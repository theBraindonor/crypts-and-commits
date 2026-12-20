---
archived: false
bosses:
- b014-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:26:07Z'
name: c013-git-worktree-support
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T05:38:18Z'
---

# Git worktree support

## Goal

Verify CAC worktree setup end to end in Codex and Claude Code, then document the steps that worked.

## Tactics

1. Run one spike in Codex and one in Claude Code. Give each client a real worktree on its own throwaway branch. Record the commands, prerequisites, and any manual steps needed to make each worktree usable.
2. In each worktree, create its own Python environment with uv and verify that CAC's CLI and the client's CAC MCP server operate against that checkout. If provisioning requires `cac bootstrap init`, the developer runs it in that worktree under the current repository instructions. Rebuild the CAC index and verify its status. Verify that `uv run pytest -q` and `uv run ruff check .` pass from that worktree.
3. In each spike, verify the repository's separate CodeGraph initialization and how the client finds the worktree's index. Keep CodeGraph guidance in this repository's AGENTS.md and CLAUDE.md.
4. After both spikes verify the procedure, update the packaged CAC guides and skill templates with the verified worktree steps, including client setup, when bootstrap is needed, one open campaign per checkout, and how worktrees fit the branch workflow. Discuss any change to bootstrap permissions with the developer based on the results.

## Completion evidence

Capture both worktree runs, including checkout identity, environment paths, CAC MCP and CLI checks, index status, and test and lint results. Verify the documentation and skill changes against those runs.

## Log

### Completed - 2026-12-20T05:38:18Z - John Hoff

Completed b014 by verifying Git worktree setup end to end in Codex and Claude Code and documenting the verified procedure in the packaged Branching Guide and skills. The two throwaway checkouts each had a uv-managed local environment, a working CAC CLI, a fresh 219-record CAC index, and a checkout-local CAC MCP server in a fresh client session. Both spikes confirmed CodeGraph used the worktree's own index and passed 1,839 tests and Ruff checks. Both spike worktrees and local throwaway branches were removed after verification.

A fresh checkout could read the committed world through the CLI before bootstrap. In this repository, bootstrap provisioned the ignored client configuration and refreshed deployed skills. The developer ran bootstrap during the spikes under the rules then in force. The new guidance records the approved exception for fresh linked worktrees created by the assistant in the current session at the developer's request after environment setup. Primary-checkout bootstrap, sourcebook repair, and deliberate redeployment into an existing checkout remain developer-run. The Codex spike verified connection and checkout isolation, and the guidance describes first-run hook trust conditionally because that prompt was not exercised.

The shared guides and paired client templates document the setup and one-open-campaign-per-checkout behavior. Repository CodeGraph instructions live in AGENTS.md and CLAUDE.md. The developer redeployed the skills and their copies matched the templates. Final verification passed 1,846 tests, Ruff lint and formatting, and git diff --check. The recorded bootstrap rulings and related lore reconciliation remain for planning triage after integration. Long-running worktree behavior remains with the wanderer goals.
