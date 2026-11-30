[English](README.md) | [Español](README.es.md)

![Multi-Agent Panel Auditor by Synthex](assets/banner.svg)

[![CI](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-E0F9B5.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-2.0.0-1A1A1A.svg)](SKILL.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Built by Synthex](https://img.shields.io/badge/Built_by-Synthex_Engineers-111111.svg)](https://synthex-engineers.netlify.app)

**Adversarial multi-perspective auditing for products, architectures, code, UX, and pricing.**

---

## Why Single-Agent Reviews Give You False Confidence

Asking one AI assistant to review your MVP spec, pricing page, pull request, or system architecture reliably produces polite agreement and shallow praise. A single context window blends roles together, anchors immediately on your proposed price, and glosses over real-world switching costs.

**Multi-Agent Panel Auditor** replaces optimistic single-viewpoint feedback with a structured, cognitively isolated panel of **4 to 12+ skeptical personas**:

- **Zero Politeness Bias:** Enforces *The Mom Test* anti-complacency rules so every reviewer hunts for operational blockers, migration pain, and budget ceilings.
- **Blind-First Anti-Anchoring:** Evaluators estimate willingness-to-pay via **Van Westendorp Price Sensitivity Meter (PSM)** *before* seeing your actual pricing sheet.
- **Evidence Anchoring:** Every reported `dealbreaker` must cite an exact `file:line` reference or `MISSING_ARTIFACT:<path>` tag.
- **Deterministic Math:** Python 3.10+ stdlib-only scripts compute panel averages, convergence clusters, polarization, and Van Westendorp intersections instead of relying on LLM arithmetic.
- **Empirical Falsification Gate:** Every audit ends with concrete human/system experiments and falsification thresholds rather than blind ship recommendations.

---

## 5-Phase Blind-First Architecture

```mermaid
flowchart TD
    P1["Phase 1: Scope, Mode & Heterogeneous Panel Design"] --> P2["Phase 2: Cognitive Isolation & Blind-First Anti-Anchoring"]
    P2 --> P3["Phase 3: Parallel Multi-Platform Dispatch"]
    P3 -->|"Round 1 Role Cards + JSON"| P4["Phase 4: Deterministic Synthesis & Van Westendorp PSM"]
    P2 -.->|"Optional Round 2: Pricing Reveal / Deep Debate"| P3
    P4 --> P5["Phase 5: Consolidated Report, Falsification Matrix & Quality Gate"]
```

1. **Scope & Panel Design:** Bound target artifacts, select one of 6 archetypes, and balance 5 canonical `archetype_group` perspectives (`decision_maker`, `operator`, `incumbent`, `manual`, `edge_case`).
2. **Cognitive Isolation & Blind-First:** Run Round 1 without peer visibility and without pricing artifacts so value perception is unanchored.
3. **Parallel Multi-Platform Dispatch:** Fan out isolated subagents in a single turn across Antigravity, Claude Code, Codex, OpenCode, Cursor, Windsurf, or Gemini CLI.
4. **Deterministic Aggregation:** Run `synthesize_panel.py` and `van_westendorp.py` on collected JSON outputs to calculate verified statistics.
5. **Consolidated Report & Quality Gate:** Generate the 9-section report, define empirical falsification tests, and verify compliance with `validate_skill_and_report.py`.

---

## Calibration Modes

| Mode | Panel Size | Rounds | Best Used For |
| :--- | :--- | :--- | :--- |
| **Quick** | 4 profiles | 1 round | Fast sanity checks on focused PR diffs, hero copy, or narrow RFCs |
| **Standard** | 6-8 profiles | 1 round (+ Blind-First pricing reveal if commercial) | Default mode for MVPs, API/security reviews, UX/CRO funnels, and B2B proposals |
| **Deep** | 10-12+ profiles | 1 primary + optional Round 2 Adversarial Debate | High-stakes launches, enterprise pricing, core architecture rewrites, and GTM pivots |

---

## 6 Domain Archetypes

| Code | Archetype | Primary Artifacts Audited | Default Mode |
| :--- | :--- | :--- | :--- |
| **A** | **Product, MVP & Pricing Validation** | Specs, PRDs, prototypes, Blind-First pricing sheets | Standard (8) |
| **B** | **Software Architecture, APIs & Security** | Architecture docs, OpenAPI, DB schemas, IaC, core services | Standard (6-8) |
| **C** | **UX, Onboarding & Landing Page CRO** | Landing pages, onboarding flows, Figma specs, conversion copy | Standard (6) |
| **D** | **Commercial Proposals, RFCs & Technical Docs** | Client quotes, SOWs, budget breakdowns, architecture RFCs | Standard (6) |
| **E** | **Adversarial Code & Pull Request Review** | Git diffs, PR descriptions, test suites, DB migrations | Quick (4) |
| **F** | **Go-To-Market, Messaging & Positioning** | Positioning canvas, ICP docs, battlecards, outbound scripts | Standard (6-8) |

See [references/panel-archetypes.md](references/panel-archetypes.md) for full calibration tables and Deep debate pairings.

---

## Installation

### Quick Install (Agent Skills CLI)

```bash
npx skills add synthexengineers/multi-agent-panel-auditor
```

### Manual Installation by Platform

Clone or copy this repository into your agent runtime's skills directory (see [references/platform-adapters.md](references/platform-adapters.md) for copy-ready dispatch prompts):

- **Antigravity:**
  Copy the skill folder to your workspace `.agents/skills/multi-agent-panel-auditor/` or global `~/.gemini/config/skills/multi-agent-panel-auditor/`. Uses parallel `invoke_subagent` calls in a single turn with `TypeName: "research"` and `Model: "inherit"`.
- **Claude Code:**
  Copy the skill folder to `.claude/skills/multi-agent-panel-auditor/` (project) or `~/.claude/skills/multi-agent-panel-auditor/` (global). Uses parallel `Agent` / `Task` calls in one assistant turn.
- **Codex / OpenCode:**
  Copy the skill folder to `.agents/skills/multi-agent-panel-auditor/` or `~/.codex/skills/multi-agent-panel-auditor/`. Supports native parallel subagent workers or headless `codex exec --sandbox read-only` shell loops.
- **Cursor / Windsurf / Gemini CLI:**
  Place the skill under `.cursor/skills/`, `.windsurf/skills/`, or `.gemini/skills/multi-agent-panel-auditor/`. Supports parallel subagents, isolated `@file` chats, or parallel `gemini -p` workers.

---

## Deterministic Scripts CLI

All scripts in `scripts/` use **Python 3.10+ standard library only** with zero external runtime dependencies.

### 1. Van Westendorp Price Sensitivity Meter (`van_westendorp.py`)

```bash
# Output deterministic PMC, OPP, IDP, PME, and APR as JSON
python scripts/van_westendorp.py --input pricing_input.json --format json

# Render a Markdown pricing summary table
python scripts/van_westendorp.py --input pricing_input.json --format markdown
```

### 2. Panel Synthesis Engine (`synthesize_panel.py`)

```bash
# Compute mean/median/stdev scores, verdict counts, convergence tags, and evidence coverage
python scripts/synthesize_panel.py --input panel_input.json --format json

# Generate a formatted Markdown synthesis summary
python scripts/synthesize_panel.py --input panel_input.json --format markdown
```

### 3. Skill & Audit Report Validator (`validate_skill_and_report.py`)

```bash
# Validate the skill package structure, frontmatter, and reference links
python scripts/validate_skill_and_report.py --skill .

# Validate a generated audit report for required sections, placeholders, and ASCII hygiene
python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md

# Emit machine-readable JSON validation output
python scripts/validate_skill_and_report.py --skill . --report examples/sample-audit-report.md --json
```

---

## Sample Output

Inspect a complete end-to-end audit output generated with this workflow in [examples/sample-audit-report.md](examples/sample-audit-report.md).

---

## Repository Structure

```text
multi-agent-panel-auditor/
|-- SKILL.md                         # Core 5-phase Blind-First skill specification
|-- references/
|   |-- panel-archetypes.md          # 6 domain archetypes, calibration tables, debate pairs
|   |-- prompts-and-schemas.md       # Anti-complacency prompts & JSON/Markdown contracts
|   `-- platform-adapters.md         # Multi-runtime parallel orchestration patterns
|-- scripts/
|   |-- van_westendorp.py            # Deterministic Van Westendorp PSM calculator
|   |-- synthesize_panel.py          # Panel aggregation, convergence & evidence stats
|   `-- validate_skill_and_report.py # Skill & report structural quality gate
|-- examples/
|   `-- sample-audit-report.md       # Complete reference audit report
|-- tests/                           # Pytest + stdlib coverage suite (>= 80% required)
|-- assets/banner.svg                # Official Synthex Refined Tech repository banner
|-- AGENTS.md                        # Repository domain governance memory
`-- .github/workflows/ci.yml         # Python 3.10-3.13 CI test and validation pipeline
```

---

## Contributing & Governance

- Read [CONTRIBUTING.md](CONTRIBUTING.md) for TDD requirements (`>= 80%` coverage), Conventional Commits, and local verification commands.
- Review [SECURITY.md](SECURITY.md) for private vulnerability disclosure (`48h` acknowledgement SLA).
- Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Released under the [MIT License](LICENSE).

---

<div align="center">
  <strong>Built by <a href="https://synthex-engineers.netlify.app">Synthex Engineers</a></strong><br/>
  Authored by <a href="https://github.com/mininh1206">Daniel Marchena Jiménez</a> |
  <a href="https://github.com/synthexengineers">GitHub</a> |
  <a href="https://www.linkedin.com/company/synthex-engineers/">LinkedIn</a> |
  <a href="mailto:synthexengineers@gmail.com">synthexengineers@gmail.com</a>
</div>
