---
archived: false
bosses:
- b010-agents-rebuild-index
- b012-migrate-workspace-to-uv
- b013-mcp-launch-via-package-manager
created_by: John Hoff
created_on: '2026-12-19T22:41:57Z'
name: c010-worktree-readiness
status: draft
updated_by: John Hoff
updated_on: '2026-12-19T22:41:57Z'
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
