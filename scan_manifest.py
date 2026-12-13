"""Scan audit metadata: target-tree digests; bookkeeping only, not sandbox
lifecycle or confinement."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import Any

# Excluded from the target-source digest: VCS, deps, build caches, scan outputs.
SKIP_PARTS = frozenset({
    ".git", "node_modules", ".venv", "venv", "__pycache__",
    "dist", "build", ".tox", ".mypy_cache", ".pytest_cache",
    ".hg", ".svn", ".idea", ".vscode", ".codegraph", "tmp",
    ".cerberus",
})

_MANIFESTS: dict[str, dict[str, Any]] = {}
_MAX_MANIFESTS = 128


def _digest_repo(repo: str | Path) -> dict[str, Any]:
    """Fast stat-based manifest: hashes relative path, size, and mtime without
    reading file contents into memory, avoiding multi-megabyte host I/O."""
    manifest = hashlib.sha256()
    base = Path(repo)
    entries: list[tuple[str, int, int]] = []
    try:
        for dirpath, dirs, filenames in os.walk(base, topdown=True, followlinks=False):
            dirs[:] = [d for d in dirs if d not in SKIP_PARTS]
            for fname in filenames:
                path = Path(dirpath) / fname
                try:
                    if path.is_symlink():
                        continue
                    rel = path.relative_to(base)
                    st = path.stat()
                    entries.append((str(rel), st.st_size, st.st_mtime_ns))
                except (OSError, ValueError):
                    continue
    except OSError:
        pass
    entries.sort(key=lambda e: e[0])
    for rel_str, size, mtime_ns in entries:
        manifest.update(f"{rel_str}\0{size}\0{mtime_ns}\0".encode())
    return {"manifest_hash": manifest.hexdigest(), "manifest_files": len(entries)}


def record_scan_manifest(repo_path: str | Path) -> dict[str, Any]:
    """Record the target tree at scan start."""
    key = str(Path(repo_path).resolve())
    try:
        record = {"repo": key, **_digest_repo(key)}
    except OSError:
        record = {"repo": key, "manifest_hash": "", "manifest_files": 0}
    while len(_MANIFESTS) >= _MAX_MANIFESTS:
        _MANIFESTS.pop(next(iter(_MANIFESTS)), None)
    _MANIFESTS[key] = record
    return dict(record)


def close_scan(repo_path: str | Path) -> dict[str, Any]:
    """Compare the target tree with its scan-start digest."""
    key = str(Path(repo_path).resolve())
    start = _MANIFESTS.get(key, {})
    try:
        end = _digest_repo(key)
    except OSError:
        end = {"manifest_hash": "", "manifest_files": 0}
    record = {
        "repo": key,
        "manifest_hash": end["manifest_hash"],
        "manifest_files": end["manifest_files"],
        "tree_changed_during_scan": bool(start.get("manifest_hash")) and (
            end.get("manifest_hash") != start.get("manifest_hash")
        ),
    }
    _MANIFESTS[key] = record
    return dict(record)
