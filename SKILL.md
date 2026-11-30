---
name: multi-agent-panel-auditor
description: Orchestrates parallel independent subagent panels (4-12+ heterogeneous skeptical profiles) to audit, stress-test, and validate products, MVPs, software architectures, APIs, code/PRs, UX/CRO flows, pricing strategies, GTM positioning, and commercial proposals from multiple real-world perspectives. Enforces The Mom Test anti-complacency, Blind-First anti-anchoring pricing evaluation (Van Westendorp PSM), evidence anchoring (file:line citations), optional Deep adversarial debate, and deterministic Python aggregation. Trigger whenever the user asks to launch subagents to audit, simulate skeptical customers or users, critique from multiple angles, stress-test pricing or architecture, validate an MVP or proposal, or run a multi-perspective red-team review.
license: MIT
metadata:
  author: Synthex Engineers
  version: "2.0.0"
  repository: https://github.com/synthexengineers/multi-agent-panel-auditor
---

# Multi-Agent Panel Auditor

Orchestrate an independent, skeptical panel of specialized subagents to audit any software product, MVP, system architecture, Pull Request, UX/CRO funnel, GTM strategy, or commercial proposal before writing code, refactoring, or launching to market.

The objective is to replace optimistic single-viewpoint reviews with a **realistic adversarial audit** that exposes blocking dealbreakers, switching-cost friction, architectural bottlenecks, pricing ceilings, and testable empirical hypotheses.

---

## When to Trigger (and When to Skip)

- **Use this skill when:**
  - Evaluating an MVP spec, commercial pricing sheet, B2B proposal, or GTM positioning before investing build or campaign budget.
  - Red-teaming software architecture, multi-tenant APIs, database migrations, or non-trivial Pull Requests from opposing engineering and security angles.
  - Diagnosing UX/onboarding drop-off or landing page conversion leaks across distinct buyer and operator personas.
- **Do NOT use this skill when:**
  - Making trivial single-file edits, typo fixes, or isolated deterministic bug fixes covered by standard unit tests.
  - Executing straightforward implementation tasks where no multi-stakeholder validation or adversarial critique was requested.

---

## Language Mirroring Rule (Mandatory)

These skill instructions are authored in English for universal cross-agent compatibility. However, **the orchestrator MUST mirror the exact language of the user's request** across every stage:

1. **Subagent Prompts & Follow-Ups:** Write all Round 1 prompts, persona constraints, Blind-First instructions, and Round 2 reveals in the exact language used by the user (unless the user explicitly requests a different output language).
2. **Consolidated Deliverables:** Write all final report headings, Executive Summary prose, Role Cards, verbatim quotes, Empirical Falsification tests, and Action Plans in that same target language.
3. **Script Schema Boundary:** Keep JSON property names and enum literals (`go`, `conditional`, `no-go`, `quick`, `standard`, `deep`, `incumbent`, `manual`, `operator`, `decision_maker`, `edge_case`) in English so deterministic Python aggregation scripts validate cleanly, while writing human-readable text fields (`role`, `current_stack`, `summary`, `top_value`, `price_signal`) in the target language.
4. **Pure Formatting Discipline:** Use standard ASCII punctuation across all outputs and avoid untrimmed template markers or unfinished placeholder tokens.

---

## Calibration Modes

Select the audit intensity to match project blast radius, commercial stakes, and token budget:

| Mode | Panel Size | Rounds | Best Used For |
| :--- | :--- | :--- | :--- |
| **Quick** | 4 profiles | 1 round | Fast sanity check on focused PR diffs, landing hero copy, or narrow technical RFCs |
| **Standard** | 6-8 profiles | 1 round (+ Round 2 pricing reveal if commercial) | Default mode for MVPs, API/security audits, UX/CRO funnels, GTM positioning, and B2B proposals |
| **Deep** | 10-12+ profiles | 1 primary + optional Round 2 Adversarial Debate | High-stakes launches, enterprise pricing overhauls, core architecture rewrites, or multi-region GTM |

### Deep Mode Adversarial Debate Rules
- When running in **Deep** mode, optionally select **2-3 high-tension opposing pairs** from `references/panel-archetypes.md` (for example, *AppSec Auditor* vs *API Consumer*, or *Budget-Constrained Skeptic* vs *High-Scale Multi-Site Manager*).
- Provide each participant with a 3-4 line summary of its counterpart's Round 1 verdict and cited evidence.
- Require each participant to return a **~100-word evidence-backed rebuttal** highlighting understated risks, overstated blockers, and one concrete compromise boundary.

---

## 5-Phase Audit Workflow

### Phase 1: Scope, Mode Selection, and Heterogeneous Panel Design

1. **Bound the Target Artifacts:**
   - Enumerate the exact files, architecture docs, specs, PR diffs, UX flows, or proposals under audit.
   - Immediately separate **non-pricing artifacts** from **pricing artifacts** (fee tables, quote breakdowns, tier matrices) whenever commercial pricing is in scope.
2. **Select Domain Archetype and Mode:**
   - Read `references/panel-archetypes.md` and select one of the 6 canonical archetypes:
     - **A.** Product, MVP & Pricing Validation (B2B / B2C / B2B2C)
     - **B.** Software Architecture, APIs & Security
     - **C.** UX, Onboarding & Landing Page CRO
     - **D.** Commercial Proposals, RFCs & Technical Docs
     - **E.** Adversarial Code & Pull Request Review
     - **F.** Go-To-Market, Messaging & Positioning
   - Pick `Quick` (4), `Standard` (6-8), or `Deep` (10-12+) using the archetype Calibration Table.
3. **Enforce Structural Heterogeneity:**
   - Never assemble a panel of identical mindsets. Every panel MUST balance these 5 `archetype_group` perspectives:
     - `decision_maker`: Budget holder or executive sponsor who signs checks and owns ROI accountability.
     - `operator`: Daily hands-on operator or developer who uses the system continuously and holds operational veto.
     - `incumbent`: Current payer of a competing vendor or legacy toolchain with real migration and switching costs.
     - `manual`: Spreadsheet, paper, email, or ad-hoc script user with strong status-quo inertia and low setup tolerance.
     - `edge_case`: Skeptical extreme-constraint profile (24/7 uptime, strict GDPR/NIS2 compliance, minimal budget, accessibility, or high concurrency).

---

### Phase 2: Cognitive Isolation and Blind-First Anti-Anchoring Protocol

1. **Strict Cognitive Isolation:**
   - In Round 1, each subagent receives only the bounded target artifacts and its assigned persona.
   - Subagents MUST NOT read peer critiques, shared scratchpads, or consensus summaries during Round 1.
2. **Blind-First Pricing Protocol (Anti-Anchoring):**
   - Whenever commercial pricing is part of the audit, execute pricing in two strictly isolated stages:
     - **Round 1 (Blind Value Assessment):** Explicitly OMIT all pricing files, tier tables, and budget quotes from every subagent's prompt and file list. Instruct the subagent to estimate its 4-point **Van Westendorp Price Sensitivity Meter (PSM)** thresholds (`too_cheap`, `bargain`, `expensive`, `too_expensive`) solely from perceived workflow value and current incumbent spend.
     - **Round 2 (Pricing Reveal):** After locking all Round 1 JSON estimates, send a follow-up prompt (or isolated Round 2 call containing that role's Round 1 assessment plus the pricing document) to capture candid friction against actual prices, seat rules, and tier gating.
3. **The Mom Test Anti-Complacency:**
   - Inject the verbatim anti-complacency block from `references/prompts-and-schemas.md`.
   - Forbid polite filler ("looks comprehensive", "very promising", "solid work"). Force concrete quantification of migration effort, onboarding friction, downtime risk, and hard rejection triggers.
4. **Mandatory Evidence Anchoring:**
   - Every `dealbreaker` reported by a subagent MUST cite an exact `file:line` location or verbatim quote from the audited artifacts in its `evidence` field.
   - When an expected capability, security control, or importer is absent, require `MISSING_ARTIFACT:<expected-path-or-doc>`.
   - Unanchored claims must be verified against the source files or discarded prior to synthesis.

---

### Phase 3: Multi-Platform Parallel Orchestration

1. **Pick the Runtime Adapter:**
   - Read `references/platform-adapters.md` for copy-ready orchestration templates across:
     - **Antigravity:** Parallel `invoke_subagent` calls in one single assistant turn (`TypeName: "research"` for read-only audits, `Model: "inherit"`, concise 2-5 word `Role`).
     - **Claude Code:** Parallel `Agent` / `Task` calls in a single assistant turn with read-only instructions and bounded file lists.
     - **Codex / OpenCode / Cursor / Windsurf / Gemini CLI:** Parallel subagent spawning or sandboxed CLI worker delegation patterns.
     - **Single-Agent Isolated Sequential Fallback:** Explicit context-reset isolation checklist when the host runtime lacks parallel subagent execution.
2. **Enforce Dual Output Contract:**
   - Require every panelist to stay within **350-450 words** for its Markdown Role Card (preventing orchestrator context overflow).
   - Require both the homogeneous Markdown Role Card and the strict JSON block defined in `references/prompts-and-schemas.md`.
3. **Reactive Wait (Zero Polling):**
   - After dispatching all Round 1 subagents in one batch, stop issuing tool calls and wait passively for the runtime to deliver all responses.
4. **Round 2 Execution (When Applicable):**
   - Run Blind-First Pricing Reveal follow-ups (if commercial pricing exists) and/or Deep Adversarial Debate rebuttals (~100 words per paired participant).

---

### Phase 4: Deterministic Aggregation and Statistical Pricing

Never compute panel averages, medians, verdict splits, convergence counts, or Van Westendorp intersections via manual LLM arithmetic.

1. **Serialize Panel JSON:**
   - Assemble all subagent JSON outputs into `panel_input.json` matching the exact schema (`subject`, `mode`, `panel[]`) documented in `references/prompts-and-schemas.md`.
2. **Execute Panel Synthesis:**
   ```bash
   python scripts/synthesize_panel.py --input panel_input.json --output panel_summary.json
   ```
   - Consumes `panel_input.json` and deterministically calculates mean/median scores, verdict counts (`go`, `conditional`, `no-go`), `archetype_group` breakdowns, and tag convergence clusters (`>= 3` independent profiles or `>= 30%` of the panel).
3. **Execute Van Westendorp PSM (When Pricing Applies):**
   - Serialize all Round 1 blind estimates into `pricing_input.json` (`currency`, `period`, `proposed_price`, `responses[]`) and run:
   ```bash
   python scripts/van_westendorp.py --input pricing_input.json --output vw_summary.json
   ```
   - Deterministically derives Point of Marginal Cheapness (PMC), Optimal Price Point (OPP), Indifference Price Point (IDP), Point of Marginal Expensiveness (PME), and Acceptable Price Range (APR) against `proposed_price`.

---

### Phase 5: Consolidated Actionable Report and Quality Gate

Compile the final unified Markdown report strictly matching the 9-section structure in `examples/sample-audit-report.md`:

1. **Executive Summary and Verdict:** Overall readiness verdict (`GO`, `CONDITIONAL GO`, or `NO-GO`), deterministic mean/median score, verdict distribution, and top structural blockers.
2. **Methodological Disclaimer:** Explicit statement that multi-agent simulation sharpens hypotheses and exposes blind spots, and **never replaces empirical validation with real human users, customer interviews, or production telemetry**.
3. **Panel Comparison Matrix:** Unified table covering Profile, Group, Current Stack, Score (1-7), Verdict, Main Dealbreaker, Top Value, and Price Signal.
4. **Tier Readiness Map:** Mermaid `flowchart TD` diagram (using double-quoted node labels) and concise breakdown separating Tier 1 (ready now), Tier 2 (requires targeted fixes), and Tier 3 (deferred or blocked).
5. **Convergence and Polarization Analysis:** Cross-panel patterns independently flagged by `>= 3` profiles (or `>= 30%`), plus opposing stances from `Deep` debate, each anchored with exact `file:line` citations.
6. **Van Westendorp Price Sensitivity Analysis:** Deterministic PMC, OPP, IDP, PME, and APR compared against `proposed_price`, alongside Round 2 post-reveal friction findings (omit this section only for purely non-commercial technical/PR audits).
7. **Individual Role Cards:** Compact card per panelist summarizing key dealbreakers, exact evidence references, and one representative first-person quote.
8. **Empirical Falsification Matrix:** Table mapping each major risk/hypothesis to a Minimum Empirical Test with real humans or production systems, a quantitative Success Threshold, and an explicit Falsification Criterion.
9. **Prioritized Action Plan:** Ordered P0/P1/P2 remediation table with target `file:line` paths and verification gates.

### Mandatory Pre-Delivery Quality Gate

Before delivering the report to the user or persisting it to a repository or Obsidian Vault, run:

```bash
python scripts/validate_skill_and_report.py --report <path-to-report.md>
```

Confirm zero validation errors (all mandatory sections present, zero unfinished placeholder tokens, zero forbidden Unicode punctuation, valid Mermaid syntax, and numeric alignment with deterministic script outputs).

---

## Reference Map and Guardrails

| Resource | Purpose |
| :--- | :--- |
| `references/panel-archetypes.md` | 6 domain archetypes (A-F), Quick/Standard/Deep calibration tables, Deep debate pairs |
| `references/platform-adapters.md` | Copy-ready adapters for Antigravity, Claude Code, Codex, OpenCode, Cursor, Gemini CLI, and sequential fallback |
| `references/prompts-and-schemas.md` | Anti-complacency block, Blind-First templates, Debate rebuttals, Markdown card, and JSON schemas |
| `examples/sample-audit-report.md` | Complete 9-section reference report for PulseOps with deterministic metrics and Mermaid diagram |
| `scripts/synthesize_panel.py` | Deterministic panel scoring, verdict distribution, and convergence clustering |
| `scripts/van_westendorp.py` | Deterministic Van Westendorp PSM intersection curves (`PMC`, `OPP`, `IDP`, `PME`, `APR`) |
| `scripts/validate_skill_and_report.py` | Automated report and skill structural Quality Gate |

**Hard Guardrails:** Never poll subagents in a loop; never leak pricing files into Round 1; never accept unanchored dealbreakers; never replace Python aggregation with mental arithmetic.

---

## Pre-Delivery Checklist

Before presenting the final audit report, verify every item below:

1. **Language Alignment:** User language mirrored across all subagent prompts, role cards, quotes, and final report sections.
2. **Panel Balance:** All 5 `archetype_group` buckets (`decision_maker`, `operator`, `incumbent`, `manual`, `edge_case`) represented proportionally for the selected mode.
3. **Blind-First Integrity:** Pricing documents withheld in Round 1 and revealed only in Round 2 when commercial pricing applies.
4. **Evidence Anchoring:** Every dealbreaker backed by `file:line`, verbatim quote, or `MISSING_ARTIFACT:<path>`.
5. **Deterministic Scripts:** Both `synthesize_panel.py` and (when applicable) `van_westendorp.py` executed cleanly with outputs reflected verbatim in the report.
6. **Quality Gate:** `python scripts/validate_skill_and_report.py --report <path-to-report.md>` exited with status `0`.

