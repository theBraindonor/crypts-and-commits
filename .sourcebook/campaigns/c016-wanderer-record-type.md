---
archived: false
bosses:
- b016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T01:24:29Z'
name: c016-wanderer-record-type
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T05:18:54Z'
---

# c016 Wanderer record type

## Objective

Vanquish **b016-wanderer-record-type**: a wanderer sourcebook record type and skill for tightly scoped, mostly autonomous workloads run in their own git worktree, producing quests and ending in a pushed PR of sourcebook changes. Meet every b016 success condition and follow its planning decisions (2026-12-20):

- Wanderers are unnumbered (named like regions and lore), with no short references.
- Each wanderer declares a write scope (none / sourcebook-only / specific paths), enforced by the wanderer skill and declarative permission rules where the agent supports them. No hooks.
- Sending a wanderer out on a run authorizes that run to push its own wanderer branch and open a PR into the merge target; never a merge, and no standing authorization on the record.
- Re-bootstrap of a long-lived wanderer worktree stays developer-run; the fresh-worktree bootstrap exception is not extended.

## Tactics

Planned encounter sequence; each is drafted, independently reviewed and approved separately, and may be split or adjusted with the developer.

1. **e001 - core wanderer record type.** A `wanderer` record in `core/` (name, summary, body instructions, declared write scope, enabled flag, optional related regions and lore so applicable lore governs a wanderer's work), CLI and MCP tools with parity (`cli-mcp-parity`), a `wanderer` search type, archival, inclusion in referenced-delete referrer lists, and tests. `tool-reference.md`, the phase guides and their mirrors are updated in the same change (`workflow-doc-source-of-truth`).
2. **e002 - run logs.** Storage for one log per run, shared by every quest the run offers; a quest's `run_log` resolves to it, with optional validation of a quest's `wanderer` and `run_log` fields (ruling c014-e000-quest-run-details). Where logs live is the main design choice, settled in the e002 draft.
3. **e003 - wanderer skill.** Claude and Codex template flavors deployed by `cac bootstrap init`: worktree setup via the existing procedure, running the wanderer, recording quests (number allocation on the wanderer's branch, `wanderer` and `run_commit`; ruling c014-e003-quests-captured-by-wanderers-only), write-scope guardrails, commit/push/PR under per-run authorization, and what still needs developer approval. Templates only; the developer redeploys (`skills-authored-only-in-templates`, including its skill-behavior tuning exception if behavior iteration is needed). Open question: whether a trivial example wanderer is needed to demonstrate an end-to-end run, or b017 serves as the first real run.
4. **e004 - integration guidance.** The long-running wanderer branch model, and how a wanderer's sourcebook PRs land alongside an open campaign on another branch (collision checks, quest renumbering on planning), in `branching-guide.md` and the phase guides; CHANGELOG entry.

- **Region:** `crypts-and-commits`.
- **Verification:** every encounter ends with `uv run pytest -q` passing and ruff clean (`clean-tests-and-lint`).
- **Phase-guide size:** `planning-workflow.md` is already over the 40,000-character release gate and will grow; guidance stays complete and b021 restores the budget before release.
- **Review-gate validation (from c015):** every review in this campaign also exercises the main-thread per-note response and overall recommendation; gaps go back to planning as rumors.

## Out of scope

- Any concrete wanderer workload: mutation testing is b017, E2E test maintenance is r016.
- Extending the fresh-worktree bootstrap exception.
- Hook-based write-scope enforcement.

## Success conditions

Every b016 success condition is met: core record type with MCP/CLI parity, run log storage with quest `run_log` resolution, the wanderer skill in both template flavors with explicit autonomy guardrails, integration guidance for wanderer PRs alongside open campaigns, packaged docs updated, deployed skill copies untouched, and tests and ruff clean.

## Log

### Completed - 2026-12-21T05:18:54Z - John Hoff

Postmortem: b016 vanquished. All four encounters were completed and verified, ending with pytest at 2045 passed (only the known phase-guide size warnings, b021 scope) and ruff clean.

Delivered:
- **e001:** the wanderer record type, with MCP/CLI parity, the `wanderer` search type and referenced-delete coverage.
- **e002:** the travel run log, append-only and stored in the archive, named by each quest's `run_log`.
- **e003:** the wanderer skill (Claude and Codex) and the `wanderer-guide` doc, covering setup, runs, duplicate checks, cleanup that keeps only declared persistent changes, and per-run push/PR authorization.
- **e004:** the integration model: a long-lived branch, one pull request per run, merge commits only with developer-run recovery, and wanderer pull requests landing alongside open campaigns. Also world-manager ownership of wanderer records, with routing from world-planner and campaign-manager.

Deviations from b016's text, all decided by the developer and recorded as rulings:
- There is no `write_scope` field. Write scope is declared in the body's Changes Allowed section and enforced by the skill (c016-e001-wanderer-record-shape, c016-e003-wanderer-keeps-only-declared-persistent-changes).
- There is no lore link: applicable lore comes through the wanderer's regions.
- Wanderers are never archived.

What went well: the main-thread review gate from c015 held up across three e004 reviews. It caught a real ownership gap (no skill routed the wanderer mutation tools, a gap dating from e001) and a squash-merge flaw before execution.

What to learn: e004 needed three review rounds because integration questions crossed skill boundaries. A cross-skill mirror check at draft time would have caught the missing world-manager section earlier.

Not verified: no end-to-end wanderer run. A Codex dry-run attempt from the unmerged branch was declined. Rumor r022 proposes a read-only documentation-consistency wanderer as a smaller first real run than mutation testing (b017/r015).

Ten c016 rulings await triage in planning, including the refinement of c016-e001-wanderer-record-shape by c016-e004-wanderer-definitions-change-in-planning-or-encounters.
