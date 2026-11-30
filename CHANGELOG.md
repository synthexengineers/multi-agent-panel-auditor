# Changelog

All notable changes to **Multi-Agent Panel Auditor** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-11-30

### Added
- **5-Phase Blind-First Workflow (`SKILL.md`):** Added Language Mirroring Rule, Calibration Modes (`Quick`, `Standard`, `Deep`), Round 2 Adversarial Debate, mandatory `file:line` evidence anchoring, and Empirical Falsification Matrix.
- **Six Domain Archetypes (`references/panel-archetypes.md`):** Expanded from 4 to 6 structured domain archetypes (Product/MVP/Pricing, Architecture/Security, UX/CRO, Commercial Proposals/RFCs, Adversarial Code/PR Review, and Go-To-Market/Positioning) with `archetype_group` calibration tables and Deep debate pairings.
- **Prompt & Schema Contracts (`references/prompts-and-schemas.md`):** Added standardized anti-complacency blocks, dual Markdown + JSON output contracts, Blind-First Round 1/Round 2 templates, and Debate Rebuttal prompts.
- **Multi-Platform Adapters (`references/platform-adapters.md`):** Added copy-ready parallel orchestration templates for Antigravity, Claude Code, Codex, OpenCode, Cursor, Windsurf, Gemini CLI, and isolated sequential fallback.
- **Deterministic Python Tooling (`scripts/`):**
  - `scripts/van_westendorp.py`: Deterministic Van Westendorp PSM intersection engine computing PMC, OPP, IDP, PME, and APR from Python 3.10+ stdlib only.
  - `scripts/synthesize_panel.py`: Deterministic score statistics, verdict aggregation, polarization detection, convergence clustering, and evidence coverage calculator.
  - `scripts/validate_skill_and_report.py`: Skill package linter and audit report quality gate checking required sections, placeholders, Mermaid syntax, and ASCII punctuation hygiene.
- **Bilingual Documentation, Assets, Tests & OSS Governance:** Added Synthex Refined Tech SVG banner, English and Spanish READMEs, full pytest + stdlib coverage suite (`>= 80%`), sample audit report (`examples/sample-audit-report.md`), MIT license, security policy, code of conduct, and GitHub Actions CI matrix across Python 3.10-3.13.

### Changed
- Replaced manual LLM score averaging and ad-hoc pricing guesses with deterministic Python aggregation and Blind-First Round 1 isolation.
- Migrated all documentation and templates to strict ASCII punctuation and English/Spanish parity.

## [1.0.0] - 2026-06-15

### Added
- Initial release of `multi-agent-panel-auditor` skill specification (`SKILL.md`) with a 4-phase parallel subagent audit flow.
- Initial catalog of 4 panel archetypes (`references/panel-archetypes.md`) covering Product/MVP, Architecture/Security, UX/CRO, and Commercial Proposals.
- Baseline The Mom Test anti-complacency instructions and Van Westendorp blind estimation prompt pattern.
