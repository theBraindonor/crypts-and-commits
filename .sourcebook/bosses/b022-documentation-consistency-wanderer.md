---
archived: false
campaign: c017-documentation-consistency-wanderer
created_by: John Hoff
created_on: '2026-12-21T05:38:35Z'
depends_on:
- b016-wanderer-record-type
name: b022-documentation-consistency-wanderer
status: vanquished
summary: Validate the wanderer workflow end to end with a read-only documentation
  consistency run. Check the packaged phase guides, Wanderer Guide, and Claude/Codex
  skill templates, record the run in a travel, and offer deduplicated quests for distinct
  findings. The run changes no code or documentation.
updated_by: John Hoff
updated_on: '2026-12-21T18:32:16Z'
---

## Goal

Validate the integrated wanderer workflow with a read-only documentation consistency run in the crypts-and-commits region. Source: r022.

The first run checks shared rules in the packaged planning and development guides, the Wanderer Guide against both wanderer skill templates, and relevant Claude/Codex template agreement. Focus on procedural drift that existing doc and skill tests do not already catch.

## Prerequisite

b016 provided the wanderer record, append-only travel log, and skill. The campaign is integrated into main.

## Success conditions

- Define the workload and integrate its definition before setting up its long-lived worktree.
- Run from a session rooted in that worktree and record the run in a travel log.
- Check for existing quests before offering one per distinct inconsistency. Each quest identifies the conflicting statements and their source documents, and suggests which document owns the rule. A run with no findings records that outcome in the travel log.
- Verify that the only changes carried by the run are its travel and any quests. Publish one pull request carrying the run under the Wanderer Guide's merge-commit procedure.
