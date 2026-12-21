---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T06:33:50Z'
history: []
name: q003-guard-wanderer-runs-after-publication-failure
origin: documentation-consistency wanderer run documentation-consistency-20261221T063228Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T063228Z
status: open
summary: After a failed push or PR creation, the next run can pass the clean-tree
  and open-PR checks and publish two runs in one PR.
updated_by: John Hoff
updated_on: '2026-12-21T06:33:50Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:235-242` promises “Each pull request carries exactly one run and its travel.” Its preflight (lines 113–121) checks the worktree and open PRs, and its publish step (lines 150–156) commits before pushing or creating a PR. Both templates mirror the preflight and publish order at lines 92–99 and 124–129.
- The stop condition at `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:81` ends a run when pushing or opening the PR fails. It leaves the committed travel and quests on the long-lived branch. A failed push or failed PR creation can leave a clean tree and no open PR, so the next run can pass preflight, add another travel, and open one PR that contains the earlier run as well.

Document how preflight detects a committed run that is still awaiting publication or integration, and how the prior run is published or resolved before a new travel starts. Account for both push and PR-creation failure.

## Rule owner

`wanderer-guide.md` owns the preflight, publication failure handling, and one-PR-per-run rule. Both wanderer skill templates mirror that procedure. The integration coverage in `packages/crypts-and-commits/tests/core/test_skills.py:350-394` checks for the open-PR rule but does not cover this clean-tree/no-open-PR state.
