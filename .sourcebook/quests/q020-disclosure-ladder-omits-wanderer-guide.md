---
archived: false
boss: b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-22T20:58:25Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: renumbered from q014 after a collision between parallel
    wanderer runs, then promoted to b029.'
  'on': '2026-12-22T21:50:55Z'
name: q020-disclosure-ladder-omits-wanderer-guide
origin: documentation-consistency wanderer run documentation-consistency-20261222T205650Z
  at e2f3f96
resolution: 'Planning 2026-12-22: renumbered from q014 after a collision between parallel
  wanderer runs, then promoted to b029.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: documentation-consistency-20261222T205650Z
status: promoted
summary: The disclosure ladder's "Go deeper" step lists which guide to read for each
  kind of question but omits the Wanderer Guide, in both phase guides and both world-manager
  templates. The workflow index does route to it, and the phase guides name it as
  the owner of wanderer procedure. No test pins the ladder's list.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:55Z'
wanderer: documentation-consistency
---

# Disclosure ladder omits the Wanderer Guide

Paths are under `packages/crypts-and-commits/src/cac/core/templates/`. Line numbers are at e2f3f96.

## Conflicting statements

**The ladder's step 4 ("Go deeper")** routes each kind of question to a guide, without the Wanderer Guide:

- `docs/planning-workflow.md` L492-498 and `docs/development-workflow.md` L509-515 (identical): "Read the Planning Workflow for goals, triage or context, the Development Workflow for campaigns, encounters and approval gates, the Tool Reference for an argument, result shape, error or budget, the branching guide for a worked Git example, and the migration guide for upgrades, adoption and maintenance. `docs_list` shows what is registered."
- `skills/claude/world_manager/SKILL.md` L111 and `skills/codex/world_manager/SKILL.md` L114: name `planning-workflow`, `development-workflow`, `workflow`, `tool-reference`, `branching-guide` and `migration-guide`, but not `wanderer-guide`.

**Other statements treat it as a deep guide of equal standing:**

- `docs/workflow.md` L14-16 (routing index): "Wanderer Guide: setting up and running wanderers, their travel logs, quest capture and pull requests."
- `docs/planning-workflow.md` L524-527 and `docs/development-workflow.md` L541-544 (Ownership): "The Wanderer Guide ... owns that procedure".

It is the only registered guide a reader would need that the ladder leaves out. The ladder's wording dates from 97069f7 (2026-11-20); the guide was added in 45bbe3b (2026-12-20).

## Impact

Low. `docs_list`, the Ownership section and the world-manager template's Wanderers section still lead to the guide, but the list meant to route questions is out of date.

## Owner

`planning-workflow.md` is the primary home for priming under `workflow-doc-source-of-truth`. `development-workflow.md` and both world-manager templates mirror it, so all four need the same change.

## Test gap

`tests/core/test_docs.py` and `tests/core/test_skills.py` never check the ladder's list against the registered docs.
