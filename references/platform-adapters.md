# Multi-Platform Orchestration Adapters

Use these copy-ready adapters in **Phase 3** to dispatch isolated panelists across different AI runtimes without cross-contamination or polling loops.

---

## 1. Antigravity (`invoke_subagent`)

Dispatch all Round 1 panelists in a **single assistant turn** using parallel `invoke_subagent` calls.

### Rules
- Set `TypeName: "research"` whenever the audit only reads files, specs, code, or URLs.
- Set `Model: "inherit"` unless the user explicitly overrides the model.
- Keep `Role` concise (2-5 words, e.g., `AppSec Auditor`, `Budget Skeptic`).
- Do **not** inspect subagent logs or poll in a loop; end the turn with no further tool calls and rely on reactive wakeup.
- In Blind-First pricing audits, omit pricing file paths from the `Prompt` in Round 1, then send a follow-up `send_message` (or Round 2 invocation) containing the pricing document.

### Copy-Ready Template (Round 1)

```text
Role: "<Role Name>"
TypeName: "research"
Model: "inherit"
Prompt: |
  You are an independent panelist auditing "<Subject>".
  <Language Mirroring instruction matching user's language>

  READ ONLY THESE ARTIFACTS:
  - <path/to/artifact_1>
  - <path/to/artifact_2>
  (DO NOT read pricing files in Round 1 if Blind-First applies.)

  ASSIGNED PERSONA:
  - Role: <Role Name>
  - Group: <decision_maker|operator|incumbent|manual|edge_case>
  - Current Stack & Constraints: <budget, team size, legacy habits, failure tolerance>

  <Insert Anti-Complacency & Evidence-Anchoring Block from references/prompts-and-schemas.md>
  <Insert Blind-First Round 1 Block if commercial pricing applies>
  <Insert Homogeneous Markdown + JSON Output Contract from references/prompts-and-schemas.md>
```

---

## 2. Claude Code (`Agent` / `Task` Tool)

Claude Code supports parallel read-only subagents via multiple `Agent` (or `Task`) tool invocations in a single assistant message.

### Rules
- Invoke one `Agent` tool call per panelist in the **same turn** so the runtime executes them concurrently.
- Use a read-only subagent type (e.g., `Explore` or `general-purpose` restricted via prompt to read-only inspection).
- Pass explicit file paths in every prompt so each subagent starts with identical, bounded context.
- Demand the exact Markdown + JSON dual block at the end of the response so the orchestrator can extract all JSON objects directly into `panel_input.json`.

### Copy-Ready Invocation Pattern

```text
[Turn N: Issue K parallel Agent calls in one message, one per panelist]

Agent Call #i:
- description: "Panel audit: <Role Name>"
- subagent_type: "general-purpose"
- prompt: |
    Operate strictly in READ-ONLY mode. Do not edit or create files.
    Target artifacts:
    - <path/to/artifact_1>
    - <path/to/artifact_2>

    Persona: <Role Name> (archetype_group: <group>)
    Constraints: <current stack, budget ceiling, operational risk>

    [Anti-Complacency + Evidence Anchoring Block]
    [Round 1 Blind-First Pricing Block if applicable]
    [Required 350-450 word Markdown + JSON Output Contract]
```

For Round 2 (Pricing Reveal or Deep Debate), resume each subagent via its returned `agentId` (if supported) or launch a fresh Round 2 call seeded only with that role's Round 1 JSON/Markdown plus the pricing file (or debate partner's summary).

---

## 3. Codex / OpenCode

Codex CLI and OpenCode support spawning parallel subagent workers or isolated background tasks.

### Option A: Native Subagent Spawning (OpenCode / Codex Multi-Agent)
- Spawn all `N` role workers in parallel in a single dispatch step, setting each worker's working scope to read-only inspection of the bounded artifact list.
- Instruct each worker to return its 350-450 word Markdown card + strict JSON block directly in its final message (or write to an isolated per-role path such as `.audit-tmp/role-<slug>.md` when returning large outputs via files).
- Clean up `.audit-tmp/` after `synthesize_panel.py` and `van_westendorp.py` produce the consolidated artifacts.

### Option B: Parallel Headless CLI Workers (Shell)
When orchestrating from a shell-capable agent without built-in subagent tools:

```bash
# Run read-only isolated prompts in parallel and capture per-role outputs
mkdir -p .audit-tmp
for role_file in .audit-tmp/prompts/*.txt; do
  base=$(basename "$role_file" .txt)
  codex exec --sandbox read-only "$(cat "$role_file")" > ".audit-tmp/${base}.out.md" &
done
wait
```

Ensure every prompt file explicitly prohibits inspecting `.audit-tmp/` so workers cannot read peer outputs.

---

## 4. Cursor / Windsurf / Gemini CLI

### Cursor / Windsurf
- **Parallel Subagent Mode:** When the IDE runtime exposes parallel task/subagent execution, dispatch one read-only subagent per profile in a single turn with explicit `@file` references (omitting pricing files during Round 1).
- **Multi-Tab / Multi-Composer Pattern (Manual Fallback):** If the workspace lacks native parallel dispatch, open isolated read-only chats per role, paste the self-contained prompt from `references/prompts-and-schemas.md`, save each output to `.audit-tmp/<role>.json`, and execute Phase 4 Python scripts locally.

### Gemini CLI
- Invoke parallel background tool/subagent workers if enabled in the active Gemini CLI profile; otherwise pass each self-contained role prompt through non-interactive `gemini -p` invocations in parallel (ensuring `--sandbox` / read-only mode and no shared session history):

```bash
mkdir -p .audit-tmp
for role_file in .audit-tmp/prompts/*.txt; do
  base=$(basename "$role_file" .txt)
  gemini -p "$(cat "$role_file")" > ".audit-tmp/${base}.out.md" &
done
wait
```

---

## 5. Single-Agent Isolated Sequential Fallback

When the active runtime **cannot** spawn subagents or background workers, the orchestrator may simulate the panel sequentially **only if** it strictly enforces the Context-Reset Isolation Checklist below. Never blend two personas into a single stream-of-consciousness pass.

### Context-Reset Isolation Checklist
1. **Pre-Split Artifacts:** Before starting Role 1, list the exact Round 1 files (excluding pricing documents when Blind-First applies).
2. **Independent Execution Blocks:** Run each role in a dedicated, bounded evaluation pass (`Role 1 of N`, `Role 2 of N`, ...) and write its output immediately to `.audit-tmp/<role_slug>.json`.
3. **Zero Cross-Reference Rule:** While drafting Role `k`, do **not** cite, agree with, counter, or borrow terminology from Roles `1 .. k-1`. Each role must discover dealbreakers independently from the raw artifacts.
4. **Forced Perspective Shift:** Before starting each role, explicitly restate that role's `current_stack`, pain threshold, and what makes it say `no-go` even if earlier roles said `go`.
5. **Blind-First Gate:** Complete and lock all `N` Round 1 JSON evaluations (and write `pricing_input.json`) **before** opening or quoting the proposed pricing document for Round 2 reactions.
6. **Mandatory Deterministic Aggregation:** Even in sequential mode, never summarize scores or Van Westendorp points mentally. Run `scripts/synthesize_panel.py` and `scripts/van_westendorp.py` on the saved JSON files, then run `scripts/validate_skill_and_report.py` on the finished report.
