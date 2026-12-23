---
archived: false
bosses:
- b032-wanderer-memory
created_by: John Hoff
created_on: '2026-12-23T03:18:08Z'
name: c026-wanderer-memory
status: draft
updated_by: John Hoff
updated_on: '2026-12-23T03:18:08Z'
---

# c026 Wanderer memory

## Objective

Complete b032: give each wanderer an optional memory of at most 1,000 characters in its own record, so a run can leave short notes for the next one. A run may change its memory and nothing else in the record.

## Timing

b032 says this comes after the 0.5.0 release. On 2026-12-22 the developer chose to do it first, because it is small and they want to run the existing wanderers a few more times. This campaign's timing replaces b032's; everything else in b032 stands. The memory therefore ships in 0.5.0 along with the wanderer record type, so the changelog and tool reference describe it as part of that release.

## Tactics

One scripted encounter covers the whole goal, because the operation and the guidance for using it are only useful together and need one redeployment.

1. **Core.** Add the optional `memory` field and one function in `core/wanderer.py` that replaces it, refuses more than 1,000 characters without changing the record, and clears it when given empty text. Reading, updating, enabling, disabling and changing regions keep it.
2. **MCP and CLI.** Add `wanderer_set_memory` and `cac wanderer set-memory` as thin wrappers with the same behavior and errors. `wanderer_get` already returns every other field of the record, so confirm that it shows the memory rather than adding a second way to read it.
3. **Run procedure.** In the Wanderer Guide and both wanderer templates, a run reads the memory with its definition, treats it as notes that never widen the definition, and replaces it before closing its log.
4. **The rule's exception.** Name the one exception wherever the guides, templates, `CLAUDE.md` or the world summary would otherwise contradict it.
5. **Tests.** Cover the operation, the fields it must not touch, and the new guidance, so none of it can be dropped unnoticed.

## Places b032 does not name

- The Wanderer Guide and the Claude wanderer template list the exact commands a run is pre-approved to use. `cac wanderer set-memory` must be added to both, or the CLI fallback would interrupt a run with a prompt.
- "Run wanderer NAME" lists what a run is authorized to do. It must include replacing its own memory.
- The Wanderer Guide says a run's pull request carries only its travel, its quests and declared persistent paths. It must also allow the memory change.

## Settle in encounter design

- What a run does with the memory when it stops early. Suggested: leave it unchanged, because the travel already says why the run stopped.
- Whether blank text, such as only spaces, counts as empty.
- Whether the memory is searchable. Suggested: no, because it is short-lived and `wanderer_get` shows it.
- Which of the places that repeat the rule need the exception. The phase guides have very little room: 332 characters left in planning and 402 in development.

## Out of scope

- Changing the existing wanderer definitions, or writing their first memories. Their next runs do that.
- Any change to what a wanderer may offer as a quest.
- Running wanderers, and the 0.5.0 release itself.

## Success conditions

- Every success condition in b032 is met.
- A run can use the CLI fallback for its memory without an extra permission prompt from the skill's own list.
- Both phase guides pass the budget test with `CAC_RELEASE_GATE=1`.
- `uv run pytest -q` passes and ruff is clean.
- The deployed skill copies match the templates after the developer redeploys them.

## After this campaign

The developer plans to run the current wanderers again. Those runs are the first live use of the memory, and of the setup and side-observation guidance from c024.
