---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T03:29:26Z'
encounter: e002-travel-log-record
history:
- action: note
  by: John Hoff
  message: The integrated world summary, tool reference, and Wanderer Guide already
    describe the append-only travel archive, log operations, and free-text quest references.
  'on': '2026-12-21T05:28:05Z'
name: c016-e002-travel-log-record
origin: Developer (GM), c016 e002 design questions and draft handoff, 2026-12-20
resolution: The integrated world summary, tool reference, and Wanderer Guide already
  describe the append-only travel archive, log operations, and free-text quest references.
status: noted
summary: 'A wanderer''s run log is a sourcebook ''travel'' record, managed via MCP/CLI
  as an append-only log: the driving skill starts a travel and then logs progress,
  with no file manipulation. Travels are stored directly in the archive (archive/travels/).
  There is no finish operation; the run''s outcome is its quests, whose run_log names
  the travel. Quest run details stay free text, and wanderers can be deleted while
  travels name them.'
updated_by: John Hoff
updated_on: '2026-12-21T05:28:07Z'
---

## Decision

1. **Run logs are sourcebook records called travels**, since they record the wanderer's travels. They are managed via MCP/CLI and behave as a log: the skill driving a wanderer **starts** a travel, then **logs progress** to it by appending. This avoids any significant file manipulation by the skill.
2. **Quest run details stay free text.** A quest's `wanderer` and `run_log` are not validated against wanderer or travel records.
3. **Wanderer delete stays unguarded.** Travels, like quests, keep the wanderer's name as history and do not block deleting the wanderer.
4. **Travels are stored directly in the archive**, at `.sourcebook/archive/travels/<name>.md`.
5. **No finish operation and no summary.** The outcome of a wanderer's travel is its quests; each quest's `run_log` names the travel, and that is all the link needed. If a travel needs explaining later, the developer can ask for it to be summarized.

## Context

Ruling c014-e000-quest-run-details left run-log storage to b016 (one log per run, shared by the run's quests). In e002 drafting the main thread offered three storage options (a sourcebook record, a repository file, or the PR description) plus the validation and delete-guard questions. The developer chose a sourcebook record, renamed it from "run" to "travel", and asked that it be much more of a log than an editable document, accepting the recommended answers on validation and the delete guard. At the draft handoff the developer added items 4 and 5, in response to the draft's live `travels/` storage and its note that there was no finish operation or summary.

## Consequences

- e002 adds a `travel` record with start and log-progress operations (plus get and list), append-only, with no update, delete, archive or finish, stored under `archive/travels/` with `archived: true` from creation.
- Search treats travels as archived records: they appear only with `include_archived`.
- Quests' `run_log` conventionally names the travel; docs say so without validating it.
- The e001 region-like wanderer (unguarded delete) is unchanged.
