---
archived: false
boss: b032-wanderer-memory
created_by: John Hoff
created_on: '2026-12-23T00:06:32Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b032, which carries the design questions.'
  'on': '2026-12-23T02:18:13Z'
name: r035-wanderer-memory-between-runs
origin: Developer (GM), joint review of six wanderer runs in c023/e001, 2026-12-22
resolution: 'Planning 2026-12-22: promoted to b032, which carries the design questions.'
status: promoted
summary: 'Give wanderers an official memory, so a run can leave notes for the next
  one. The developer''s idea: an easily updated "Memory" section in the wanderer''s
  own record, kept under 1,000 characters.'
updated_by: John Hoff
updated_on: '2026-12-23T02:18:13Z'
---

# Wanderer memory between runs

## Idea

Add an official memory mechanism, so a wanderer can leave notes for its next run. The developer thinks a "Memory" section in the wanderer's markdown record would be sufficient, if a run can update it easily and it stays under 1,000 characters.

## What runs do today

A run learns about earlier runs only by reading their travels and searching the quests. `mutation-testing` and `unit-test-smells` read earlier travels to choose a module that has not been covered. `documentation-consistency` compared its findings with earlier quests. Travels are append-only logs, so nothing holds a short, current summary for the next run.

## Things planning should consider

- **It changes a rule.** The Wanderer Guide says "A run never changes wanderer records", and definitions change only in planning or a campaign encounter. A run would need permission to change its memory and nothing else in the record.
- **A narrow operation.** Updating only the memory, through MCP and the CLI, would keep a run from rewriting its own Purpose or Changes Allowed. It could also enforce the 1,000-character limit.
- **Who else edits it.** The developer may want to correct or clear the memory. `wanderer_update` replaces the whole body, so an ordinary definition edit must not lose it by accident.
- **Merging.** The memory would travel in the run's pull request. A definition edited on another branch at the same time could conflict with it.
- **What belongs there.** Notes that help the next run, such as what to try next or what was a dead end. Quests stay the place for findings, and travels the full history.
- **Trust.** The next run would read these notes as guidance, so they must not widen what the definition allows.
