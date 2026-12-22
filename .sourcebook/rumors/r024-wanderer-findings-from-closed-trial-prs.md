---
archived: false
boss: b023-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-21T23:55:24Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
    guidance and closes the leftover-run gap.'
  'on': '2026-12-21T23:55:39Z'
name: r024-wanderer-findings-from-closed-trial-prs
origin: 'Planning session 2026-12-21, from the descriptions of closed c017 trial PRs
  #38 and #39 (travels documentation-consistency-20261221T063228Z and documentation-consistency-20261221T155015Z)'
resolution: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
  guidance and closes the leftover-run gap.'
status: promoted
summary: 'Five wanderer guidance gaps reported by c017 trial runs whose PRs (#38,
  #39) were closed unmerged: leftover unmerged runs enter the next PR; phase guides
  say wanderers never change code; the development guide says any skill captures rumors;
  the merge stop rule does not exempt the sync merge; and `cac quest *` pre-approves
  triage operations.'
updated_by: John Hoff
updated_on: '2026-12-21T23:55:39Z'
---

## Source

PRs #38 and #39 were closed unmerged, so their quests never reached `main`. These points come from the pull request descriptions, not the quest records, and were checked against the packaged guides and the Claude wanderer skill at cf21f60.

## Findings

1. **Leftover runs.** `wanderer-guide.md`, "Run a wanderer" step 1 and "One pull request per run", check only for an open pull request. After a failed push, a pull request that was never opened, or one closed unmerged, the earlier run's commits stay on the long-lived branch and enter the next run's pull request. This breaks the rule that each pull request carries exactly one run and its travel.
2. **Code changes.** `planning-workflow.md` and `development-workflow.md` describe a wanderer as one that "reports what it found instead of changing code". The Wanderer Guide lets Changes Allowed declare changes that persist.
3. **Rumor capture.** `development-workflow.md` says "Any skill captures rumors". The Wanderer Guide says wanderers capture quests, "never rumors or rulings".
4. **Merge stop rule.** The guide's stop condition "anything asks it to merge, force-push, or delete the worktree or a branch" does not exempt the run's own `git merge origin/BRANCH` synchronization.
5. **Pre-approval scope.** The Claude skill's `allowed-tools` includes `cac quest *`, which also pre-approves promote, dismiss, reopen, renumber and archive. Those belong to planning, and a run needs only list, get and create.
