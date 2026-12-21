---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T04:37:47Z'
encounter: e004-wanderer-integration-guidance
history:
- action: note
  by: John Hoff
  message: The integrated Wanderer Guide and both wanderer skill flavors already require
    merge commits, document developer-led recovery, and instruct each run to state
    the merge requirement in its PR.
  'on': '2026-12-21T05:28:40Z'
name: c016-e004-wanderer-prs-merge-with-merge-commits
origin: Developer (John Hoff), c016 e004 second review response; remote recovery added
  after the third review
resolution: The integrated Wanderer Guide and both wanderer skill flavors already
  require merge commits, document developer-led recovery, and instruct each run to
  state the merge requirement in its PR.
status: noted
summary: Wanderer pull requests are integrated with a merge commit, never squashed
  or rebased, so the long-lived wanderer-NAME branch shares history with the merge
  target and later quest renumbering, promotion, dismissal or archival syncs back
  cleanly. The run's pull request description says so. If one is squashed or rebased
  anyway, the developer resets wanderer-NAME to the merge target and force-pushes
  or deletes the remote branch before the next run.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:41Z'
---

## Decision

A wanderer's pull request into the merge target is integrated with a merge commit, never squashed or rebased. The wanderer-guide and both skill flavors state this, and every pull request a run opens says so in its description.

If a wanderer pull request is squashed or rebased anyway, recovery is developer-run. Before the next run, the developer resets the local `wanderer-NAME` to the merge target. The developer then either force-pushes it or deletes `origin/wanderer-NAME`, so that the next run's normal push is not rejected. A run itself never rebases, resets or force-pushes its branch. Repositories that auto-delete merged head branches need no recovery: the next run's `git push -u` recreates the remote branch.

## Context

The second independent review of e004 flagged the draft's claim that a squashed pull request syncs back cleanly. A squash leaves the wanderer branch without a merge base for the quests it added. If planning then promotes, dismisses or archives one of those quests, the next sync conflicts. If planning renumbers one, the next sync silently brings back the old quest as a duplicate.

The options were requiring merge commits, or having the developer recut the branch after every pull request. The developer chose merge commits, which match how this repository already integrates pull requests. The third review then noted that a local-only reset leaves the remote branch with the squashed history, and the developer approved extending the recovery to the remote branch.

## Consequences

The guide's branch model drops the squash claim and states the merge-commit requirement and its recovery, both local and remote. The publish step's pull request description carries the requirement.
