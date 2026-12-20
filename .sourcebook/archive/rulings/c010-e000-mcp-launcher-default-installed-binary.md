---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T00:00:15Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: the installed-binary fallback is implemented
    and documented in tool-reference; the world body now names the mcp_launcher setting
    (canonized via c010-e000-mcp-launcher-detect-and-persist). No further record change
    needed.'
  'on': '2026-12-20T02:36:40Z'
name: c010-e000-mcp-launcher-default-installed-binary
origin: Developer (John Hoff), c010 b013 open question, 2026-12-19
resolution: 'Planning session 2026-12-19: the installed-binary fallback is implemented
  and documented in tool-reference; the world body now names the mcp_launcher setting
  (canonized via c010-e000-mcp-launcher-detect-and-persist). No further record change
  needed.'
status: noted
summary: 'b013: when bootstrap is given no package-manager choice and none can be
  found or detected, it keeps registering the absolute installed cac-mcp binary path
  (backward compatible).'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:54Z'
---

## Decision

If `cac bootstrap init` gets no package-manager choice and none can be found or detected, it falls back to registering today's absolute installed `cac-mcp` path in `.mcp.json` and the Codex config.

## Context

This answers b013's open question about the default: keep the installed binary, or detect a `uv.lock`/`pdm.lock`. Lockfile detection was rejected as the default. A project can lock with uv or PDM without depending on cac itself, for example when cac is installed globally with `uv tool` or pipx. In that case `uv run cac-mcp` would fail.

## Consequences

- Existing pip-installed projects keep working unchanged.
- Package-manager launch happens only when it is chosen, or detected from how bootstrap itself was invoked. How that detection and persistence work is still being decided.
