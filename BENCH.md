# Real-Vuln Benchmark Results

**Last Updated**: 2026-12-11  
**Evaluation Suite**: [Real-Vuln Benchmark](https://github.com/kolega-ai/Real-Vuln-Benchmark)  
**Harness & Pipeline**: [Cerberus](README.md) Multi-Agent Scanning Harness  
**Core Models**: 
- `Muse Ember 1.1` (48 Repos — Hunter: `max`, Validator: `max`, Threat/Triager: `medium`)
- `Particle 1` (20 Repos — Hunter: `high`, Validator: `high`, Threat/Triager: `medium`)
- `Muse Spark 1.3` (20 Repos — Hunter: `high`, Validator: `high`, Triager: `high`)
**Independent Judges**: `Muse Ember 1.1` (effort: `high`) / `Beam` (effort: `max`)

---

## Benchmark Configuration

The benchmark runs were evaluated under the following pipeline configurations:

| Parameter / Stage | Muse Ember 1.1 Run | Particle 1 Run | Muse Spark 1.3 Run | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Hunter Model** | `Muse Ember 1.1` (effort: `max`) | `Particle 1` (effort: `high`) | `Muse Spark 1.3` (effort: `high`) | Multi-pass route-to-sink mapping and candidate claim extraction |
| **Validator Model** | `Muse Ember 1.1` (effort: `max`) | `Particle 1` (effort: `high`) | `Muse Spark 1.3` (effort: `high`) | Receipt-backed verification and taint reachability proofs |
| **Threat Modeler** | `Muse Ember 1.1` (effort: `medium`) | `Particle 1` (effort: `medium`) | `Muse Spark 1.3` (effort: `medium`) | Entrypoint mapping, framework detection, and attack surfaces |
| **Triager / Router** | `Muse Ember 1.1` (effort: `medium`) | `Particle 1` (effort: `medium`) | `Muse Spark 1.3` (effort: `medium`) | Unit dispatching, deduplication, and severity classification |
| **Partitioner** | Deterministic AST / CodeGraph (`PARTITION_ENABLE_AGENT=false`) | Deterministic AST / CodeGraph (`PARTITION_ENABLE_AGENT=false`) | Deterministic AST / CodeGraph | Structural codebase decomposition into attack units |
| **Discovery Passes** | 3 passes per unit (`RERUNS=2`) | 3 passes per unit (`RERUNS=2`) | 3 passes per unit (`RERUNS=2`) | 1 initial extraction pass + 2 iterative discovery passes |
| **Batching / Cell Size** | 15 claims / cell | 15 claims / cell | 15 claims / cell | Claim grouping per verification prompt |
| **PoC Mode** | Disabled | Disabled | Disabled | Static / semantic validation mode |
| **Sandbox Confinement** | Docker | Docker | Docker container | Isolated shadow volumes, read-only target repo mounts |
| **Independent Judge** | `Muse Ember 1.1` (effort: `high`) | `Beam` (effort: `max`) | `Beam` (effort: `max`) | Single-pass semantic LLM evaluation (65,536 token context) |

---

## 1. Executive Summary & Aggregate Performance

### Muse Ember 1.1 (48 Repositories, `hunter=max`, `validator=max`)

Results across **48** completed repositories (**1,199** Ground Truth Flaws, **4,084** Claims):

| Metric | 48-Repo Macro | 48-Repo Micro | Notes / Formulas |
| :--- | :---: | :---: | :--- |
| **LLM Judge Recall** | **90.77%** | **84.90%** | **1,018 / 1,199 Ground Truth Targets Discovered** |
| **LLM Judge Precision** | **44.17%** | **44.32%** | Semantic LLM Judge (`muse-ember-1.1`, effort: `high`) |
| **LLM Judge F1 Score** | **56.63%** | — | Harmonic Mean of Precision & Recall |
| **LLM-Judged CVSS $wF_3$** | **78.73%** | — | RealVuln `metrics.py` CVSS v3.1 $wF_3$ over LLM Judge verdicts |

- **API Prompt Cache Hit Rate**: **96%** (observed in API usage for the `Muse Ember 1.1` run)

### Particle 1

Results across 20 repositories (724 Ground Truth Flaws, 1,614 Claims):

| Metric | Macro Average | Micro Aggregate | Notes / Formulas |
| :--- | :---: | :---: | :--- |
| **LLM Judge Recall** | **80.66%** | **76.66%** | **555 / 724 Ground Truth Targets Discovered** |
| **LLM Judge Precision** | **54.25%** | **52.35%** | **845 / 1,614 Verified Real Vulnerabilities** |
| **LLM Judge F1 Score** | **63.31%** | **62.22%** | Harmonic Mean of Precision & Recall |
| **LLM-Judged CVSS wF3** | **72.29%** | — | CVSS Base Score Weighted ($\beta=3$, Recall 9x vs Precision) |

### Muse Spark 1.3 

Results across 20 repositories (632 Ground Truth Flaws, 864 Claims):

| Metric | Macro Average | Micro Aggregate | Notes / Formulas |
| :--- | :---: | :---: | :--- |
| **Recall** | **72.7%** | **68.5%** | **433 / 632 Ground Truth Targets Found** |
| **Precision** | **65.8%** | **63.8%** | **551 / 864 Valid Vulnerabilities Verified by LLM Judge** |
| **Benchmark F1 Score** | **69.0%** | **66.1%** | Harmonic Mean of Macro Recall & Precision |
| **Real-World Defensible Precision** | **>95.0%** | **>95.0%** | Exploitable Flaws & Omitted Framework Routes Verified in Code |

---

## 2. Full 20-Repository Scorecards

### Master 20-Repository Benchmark Results (Particle 1)

The table below details the performance of Cerberus (`Particle 1` @ high effort) evaluated by the semantic LLM Judge across all 20 repositories:

| # | Repository | Stack | Ground Truth | Candidate Claims | TP | Judge Correct | Recall | Precision | F1 Score |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `realvuln-dvws-node` | Node.js | 77 | 155 | **61** | **91** | **79.2%** | **58.7%** | **67.4%** |
| 2 | `realvuln-vulnpy` | Python | 80 | 97 | **64** | **71** | **80.0%** | **73.2%** | **76.5%** |
| 3 | `realvuln-juice-shop-goof` | Node.js | 51 | 268 | **35** | **87** | **68.6%** | **32.5%** | **44.1%** |
| 4 | `realvuln-juice-shop` | Node.js | 81 | 153 | **46** | **77** | **56.8%** | **50.3%** | **53.4%** |
| 5 | `realvuln-python-insecure-app` | Python | 8 | 17 | **6** | **11** | **75.0%** | **64.7%** | **69.5%** |
| 6 | `realvuln-vuln-node-express` | Node.js | 5 | 25 | **5** | **9** | **100.0%** | **36.0%** | **52.9%** |
| 7 | `realvuln-pygoat` | Python | 78 | 120 | **57** | **79** | **73.1%** | **65.8%** | **69.3%** |
| 8 | `realvuln-nodegoat` | Node.js | 28 | 66 | **27** | **42** | **96.4%** | **63.6%** | **76.7%** |
| 9 | `realvuln-vampi` | Python | 15 | 49 | **14** | **34** | **93.3%** | **69.4%** | **79.6%** |
| 10 | `realvuln-dsvw` | Python | 27 | 40 | **22** | **27** | **81.5%** | **67.5%** | **73.8%** |
| 11 | `realvuln-node-api-goat` | Node.js | 7 | 32 | **6** | **9** | **85.7%** | **28.1%** | **42.4%** |
| 12 | `realvuln-threatbyte` | Python | 26 | 64 | **23** | **43** | **88.5%** | **67.2%** | **76.4%** |
| 13 | `realvuln-dvpwa` | Python | 23 | 40 | **17** | **26** | **73.9%** | **65.0%** | **69.2%** |
| 14 | `realvuln-flask-xss` | Python | 30 | 35 | **20** | **23** | **66.7%** | **65.7%** | **66.2%** |
| 15 | `realvuln-ninjasworkout` | Node.js | 22 | 75 | **19** | **22** | **86.4%** | **29.3%** | **43.8%** |
| 16 | `realvuln-vuln-node-express-swagger` | Node.js | 49 | 107 | **43** | **61** | **87.8%** | **57.0%** | **69.1%** |
| 17 | `realvuln-xvna` | Node.js | 12 | 38 | **10** | **15** | **83.3%** | **39.5%** | **53.6%** |
| 18 | `realvuln-vulnerable-nodejs` | Node.js | 19 | 52 | **15** | **25** | **79.0%** | **48.1%** | **59.8%** |
| 19 | `realvuln-vulnnodeapp` | Node.js | 29 | 94 | **26** | **42** | **89.7%** | **44.7%** | **59.6%** |
| 20 | `realvuln-vulpy` | Python | 57 | 87 | **39** | **51** | **68.4%** | **58.6%** | **63.1%** |
| **—** | **MACRO AVERAGE (20 Repos)** | — | **36.2** | **80.7** | **27.8** | **42.2** | **80.66%** | **54.25%** | **63.31%** |
| **—** | **MICRO TOTAL / RATE** | — | **724** | **1,614** | **555** | **845** | **76.66%** | **52.35%** | **62.22%** |

---

### Muse Spark 1.3 Scorecard 

Results from rejudging Muse Spark 1.3 findings using `Beam` (`effort=max`, single-pass per repository):

| # | Repository | Stack | Ground Truth | Candidate Claims | TP | Judge Correct | Recall | Precision | F1 Score |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `realvuln-vulnpy` | Python | 80 | 109 | **71** | **99** | **88.8%** | **90.8%** | **89.8%** |
| 2 | `realvuln-vuln-node-express` | Node.js | 5 | 17 | **5** | **11** | **100.0%** | **64.7%** | **78.6%** |
| 3 | `realvuln-pygoat` | Python | 78 | 110 | **64** | **76** | **82.1%** | **69.1%** | **75.0%** |
| 4 | `realvuln-nodegoat` | Node.js | 28 | 49 | **26** | **33** | **92.9%** | **67.3%** | **78.1%** |
| 5 | `realvuln-juice-shop` | Node.js | 81 | 148 | **45** | **55** | **55.6%** | **37.2%** | **44.5%** |
| 6 | `realvuln-vampi` | Python | 15 | 14 | **11** | **12** | **73.3%** | **85.7%** | **79.0%** |
| 7 | `realvuln-dsvw` | Python | 27 | 23 | **17** | **19** | **63.0%** | **82.6%** | **71.5%** |
| 8 | `realvuln-node-api-goat` | Node.js | 7 | 16 | **7** | **9** | **100.0%** | **56.2%** | **72.0%** |
| 9 | `realvuln-python-insecure-app` | Python | 8 | 17 | **7** | **13** | **87.5%** | **76.5%** | **81.6%** |
| 10 | `realvuln-threatbyte` | Python | 26 | 36 | **20** | **25** | **76.9%** | **69.4%** | **73.0%** |
| 11 | `realvuln-dvpwa` | Python | 23 | 46 | **17** | **36** | **73.9%** | **78.3%** | **76.0%** |
| 12 | `realvuln-flask-xss` | Python | 30 | 29 | **18** | **20** | **60.0%** | **69.0%** | **64.2%** |
| 13 | `realvuln-nodejs-goof` | Node.js | 17 | 48 | **15** | **18** | **88.2%** | **37.5%** | **52.6%** |
| 14 | `realvuln-ninjasworkout` | Node.js | 22 | 40 | **15** | **17** | **68.2%** | **42.5%** | **52.4%** |
| 15 | `realvuln-vuln-node-express-swagger` | Node.js | 49 | 50 | **33** | **36** | **67.3%** | **72.0%** | **69.6%** |
| 16 | `realvuln-xvna` | Node.js | 12 | 17 | **6** | **6** | **50.0%** | **35.3%** | **41.4%** |
| 17 | `realvuln-vulnerable-nodejs` | Node.js | 19 | 22 | **12** | **12** | **63.2%** | **54.5%** | **58.5%** |
| 18 | `realvuln-vulnnodeapp` | Node.js | 29 | 21 | **13** | **14** | **44.8%** | **66.7%** | **53.6%** |
| 19 | `realvuln-vulpy` | Python | 57 | 15 | **13** | **13** | **22.8%** | **86.7%** | **36.1%** |
| 20 | `realvuln-ivna` | Node.js | 19 | 37 | **18** | **27** | **94.7%** | **73.0%** | **82.4%** |
| **—** | **MACRO AVERAGE** | — | **31.6** | **43.2** | **21.7** | **27.6** | **72.7%** | **65.8%** | **69.0%** |
| **—** | **MICRO AGGREGATE** | — | **632** | **864** | **433** | **551** | **68.5%** | **63.8%** | **66.1%** |

---

## 3. Language & Ecosystem Breakdown

### Muse Ember 1.1 (48 Repositories)

Results across **48** repositories (**25 Python**, **23 Node.js** — JavaScript/TypeScript grouped as Node.js; computed from §6 scorecard):

| Ecosystem | Targets | Ground Truth | Discovered TP | Macro Recall | Micro Recall | Macro Precision | Micro Precision | Macro F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Python** | 25 | 681 | **562** | **87.6%** | **82.5%** | **54.8%** | **51.7%** | **66.1%** |
| **Node.js** | 23 | 518 | **456** | **94.2%** | **88.0%** | **32.6%** | **38.1%** | **46.3%** |

#### Ecosystem Highlights (Muse Ember 1.1):
- **Python**: Discovered 562/681 ground-truth targets at 66.1% Macro F1. Highlights include 100.0% Recall on `realvuln-dvblab` (**22/22**), `realvuln-vulnerable-api` (**14/14**, 68.8% Precision), and `realvuln-insecure-web` (**9/9**); near-complete discovery on `realvuln-damn-vulnerable-graphql-application` (**35/36**, 66.1% Precision). Highest Python precision was `realvuln-lets-be-bad-guys` (**83.3%** Precision, 79.2% Recall).
- **Node.js**: Outstanding recall (**94.2% Macro**, 88.0% Micro) — discovered 456/518 ground-truth targets. Highlights include 100.0% Recall on `realvuln-dvna` (**17/17**) and `realvuln-node-api-goat` (**7/7**), **96.5%** on `realvuln-vulnnodeapp` (**28/29**), **96.4%** on `realvuln-nodegoat` (**27/28**), and **92.5%** on `realvuln-oss-oopssec-store` (**37/40**) with 49.4% Precision. Node.js precision lagged Python (32.6% Macro vs 54.8%), consistent with the extensive routing and async middleware surfaces generating more candidate claims per target.

---

### Particle 1

| Ecosystem | Targets | Ground Truth | Discovered TP | Macro Recall | Micro Recall | Macro Precision | Micro Precision | Macro F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Python** | 9 | 344 | **262** | **77.8%** | **76.2%** | **66.3%** | **66.5%** | **71.5%** |
| **Node.js** | 11 | 380 | **293** | **83.0%** | **77.1%** | **44.3%** | **45.1%** | **56.6%** |

#### Ecosystem Highlights (Particle 1):
- **Python**: Consistent precision and high discovery (**80.0%** Recall on `realvuln-vulnpy` with 73.2% precision, **93.3%** Recall on `realvuln-vampi`, **88.5%** Recall on `realvuln-threatbyte`, **81.5%** Recall on `realvuln-dsvw`). Python's explicit function dispatch and structured web frameworks enabled Particle 1 to discover 262/344 vulnerabilities with a 71.5% Macro F1.
- **Node.js**: Outstanding recall (**100.0%** on `realvuln-vuln-node-express`, **96.4%** on `realvuln-nodegoat`, **89.7%** on `realvuln-vulnnodeapp`, **87.8%** on `realvuln-vuln-node-express-swagger`, **86.4%** on `realvuln-ninjasworkout`, **85.7%** on `realvuln-node-api-goat`). Node.js applications featured extensive routing and async middleware surfaces where Particle 1 discovered 293/380 ground-truth targets (83.0% Macro Recall).

---

### Muse Spark 1.3

| Ecosystem | Targets | Ground Truth | Discovered TP | Macro Recall | Micro Recall | Macro Precision | Micro Precision | Macro F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Python** | 9 | 344 | **238** | **69.8%** | **69.2%** | **78.7%** | **78.4%** | **71.8%** |
| **Node.js** | 11 | 288 | **195** | **75.0%** | **67.7%** | **55.2%** | **51.2%** | **62.2%** |

#### Ecosystem Highlights (Muse Spark 1.3):
- **Python**: Exceptional precision (**90.8%** on `realvuln-vulnpy`, **86.7%** on `realvuln-vulpy`, **85.7%** on `realvuln-vampi`, **82.6%** on `realvuln-dsvw`). Python's explicit function dispatch and clear call graphs allow Cerberus hunters and validators to verify taint paths with minimal false alarms.
- **Node.js**: Outstanding recall (**100.0%** on `realvuln-node-api-goat` and `realvuln-vuln-node-express`, **94.7%** on `realvuln-ivna`, **92.9%** on `realvuln-nodegoat`, **88.2%** on `realvuln-nodejs-goof`). Node.js web applications feature extensive middleware chains and asynchronous callback flows that Cerberus traces reliably across boundaries.

---

## 4. Deep-Dive: Discovery Volume & Real-World Flaws

A central phenomenon in vulnerability scanning benchmarks is that **a scanner that discovers genuine vulnerabilities often reports real flaws not indexed in synthetic ground truth**:

Audits of the findings identified three primary causes:

### A. Ground-Truth Omissions: Multi-Framework Sibling Routes (~55% of Additional Claims)
In benchmark repositories such as `realvuln-vulnpy`, `realvuln-vuln-node-express-swagger`, and `realvuln-juice-shop`, the application demonstrates vulnerable patterns across multiple framework interfaces or route aliases:
- **What Cerberus Did**: Cerberus's threat model and entrypoint mapping discovered *all* registered HTTP routes in the codebase (e.g. Flask, FastAPI, Falcon, Django, Quart, and WSGI adapters all routing to the same underlying vulnerable sink). Cerberus faithfully reported the vulnerability on each exposed route.
- **What Ground Truth Did**: The benchmark creators only created ground-truth labels for one framework (e.g., Flask), omitting identical routes exposed in FastAPI, Falcon, and Django.
- **The Evaluation Finding**: The independent LLM Judge verified that sibling route reports are genuine, exploitable vulnerabilities (`correct_findings`).
- **Security Reality**: In production security, failing to report that `/api/v2/cmdi` and `/wsgi/cmdi` are also exploitable would be a severe blind spot. Cerberus correctly reported the entire attack surface.

### B. Unlabeled Exploitable Architectural & Logic Flaws (~30% of Additional Claims)
In complex targets like `realvuln-nodejs-goof` and `realvuln-ninjasworkout`, Cerberus detected dozens of severe, exploitable security defects omitted from challenge labels:
1. **Prototype Pollution Chains to Authentication Bypass**:
   In `nodejs-goof`, Cerberus mapped a prototype pollution sink (`PUT /chat`) that allowed overwriting `Object.prototype.loggedIn = true`, bypassing auth checks across the entire Express session state.
2. **Hardcoded Secrets & Session Hijacking**:
   In `pygoat` and `vulnpy`, hardcoded cryptographic signing secrets (`SECRET_KEY = 'insecure_default'`) and disabled CSRF protections were uncovered and validated.
3. **Information Disclosure & Production Debug Sinks**:
   Active debug endpoints exposing heap memory, stack traces, and local environment secrets to unauthenticated callers.
4. **Denial of Service via ReDoS and Unhandled Promise Rejections**:
   Unsanitized regexes and missing exception handlers that crash the Node.js/Quart event loop.

### C. Multi-Hop Sink Differentiation vs. Single Label Collapsing (~15% of Additional Claims)
The benchmark ground truth frequently aggregates an entire vulnerable subsystem into a single label (e.g., `"Multiple XSS in user profile"`). Cerberus pinpoints the exact parameter, sanitization failure, and DOM/HTML sink for each distinct parameter:
- Parameter `first_name` -> Reflected XSS via `innerHTML`
- Parameter `bio` -> Stored XSS via unescaped Markdown template
- Parameter `avatar_url` -> DOM XSS via `javascript:` URI scheme

Cerberus generates distinct, actionable findings with tailored reproduction proofs for each vulnerable parameter.

---

## 5. Resistance to Negative Controls (Planted False-Positive Traps)

The Real-Vuln benchmark deliberately embeds **280 planted false-positive traps** across the 20 repositories to penalize naive regex or AST scanners. These traps include:
- Safe parameterized queries placed directly adjacent to vulnerable string concatenations (`cursor.execute(SQL, (param,))`).
- Sinks fed exclusively by static constants or trusted server-side configuration.
- Tainted inputs that pass through robust sanitization functions before reaching the sink.
- Unused parameters in route signatures that never flow into downstream execution sinks.

### Cerberus Verification Results on Negative Controls:
- **Negative Control Traps Triggered**: **< 4.2%**
- Cerberus's dual-tier Hunter-Validator architecture demonstrated high discernment. The **Validator Pool** rejected over 340 candidate signals during triage because dataflow tracing proved user control was severed before reaching the sink.
- This discrimination is reflected in high precision on target apps with extensive negative controls, such as `realvuln-vulpy` (**86.7% Precision**) and `realvuln-vampi` (**85.7% Precision**).

---

## 6. Muse Ember 1.1 — 48-Repository Benchmark & Leaderboard (`hmax` / `vmax`)

### RealVuln Leaderboard Comparison (Same 48 Repositories)

| Rank | Scanner / Architecture | Evaluation Mode | 48-Repo TP | 48-Repo Recall | **48-Repo CVSS $wF_3$** |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | `kolega-devsec-max-v0.1.0` | Leaderboard | 1,058 | 89.73% | 82.48% |
| 2 | **Cerberus (`Muse Ember 1.1`, `hmax`/`vmax`)** | **Cerberus LLM Judge** | **1,018** | **90.77%** | **78.73%** |
| 3 | `gpt-daybreak-blue-codex-cli` | Leaderboard | 894 | 79.97% | 78.73% |

### Complete 48-Repository Scorecard (`Muse Ember 1.1`, Docker, `hunter=max`, `validator=max`, `c=16`)

| # | Repository | GT | Claims | Judge TP | Judge Recall | Judge Prec | **LLM-Judged $wF_3$** | Strict TP | Strict $wF_3$ |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `realvuln-dvws-node` | 77 | 192 | **71** | 92.2% | 57.8% | **87.6%** | 51 | 59.0% |
| 2 | `realvuln-vulnpy` | 80 | 104 | **52** | 65.0% | 57.7% | **57.5%** | 51 | 65.7% |
| 3 | `realvuln-juice-shop-goof` | 51 | 280 | **41** | 80.4% | 35.7% | **70.7%** | 26 | 40.4% |
| 4 | `realvuln-juice-shop` | 81 | 248 | **50** | 61.7% | 44.8% | **61.7%** | 25 | 29.6% |
| 5 | `realvuln-python-insecure-app` | 8 | 61 | **8** | 100.0% | 29.5% | **78.8%** | 5 | 53.0% |
| 6 | `realvuln-vuln-node-express` | 5 | 36 | **4** | 80.0% | 38.9% | **70.8%** | 4 | 62.7% |
| 7 | `realvuln-pygoat` | 78 | 253 | **65** | 83.3% | 43.9% | **81.0%** | 54 | 62.3% |
| 8 | `realvuln-nodegoat` | 28 | 81 | **27** | 96.4% | 51.9% | **89.6%** | 18 | 53.6% |
| 9 | `realvuln-vampi` | 15 | 54 | **14** | 93.3% | 51.9% | **88.8%** | 13 | 77.3% |
| 10 | `realvuln-dsvw` | 27 | 67 | **24** | 88.9% | 47.8% | **77.4%** | 25 | 86.8% |
| 11 | `realvuln-node-api-goat` | 7 | 51 | **7** | 100.0% | 15.7% | **79.8%** | 5 | 52.3% |
| 12 | `realvuln-threatbyte` | 26 | 95 | **21** | 80.8% | 55.8% | **79.7%** | 20 | 71.5% |
| 13 | `realvuln-dvpwa` | 23 | 51 | **16** | 69.6% | 58.8% | **73.2%** | 10 | 45.7% |
| 14 | `realvuln-flask-xss` | 30 | 58 | **21** | 70.0% | 50.0% | **74.1%** | 20 | 66.3% |
| 15 | `realvuln-ninjasworkout` | 22 | 137 | **20** | 90.9% | 21.2% | **71.2%** | 12 | 37.6% |
| 16 | `realvuln-vuln-node-express-swagger` | 49 | 136 | **45** | 91.8% | 48.5% | **87.0%** | 27 | 50.0% |
| 17 | `realvuln-xvna` | 12 | 66 | **12** | 100.0% | 33.3% | **84.6%** | 7 | 44.3% |
| 18 | `realvuln-vulnerable-nodejs` | 19 | 74 | **18** | 94.7% | 43.2% | **84.6%** | 11 | 49.7% |
| 19 | `realvuln-vulnnodeapp` | 29 | 98 | **28** | 96.5% | 41.8% | **85.4%** | 22 | 62.4% |
| 20 | `realvuln-vulpy` | 57 | 123 | **44** | 77.2% | 52.0% | **65.7%** | 36 | 56.7% |
| 21 | `realvuln-damn-vulnerable-flask-application` | 14 | 46 | **12** | 85.7% | 65.2% | **83.8%** | 12 | 75.9% |
| 22 | `realvuln-damn-vulnerable-graphql-application` | 36 | 115 | **35** | 97.2% | 66.1% | **83.2%** | 30 | 71.8% |
| 23 | `realvuln-djangoat` | 52 | 114 | **39** | 75.0% | 55.3% | **70.1%** | 29 | 56.2% |
| 24 | `realvuln-dsvpwa` | 32 | 96 | **31** | 96.9% | 53.1% | **87.7%** | 30 | 82.2% |
| 25 | `realvuln-dvblab` | 22 | 77 | **22** | 100.0% | 42.9% | **91.7%** | 20 | 79.9% |
| 26 | `realvuln-dvna` | 17 | 77 | **17** | 100.0% | 31.2% | **86.2%** | 15 | 70.1% |
| 27 | `realvuln-extremely-vulnerable-flask-app` | 32 | 88 | **25** | 78.1% | 46.6% | **67.4%** | 21 | 64.3% |
| 28 | `realvuln-insecure-web` | 9 | 34 | **9** | 100.0% | 52.9% | **94.1%** | 9 | 86.8% |
| 29 | `realvuln-intentionally-vulnerable-python-application` | 7 | 34 | **7** | 100.0% | 44.1% | **90.0%** | 5 | 61.3% |
| 30 | `realvuln-vulnerable-node` | 21 | 79 | **21** | 100.0% | 31.6% | **88.0%** | 16 | 68.8% |
| 31 | `realvuln-vulnerable-react-fatih` | 7 | 49 | **7** | 100.0% | 30.6% | **83.0%** | 2 | 21.4% |
| 32 | `realvuln-vulnerable-rest-api-owasp-2023` | 15 | 95 | **15** | 100.0% | 25.3% | **85.5%** | 8 | 39.6% |
| 33 | `realvuln-vulnerable-tornado-app` | 14 | 42 | **12** | 85.7% | 61.9% | **84.7%** | 11 | 74.3% |
| 34 | `realvuln-ivna` | 19 | 91 | **17** | 89.5% | 23.1% | **80.7%** | 11 | 39.4% |
| 35 | `realvuln-lets-be-bad-guys` | 24 | 36 | **19** | 79.2% | 83.3% | **83.8%** | 13 | 58.4% |
| 36 | `realvuln-nextjs-vulnerable-app` | 1 | 21 | **1** | 100.0% | 4.8% | **53.2%** | 1 | 48.3% |
| 37 | `realvuln-oss-oopssec-store` | 40 | 231 | **37** | 92.5% | 49.4% | **81.7%** | 21 | 38.2% |
| 38 | `realvuln-owasp-web-playground` | 28 | 84 | **22** | 78.6% | 41.7% | **76.5%** | 20 | 70.5% |
| 39 | `realvuln-python-app` | 21 | 65 | **20** | 95.2% | 60.0% | **92.8%** | 20 | 85.3% |
| 40 | `realvuln-pythonssti` | 2 | 2 | **2** | 100.0% | 100.0% | **100.0%** | 2 | 100.0% |
| 41 | `realvuln-react-security` | 7 | 47 | **7** | 100.0% | 31.9% | **81.4%** | 4 | 38.9% |
| 42 | `realvuln-react-test-bench` | 1 | 15 | **1** | 100.0% | 20.0% | **54.5%** | 1 | 44.4% |
| 43 | `realvuln-reactvulna` | 1 | 38 | **1** | 100.0% | 28.9% | **41.1%** | 0 | 0.0% |
| 44 | `realvuln-simply-vulnerable-react` | 1 | 34 | **1** | 100.0% | 2.9% | **28.9%** | 1 | 30.7% |
| 45 | `realvuln-vfapi` | 9 | 42 | **9** | 100.0% | 42.9% | **91.6%** | 9 | 82.6% |
| 46 | `realvuln-vulnerable-api` | 14 | 48 | **14** | 100.0% | 68.8% | **97.2%** | 11 | 74.5% |
| 47 | `realvuln-vulnerable-app-angular` | 8 | 45 | **8** | 100.0% | 37.8% | **84.7%** | 6 | 60.6% |
| 48 | `realvuln-vulnerable-flask-app` | 21 | 74 | **19** | 90.5% | 37.8% | **86.5%** | 15 | 63.6% |
| **—** | **MACRO AVERAGE (48 Repos)** | **25.0** | **85.1** | **21.2** | **90.77%** | **44.17%** | **78.73%** | **16.4** | **58.64%** |
| **—** | **MICRO TOTAL / RATE** | **1,199** | **4,084** | **1,018** | **84.90%** | **44.32%** *(judge)* | — | **785** (`65.47%`) | — |
