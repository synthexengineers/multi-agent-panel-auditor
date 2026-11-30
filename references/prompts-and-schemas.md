# Prompt Templates and Deterministic JSON Schemas

Use these copy-ready blocks during **Phase 2**, **Phase 3**, and **Phase 4**. Translate all prompt instructions into the user's language at dispatch time per the **Language Mirroring Rule** in `SKILL.md`, while preserving exact JSON property names and enum literals.

---

## 1. Anti-Complacency and Evidence-Anchoring Prompt Block

Inject this block verbatim (translated if needed) into every Round 1 panelist prompt:

```text
RIGOR, ANTI-COMPLACENCY, AND EVIDENCE RULES (MANDATORY):
1. Stay strictly inside your assigned role, real budget limits, team bandwidth, and change aversion.
2. ZERO POLITE FLATTERY: Do not write generic praise ("very thorough", "looks promising", "nice architecture"). Apply The Mom Test: evaluate what breaks your daily workflow, what migration/training cost it imposes today, and why you would reject or stall approval.
3. MANDATORY EVIDENCE ANCHORING: Every dealbreaker you report MUST cite an exact `file:line` location or verbatim quote from the reviewed artifacts. If a required capability or control is missing, cite the closest artifact with `MISSING_ARTIFACT:<expected-path-or-doc>`. Unanchored claims will be discarded.
4. SEPARATE HORIZONS (when auditing products/systems):
   - Horizon A (Current State / MVP): Would you adopt, deploy, or sign off TODAY? List up to 3 blocking dealbreakers.
   - Horizon B (Backlog / Future): Name at most 2 capabilities that would unlock adoption, and identify features that add unnecessary complexity.
5. OUTPUT BUDGET: Keep your Markdown Role Card between 350 and 450 words, followed by one valid JSON code block matching the schema below.
```

---

## 2. Blind-First Pricing Protocol Templates

### Round 1: Blind Value Assessment (Omit All Pricing Files)

Add this block in Round 1 whenever commercial pricing is part of the audit. **Do NOT pass pricing files or fee tables in Round 1.**

```text
BLIND-FIRST PRICING ASSESSMENT (ROUND 1):
You have NOT been shown the proposed pricing. Based strictly on the product/service scope you just reviewed and what you currently spend on tools, labor, or workarounds, provide four honest Van Westendorp Price Sensitivity estimates in <currency> per <period>:
- too_cheap: Price so low you would suspect poor quality, hidden fees, or zero support.
- bargain: Price that feels like an obvious good deal given the value delivered.
- expensive: Price that feels high and requires ROI justification, yet you would still consider paying.
- too_expensive: Price so high you would walk away regardless of features.

Constraint: too_cheap <= bargain <= expensive <= too_expensive.
```

### Round 2: Pricing Reveal Follow-Up

Once all Round 1 outputs and `pricing_input.json` are locked, send this follow-up (containing only that panelist's Round 1 assessment plus the pricing artifact):

```text
PRICING REVEAL (ROUND 2):
Here is your Round 1 blind valuation:
- too_cheap: <X> | bargain: <Y> | expensive: <Z> | too_expensive: <W> (<currency>/<period>)

Now inspect the actual proposed pricing in `<path/to/pricing-doc>`:
1. Does the proposed price fall inside your acceptable range, or trigger immediate friction?
2. Which gated feature, seat rule, or tier jump feels punitive or misaligned with your workflow?
3. Update ONLY `price_signal` (and `verdict`/`score` if the price creates or removes a blocker) in 120-180 words plus an updated JSON block.
```

---

## 3. Deep Mode: Adversarial Debate Rebuttal Template

In **Deep** mode, select 2-3 opposing role pairs from `references/panel-archetypes.md` and send each participant its counterpart's Round 1 summary:

```text
ADVERSARIAL DEBATE REBUTTAL (ROUND 2 - DEEP MODE):
Your role: <Role A>
Counterpart role: <Role B>

Counterpart's core position and cited evidence:
"<Insert 3-4 line summary of Role B's verdict, dealbreakers, and file:line citations>"

Write a ~100-word evidence-backed rebuttal:
1. State where Role B underestimates or overstates operational/technical risk from your real-world vantage point.
2. Anchor your rebuttal in concrete artifacts (`file:line` or verbatim quotes).
3. Conclude with one concrete compromise or architectural/commercial boundary that satisfies both roles, or state clearly why the tension is irreconcilable without scope cuts.
```

---

## 4. Homogeneous Markdown Output Template (Per Panelist)

Every panelist must return this 350-450 word Markdown card before its JSON block:

```markdown
### Role Card: <Role Name>
- **Group and Current Stack:** `<archetype_group>` | Current stack: <tools/process and current monthly cost or hours>
- **Verdict (Current State):** <score 1.0-7.0>/7 - `<go|conditional|no-go>`
- **Blocking Dealbreakers (Max 3):**
  1. `[<tag>]` <concrete blocker> (Evidence: `<file:line or verbatim quote or MISSING_ARTIFACT:...>`)
  2. `[<tag>]` <concrete blocker> (Evidence: `<file:line or verbatim quote>`)
- **Top Value Delivered:** <single highest-impact pain solved>
- **Unnecessary Complexity / Would Not Pay For:** <features or clauses perceived as bloat>
- **Pricing / Effort Signal:**
  - *Blind Van Westendorp (if applicable):* Too Cheap `<n>` | Bargain `<n>` | Expensive `<n>` | Too Expensive `<n>`
  - *Post-Reveal Reaction (Round 2):* <candid assessment against proposed price>
- **Representative Quote:** "<one punchy first-person quote summarizing the persona's stance>"
- **Single Decisive Change to Sign Off:** <the one fix that flips conditional/no-go to go>
```

---

## 5. Exact JSON Schemas for Deterministic Scripts

### A. Panel Synthesis Input (`panel_input.json` for `scripts/synthesize_panel.py`)

Each subagent emits one item matching an element of `panel[]`, and the orchestrator assembles the root object:

```json
{
  "subject": "PulseOps - Incident Runbook Platform",
  "mode": "standard",
  "panel": [
    {
      "role": "IT Operations Director",
      "archetype_group": "incumbent",
      "current_stack": "PagerDuty + Confluence (EUR 140/month)",
      "score": 4.5,
      "verdict": "conditional",
      "dealbreakers": [
        {
          "tag": "missing-sso",
          "summary": "SAML 2.0 SSO is gated to the Enterprise plan without a self-serve option.",
          "evidence": "docs/auth.md:42"
        },
        {
          "tag": "no-pagerduty-import",
          "summary": "No automated importer exists for existing PagerDuty escalation policies.",
          "evidence": "MISSING_ARTIFACT:docs/migrations/pagerduty-importer.md"
        }
      ],
      "top_value": "Automated post-incident timeline capture directly from Slack threads",
      "price_signal": "Accepts EUR 79/month only if SAML 2.0 SSO is included in Pro"
    }
  ]
}
```

#### Field Constraints (`synthesize_panel.py`)
- `subject` (`string`, required): Non-empty title of the audited system, MVP, PR, or document.
- `mode` (`string`, required): Exact enum `"quick"`, `"standard"`, or `"deep"`.
- `panel` (`array`, required, non-empty):
  - `role` (`string`, required): Concise unique persona title.
  - `archetype_group` (`string`, required): Exact enum `"incumbent"`, `"manual"`, `"operator"`, `"decision_maker"`, or `"edge_case"`.
  - `current_stack` (`string`, required): Incumbent tools, spreadsheets, or baseline process.
  - `score` (`number`, required): Float or integer from `1.0` to `7.0`.
  - `verdict` (`string`, required): Exact enum `"go"`, `"conditional"`, or `"no-go"`.
  - `dealbreakers` (`array`, required): `0` to `3` objects, each with:
    - `tag` (`string`, required): Lowercase kebab-case cluster key (reuse shared canonical tags like `missing-sso`, `migration-friction`, `mobile-ux`, `no-audit-trail`, `pricing-tier-jump`).
    - `summary` (`string`, required): Concise explanation of the blocker.
    - `evidence` (`string`, required): Exact `file:line`, verbatim quote, or `MISSING_ARTIFACT:<path>`.
  - `top_value` (`string`, required): Highest-value capability identified.
  - `price_signal` (`string`, required): Pricing or effort threshold summary (or `"N/A - technical audit"` when non-commercial).

---

### B. Van Westendorp PSM Input (`pricing_input.json` for `scripts/van_westendorp.py`)

Assemble Round 1 blind pricing responses into this exact schema:

```json
{
  "currency": "EUR",
  "period": "month",
  "proposed_price": 79,
  "responses": [
    {
      "role": "IT Operations Director",
      "too_cheap": 20,
      "bargain": 45,
      "expensive": 90,
      "too_expensive": 140
    },
    {
      "role": "Startup SRE Lead",
      "too_cheap": 15,
      "bargain": 35,
      "expensive": 75,
      "too_expensive": 120
    }
  ]
}
```

#### Field Constraints (`van_westendorp.py`)
- `currency` (`string`, required): ISO currency code (e.g., `"EUR"`, `"USD"`, `"GBP"`).
- `period` (`string`, required): Billing cadence (e.g., `"month"`, `"year"`, `"seat/month"`, `"project"`).
- `proposed_price` (`number`, required): Non-negative target price being evaluated.
- `responses` (`array`, required, minimum 2 responses recommended, 4+ for meaningful curves):
  - `role` (`string`, required): Must match panelist `role`.
  - `too_cheap` (`number`, required, `>= 0`)
  - `bargain` (`number`, required, `>= too_cheap`)
  - `expensive` (`number`, required, `>= bargain`)
  - `too_expensive` (`number`, required, `>= expensive`)

The script deterministically outputs:
- **PMC (Point of Marginal Cheapness):** Intersection of *Too Cheap* and *Not Bargain* (lower bound of Acceptable Price Range).
- **OPP (Optimal Price Point):** Intersection of *Too Cheap* and *Too Expensive* (lowest price-driven resistance).
- **IDP (Indifference Price Point):** Intersection of *Bargain* and *Expensive*.
- **PME (Point of Marginal Expensiveness):** Intersection of *Too Expensive* and *Not Expensive* (upper bound of Acceptable Price Range).
- **APR (Acceptable Price Range):** `[PMC, PME]` compared directly against `proposed_price`.
