---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T06:33:47Z'
history: []
name: q001-clarify-wanderer-change-scope-in-phase-guides
origin: documentation-consistency wanderer run documentation-consistency-20261221T063228Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T063228Z
status: open
summary: The phase guides describe wanderers as reporting findings instead of changing
  code, while the Wanderer Guide allows changes expressly authorized by each definition.
updated_by: John Hoff
updated_on: '2026-12-21T06:33:47Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md:420-425` and `packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md:443-448`, “Quests”, describe a wanderer as reporting what it found “instead of changing code”. The sentence presents that as a general property of the workload.
- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:17-22,43-46,134-135,252-253` says the wanderer's Changes Allowed section decides which repository changes are permitted and which persist. Both phase guides themselves mirror that a pull request may carry declared persistent paths in their “Collision checks” sections (planning lines 676–681 and development lines 676–681).

A reader of the quest description could treat every wanderer as read-only, including one whose definition explicitly allows code changes. Describe quest reporting independently of the allowed change scope.

## Rule owner

`wanderer-guide.md` owns run and change guardrails. `planning-workflow.md` owns quest semantics and its development-guide mirror should agree. The existing integration assertions in `packages/crypts-and-commits/tests/core/test_skills.py:397-402` cover the persistent-path language in “Collision checks”, but leave the earlier quest descriptions unchecked.
