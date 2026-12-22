---
archived: false
campaign: c018-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-21T23:55:18Z'
depends_on: []
name: b023-wanderer-guidance-consistency
status: vanquished
summary: 'Make the wanderer guidance agree with itself and close the leftover-run
  gap: before syncing, a run checks its branch for commits missing from the merge
  target and stops if any exist, which also catches squashed or rebased PRs; Claude
  pre-approvals match the guide and exclude quest triage; and the phase guides describe
  wanderer changes and rumor capture correctly. Covers q002, q003 and r024.'
updated_by: John Hoff
updated_on: '2026-12-22T04:06:35Z'
---

# b023 Wanderer guidance consistency

## Goal

Make the Wanderer Guide, both wanderer skill templates and the phase guides agree on how wanderers behave, and close the gap that lets one run's pull request carry an earlier run's work.

1. **Leftover runs (r024).** A run checks only for an open pull request from its branch. If the previous pull request was closed unmerged, or was never opened, its commits stay on the branch and enter the next run's pull request. A run must detect this and stop before starting a travel.
2. **Squash or rebase (q003).** The skills tell a run to stop and report after a squashed or rebased predecessor; the guide has no such stop condition and no way to detect the case.
3. **Pre-approvals (q002, r024).** The guide says the Claude skill pre-approves the `cac` read commands, but `cac docs get` is not listed. The guide's wording reads as calling `gh pr create` read-only. The `cac quest *` pattern also pre-approves triage operations, such as promote and dismiss, that a run never performs.
4. **Merge wording (r024).** The stop condition for being asked to merge does not exempt the run's own synchronization merge.
5. **Phase guides (r024).** They say a wanderer reports findings "instead of changing code", though Changes Allowed may declare lasting changes. The development guide says any skill captures rumors, though wanderers never do.

## Rationale

The c017 trial runs of the documentation-consistency wanderer found these. The leftover-run gap matters most, because it breaks the rule that each pull request carries exactly one run. It is kept separate from b021 because it changes wanderer behavior rather than release readiness.

## Decisions (planning 2026-12-21)

- **Leftover work:** after fetching the merge target and before merging it, the run checks for commits on its branch that the merge target lacks (for example `git rev-list --count origin/BRANCH..HEAD`). If there are any, it stops before starting a travel. Recovery is developer-run, as the guide already says for squashed pull requests.
- **Squash or rebase:** the same check covers it, because the original commits never reach the merge target. It becomes a detectable stop condition in the guide and both skills, and does not need `gh`.
- **Quest permissions:** narrow `cac quest *` to list, get and create. The skill also pre-approves the whole MCP server, so the guide and both skills state the limit as a rule too.

## Likely touch points

- `templates/docs/wanderer-guide.md` (owner) and both `templates/skills/{claude,codex}/wanderer/SKILL.md`, including the Claude `allowed-tools` for any new Git command.
- `templates/docs/planning-workflow.md` and `development-workflow.md`, for the shared quest and rumor wording. Do this before b021's budget restructuring.
- `tests/core/test_skills.py` and `tests/core/test_docs.py`.

## Success conditions

- A run whose branch holds an earlier run's unintegrated work stops before starting a travel, by a check stated in the guide and both skills.
- The guide and both skills list the same stop conditions, and each one tells the run how to recognize it.
- The guide's description of pre-approved commands matches the Claude skill's `allowed-tools`, and a test compares them.
- The phase guides describe wanderer changes and rumor capture as the Wanderer Guide does.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level.
