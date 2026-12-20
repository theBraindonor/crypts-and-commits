---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:30:09Z'
depends_on: []
kind: scripted
name: e002-claude-worktree-spike
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T04:52:15Z'
---

## Requirements

Demonstrate the CAC worktree setup end to end in Claude Code using a new linked Git worktree on local throwaway branch `spike/c013-claude-worktree`. Verify a checkout-local uv environment, whether CAC bootstrap is required, CLI and client MCP behavior, the CAC index rebuild, unit tests, and Ruff. Independently verify repository CodeGraph setup in this worktree.

## Rationale

A fresh checkout is needed to distinguish committed configuration from machine-local state. Repeat the procedure independently in each client because project configuration, MCP startup, and trust prompts can differ. Capture the observed procedure before revising the packaged CAC guides and skills or the repository's CodeGraph instructions.

## Plan

1. Create a new linked worktree from the accepted registration commit. Record its path, branch and commit. Use committed `.python-version`, `pyproject.toml` and `uv.lock` with `uv sync --locked` from that root. Verify the Python executable resolves inside the worktree's own `.venv`.
2. Run `uv run cac world get` as a pre-bootstrap baseline and check which project configuration the client has. Coordinate a developer-run `uv run cac bootstrap init` in this throwaway worktree and record what that step provisions and whether it was needed for the CLI and for MCP. Observe the Git status before and after to distinguish generated files from tracked changes. Follow the repository's AGENTS.md and CLAUDE.md bootstrap and managed-record rules throughout.
3. Run `uv run cac index rebuild` and `uv run cac index status` from the spike root. Start a fresh Claude Code session rooted at the spike worktree. Use the worktree's project MCP configuration, follow any project trust or MCP approval prompts, and inspect the new session's CAC tool results and resolved launch context. Record Claude-specific steps and results from that session. Correlate the client tools with the spike checkout using launch context and checkout-local index evidence. An identical world summary alone gives insufficient evidence of isolation.
4. Locate and verify the installed CodeGraph launcher and supported initialization command. Run the verified `codegraph init` procedure in the throwaway worktree, and use a read-only query to verify the client uses the worktree index. Record discovery, installation or approval requirements, and the observed commands separately from CAC setup.
5. Run `uv run pytest -q`, `uv run ruff check .`, and `uv run ruff format --check .` from the worktree root. Record each outcome, including environment or access failures and any steps needed to reproduce them. Check that templates and instructions have no changes from this spike. Leave the worktree available for inspection.

## Verification

Record the worktree identity, local interpreter path, bootstrap findings and any trust or restart steps, and evidence that CLI and Claude Code MCP use that checkout. Confirm the rebuilt CAC index reports current, CodeGraph queries the spike index, and the tests, lint, and format check all pass. Record unresolved blockers if any verification fails and keep documentation changes for after both spikes verify the setup.

## Log

### Review - 2026-12-20T04:32:30Z - John Hoff

PASS-WITH-NOTES. The plan meets the applicable lore by requiring clean tests and Ruff checks, reserving bootstrap for the developer, running index rebuild through the CLI, and keeping command, skill, and workflow changes outside the spike. Proceed with the draft. If MCP is configured before bootstrap, capture a Claude Code baseline then so the record can establish whether bootstrap was needed. Keep verification open if any required check fails.

### Opened - 2026-12-20T04:43:07Z - John Hoff

Developer approved opening the Claude Code worktree spike.

### Message - 2026-12-20T04:43:38Z - John Hoff

Steps 1-2 pre-bootstrap baseline. Created linked worktree with git worktree add -b spike/c013-claude-worktree ../crypts-and-commits-c013-claude 5059cfb, giving path C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude on branch spike/c013-claude-worktree at commit 5059cfbc72e8d769e48591dc8d36028ecae45656. uv sync --locked created the worktree's own .venv and uv run python resolved to C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude\.venv\Scripts\python.exe (CPython 3.14.6). Before bootstrap, uv run cac world get succeeded against the tracked world and cac index status reported no index built. The tracked .claude/settings.json was already present, with the crypts-and-commits MCP allow entry, the Edit(.sourcebook/**) deny rule, and enabledMcpjsonServers crypts-and-commits. .mcp.json, .codex/config.toml and .claude/settings.local.json were absent, and .gitignore ignores .mcp.json and .codex/config.toml. Run from the worktree, claude mcp list showed only the user-scoped codegraph and claude.ai servers and no crypts-and-commits server. Claude Code therefore has no CAC MCP configuration in a fresh worktree before bootstrap, so no pre-bootstrap Claude MCP baseline was possible. The CLI works without bootstrap. git status was clean apart from ignored .venv and __pycache__ entries. The Claude Code harness did not prompt for access to the sibling worktree or the uv cache.

### Message - 2026-12-20T04:44:33Z - John Hoff

Bootstrap, CAC index and CodeGraph CLI setup. The developer ran uv --directory C:/Repos/Braindonor.Net/crypts-and-commits-c013-claude run cac bootstrap init. It detected the uv launcher from the worktree's .venv and used the world.md mcp_launcher uv setting. It created the ignored .mcp.json with a crypts-and-commits server of command uv and args run cac-mcp, which has no directory argument and so resolves against the client's project working directory. It found the tracked .claude/settings.json already compliant and created the ignored .codex/config.toml with the MCP server and patch guard registration. The tracked hook script and the world-manager and world-planner skills were already current. It redeployed both tracked campaign-manager SKILL.md copies, the same tracked diff Codex saw (34 insertions, 18 deletions), because the copies committed at 5059cfb lag the packaged templates. That drift is unrelated to worktrees, and the main checkout shows the same uncommitted redeploy. After bootstrap, git status showed only those two tracked skill files, plus the ignored .mcp.json and .codex/config.toml. uv run cac index rebuild indexed 219 items and uv run cac index status reported fresh (boss 19, campaign 22, encounter 115, lore 6, region 3, ruling 33, rumor 20, world 1). CodeGraph: the user-installed npm launcher C:\Users\johnh\AppData\Roaming\npm\codegraph version 1.6.7 was on PATH. The worktree contained only the tracked .codegraph/.gitignore, and codegraph status . reported not initialized. codegraph init . indexed 172 files (3,382 nodes, 11,019 edges) and codegraph status . reported project C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude. CodeGraph init made no tracked changes.

### Message - 2026-12-20T04:49:09Z - John Hoff

Claude Code MCP isolation and checks. The developer started a fresh Claude Code session rooted at C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude. In that session CAC campaign_get("c013") returned c013-git-worktree-support as draft with only b014 linked and no update since creation. encounter_list(campaign="c013") returned no encounters. index_status reported built and fresh with 219 items, the same counts as the CLI rebuild. At the same time, the source checkout's MCP server in this session reports c013 open with e001 completed and e002 open. Those records exist only in the source checkout's uncommitted working tree, so the two sessions are reading different .sourcebook directories. Launch context from Win32_Process: the spike session's server was uv run cac-mcp (PID 11068), resolving to C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude\.venv\Scripts\cac-mcp.exe and that worktree's .venv python. The source checkout's two servers run C:\Repos\Braindonor.Net\crypts-and-commits\.venv\Scripts\cac-mcp.exe. The relative uv run cac-mcp entry in .mcp.json is therefore resolved from the session's project root, and starting a new session in the worktree is enough to activate its own server. The uv on PATH was C:\Repos\Braindonor.Net\hermes-sandbox\bin\uv.exe. Checks from the worktree root: uv run pytest -q passed all 1,839 tests in 109s, uv run ruff check . reported all checks passed, and uv run ruff format --check . reported 413 files already formatted. The CodeGraph client query and the record of any trust or MCP approval prompts are still pending.

### Message - 2026-12-20T04:50:39Z - John Hoff

CodeGraph client verification and final spike state. In the fresh spike session, codegraph_explore for rebuild_index returned search_index.py:150 with its single production caller, cli/index.py:43, and 109 test call sites. The answer used repo-relative paths, so it did not identify the index by itself, unlike the absolute paths in the Codex run. Process evidence settles it. The spike session (claude.exe PID 36404) launched the user-scoped codegraph serve --mcp entry (cmd 12352, npm shim 29312, server 36684), which started a project server (PID 9904) with serve --mcp --path C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude. Its watchdog watches C:\Repos\Braindonor.Net\crypts-and-commits-c013-claude\.codegraph\codegraph.db and its WAL. The source checkout's project server runs with --path C:\Repos\Braindonor.Net\crypts-and-commits. The same user-scoped CodeGraph MCP entry therefore resolves the project from the session's root, so after codegraph init a new Claude Code session in the worktree queries that worktree's own index without any per-worktree MCP configuration. Final state: HEAD is still 5059cfb. git status shows only the two campaign-manager SKILL.md copies that bootstrap redeployed, plus ignored generated files (.mcp.json, .codex/config.toml, .venv, .codegraph index, and the CAC index). There are no changes to packaged templates, AGENTS.md or CLAUDE.md. The worktree remains available for inspection. Developer report on trust or MCP approval prompts at session start is pending.

### Message - 2026-12-20T04:51:13Z - John Hoff

Trust and approval prompts. The developer reported that the fresh Claude Code session in the spike worktree did not ask them to trust or approve the crypts-and-commits MCP server. The tracked .claude/settings.json already lists crypts-and-commits under enabledMcpjsonServers and allows mcp__crypts-and-commits, so once bootstrap writes the ignored .mcp.json the project server starts with no approval step. The user-scoped CodeGraph server needed no approval either. The only manual step in Claude Code was starting a new session rooted at the worktree.

### Completed - 2026-12-20T04:52:15Z - John Hoff

Developer confirmed completion. The Claude Code worktree spike verified the isolated uv environment and that bootstrap is needed for MCP but not the CLI. It also verified checkout-local CAC MCP launch with no approval prompt and a fresh CAC index. CodeGraph used the worktree's own index. 1,839 tests passed, and Ruff lint and format checks were clean.
