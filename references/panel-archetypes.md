# Panel Archetypes and Calibration Reference

Use this catalog in **Phase 1** to select the domain archetype, scale the panel cleanly across `Quick` (4), `Standard` (6-8), and `Deep` (10-12) modes, and assign opposing pairs for optional Round 2 Adversarial Debate in `Deep` mode.

Every role maps to one of the five canonical `archetype_group` values expected by `scripts/synthesize_panel.py`:
- `decision_maker`: Budget owner, executive sponsor, or final approver.
- `operator`: Daily hands-on user or engineer with operational veto power.
- `incumbent`: Current user of a paid competitor or legacy system with real switching costs.
- `manual`: Spreadsheet, email, CLI-ad-hoc, or paper-based user with high inertia.
- `edge_case`: Extreme-constraint reviewer (24/7 uptime, strict compliance, minimal budget, accessibility, high concurrency).

---

## Quick Archetype Selection Matrix

| Code | Domain | Primary Artifacts Audited | Default Mode |
| :--- | :--- | :--- | :--- |
| **A** | Product, MVP & Pricing Validation | Specs, PRDs, prototypes, Blind-First pricing sheets | Standard (8) |
| **B** | Software Architecture, APIs & Security | Architecture docs, OpenAPI, DB schemas, IAC, core services | Standard (6-8) |
| **C** | UX, Onboarding & Landing Page CRO | Live/HTML landing pages, onboarding flows, Figma specs, copy | Standard (6) |
| **D** | Commercial Proposals, RFCs & Technical Docs | Client proposals, SOWs, budget breakdowns, RFCs | Standard (6) |
| **E** | Adversarial Code & Pull Request Review | Git diffs, PR descriptions, test suites, migrations | Quick (4) |
| **F** | Go-To-Market, Messaging & Positioning | Positioning canvas, ICP docs, battlecards, outbound scripts | Standard (6-8) |

---

## Archetype A: Product, MVP & Pricing Validation (B2B / B2C / B2B2C)

Best for stress-testing MVP scope, switching friction, willingness to pay (Van Westendorp), and post-launch retention risks.

### Calibration Table (Archetype A)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (8) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Primary Incumbent Buyer | `incumbent` | Yes | Yes | Yes | Feature parity vs current vendor, data migration pain |
| 2 | Spreadsheet / Paper Operator | `manual` | Yes | Yes | Yes | Setup friction, learning curve, time-to-first-value |
| 3 | Daily Frontline Operator | `operator` | Yes | Yes | Yes | Click count, speed under load, operational veto |
| 4 | Budget-Constrained Skeptic | `decision_maker` | Yes | Yes | Yes | Hard ROI within 30 days, hidden fees, seat traps |
| 5 | High-Scale Multi-Site Manager | `decision_maker` | - | Yes | Yes | RBAC, audit logs, SLA guarantees, bulk operations |
| 6 | Vertical Niche Power User | `operator` | - | Yes | Yes | Specialized workflow edge cases missing from generic MVP |
| 7 | Compliance / Legal / DPO | `edge_case` | - | Yes | Yes | GDPR, data residency, SSO/SAML, contract lock-in |
| 8 | Indirect End User (B2B2C) | `edge_case` | - | Yes | Yes | Zero-friction end-customer UX (no forced account wall) |
| 9 | Seasonal / Low-Volume Buyer | `manual` | - | - | Yes | Pause/cancel friction, minimum monthly commitments |
| 10 | Churn-Scarred Migration Lead | `incumbent` | - | - | Yes | Export guarantees, API exit path, vendor lock-in fear |

### Deep Debate Pairings (Archetype A)
- **Pair 1 (Complexity vs Simplicity):** *High-Scale Multi-Site Manager* vs *Spreadsheet / Paper Operator* (enterprise controls vs zero-config simplicity).
- **Pair 2 (Price Floor vs ROI Ceiling):** *Budget-Constrained Skeptic* vs *Vertical Niche Power User* (bare-bones low tier vs specialized capability premium).
- **Pair 3 (Velocity vs Governance):** *Daily Frontline Operator* vs *Compliance / Legal / DPO* (fast frictionless access vs mandatory SSO and audit trails).

---

## Archetype B: Software Architecture, APIs & Security

Best for reviewing system designs, service boundaries, database migrations, authentication, and operational resilience.

### Calibration Table (Archetype B)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (6) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | AppSec Auditor / Pentester | `edge_case` | Yes | Yes | Yes | Auth bypass, IDOR/BOLA, injection, secrets, rate limits |
| 2 | Cloud Architect / SRE | `operator` | Yes | Yes | Yes | SPOFs, observability, cold starts, deploy blast radius |
| 3 | DBA / Data Engineer | `incumbent` | Yes | Yes | Yes | Schema locks, indexes, N+1 queries, encryption at rest |
| 4 | API Consumer (Mobile / Web Dev) | `operator` | Yes | Yes | Yes | Contract ergonomics, error payloads, offline retries |
| 5 | QA / Reliability Engineer | `manual` | - | Yes | Yes | Race conditions, idempotency keys, test determinism |
| 6 | Compliance Auditor (ISO / NIS2) | `decision_maker` | - | Yes | Yes | Audit trail immutability, retention, data minimization |
| 7 | FinOps / Infra Budget Owner | `decision_maker` | - | - | Yes | Egress spikes, over-provisioned queues, LLM/DB unit cost |
| 8 | Legacy Integrator (Webhook/ERP) | `incumbent` | - | - | Yes | Backward compatibility, versioning, retry storms |
| 9 | Chaos / High-Concurrency Lead | `edge_case` | - | - | Yes | Backpressure, connection pool exhaustion, thundering herd |
| 10 | On-Call Junior Maintainer | `manual` | - | - | Yes | Runbook clarity, alert fatigue, local dev reproducibility |

### Deep Debate Pairings (Archetype B)
- **Pair 1 (Security vs Ergonomics):** *AppSec Auditor / Pentester* vs *API Consumer (Mobile / Web Dev)* (strict token/payload verification vs frictionless developer UX).
- **Pair 2 (Resilience vs Cost):** *Chaos / High-Concurrency Lead* vs *FinOps / Infra Budget Owner* (active-active redundancy vs lean unit economics).
- **Pair 3 (Schema Purity vs Delivery Speed):** *DBA / Data Engineer* vs *Legacy Integrator* (strict normalization and locks vs tolerant evolution).

---

## Archetype C: UX, Onboarding & Landing Page CRO

Best for exposing conversion leaks, confusing hero messaging, mobile layout issues, and onboarding drop-off before driving paid traffic.

### Calibration Table (Archetype C)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (6) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Cold Visitor (5-Second Rule) | `edge_case` | Yes | Yes | Yes | Immediate clarity of what it does, for whom, and next step |
| 2 | Skeptical Analytical Buyer | `decision_maker` | Yes | Yes | Yes | Verifiable proof, concrete numbers, zero hype jargon |
| 3 | Non-Tech Mobile User | `manual` | Yes | Yes | Yes | Thumb targets, form length, contrast, error recovery |
| 4 | First-Time Onboarding User | `operator` | Yes | Yes | Yes | Completing core task in under 2 minutes without docs |
| 5 | High-Frequency Power User | `incumbent` | - | Yes | Yes | Keyboard shortcuts, bulk actions, zero redundant modals |
| 6 | Accessibility & Copy Auditor | `edge_case` | - | Yes | Yes | WCAG contrast, ARIA semantics, plain-language hierarchy |
| 7 | Price-Anchored Comparison Shopper | `incumbent` | - | - | Yes | Transparent tier comparison, hidden-cost triggers |
| 8 | Interrupted Field Worker | `operator` | - | - | Yes | Session persistence, slow 3G tolerance, draft auto-save |
| 9 | Procurement Reviewer | `decision_maker` | - | - | Yes | Trust badges, security page links, SLA/legal clarity |
| 10 | Screen-Reader / Keyboard-Only User | `edge_case` | - | - | Yes | Focus traps, logical tab order, screen-reader labels |

### Deep Debate Pairings (Archetype C)
- **Pair 1 (Brevity vs Proof):** *Cold Visitor (5-Second Rule)* vs *Skeptical Analytical Buyer* (minimalist above-the-fold punch vs deep technical proof).
- **Pair 2 (Guided Hand-Holding vs Speed):** *Non-Tech Mobile User* vs *High-Frequency Power User* (step-by-step wizards vs dense keyboard-first screens).

---

## Archetype D: Commercial Proposals, RFCs & Technical Docs

Best for red-teaming B2B quotes, consulting SOWs, architecture RFCs, and grant/enterprise submissions prior to client delivery.

### Calibration Table (Archetype D)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (6) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Client CEO / Executive Sponsor | `decision_maker` | Yes | Yes | Yes | Business outcome alignment, payback horizon, risk framing |
| 2 | Client CTO / Technical Lead | `operator` | Yes | Yes | Yes | Technical realism, hidden assumptions, team handoff |
| 3 | Procurement / Finance Officer | `incumbent` | Yes | Yes | Yes | Hour breakdown, contingency padding, payment milestones |
| 4 | Simulated Competing Vendor | `edge_case` | Yes | Yes | Yes | Weakest claims a rival bidder will exploit to undercut |
| 5 | Client Legal / DPO Counsel | `edge_case` | - | Yes | Yes | IP ownership, liability caps, SLA penalties, GDPR clauses |
| 6 | Client Day-to-Day Project Owner | `manual` | - | Yes | Yes | Acceptance criteria ambiguity, scope-creep traps |
| 7 | External Implementation Partner | `operator` | - | - | Yes | Integration dependencies, environment readiness prereqs |
| 8 | Post-Delivery Support Lead | `manual` | - | - | Yes | Maintenance burden, documentation gaps after sign-off |
| 9 | Board / CFO Risk Reviewer | `decision_maker` | - | - | Yes | Opportunity cost, vendor dependency, exit clauses |
| 10 | Domain End-User Representative | `incumbent` | - | - | Yes | Operational disruption during rollout and training |

### Deep Debate Pairings (Archetype D)
- **Pair 1 (Margin Protection vs Client Budget):** *Procurement / Finance Officer* vs *Client CTO / Technical Lead* (cutting contingency buffers vs protecting engineering scope).
- **Pair 2 (Win Strategy vs Legal Exposure):** *Simulated Competing Vendor* vs *Client Legal / DPO Counsel* (aggressive delivery promises vs enforceable liability boundaries).

---

## Archetype E: Adversarial Code & Pull Request Review

Best for catching subtle bugs, broken invariants, missing tests, concurrency hazards, and security regressions before merge.

### Calibration Table (Archetype E)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (6) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Correctness & Invariant Reviewer | `operator` | Yes | Yes | Yes | Edge cases, nil/null paths, off-by-one, state transitions |
| 2 | Security & Auth Diff Auditor | `edge_case` | Yes | Yes | Yes | Trust boundaries, input sanitization, authz checks, leaks |
| 3 | Test Coverage & Regression Lead | `manual` | Yes | Yes | Yes | Uncovered branches, brittle mocks, missing negative tests |
| 4 | Maintainability & API Reviewer | `incumbent` | Yes | Yes | Yes | Coupling, breaking contract changes, DRY/SOLID violations |
| 5 | Performance & Concurrency Auditor | `edge_case` | - | Yes | Yes | Allocations, locks, deadlocks, N+1 DB calls, timeouts |
| 6 | Operations & Rollback Reviewer | `decision_maker` | - | Yes | Yes | Feature flags, migration reversibility, log cardinality |
| 7 | Dependency & Supply-Chain Auditor | `edge_case` | - | - | Yes | New packages, license risk, transitive CVEs |
| 8 | Cross-Platform / Encoding Reviewer | `manual` | - | - | Yes | Timezones, UTF-8/ASCII handling, Windows vs POSIX paths |
| 9 | Downstream Module Consumer | `operator` | - | - | Yes | Ergonomics, unexpected exceptions, semantic versioning |
| 10 | Documentation & Changelog Auditor | `incumbent` | - | - | Yes | Stale comments, mismatched README/OpenAPI contracts |

### Deep Debate Pairings (Archetype E)
- **Pair 1 (Velocity vs Defensive Rigor):** *Maintainability & API Reviewer* vs *Correctness & Invariant Reviewer* (clean minimal diff vs exhaustive defensive guards).
- **Pair 2 (Zero-Downtime Safety vs Simplicity):** *Operations & Rollback Reviewer* vs *Performance & Concurrency Auditor* (multi-step backward-compatible rollout vs direct hot-path refactor).

---

## Archetype F: Go-To-Market, Messaging & Positioning

Best for validating ICP clarity, category framing, outbound hooks, and competitive differentiation before campaign spend.

### Calibration Table (Archetype F)

| # | Profile Role | `archetype_group` | Quick (4) | Standard (6) | Deep (10) | Primary Audit Focus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Target ICP Cold Prospect | `incumbent` | Yes | Yes | Yes | Why switch now vs status quo; urgency vs nice-to-have |
| 2 | Category Competitor Strategist | `edge_case` | Yes | Yes | Yes | Commoditized claims, easy counter-positioning attacks |
| 3 | Outbound SDR / Cold Caller | `operator` | Yes | Yes | Yes | Can the value prop survive a 15-second cold DM or call? |
| 4 | Non-Buyer Status-Quo Operator | `manual` | Yes | Yes | Yes | Why "do nothing / keep Excel" still beats your pitch |
| 5 | Category Analyst / Skeptical Press | `decision_maker` | - | Yes | Yes | Buzzword density, unsubstantiated claims, category fit |
| 6 | Channel / Agency Partner | `decision_maker` | - | Yes | Yes | Co-sell margin, white-label friction, cannibalization risk |
| 7 | Late-Majority Conservative Buyer | `manual` | - | - | Yes | Social proof deficit, fear of being an early guinea pig |
| 8 | Expansion / Upsell Champion | `operator` | - | - | Yes | Internal pitchability to CFO/board after initial pilot |
| 9 | Price-Anchor Outlier (Micro-SMB) | `edge_case` | - | - | Yes | Messaging alienating smaller buyers or inviting wrong fit |
| 10 | Enterprise Procurement Gatekeeper | `incumbent` | - | - | Yes | Vendor credibility signals, security posture, references |

### Deep Debate Pairings (Archetype F)
- **Pair 1 (Bold Wedge vs Broad TAM):** *Outbound SDR / Cold Caller* vs *Expansion / Upsell Champion* (razor-sharp single-pain wedge vs multi-team platform story).
- **Pair 2 (Challenger Framing vs Safe Proof):** *Category Competitor Strategist* vs *Late-Majority Conservative Buyer* (aggressive disruption claims vs low-risk peer validation).
