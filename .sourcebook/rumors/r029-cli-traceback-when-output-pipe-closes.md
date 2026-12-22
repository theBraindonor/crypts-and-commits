---
archived: false
boss: b027-small-maintenance-fixes
created_by: John Hoff
created_on: '2026-12-22T17:53:02Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to new boss b027, which bundles three small,
    independent fixes. The exit code and the platforms to verify are open questions
    there.'
  'on': '2026-12-22T18:42:36Z'
name: r029-cli-traceback-when-output-pipe-closes
origin: 'Assistant, seen twice on 2026-12-22: in the planning session and while running
  campaign c020'
resolution: 'Planning 2026-12-22: promoted to new boss b027, which bundles three small,
  independent fixes. The exit code and the platforms to verify are open questions
  there.'
status: promoted
summary: 'On Windows, piping `cac` output into a command that stops reading early,
  such as `head`, ends in long Python tracebacks (`OSError: [Errno 22] Invalid argument`)
  instead of exiting quietly. The error handler then fails the same way when it prints
  its message. Reads only were seen; no records were affected.'
updated_by: John Hoff
updated_on: '2026-12-22T18:42:36Z'
---

## Observation

In Git Bash on Windows, both of these printed the expected first lines and then long tracebacks:

- `uv run cac encounter get c019/e001 | head -25`
- `uv run cac index status | head -1`

Each ends in `OSError: [Errno 22] Invalid argument`, raised when rich writes to the closed pipe. In the first, `invoke` in `cli/common.py` caught the `OSError` and printed the message through a new `Console`, which wrote to the same closed pipe and raised again.

On Windows a closed pipe can surface as `OSError` with `EINVAL` rather than `BrokenPipeError`, and the traceback shows rich handling only the latter.

## Impact

Noise only, for the reads seen here. It does fill an assistant's context with tracebacks and can look like a real failure. Agents use the CLI as the fallback when the MCP server is unavailable, where piping is common.

## Things planning should consider

- Whether to treat a closed output pipe as a quiet exit for every command.
- A write command whose output pipe closes may already have saved its change. Any fix should not hide a genuine error.
- Not checked: macOS, Linux and PowerShell.
