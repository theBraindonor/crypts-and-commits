---
archived: false
bosses:
- b023-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-22T02:27:24Z'
name: c018-wanderer-guidance-consistency
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T02:27:24Z'
---

# c018 Wanderer guidance consistency

## Objective

Complete b023: a wanderer run detects work left on its branch by an earlier run and stops before starting a travel, and the Wanderer Guide, both wanderer skill templates and the phase guides describe the same behavior. Covers q002, q003 and r024.

## Tactics

1. **Leftover-run check and stop conditions.** Draft an encounter that adds the check to `wanderer-guide.md` (the owner) and both wanderer skill templates: after fetching the merge target and before merging it, look for commits on the run's branch that the merge target lacks, and stop if there are any. State squashed or rebased predecessors as a case this check detects, exempt the run's own synchronization merge from the stop condition about being asked to merge, and give the guide and both skills the same stop list. Confirm in encounter design how the check treats a synchronization merge commit left by a run that stopped early. Try the check against real Git histories: clean, unmerged leftover, squashed and rebased.
2. **Pre-approvals.** Align the Claude skill's `allowed-tools` with the guide: add `cac docs get` and any Git command the new check needs, narrow `cac quest *` to list, get and create, and stop describing `gh pr create` as read-only. State the quest limit as a rule in the guide and both skills, because the MCP server is pre-approved as a whole. Add a test comparing the guide's description with `allowed-tools`.
3. **Phase guides.** Correct the shared wording in `planning-workflow.md` and `development-workflow.md`: Changes Allowed may declare lasting changes, and wanderers never capture rumors. Keep the edits small; restructuring to the character budget belongs to b021.

Items 1 and 2 edit the same guide and skill files, so encounter design decides whether they share an encounter. Skill changes are made only in the packaged templates; the developer redeploys the copies with `cac bootstrap init`.

## Out of scope

- Phase-guide budget restructuring, the bootstrap exclusions (q001) and release framing (r020): b021.
- Improving the quality of wanderer findings (r023), and new wanderers (b017, r016).
- Changing or running the documentation-consistency wanderer.

## Success conditions

- A run whose branch holds an earlier run's unintegrated work stops before starting a travel, by a check stated in the guide and both skills.
- The guide and both skills list the same stop conditions, and each one tells the run how to recognize it.
- The guide's description of pre-approved commands matches the Claude skill's `allowed-tools`, and a test compares them.
- The phase guides describe wanderer changes and rumor capture as the Wanderer Guide does.
- `uv run pytest -q` passes and ruff is clean.
