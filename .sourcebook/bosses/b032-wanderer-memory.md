---
archived: false
campaign: c026-wanderer-memory
created_by: John Hoff
created_on: '2026-12-23T02:18:09Z'
depends_on:
- b029-guide-routing-and-setup-fixes
name: b032-wanderer-memory
status: vanquished
summary: Give wanderers an official memory of at most 1,000 characters, so a run can
  leave short notes for the next one. It is stored as its own field in the wanderer's
  record and changed only by a new set-memory operation (MCP and CLI), the one exception
  to the rule that a run never changes wanderer records. Planned after b029 and the
  0.5.0 release.
updated_by: John Hoff
updated_on: '2026-12-23T03:48:01Z'
---

# b032 Wanderer memory

## Goal

Let a wanderer leave short notes for its next run, in its own record, without letting a run change anything else in its definition.

## Rationale

A run learns about earlier runs only by reading their travels and searching the quests. Travels are append-only logs, so nothing holds a short, current summary for the next run. The developer proposed the idea while reviewing the six wanderer runs in c023 (r035).

## Constraints

- A run may change its memory and nothing else in its record. Purpose, Process, Changes Allowed and the other sections still change only in planning or a campaign encounter.
- The next run reads the memory as notes. It never widens what the definition allows.
- Quests stay the place for findings, and travels the full history.
- MCP and the CLI offer the same operation.

## Decisions (planning 2026-12-22)

- **Storage:** a separate, optional `memory` field in the wanderer's record, shown by `wanderer_get`. The developer first suggested a "Memory" section in the body. The field was chosen because `wanderer_update` replaces the whole body but keeps the other fields, so a definition edit cannot lose the memory.
- **Operation:** `wanderer_set_memory` / `cac wanderer set-memory` replaces the whole memory, refuses more than 1,000 characters, and clears it when given empty text. Runs and the developer use the same operation; the developer corrects or clears a memory through world-manager.
- **Merging:** the memory travels in the run's pull request. A conflict needs a definition edit while that pull request is open, because each run first synchronizes with the merge target. Such a conflict is resolved by hand, with no special mechanism.
- **Content:** what to try next, known dead ends and what was covered recently. No findings, and no instructions that widen the definition. A run reads the memory before starting work and replaces it before closing its log.
- **Timing:** after the 0.5.0 release. The field is optional, so adding it later needs no migration.
- **Order:** depends on b029, because both edit the Wanderer Guide and the wanderer templates.

## Likely touch points

- `core/wanderer.py`, `cli/wanderer.py` and `mcp/wanderer.py`, with their tests.
- `templates/docs/wanderer-guide.md`, `templates/docs/tool-reference.md`, and the wanderer and world-manager templates for Claude and Codex.
- Any other guide that repeats the rule that a run never changes wanderer records.
- Other places that say wanderer records or definitions change only outside a run: `planning-workflow.md`, `development-workflow.md`, the world-planner and campaign-manager templates for Claude and Codex, `CLAUDE.md` and the world summary. Encounter design decides which of them need to name the exception.
- The phase guides are close to their 40,000-character release limit: planning has 332 characters left and development has 402. Keep the memory procedure in the Wanderer Guide, and add at most a short mention to the phase guides.

## Success conditions

- A run can read the previous run's memory and replace it with its own through MCP or the CLI.
- Memory over 1,000 characters is refused with a clear error and leaves the record unchanged. Empty text clears the memory.
- Updating, enabling, disabling or changing the regions of a wanderer keeps its memory.
- Wanderers without a memory keep working unchanged.
- The Wanderer Guide and both wanderer templates say when a run reads and replaces its memory and what belongs there, and the rule that a run never changes wanderer records names this one exception.
- `uv run pytest -q` passes and ruff is clean.
- The developer redeploys the skills into this repository, and the deployed copies match the templates.

## Open questions

None at goal level.
