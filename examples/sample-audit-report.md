# Audit Report: PulseOps - Incident Runbook Platform

**Audit Date:** 2026-11-30  
**Archetype:** A - Product, MVP & Pricing Validation (B2B2C)  
**Calibration Mode:** Standard (8 independent profiles, Blind-First Pricing Protocol)  
**Target Artifacts:** `docs/mvp-spec.md`, `docs/auth.md`, `docs/onboarding.md`, `docs/security.md`, `docs/pricing.md`, `src/auth/sso.go`, `src/auth/magic_link.go`, `src/web/routes/ack.tsx`

---

## 1. Executive Summary and Verdict

- **Overall Verdict:** `CONDITIONAL GO` (Mean Score: **4.25 / 7.0** | Median Score: **4.25 / 7.0**)
- **Verdict Distribution:** **2 Go (25.0%)** | **4 Conditional (50.0%)** | **2 No-Go (25.0%)**
- **Proposed Price Tested:** `EUR 79.00 / month` (Pro Plan, Blind-First reveal in Round 2)

PulseOps delivers strong operational value in automated Slack-to-timeline incident capture and shift handoffs, earning clear adoption interest from on-call SREs and multi-region operations leads. However, two cross-panel blockers prevent immediate broad launch: **Enterprise-gated SAML 2.0 SSO** (`missing-sso`, flagged by 37.5% of the panel) and **YAML/JSON-heavy initial setup** (`setup-complexity`, flagged by 37.5% of the panel). Furthermore, while `EUR 79/month` falls inside the deterministic Acceptable Price Range (`EUR 31.25 - EUR 102.50`), it sits above the Optimal Price Point (`EUR 50.00`) and triggers sharp resistance from smaller teams due to the absence of a starter tier and steep per-seat overage jumps.

---

## 2. Methodological Disclaimer

This audit was generated via a cognitively isolated, multi-agent adversarial simulation applying The Mom Test anti-complacency protocol and Blind-First Van Westendorp pricing estimation. **Multi-agent simulation sharpens product hypotheses, surfaces hidden friction, and exposes internal contradictions; it never replaces empirical validation with real paying customers, live usability testing, or production telemetry.** Every high-impact assumption identified below must be tested against real human behavior using the Empirical Falsification Matrix in Section 8 before committing multi-sprint engineering capacity.

---

## 3. Panel Comparison Matrix

| Profile | Group | Current Stack | Score (1-7) | Verdict | Main Dealbreaker | Top Value | Price Signal (EUR/mo) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| IT Operations Director | `incumbent` | PagerDuty + Confluence (EUR 140/mo) | 4.5 | `conditional` | `[missing-sso]` Enterprise-only SAML (`docs/pricing.md:28`) | Automated Slack incident timeline capture | Accepts EUR 79/mo if SAML is in Pro |
| On-Call SRE Lead | `operator` | Opsgenie + Notion (EUR 85/mo) | 5.5 | `go` | `[cli-offline-gap]` No CLI fallback during DNS outage (`docs/mvp-spec.md:64`) | One-click runbook step execution | EUR 79/mo beats current EUR 85/mo spend |
| Spreadsheets & Chat Maintainer | `manual` | Google Sheets + Slack (EUR 0/mo) | 3.0 | `no-go` | `[setup-complexity]` YAML webhook required (`docs/onboarding.md:19`) | Pre-built management post-mortem PDF | Exceeds EUR 55/mo walk-away ceiling |
| VP of Finance | `decision_maker` | Jira Service Mgmt (EUR 60/mo) | 3.5 | `conditional` | `[pricing-tier-jump]` Steep seat overage past 5 users (`docs/pricing.md:22`) | Quantifiable MTTR reduction tracking | Above EUR 65/mo expensive threshold |
| Fintech Compliance & DPO | `edge_case` | ServiceNow + Audit DB (EUR 220/mo) | 2.5 | `no-go` | `[missing-sso]` No SAML/SCIM on Pro (`src/auth/sso.go:114`) | Automated PII redaction webhook hook | Blocked by compliance regardless of price |
| Multi-Region Logistics Lead | `decision_maker` | VictorOps + SharePoint (EUR 115/mo) | 5.0 | `conditional` | `[no-pagerduty-import]` Manual JSON migration (`docs/migrations/import-guide.md:12`) | Unified cross-shift incident handoff | EUR 79/mo fits budget; migration blocks |
| Mobile Field Support Engineer | `operator` | PagerDuty Mobile (EUR 40/mo) | 4.0 | `conditional` | `[mobile-ack-latency]` Heavy ack bundle (`src/web/routes/ack.tsx:33`) | Deep-linked push mitigation checklist | Needs sub-2s 3G ack to justify EUR 79/mo |
| External Partner Viewer | `edge_case` | Email status updates (EUR 0/mo) | 6.0 | `go` | `[forced-partner-login]` Guest status requires signup (`src/auth/magic_link.go:27`) | Live read-only client incident timeline | Indirect user; host team absorbs fee |

---

## 4. Tier Readiness Map

```mermaid
flowchart TD
    ROOT["PulseOps MVP Readiness Assessment"]
    T1["Tier 1: Ready Now (25% Go)"]
    T2["Tier 2: Conditional Fix Required (50%)"]
    T3["Tier 3: Deferred / Blocked (25% No-Go)"]

    ROOT --> T1
    ROOT --> T2
    ROOT --> T3

    T1 --> T1A["On-Call SRE Teams (5.5/7)"]
    T1 --> T1B["B2B2C Status Viewers after Magic-Link Fix (6.0/7)"]
    T2 --> T2A["Incumbent PagerDuty Switchers: Un-gate SAML + Importer"]
    T2 --> T2B["Finance & Ops Buyers: Cap Seat Overages"]
    T2 --> T2C["Mobile Field Responders: Slim Ack Route"]
    T3 --> T3A["Regulated Fintech: Requires SCIM + Immutable EU Audit"]
    T3 --> T3B["Zero-Budget Manual Teams: Needs Starter Tier + No-YAML Wizard"]
```

- **Tier 1 (Ready Now):** DevOps/SRE teams under 10 responders already paying EUR 80-120/month for alerting tools who value Slack timeline automation.
- **Tier 2 (Fix Before Broad GTM):** Mid-market IT teams (10-50 seats) stalled by SAML gating, missing PagerDuty/Opsgenie importers, and mobile acknowledgement bloat.
- **Tier 3 (Defer Post-MVP):** Heavily regulated fintech/banking buyers requiring SOC2/SCIM/EU pinning, and EUR 0 spreadsheet teams unwilling to pay EUR 79/month out of the gate.

---

## 5. Convergence and Polarization Analysis

### Cross-Panel Convergence (`>= 3` Independent Profiles or `>= 30%`)

1. **`missing-sso` - SAML 2.0 SSO Gated to Enterprise (3 / 8 profiles, 37.5%):**
   - Flagged independently by *IT Operations Director*, *VP of Finance*, and *Fintech Compliance & DPO*.
   - **Anchored Evidence:** `docs/pricing.md:28` locks SAML 2.0 behind the `EUR 249/month` Enterprise tier, while `src/auth/sso.go:114` hard-codes `if plan.Tier != "enterprise" { return ErrFeatureGated }`. Mid-market buyers treat SSO as baseline security hygiene, not a luxury feature.
2. **`setup-complexity` - High First-Run Friction (3 / 8 profiles, 37.5%):**
   - Flagged independently by *Spreadsheets & Chat Maintainer*, *Multi-Region Logistics Lead*, and *Mobile Field Support Engineer*.
   - **Anchored Evidence:** `docs/onboarding.md:19` requires editing a raw YAML webhook payload before triggering a test alert, `docs/mvp-spec.md:88` exposes raw JSON for routing policies, and `docs/onboarding.md:41` forces 6 mandatory wizard steps before reaching a live runbook.

### Secondary Polarization Clusters (`< 30%`, High Impact)

- **Migration Parity (`no-pagerduty-import`, 2 / 8 profiles, 25.0%):** Incumbents migrating from PagerDuty or VictorOps refuse manual JSON rewrites (`MISSING_ARTIFACT:docs/migrations/pagerduty-importer.md`, `docs/migrations/import-guide.md:12`).
- **Price Architecture Tension (`pricing-tier-jump`, 2 / 8 profiles, 25.0%):** *On-Call SRE Lead* views `EUR 79/month` as a bargain vs Opsgenie (`EUR 85/month`), whereas *Spreadsheets & Chat Maintainer* and *VP of Finance* reject the jump from `EUR 0` or `EUR 60` without a 3-seat Starter tier (`docs/pricing.md:14`, `docs/pricing.md:22`).

---

## 6. Van Westendorp Price Sensitivity Analysis

Deterministic intersection analysis computed from the 8 Round 1 blind valuations (`EUR / month`) prior to revealing `docs/pricing.md`:

| Metric | Value (EUR/mo) | Interpretation |
| :--- | :--- | :--- |
| **PMC (Point of Marginal Cheapness)** | **EUR 31.25** | Below EUR 31.25, ops and compliance buyers suspect toy-grade reliability or hidden overages. |
| **OPP (Optimal Price Point)** | **EUR 50.00** | Lowest combined price resistance across both manual/budget and incumbent segments. |
| **IDP (Indifference Price Point)** | **EUR 58.33** | Midpoint where equal shares view the platform as a bargain vs getting expensive. |
| **PME (Point of Marginal Expensiveness)** | **EUR 102.50** | Above EUR 102.50, even incumbent buyers balk without Enterprise SLAs. |
| **APR (Acceptable Price Range)** | **EUR 31.25 - 102.50** | Target Pro price (`EUR 79.00`) lies inside APR, but **+58% above OPP (EUR 50.00)**. |

### Round 2 Post-Reveal Findings
- **Why EUR 79/mo triggers friction despite sitting inside APR:** Once `docs/pricing.md:22` and `docs/pricing.md:28` were revealed, 4 of 8 panelists flagged that `EUR 79/month` caps at 5 responders (`EUR 19/seat` thereafter) and excludes SAML SSO, pushing real effective spend for a 12-person team to `EUR 212/month` (well above the `PME` of `EUR 102.50`).
- **Packaging Adjustment:** Introduce a `EUR 39/month` Starter tier (up to 3 responders, Slack sync) aligned near `PMC/OPP`, keep Pro at `EUR 79/month` with **10 responders + SAML included**, and cap overages cleanly.

---

## 7. Individual Role Cards

### 1. IT Operations Director (`incumbent`) - 4.5 / 7 (`conditional`)
- **Dealbreakers:** `[missing-sso]` SAML gated to Enterprise (`docs/pricing.md:28`); `[no-pagerduty-import]` no automated escalation import (`MISSING_ARTIFACT:docs/migrations/pagerduty-importer.md`).
- **Evidence Ref:** `docs/pricing.md:28`, `src/auth/sso.go:114`.
- **Quote:** *"Your Slack timeline capture is better than Confluence, but my CISO will block any tool that charges a 3x SSO tax."*

### 2. On-Call SRE Lead (`operator`) - 5.5 / 7 (`go`)
- **Dealbreakers:** `[cli-offline-gap]` No local CLI fallback when web UI is unreachable (`docs/mvp-spec.md:64`).
- **Evidence Ref:** `docs/mvp-spec.md:64`.
- **Quote:** *"If DNS is down at 03:00, I need a cached terminal runbook, not a spinning browser tab."*

### 3. Spreadsheets & Chat Maintainer (`manual`) - 3.0 / 7 (`no-go`)
- **Dealbreakers:** `[setup-complexity]` Mandatory YAML webhook config (`docs/onboarding.md:19`); `[pricing-tier-jump]` no sub-EUR 79 entry plan (`docs/pricing.md:14`).
- **Evidence Ref:** `docs/onboarding.md:19`, `docs/pricing.md:14`.
- **Quote:** *"We have zero DevOps staff. Asking us to write YAML on screen one means we close the tab and go back to Google Sheets."*

### 4. VP of Finance (`decision_maker`) - 3.5 / 7 (`conditional`)
- **Dealbreakers:** `[pricing-tier-jump]` Uncapped EUR 19/seat overage past 5 users (`docs/pricing.md:22`); `[missing-sso]` forced Enterprise tier jump (`docs/pricing.md:28`).
- **Evidence Ref:** `docs/pricing.md:22`, `docs/pricing.md:28`.
- **Quote:** *"EUR 79 looks cheap on the hero card, until 12 engineers join an incident and our bill triples overnight."*

### 5. Fintech Compliance & DPO (`edge_case`) - 2.5 / 7 (`no-go`)
- **Dealbreakers:** `[missing-sso]` SAML/SCIM absent on Pro (`src/auth/sso.go:114`); `[no-immutable-audit]` lacks tamper-evident audit log and EU data pinning (`docs/security.md:47`).
- **Evidence Ref:** `src/auth/sso.go:114`, `docs/security.md:47`.
- **Quote:** *"Without SCIM deprovisioning and EU residency guarantees, we cannot legally pass vendor due diligence."*

### 6. Multi-Region Logistics Lead (`decision_maker`) - 5.0 / 7 (`conditional`)
- **Dealbreakers:** `[no-pagerduty-import]` Manual JSON import required (`docs/migrations/import-guide.md:12`); `[setup-complexity]` raw JSON routing rules (`docs/mvp-spec.md:88`).
- **Evidence Ref:** `docs/migrations/import-guide.md:12`, `docs/mvp-spec.md:88`.
- **Quote:** *"Cross-shift handoffs solve our biggest weekend outage pain, provided we do not spend two weeks hand-migrating 90 runbooks."*

### 7. Mobile Field Support Engineer (`operator`) - 4.0 / 7 (`conditional`)
- **Dealbreakers:** `[mobile-ack-latency]` Ack route bundles full desktop editor assets (`src/web/routes/ack.tsx:33`); `[setup-complexity]` 6-step onboarding gate (`docs/onboarding.md:41`).
- **Evidence Ref:** `src/web/routes/ack.tsx:33`, `docs/onboarding.md:41`.
- **Quote:** *"On weak warehouse LTE, waiting 6 seconds just to tap Acknowledge makes the pager useless."*

### 8. External Partner Viewer (`edge_case`) - 6.0 / 7 (`go`)
- **Dealbreakers:** `[forced-partner-login]` Read-only partner status link forces full signup (`src/auth/magic_link.go:27`).
- **Evidence Ref:** `src/auth/magic_link.go:27`.
- **Quote:** *"I just want to see when the API is back up without creating yet another password I will never use again."*

---

## 8. Empirical Falsification Matrix

| Risk / Hypothesis | Minimum Empirical Test (Real Humans / Production) | Success Threshold | Falsification Criterion |
| :--- | :--- | :--- | :--- |
| **R1: SAML gating kills mid-market conversion** | Run 10 discovery interviews + split-test pricing page (SAML in Pro at EUR 79 vs Enterprise at EUR 249) across 200 qualified visitors. | `>= 25%` higher trial-to-qualified-demo rate when SAML is included in Pro. | `< 5%` conversion delta or 0/10 buyers mention SSO unprompted when discussing blockers. |
| **R2: YAML onboarding drives >50% trial drop-off** | Observe 8 real non-SRE ops users in moderated 5-minute first-run usability tests without YAML templates. | `>= 6 / 8` complete first test alert in `< 120 seconds` once UI wizard replaces YAML. | `>= 4 / 8` still abandon or fail setup even with guided UI templates. |
| **R3: EUR 79/mo (10 seats) outperforms EUR 79/mo (5 seats)** | Smoke-test checkout intent with 2 cohort pricing cards (EUR 39 Starter / EUR 79 Pro-10 vs current EUR 79 Pro-5) on real inbound traffic. | Pro-10 cohort lifts checkout completion by `>= 20%` with net ARPA `>= EUR 72/mo`. | Lower ARPA without conversion lift, or Starter cannibalizes `> 60%` of 10-seat teams. |
| **R4: PagerDuty migration cost blocks Tier 2 switchers** | Offer white-glove CSV/API migration to 5 PagerDuty incumbents during concierge onboarding. | `>= 4 / 5` import >80% of schedules within 48 hours and activate weekly. | Teams still refuse switching due to alert-fatigue distrust rather than import effort. |
| **R5: Mobile ack bundle latency causes missed SLAs** | Measure real-device 3G throttling Lighthouse + field responder tap-to-ack timings across 15 test alerts. | Median tap-to-ack `< 1.8s` on throttled 3G after splitting `ack.tsx` bundle. | Median remains `> 3.0s` due to backend cold starts rather than frontend bundle weight. |

---

## 9. Prioritized Action Plan

| Priority | Action Item | Target Files | Validation Gate |
| :--- | :--- | :--- | :--- |
| **P0** | Un-gate SAML 2.0 SSO for the Pro plan (`EUR 79/mo`) and expand included seats from 5 to 10 responders. | `src/auth/sso.go:114`, `docs/pricing.md:22-28` | Unit test RBAC/SAML plan check + pricing smoke test (R1, R3). |
| **P0** | Replace mandatory raw YAML webhook onboarding with a 2-step Slack/Webhook auto-detect wizard. | `docs/onboarding.md:19-41`, `docs/mvp-spec.md:88` | 8-user moderated usability test `< 120s` (R2). |
| **P0** | Allow signed, expiring read-only Magic Links for external B2B2C status viewers without account creation. | `src/auth/magic_link.go:27` | Integration test token scope + zero-login E2E check. |
| **P1** | Split `src/web/routes/ack.tsx` into an ultra-light `< 40KB` mobile acknowledge route. | `src/web/routes/ack.tsx:33` | Simulated 3G `< 1.8s` tap-to-ack benchmark (R5). |
| **P1** | Ship a one-click PagerDuty/Opsgenie escalation policy importer (`CSV` + REST API). | `docs/migrations/import-guide.md:12` | Concierge migration pilot with 5 incumbent teams (R4). |
| **P2** | Add offline-cached CLI runbook export (`pulseops pull`) and a `EUR 39/mo` 3-seat Starter tier post-Tier 2 validation. | `docs/mvp-spec.md:64`, `docs/pricing.md:14` | Demand signal from Starter smoke test and SRE pilot cohort. |
