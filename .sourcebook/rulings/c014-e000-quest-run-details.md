---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:01:38Z'
encounter: null
history: []
name: c014-e000-quest-run-details
origin: Developer (GM), c014 opening session 2026-12-20, answering b015 open question
  2
resolution: null
status: recorded
summary: 'Quest origin stays free text with no validated wanderer link. Quests add
  optional structured run details: wanderer (free text, unvalidated) and run_commit
  (git commit hash at run start, format-validated), plus a free-text run reference.
  The run log itself belongs to b016, one per run shared by its quests; it should
  not be needed to fulfil a quest but may be needed to answer questions.'
updated_by: John Hoff
updated_on: '2026-12-20T16:01:38Z'
---

## Decision

- A quest's `origin` stays required free text. There is no validated link to a wanderer record, so b015 does not depend on b016.
- Quests also carry optional structured run details in frontmatter:
  - `wanderer`: free text naming the wanderer that offered the quest. Not validated against any record.
  - `run_commit`: the git commit hash the run started from. Format-validated as a hex git hash, but not checked against the repository.
  - a free-text run reference pointing at the run's log.
- The run log belongs to b016, the wanderer record type: one log per run, shared by every quest that run offers. Quests do not embed or duplicate the log.

## Context

b015 open question 2 asked whether a quest records which wanderer offered it, and whether that link is validated. The developer said free-text origin is sufficient, but wants run details: the wanderer's name, the git commit hash when the run started, and the run log. Wanderers will keep a log of what they did. The log should not be needed to fulfil a quest, but may be needed to answer questions about it. Asked where these details should live, the developer chose structured fields on the quest now, with the log owned by b016.

## Consequences

- The quest schema has optional `wanderer`, `run_commit` and run-reference fields, settable at create and editable while the quest is open, with MCP/CLI parity.
- b016 must define the run log's storage and how a quest's run reference resolves to it; it may later validate the wanderer and reference fields.
- Field names in this ruling (other than `run_commit`, which the developer described) are subject to normal encounter design and review.
