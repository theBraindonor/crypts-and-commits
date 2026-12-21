---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T03:58:46Z'
encounter: e003-wanderer-skill
history:
- action: note
  by: John Hoff
  message: The integrated Wanderer Guide and both wanderer skill flavors already describe
    the archive-inclusive duplicate check, travel-log reporting, and the new-evidence
    requirement for previously dismissed findings.
  'on': '2026-12-21T05:28:18Z'
name: c016-e003-wanderer-checks-duplicate-quests
origin: John Hoff (developer), c016/e003 drafting
resolution: The integrated Wanderer Guide and both wanderer skill flavors already
  describe the archive-inclusive duplicate check, travel-log reporting, and the new-evidence
  requirement for previously dismissed findings.
status: noted
summary: Before offering a quest, a wanderer run searches existing quests (archive-inclusive).
  If an open or promoted quest already covers the finding, it records that in its
  travel log instead of offering a new quest; a dismissed finding is re-offered only
  with new evidence, naming the earlier quest.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:19Z'
---

## Decision

Before offering a quest, a wanderer run looks for existing quests that cover the same finding. It runs `index_search` with `object_type="quest"` and `include_archived=True`, then reads any hits with `quest_get`.

- An **open or promoted** quest covering the finding: the run records the match in its travel log and offers no new quest.
- A **dismissed** quest: the run re-offers the finding only with new evidence, and the new quest names the earlier one.

## Context

Wanderers run repeatedly, so they will re-find issues they have already offered. Offering every finding again would flood planning triage.

The rejected alternative was to always offer new quests and rely on triage, on the view that repetition is a signal. The duplicate check keeps that signal in the travel logs.

## Consequences

The wanderer skill and wanderer-guide carry the duplicate check as part of quest capture. Triage's "never merge similar quests" rule is unchanged.
