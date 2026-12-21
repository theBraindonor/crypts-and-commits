---
archived: false
bosses:
- b016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T01:24:29Z'
name: c016-wanderer-record-type
status: draft
updated_by: John Hoff
updated_on: '2026-12-21T01:24:29Z'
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
