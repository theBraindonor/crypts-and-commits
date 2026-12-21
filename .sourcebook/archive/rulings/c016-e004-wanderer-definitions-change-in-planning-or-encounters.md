---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T04:27:22Z'
encounter: e004-wanderer-integration-guidance
history:
- action: note
  by: John Hoff
  message: The integrated phase guides, world-manager skill, and Wanderer Guide already
    specify where definitions may change and when the changes reach a wanderer. This
    refines c016-e001-wanderer-record-shape.
  'on': '2026-12-21T05:28:37Z'
name: c016-e004-wanderer-definitions-change-in-planning-or-encounters
origin: Developer (John Hoff), c016 e004 drafting
resolution: The integrated phase guides, world-manager skill, and Wanderer Guide already
  specify where definitions may change and when the changes reach a wanderer. This
  refines c016-e001-wanderer-record-shape.
status: noted
summary: Wanderer records are created, edited, enabled, disabled and deleted in a
  planning session or in a campaign encounter, never during a run. Encounters may
  be the more common place, because many wanderers need tooling (scripts, hooks or
  configuration) built alongside them. Changes reach a wanderer only after integration
  into the merge target and its next sync.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:38Z'
---

## Decision

Wanderer definitions (create, edit, enable, disable, delete) change either in a developer-confirmed planning session on the planning branch or in a campaign encounter. The developer expects encounters to be the most common place, because many wanderers will need hooks and/or tooling built to fulfil their purpose, and that is code work under the campaign gates. A wanderer run never changes wanderer records.

## Context

A wanderer's worktree is cut from the merge target, and a run reads its definition from its own checkout. A definition must therefore be integrated into the merge target before setup, and later changes reach the wanderer when its next run synchronizes. The options offered were planning only, any branch, or planning or a campaign encounter. The developer chose planning or a campaign encounter.

## Consequences

The wanderer-guide's "Branch and integration" section states where definitions change and how the changes reach a wanderer. Both phase guides gain one identical sentence pointing there. This refines `c016-e001-wanderer-record-shape` ("the planning workflow covers only quests, not wanderers"): planning sessions may now change wanderer records, though the procedure stays in the wanderer-guide.
