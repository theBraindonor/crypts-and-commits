---
archived: false
bosses:
- b010-agents-rebuild-index
- b012-migrate-workspace-to-uv
- b013-mcp-launch-via-package-manager
created_by: John Hoff
created_on: '2026-12-19T22:41:57Z'
name: c010-worktree-readiness
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T02:03:14Z'
---

# c010 Worktree Readiness

## Objective

Clear every prerequisite of b014 (git worktree support) in one campaign, so the next planning pass can make b014 available and open the path to the wanderer work (b015 -> b016 -> b017):

- **b012** - migrate this repository's own workspace tooling from PDM to uv.
- **b013** - let `cac bootstrap init` register the MCP server as a package-manager run command (uv, pdm, or the installed-binary fallback) that resolves the environment of the checkout it runs in.
- **b010** - let agents run `cac index rebuild` (CLI-only), and have them rebuild after a branch switch or a stale/missing `index_status` report.

## Tactical approach

1. **b012 first.** It changes every documented `pdm ...` command (CLAUDE.md, AGENTS.md, README/QUICKSTART, packaged docs that mention this repo's dev wrinkle, `noxfile.py`, any CI), so later encounters are written and verified against `uv` commands. Settle the boss's open questions early: an outright switch versus a PDM compatibility path, and whether `uv build` wheel contents match (packaged templates/docs via `importlib.resources`). Keep this repo's `.mcp.json` / Codex config launching correctly throughout.
2. **b013 second.** Builds on the uv decisions: package-manager choice in bootstrap, correct merge into existing `.mcp.json` / Codex config with "changed" reporting, Windows and POSIX, installed-binary fallback kept. Settle where the choice persists (generated config only vs a world setting) and the default when none is given. Docs (`tool-reference`, `migration-guide`, README/QUICKSTART) recommend uv; check `cli-mcp-parity` lore.
3. **b010 last (or in parallel once commands are stable).** Mostly skill templates (Claude and Codex flavors of all three skills), packaged docs (`branching-guide`, phase guides, `tool-reference`, `migration-guide`), `StaleIndexError`/recovery text in `core/search_index.py`, `index_status` descriptions, CLAUDE.md, the world summary and `cli-mcp-parity` lore. Index rebuild stays off MCP; bootstrap stays developer-only. Lore/world text changes need developer approval of the wording. Deployed skill copies are never edited; the developer redeploys after the campaign.

Expect roughly 2-3 encounters for b012, 2-3 for b013, 1-2 for b010, scoped during execution. Encounters assign the `crypts-and-commits` region (and any other regions they touch, e.g. `demo-api` for the uv install check).

## Success conditions

- Every success condition in b010, b012 and b013 is met.
- `uv run pytest -q` passes and ruff is clean (`clean-tests-and-lint`) at campaign completion.
- Packaged skills and docs agree with each other per `workflow-doc-source-of-truth`, and with the new uv commands.

## Out of scope

- b014 itself (worktree procedure and skill guidance) - planned after this campaign completes.
- Exposing `index rebuild` over MCP, or making `bootstrap` agent-runnable.

## Log

### Completed - 2026-12-20T02:03:14Z - John Hoff

**c010 Worktree Readiness — postmortem**

**Outcome.** All three selected goals were met in five encounters. c010 was scoped at 5–8, so it came in at the low end. b014 (git worktree support) now has no unmet prerequisites from this campaign.
- **b012, PDM to uv.**
  - e001 moved the workspace to a uv workspace with the `uv_build` backend.
  - e002 replaced every PDM reference in docs, instructions and tooling.
  - Decisions:
    - an outright switch with no PDM compatibility path;
    - the `uv_build` backend, with the wheel contents diffed against the PDM build;
    - uv's dependency upgrades accepted;
    - Python 3.14 as the dev interpreter;
    - the console-lore example rewritten.
- **b013, MCP launcher.**
  - e003 made `cac bootstrap init` register the MCP server through a detected launcher (`uv`, `pdm` or `binary`). The order is `--launcher`, then the stored `mcp_launcher`, then detection, then the installed binary, and the result is stored in `world.md`.
  - e004 documented the 0.5.0 upgrade path and made uv the recommended install in QUICKSTART and README.
  - The next release is numbered 0.5.0.
- **b010, agents rebuild the index.**
  - e005 lets agents run `cac index rebuild` after a branch switch or a stale or missing index report. It stays CLI-only, and bootstrap stays developer-only.
  - Stale-index recovery text now points at the rebuild, and a missing index now carries a `missing_index` recovery diagnostic.
  - Skills, packaged docs, CLAUDE.md, AGENTS.md, the world summary, and the `cli-mcp-parity` and `workflow-doc-source-of-truth` lore were updated together. The developer redeployed the skills (`27c5de8`).

**What went well.**
- The order of the goals held up: uv first, then the launcher, then the index rebuild. Later encounters could be written and checked against final commands.
- The independent review caught real inconsistencies before execution. e004 was rejected for an unconditional "switch to uv run" that contradicted the launcher order. e005 was rejected for leaving a lore sentence that still prohibited agent rebuilds.

**What to improve.**
- Running the full suite, not only targeted tests, surfaced old-wording assertions outside the obvious modules (`test_index_snapshot.py`, demo-api). Keep it as a Plan step for any wording change.
- Drafting e005 hit a stale index that the old rule forbade the agent to fix. This is the friction b010 removes.

**Carry-forward.**
- Rumors r018, r019 and r020 (the migration-guide release framing, including the stale Quickstart schema line) are open for planning triage.
- 13 recorded rulings (c010-e000 through c010-e005) await triage on the planning branch.

**Verification at completion.** `uv run pytest -q` passed with 1829 tests, ruff check and format are clean, and the index is fresh.
