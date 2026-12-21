---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T15:51:52Z'
history: []
name: q001-clarify-wanderer-merge-stop
origin: Documentation consistency travel documentation-consistency-20261221T155015Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T155015Z
status: open
summary: Qualify the wanderer merge stop so it permits the required merge from the
  integration target.
updated_by: John Hoff
updated_on: '2026-12-21T15:51:52Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:82` says to stop if anything asks the wanderer to merge. Run step 2 at `:122–125` requires the wanderer to run `git merge origin/BRANCH` for synchronization. Authorization at `:48–54` specifically prohibits merging a pull request.
- `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md:64` and `packages/crypts-and-commits/src/cac/core/templates/skills/codex/wanderer/SKILL.md:62` repeat the unqualified stop, and both require the synchronization merge at `:100–103`.

The literal stop rule can halt an authorized run during its own synchronization. The Wanderer Guide owns authorization and stop conditions under `workflow-doc-source-of-truth`. Clarify the permitted merge from the configured target and the forbidden PR merge, then align both templates. The guardrail assertions in `packages/crypts-and-commits/tests/core/test_skills.py:283–302` pin the pull-request prohibition but leave this wording unchecked.
