---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T01:44:04Z'
depends_on:
- e004-mcp-launcher-upgrade-docs
kind: scripted
name: e005-agents-rebuild-index
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T02:01:11Z'
---

## Requirements

Deliver b010: agents may run `cac index rebuild`, and should run it after switching branches or whenever the index reports stale or missing, before relying on `index_search`. Two rules stay as they are:
- `index rebuild` stays CLI-only, with no MCP tool.
- `cac bootstrap init` stays developer-only.

This encounter is governed by these rulings:
- c010-e005-missing-index-recovery-hint: stale and missing results both carry a `recovery` hint; `prime_get` is unchanged.
- c010-e005-single-encounter: all of b010 lands in this one encounter. Its scope covers every lore that states the old rule; the ruling is updated to name `workflow-doc-source-of-truth` once the developer confirms it.

The new rule, used consistently everywhere below: *Agents may run `cac index rebuild` (CLI only; never exposed over MCP). Run it after switching branches, and whenever `index_status` reports `stale` or `missing`, or `index_search` returns `stale`/`built: false`, before relying on search. Rebuilding drops and reindexes the derived index from `.sourcebook` and never changes managed records. A stale index is not evidence that records are missing; never repair records because of it.*

1. **Code** (`packages/crypts-and-commits/src/cac/`).
   - **`core/search_index.py`.**
     - One shared recovery string, e.g. `INDEX_REBUILD_RECOVERY = "Run cac index rebuild (CLI only; not exposed over MCP)."`.
     - `StaleIndexError`: its docstring, its `diagnostic["recovery"]` and its message (`"Stale index: <reason> Run cac index rebuild."`) no longer say to ask the developer.
     - A missing index now carries a diagnostic, `{code: "missing_index", message: "No search index has been built.", recovery: INDEX_REBUILD_RECOVERY}`, in place of `None`. This applies to `status()` (`freshness: "missing"`).
     - A core helper (e.g. `missing_index_diagnostic()`) builds that diagnostic. The MCP `index_search` adds it to its never-built result, `{built: false, stale: false, hits: [], diagnostic: {...}}`.
     - `core.search()` keeps returning `None` for a missing index. Its return contract is unchanged, so in-process callers such as demo-api's `search_sourcebook` tool, which reads `StaleIndexError.diagnostic` and checks `hits is None`, keep working unmodified.
     - The fresh result keeps `diagnostic: None`. No other result shapes change.
   - **`mcp/index.py`.** The `index_status` and `index_search` docstrings drop "developer-run"/"developer-only". They say a missing or stale index carries a `recovery` diagnostic pointing at `cac index rebuild`, which is CLI-only and never automatic or exposed over MCP.
   - **`cli/index.py`.**
     - The group help adds a branch switch to its "rebuild is needed for…" examples.
     - The `rebuild` command docstring may note that it never changes managed records.
     - The CLI-authored "No index has been built yet. Run [bold]cac index rebuild[/bold]…" lines may keep their markup.
     - MCP and CLI descriptions agree on every fact (cli-mcp-parity).
   - **Tests.**
     - Update assertions on the old wording.
     - Add tests for the missing-index diagnostic in core `status`, in MCP `index_status`/`index_search` (`built: false` carries `diagnostic.code == "missing_index"` and the recovery string), and in the CLI.
     - Add a test that the stale recovery text does not contain "developer".
     - Add a test that `core.search` still returns `None` when the index is missing.
2. **Skill templates** (`packages/crypts-and-commits/src/cac/core/templates/skills/{claude,codex}/{world_manager,world_planner,campaign_manager}/SKILL.md`, both flavors, kept functionally equivalent).
   - **campaign-manager.** In the guardrail sentence, replace "Missing bootstrap and stale index recovery are developer-only; never run bootstrap/index rebuild" with: bootstrap is developer-only and never run, and stale or missing index recovery is the agent's own `cac index rebuild`. In "Orient and reconcile the branch", add the new rule as a short step after the Git branch/worktree check.
   - **world-planner.** Same change to its "Missing bootstrap or stale search requires developer action…" sentence, plus the same short step in its orient paragraph.
   - **world-manager.** It has no branch-orientation section, so add one sentence to disclosure-ladder step 1 (Orient): after a branch switch, or a stale/missing index report, run `cac index rebuild` before relying on `index_search`.
   - Its "developer-run skill/hook redeployment" mentions (around lines 69-72) concern bootstrap and stay.
   - Deployed copies under `.claude/skills/` and `.agents/skills/` are never edited (skills-authored-only-in-templates). The developer redeploys with `cac bootstrap init` after the campaign.
3. **Packaged docs** (`templates/docs/`), consistent with the new rule (workflow-doc-source-of-truth). Each doc owns its part, and the shared statements are synchronized:
   - **`planning-workflow.md`.**
     - Line 29 ("Bootstrap and index rebuild are developer-only") and "Orient and synchronize" (line 491): only bootstrap is developer-only; agents rebuild the index after a branch switch or a stale/missing report.
     - Line 464 ("A stale or missing index needs a developer rebuild"): restate as the agent's rebuild.
     - Move the `### Search index rebuild` subsection out from under `## Developer-only maintenance`, e.g. into "Orient and synchronize" or a new short section. Rewrite it with the new rule, keeping that it is the only recovery and is never automatic or exposed over MCP.
     - The phase guides keep the prohibition on agent-run bootstrap.
   - **`development-workflow.md`.** The synchronized counterparts at lines 28, 467 and 494, with identical wording for the shared statements.
   - **`branching-guide.md`.** Lines 218-222 ("route rebuilding to developer-run `cac index rebuild`, never an agent rebuild"): after switching branches, the agent runs `cac index rebuild` before relying on search; still no fabricated MCP tool, and no record mutation.
   - **`tool-reference.md`.**
     - Line 24-25: developer-only maintenance is `cac bootstrap init` alone. `cac index rebuild` is CLI-only maintenance any session may run. Neither is exposed over MCP.
     - Search-index table: the row becomes "Rebuild (CLI only)".
     - The never-built MCP result shape gains `diagnostic: {code: "missing_index", message, recovery}`. `index_status`'s missing `diagnostic` is no longer null.
     - "requires a developer rebuild" becomes "requires `cac index rebuild`".
   - **`migration-guide.md`.**
     - The sample shared-guidance block (line ~150): "Bootstrap remains developer-only; agents run `cac index rebuild` after branch switches or a stale/missing index."
     - Add a paragraph to `### Upgrading from 0.4.0 to 0.5.0`:
       - agents may now rebuild;
       - missing-index results carry a recovery diagnostic, an additive field;
       - this is a skill change, so the developer redeploys skills with `cac bootstrap init`;
       - local CLAUDE.md/AGENTS.md clauses forbidding agent rebuilds need a targeted edit.
     - The historical 0.4.0 sentence ("tell the developer, who runs `cac index rebuild`") stays, since it describes that release. Note this in the Log.
   - `workflow.md` has no index text; confirm by grep. Stay within the 40k docs cap tested in `tests/core/test_docs.py`.
4. **Repository instructions.**
   - **`CLAUDE.md`.**
     - Line 13: bootstrap and index rebuild remain the two commands never exposed over MCP. Index rebuild is no longer called "developer maintenance".
     - Line 19: the paragraph that applies the developer-only rule to `cac index rebuild` is replaced with the new rule.
     - Line 63: the parenthetical becomes "(bootstrap is developer-only; index rebuild is CLI-only)".
   - **`AGENTS.md`.** Line 31-33: never run `cac bootstrap init` (developer-only). `cac index rebuild` is CLI-only and agents run it per the new rule. Neither is exposed over MCP.
   - **`docs/CHANGELOG.md`.** Add an `[Unreleased]` `### Changed` bullet.
5. **Sourcebook context, via world-manager tools only.** The developer approves the exact text before it is applied. These are all the records that state the old rule: every enabled lore was checked (`lore_list`, then the six bodies; search was unavailable because the index is stale), along with the world body.
   - **World body.** Replace the sentence "`cac bootstrap init` and `cac index rebuild` are run by the developer only - never by the assistant." with: "`cac bootstrap init` is run by the developer only - never by the assistant. The assistant runs `cac index rebuild` (CLI only, never exposed over MCP) after switching branches or whenever the index reports stale or missing." Apply it with `world_set_body` on the full current body.
   - **`cli-mcp-parity` lore.**
     - Rewrite the `index rebuild` exception bullet: never exposed via MCP; a drop-and-reindex maintenance operation run deliberately from the CLI; agents may run it per the new rule; exposing it over MCP would be a separate deliberate decision.
     - Reword the closing "(e.g. a third `bootstrap`/`index rebuild`-like, developer-only exception)" to "(e.g. a third `bootstrap`/`index rebuild`-like, CLI-only exception)".
     - Keep "permanently CLI-only bootstrap and index rebuild" in the summary.
     - Apply with `lore_update`, and `lore_set_summary` only if needed.
   - **`workflow-doc-source-of-truth` lore.**
     - Replace "The phase guides retain prohibitions on agent-run bootstrap and index rebuild." with "The phase guides retain the prohibition on agent-run bootstrap, and state that agents run `cac index rebuild` (CLI only) after a branch switch or a stale/missing index report." The summary does not mention rebuild and stays unchanged.
     - Apply with `lore_update`.
   - Show the proposed text for all three records to the developer, and wait for approval before applying any of it.
6. Tests and ruff are clean.

## Rationale

The index is a derived, content-based artifact. A rebuild drops and reindexes it and never mutates managed records. Branch switches are the main way it goes stale; this very encounter's drafting hit a stale index that the agent was not allowed to rebuild. Under the old rule, an agent either searched stale results or was blocked until the developer stepped in. The developer reversed the rule in planning (b010, from r009). Keeping rebuild off MCP keeps it a deliberate CLI action, as the developer decided.

A missing index previously returned no hint at all over MCP. Adding the same `recovery` diagnostic as the stale case lets an agent recover from either state with one rule. It is an additive field, and `core.search`'s return contract is untouched, so existing consumers, demo-api included, are unaffected.

One encounter keeps code, docs, skills, instructions and every sourcebook record stating the rule consistent in a single change, as workflow-doc-source-of-truth requires. The first draft was rejected because it left that lore's "phase guides retain prohibitions on agent-run … index rebuild" sentence in place while removing the prohibition from the guides. This revision amends that lore together with the guides. It also amends cli-mcp-parity's closing "developer-only exception" wording.

## Plan

1. **Code and tests.**
   - Implement Requirement 1 in `core/search_index.py`, `mcp/index.py` and `cli/index.py`.
   - Run the full `uv run pytest -q` (not only `-k index`), so any doc or description test asserting the old wording surfaces now. Fix those assertions.
   - Add the new tests in `tests/core/test_search_index.py`, `tests/mcp/test_index.py` and `tests/cli/test_index.py`.
2. **Skill templates.** Edit all six `SKILL.md` templates per Requirement 2, then diff the Claude and Codex flavors to confirm equivalent wording, apart from tool-name prefixes.
3. **Packaged docs.** Edit per Requirement 3. Check that the shared sentences in planning-workflow and development-workflow are identical.
4. **Repository instructions.** Edit `CLAUDE.md`, `AGENTS.md` and `CHANGELOG.md` per Requirement 4.
5. **Mirror grep.** Search `packages/crypts-and-commits/src/cac` (including `core/docs.py` and `templates/`), `packages/demo-api/src`, `CLAUDE.md`, `AGENTS.md`, `README.md` and `docs/` for `developer-only`, `developer rebuild`, `developer-run`, `Ask the developer`, `index rebuild` and `stale`. Every remaining hit must be correct under the new rule (bootstrap-only, historical 0.4.0 text, or unrelated). Justify the ones that remain in a `record_message`.
6. **Sourcebook context.**
   - Read the full world body (`world_get`, following `next_cursor`) and the `cli-mcp-parity` and `workflow-doc-source-of-truth` lore bodies.
   - Present the exact replacement text for all three to the developer.
   - After approval, apply it with `world_set_body` and `lore_update`.
7. **Lint and test.** Run `uv run ruff format .`, `uv run ruff check .` and `uv run pytest -q`.

## Verification

- `uv run pytest -q` passes. `uv run ruff check .` and `uv run ruff format --check .` are clean. The docs stay under the 40k cap.
- `uv run cac index status`, run against this repo, shows the current state with the new recovery wording (it is stale now). The missing path is covered by tests on temporary sourcebooks.
- `world_get`, `lore_get("cli-mcp-parity")` and `lore_get("workflow-doc-source-of-truth")` show the approved text.
- The mirror-grep outcome is recorded in the Log.
- This repo's own index is rebuilt only with the developer's go-ahead, since the deployed skills and this session's instructions change only after redeploy. The agent asks before running `uv run cac index rebuild` here.
- The developer confirms completion.

## Log

### Review - 2026-12-20T01:49:45Z - John Hoff

Independent lore review PASS-WITH-NOTES against clean-tests-and-lint, cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth. The plan:
- keeps `index rebuild` CLI-only and bootstrap developer-only;
- amends cli-mcp-parity and workflow-doc-source-of-truth in the same change, with developer approval, which resolves the prior rejection;
- updates tool-reference and the synchronized planning/development mirrors, plus branching and migration guides, under the 40k cap;
- edits only the packaged skill templates, with developer redeploy;
- keeps CLI markup only on CLI-authored strings;
- gates on full pytest and ruff.

Notes:
- the MCP never-built result is assembled in `mcp/index.py`; having core return the whole shape would keep the wrapper thinner;
- the CLI short-circuits a missing index with its own message, so CLI tests should assert that wording rather than the diagnostic;
- match doc edits by text, not the cited line numbers.

Unverified and outside the cited surface:
- `core/docs.py` and `test_docs.py` wording assertions;
- demo-api's reliance on `core.search()` returning `None`;
- README/docs hits from the mirror grep, which should be fixed in this encounter, not deferred;
- whether any enabled lore outside the applicable set still states the old rule.

### Opened - 2026-12-20T01:50:12Z - John Hoff

Developer approved opening after the PASS-WITH-NOTES re-review.

### Message - 2026-12-20T01:58:01Z - John Hoff

Plan steps 1-5 and 7 done; step 6 (sourcebook text) awaits developer approval.

- **Code.**
  - `core/search_index.py` adds:
    - `INDEX_REBUILD_RECOVERY`;
    - `missing_index_diagnostic()`;
    - `missing_search_result()`, the whole never-built `index_search` shape built in core per the reviewer's thin-wrapper note.
  - `StaleIndexError` text now points at the rebuild.
  - `status()` returns the `missing_index` diagnostic.
  - `mcp/index.py` docstrings are reworded and the MCP never-built branch calls the core helper.
  - `cli/index.py` help mentions a branch switch, and the rebuild docstring says managed records are never changed. The CLI keeps its own "No index has been built yet. Run cac index rebuild" line, and its tests assert that wording (reviewer note).
- **Tests.**
  - New: the core missing-status diagnostic, the missing-search shape, and that stale error/recovery text names the rebuild, not the developer.
  - The existing `test_search_returns_none_before_any_rebuild` already covers `core.search` returning `None`.
  - MCP and CLI assertions are updated.
  - The full suite (Plan step 1) surfaced two places outside the index tests that asserted the old wording, both now updated:
    - `tests/core/test_index_snapshot.py` (`match="developer"`, six parametrized cases);
    - demo-api's `tests/test_tools.py::test_search_tool_boss_filter_and_stale_snapshot`. demo-api source is unchanged and passes the diagnostic through.
- **Skills.**
  - All six templates are edited. campaign-manager and world-planner have a reworded guardrail plus a rebuild paragraph after the branch check, and world-manager has an Orient-step sentence.
  - The Claude and Codex flavors carry identical rebuild text, apart from tool-name prefixes.
- **Docs.**
  - planning-workflow and development-workflow have identical shared sentences: intro, search-index paragraph, and Orient and synchronize.
  - In planning-workflow, `### Search index rebuild` moved from "Developer-only maintenance" to after "Orient and synchronize" and was rewritten.
  - branching-guide and tool-reference changed: the intro, the "Rebuild (CLI only)" row, the never-built shape with `diagnostic`, the `index_status` diagnostic rules, and "requires `cac index rebuild`".
  - migration-guide: the sample block and a new 0.5.0 paragraph.
  - Sizes: planning 36.0k, development 34.5k (under the 40k cap). tool-reference is 43.7k but uncapped; the cap test covers only the workflow guides.
- **Instructions.** CLAUDE.md lines 13, 19 and 63, AGENTS.md, and a CHANGELOG Changed bullet.
- **Mirror grep.** Remaining hits are correct:
  - bootstrap-related: `core/docs.py` "developer-run skill/hook redeployment", the world-manager templates' same phrase, QUICKSTART's developer-run bootstrap, and planning's "## Developer-only maintenance", now holding Bootstrap and the Codex patch guard;
  - historical: migration-guide's 0.4.0 "tell the developer, who runs `cac index rebuild`" and CHANGELOG 0.4.0;
  - unrelated "stale cursor" text.

  README has no hits. demo-api source has no rebuild wording.
- **Verification so far.** `ruff format`: 402 unchanged. `ruff check` is clean. `uv run pytest -q`: 1829 passed.

### Message - 2026-12-20T02:00:12Z - John Hoff

Plan step 6 is done. The developer approved the exact text, and it was applied as presented:
- `world_set_body`: the Guardrail sentence;
- `lore_update` on `cli-mcp-parity`: the rebuild bullet and the closing "CLI-only exception";
- `lore_update` on `workflow-doc-source-of-truth`: the phase-guide sentence.

Neither lore summary changed.

Verification:
- `uv run cac index status` reports this repo's index as stale and prints the new recovery line, "Run cac index rebuild (CLI only; not exposed over MCP)."
- `ruff format --check` reports 402 formatted, and the earlier full run had 1829 passed.

This session's running MCP server still serves the pre-change index descriptions until it restarts; the new code is verified by tests and the CLI. The repo's index has not been rebuilt by the agent and awaits the developer's go-ahead.

### Completed - 2026-12-20T02:01:11Z - John Hoff

The developer confirmed completion and authorized the agent to rebuild this repo's index. `uv run cac index rebuild` indexed 208 items, and `cac index status` now reports fresh.

All verification passed:
- tests (1829 passed) and ruff;
- the CLI shows the new recovery wording;
- the world and both lore records show the approved text;
- the mirror grep was recorded.

b010's success conditions are met. The developer redeploys the skills with `cac bootstrap init`.
