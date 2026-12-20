---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T00:04:50Z'
encounter: e003-mcp-launcher-detection
history:
- action: canonize
  by: John Hoff
  message: 'Planning session 2026-12-19: the cli-mcp-parity lore''s bootstrap bullet
    now states the developer-only rule covers scratch and test directories; manual
    bootstrap checks are developer-run steps from exact commands the agent supplies,
    with the agent checking the resulting files. The docs-split part only governed
    c010''s encounter scoping and needs no record change.'
  'on': '2026-12-20T02:36:37Z'
name: c010-e003-docs-split-and-developer-bootstrap-checks
origin: Developer (John Hoff), c010/e003 review REJECT follow-up, 2026-12-19
resolution: 'Planning session 2026-12-19: the cli-mcp-parity lore''s bootstrap bullet
  now states the developer-only rule covers scratch and test directories; manual bootstrap
  checks are developer-run steps from exact commands the agent supplies, with the
  agent checking the resulting files. The docs-split part only governed c010''s encounter
  scoping and needs no record change.'
status: canonized
summary: 'After the e003 REJECT: e003 also updates the contract docs (tool-reference:
  bootstrap --launcher, mcp_launcher world setting, world_set keys; owning phase-guide
  world-settings text). e004 keeps migration-guide, README/QUICKSTART uv recommendation
  and the cli-mcp-parity check. The manual scratch-repo bootstrap checks become steps
  the developer runs; the agent checks the results.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:52Z'
---

## Decision

1. **Docs split.** The contract documentation moves into e003, in the same change as the code (workflow-doc-source-of-truth, cli-mcp-parity):
   - `tool-reference.md`: the `cac bootstrap init --launcher` option and its output and failure mode, the `mcp_launcher` world setting, and the `world_set` example keys;
   - the owning phase guide's world-settings text, plus any mirror that lists world settings.

   e004 keeps:
   - the migration-guide upgrade steps for already-bootstrapped projects;
   - README/QUICKSTART recommending uv;
   - the `cli-mcp-parity` lore check.
2. **Manual bootstrap checks.** The scratch-repo `cac bootstrap init` checks are developer steps, because bootstrap is developer-only with no scratch-directory exception. The agent supplies the exact commands and checks the resulting files afterwards. CliRunner and unit tests cover the same logic automatically.

## Context

The independent reviewer rejected e003. Its Plan deferred all documentation to e004, and its Verification had the agent run `cac bootstrap init` in a scratch repo. The developer chose to revise rather than override.
