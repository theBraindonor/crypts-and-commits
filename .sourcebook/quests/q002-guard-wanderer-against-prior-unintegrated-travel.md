---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T15:51:54Z'
history: []
name: q002-guard-wanderer-against-prior-unintegrated-travel
origin: Documentation consistency travel documentation-consistency-20261221T155015Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T155015Z
status: open
summary: Check for prior unintegrated work before starting a new one-PR-per-run travel.
updated_by: John Hoff
updated_on: '2026-12-21T15:51:54Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:233–242` requires each PR to carry exactly one travel. The preflight and sync at `:113–125` check only for open PRs and merge the target into the long-lived wanderer branch.
- `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md:92–103` and `packages/crypts-and-commits/src/cac/core/templates/skills/codex/wanderer/SKILL.md:92–103` tell the runner to proceed on an empty open-PR result. Both summaries at `:163–172` say a wanderer PR carries only that run's output.

A previous PR can be closed without merging, or publication can fail after its travel was committed. With a clean checkout and no open PR, synchronization retains the prior travel commit. A new PR can then carry both travels. The Wanderer Guide owns the run preconditions and one-PR-per-run rule under `workflow-doc-source-of-truth`. Define a check for prior unintegrated run output before starting a travel and mirror it in both skills. The integration tests at `packages/crypts-and-commits/tests/core/test_skills.py:350–394` pin the open-PR check and recovery text but do not cover this case.
