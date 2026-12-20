---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:30:06Z'
depends_on: []
kind: scripted
name: e001-codex-worktree-spike
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T04:41:26Z'
---

## Requirements

Demonstrate the CAC worktree setup end to end in Codex using a new linked Git worktree on local throwaway branch `spike/c013-codex-worktree`. Verify a checkout-local uv environment, whether CAC bootstrap is required, CLI and client MCP behavior, the CAC index rebuild, unit tests, and Ruff. Independently verify repository CodeGraph setup in this worktree.

## Rationale

A fresh checkout is needed to distinguish committed configuration from machine-local state. Repeat the procedure independently in each client because project configuration, MCP startup, and trust prompts can differ. Capture the observed procedure before revising the packaged CAC guides and skills or the repository's CodeGraph instructions.

## Plan

1. Create a new linked worktree from the accepted registration commit. Record its path, branch and commit. Use committed `.python-version`, `pyproject.toml` and `uv.lock` with `uv sync --locked` from that root. Verify the Python executable resolves inside the worktree's own `.venv`.
2. Run `uv run cac world get` as a pre-bootstrap baseline and check which project configuration the client has. Coordinate a developer-run `uv run cac bootstrap init` in this throwaway worktree and record what that step provisions and whether it was needed for the CLI and for MCP. Observe the Git status before and after to distinguish generated files from tracked changes. Follow the repository's AGENTS.md and CLAUDE.md bootstrap and managed-record rules throughout.
3. Run `uv run cac index rebuild` and `uv run cac index status` from the spike root. Start a fresh Codex session rooted at the spike worktree. Use the worktree's local Codex MCP configuration, follow any project trust or hook prompts, and inspect the new session's CAC tool results and resolved launch context. Correlate the client tools with the spike checkout using launch context and checkout-local index evidence. An identical world summary alone gives insufficient evidence of isolation.
4. Locate and verify the installed CodeGraph launcher and supported initialization command. Run the verified `codegraph init` procedure in the throwaway worktree, and use a read-only query to verify the client uses the worktree index. Record discovery, installation or approval requirements, and the observed commands separately from CAC setup.
5. Run `uv run pytest -q`, `uv run ruff check .`, and `uv run ruff format --check .` from the worktree root. Record each outcome, including environment or access failures and any steps needed to reproduce them. Check that templates and instructions have no changes from this spike. Leave the worktree available for inspection.

## Verification

Record the worktree identity, local interpreter path, bootstrap findings and any trust or restart steps, and evidence that CLI and Codex MCP use that checkout. Confirm the rebuilt CAC index reports current, CodeGraph queries the spike index, and the tests, lint, and format check all pass. Record unresolved blockers if any verification fails and keep documentation changes for after both spikes verify the setup.

## Log

### Review - 2026-12-20T04:32:12Z - John Hoff

PASS-WITH-NOTES. The Codex worktree spike honors the applicable lore by requiring passing workspace checks, reserving bootstrap for the developer, rebuilding the CAC index through the CLI, and deferring skill and guide changes. The CLI console rule requires no change for this scope. Proceed with the draft and capture the resolved MCP working directory and CodeGraph index identity as checkout-specific evidence. Keep verification incomplete if a required check fails.

### Message - 2026-12-20T04:40:45Z - John Hoff

Codex spike verified on Windows in C:\Repos\Braindonor.Net\crypts-and-commits-c013-codex, branch spike/c013-codex-worktree, commit 5059cfb. Created the linked checkout with git worktree add -b, then uv sync --locked created its .venv with CPython 3.14.6 and uv run python resolved to that .venv\Scripts\python.exe. Before bootstrap, uv run cac world get succeeded against the tracked world, the CAC index was missing, and the ignored .mcp.json and .codex/config.toml were absent. The developer ran uv --directory '<spike worktree>' run cac bootstrap init. It registered the missing MCP configuration and Codex hook registration and redeployed both already-tracked campaign-manager skill copies from the installed templates. These were the only tracked changes in the spike. uv run cac index rebuild followed by uv run cac index status reported 219 records and fresh. The existing Windows npm CodeGraph 1.6.7 launcher was available in the user environment. codegraph init followed by codegraph status reported the spike project path and indexed 172 files. A fresh Codex CLI session launched from the spike root successfully called CAC campaign_get and index_status and CodeGraph codegraph_explore for rebuild_index. CAC returned c013 as draft in the spike while the source checkout's MCP returned open. CodeGraph returned absolute paths under the spike root. The restricted shell required a worktree-specific git -c safe.directory override for Git identity checks and elevated access for the sibling worktree, Windows uv cache and installed user launchers. uv run pytest -q passed all 1,839 tests, uv run ruff check . passed, and uv run ruff format --check . confirmed all 413 files were formatted. The throwaway worktree remains available for inspection. No skill templates or repository instructions were edited.

### Completed - 2026-12-20T04:41:26Z - John Hoff

Developer confirmed completion after the Codex worktree spike verified the isolated uv environment, CAC CLI and MCP, CAC and CodeGraph indexes, 1,839 passing tests, and clean Ruff lint and format checks.
