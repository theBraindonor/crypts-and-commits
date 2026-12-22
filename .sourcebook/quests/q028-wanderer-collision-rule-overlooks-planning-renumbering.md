---
archived: false
boss: b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-22T22:48:19Z'
history:
- action: promote
  by: John Hoff
  message: Renumbered from q024 on planning; its travel names the old number.
  'on': '2026-12-22T23:42:56Z'
name: q028-wanderer-collision-rule-overlooks-planning-renumbering
origin: documentation-consistency wanderer run documentation-consistency-20261222T224708Z
  at 1069855
resolution: Renumbered from q024 on planning; its travel names the old number.
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: documentation-consistency-20261222T224708Z
status: promoted
summary: The shared collision rule says a wanderer's quest numbers can collide only
  with quests from another wanderer's branch. Planning also assigns quest numbers
  when it renumbers, so a run made before that planning work is integrated can collide
  with a planning-assigned number, even one given to its own earlier quest. The repair
  procedure still works; the stated cause is wrong.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:56Z'
wanderer: documentation-consistency
---

# Wanderer collision rule overlooks planning renumbering

Paths are under `packages/crypts-and-commits/src/cac/core/templates/`. Line numbers are at 1069855.

## Conflicting statements

**The rule says other wanderer branches are the only source of collisions:**

- `docs/planning-workflow.md` L660-662 and `docs/development-workflow.md` L654-656 ("Collision checks", identical): "its quest numbers can collide **only with another wanderer branch's** and are renumbered on planning".
- `docs/wanderer-guide.md` L305-307 ("Alongside an open campaign"): "Quest numbers can collide **only with quests from another wanderer's branch, because campaigns and planning capture rumors, never quests**. Planning renumbers such collisions (open or dismissed quests only)."
- `docs/branching-guide.md` L96-97: "Quest numbers can collide only with another wanderer branch's".

**The same guides have planning assign quest numbers:**

- `docs/planning-workflow.md` L576 (planning session step 3): "Renumber collisions, promote or dismiss".
- `docs/planning-workflow.md` L628-630 ("Allocate numbers"): quests are numbered from the list "on the current branch", and collisions are "renumbered on planning".

Planning never captures quests, but renumbering gives an existing quest a new number on the planning branch. That number is invisible to wanderer branches until planning is integrated and they synchronize. The guide's "because" therefore does not support its "only".

## Collision scenario

This follows from the text and the record timestamps; no collision was observed.

1. Parallel wanderer runs are merged, leaving q001-q019 in use on the merge target.
2. Planning renumbers this wanderer's own q014-q016 to q020-q022 and promotes them. The three quests' history records this at 2026-12-22T21:50:55Z and 21:50:56Z.
3. Planning reaches the merge target later, in 1069855 at 22:44:08Z.
4. A run synchronized between steps 2 and 3 would see q019 as the maximum and offer its finding as q020. That collides with a number planning assigned, here to a quest from the same wanderer.

## Impact

Low. The repair still works: the new quest is open, so planning can renumber it even when its counterpart is promoted. What is wrong is the stated cause. It suggests that a project with a single wanderer, or with runs that never overlap, cannot have quest collisions.

## Owner

`planning-workflow.md` ("Collision checks") is the primary home under `workflow-doc-source-of-truth`. `development-workflow.md` and `wanderer-guide.md` mirror it, and `branching-guide.md` repeats it. Both wanderer templates (`skills/{claude,codex}/wanderer/SKILL.md` L195-196) say only that "Quest number collisions with other wanderer branches are renumbered on planning", which is incomplete rather than false.

A likely fix is to say that quest numbers can collide with another wanderer branch's quests or with numbers planning assigned while renumbering, and are renumbered on planning either way.

## Test gap

`tests/core/test_skills.py` pins the current wording as `_COLLISION_RULE` (L366), checked by `test_phase_guides_share_wanderer_definition_and_collision_rules` (L597). The tests keep the copies identical but do not question the claim, and the constant must change with the text.
