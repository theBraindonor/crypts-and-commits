---
archived: true
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:44:16Z'
encounter: e003-define-unit-test-smell-wanderer
history:
- action: note
  by: John Hoff
  message: 'No world update needed. The enabled unit-test-smells wanderer definition
    already contains the one-module scope and the rules for logging partial overlap
    and gaps that other tests catch. The integration decision was carried out in PR
    #56.'
  'on': '2026-12-22T20:35:45Z'
name: c021-e003-one-core-module-and-strict-findings
origin: Developer (John Hoff), approving the revised c021/e003 draft before its independent
  review, 2026-12-22
resolution: 'No world update needed. The enabled unit-test-smells wanderer definition
  already contains the one-module scope and the rules for logging partial overlap
  and gaps that other tests catch. The integration decision was carried out in PR
  #56.'
status: noted
summary: Each unit test smell run covers one `cac.core` module and its matching test
  file, chosen as the mutation-testing wanderer chooses. Partly overlapping tests,
  and mocking gaps that another test already catches, are logged but not offered as
  quests. The finished b027 fixes are integrated into `main` in the same pull request
  as the wanderer definition.
updated_by: John Hoff
updated_on: '2026-12-22T20:36:00Z'
---

## Decision

- **Scope:** each run covers one `cac.core` module and its matching `tests/core/test_<module>.py`, chosen the way the `mutation-testing` wanderer chooses. `demo-api` and `demo-ui` are out of scope.
- **Overcoverage:** a quest needs a test that adds nothing. Partial overlap is only logged.
- **Mocking:** a gap that another test clearly catches is only logged.
- **Integration:** the b027 fixes (c021/e001 and c021/e002) go into `main` in the same pull request as the wanderer definition.

## Context

The developer doubted that one pass can find everything in a repository and asked for a focus on one module, like the mutation wanderer. b026 already limited a run to one test module; this narrows which modules are eligible. Offering quests for heavy but partial overlap was considered and would find more, but more subjectively.

## Consequences

Tests under `tests/cli/`, `tests/mcp/` and `tests/tools/`, and core tests with no matching module, are never the subject of a run. The criteria can be loosened if the first run's log shows useful cases being held back. The b027 fixes can ship in 0.5.0 without waiting for the wanderer's run, at the cost of a pull request that covers two unrelated things.
