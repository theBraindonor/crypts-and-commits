---
archived: true
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:22:38Z'
encounter: e001-quiet-exit-on-closed-pipe
history:
- action: note
  by: John Hoff
  message: No world update needed. This narrowed one success condition of b027, which
    is finished. The lasting behavior is documented in the tool reference under "Closed
    output pipes".
  'on': '2026-12-22T20:35:44Z'
name: c021-e001-powershell-check-is-no-traceback
origin: Developer (John Hoff), approving the c021/e001 draft before its independent
  review, 2026-12-22
resolution: No world update needed. This narrowed one success condition of b027, which
  is finished. The lasting behavior is documented in the tool reference under "Closed
  output pipes".
status: noted
summary: For the closed-pipe fix, the PowerShell check is only that no `cac` traceback
  appears. Exit code 1 is required in Git Bash and in the automated tests, not in
  PowerShell, where no exit code could be observed after a pipe closed early. This
  narrows b027's third success condition.
updated_by: John Hoff
updated_on: '2026-12-22T20:35:59Z'
---

## Decision

The PowerShell check for the closed-pipe fix is that no traceback from `cac` appears. Exit code 1 is required in Git Bash and in the automated process tests.

## Context

b027's third success condition asks for exit 1 with no traceback in both Git Bash and PowerShell. A probe with PowerShell 7.6.11 on 2026-12-22 found `$LASTEXITCODE` empty after an early-closed pipe, with both `Select-Object -First 1` and a native reader. The unmodified code printed no traceback there either. PowerShell appears to relay the output itself, so `cac` does not see the closed pipe.

## Consequences

b027's design is frozen, so its wording stays as it is and this ruling records the narrower check. The PowerShell check cannot show that the fix works, because the unmodified code passes it too. The evidence for the fix comes from Git Bash and the automated tests.
