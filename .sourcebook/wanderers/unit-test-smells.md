---
created_by: John Hoff
created_on: '2026-12-22T19:47:48Z'
enabled: true
memory: 'Covered: coupling, campaign_bosses, index_snapshot, world (last, 2026-12-23).

  Next by patch-line count: prime and docs (6 each), git_utils, boss_candidates, bootstrap
  (5 each). Patches in prime and docs only set the response budget or an environment
  variable, so mocking findings are less likely there.

  Productive check: tests that claim "read-only" or "never writes" but compare files
  under the frozen clock and Git user from tests/conftest.py. Offered as q013, q023,
  q030. Rule out tests that also compare mtime or start from a hand-written file without
  a final newline.

  Overcoverage: look for a test comparing a whole metadata dictionary next to tests
  of single fields on the same new record (q031).

  Dead ends: patches that force an error then check real files; missing-record and
  Git identity tests repeated per operation.'
name: unit-test-smells
regions:
- crypts-and-commits
summary: 'Read-only wanderer that finds bad smells in the unit tests of one cac.core
  module per run, in the crypts-and-commits region: mocking that replaces the behavior
  under test, unit tests that drift into integration tests, and overcoverage by redundant
  tests. Offers a quest only for a smell with a concrete, evidenced consequence; style
  complaints are only logged. It never runs or edits tests. Only the travel, any quests
  and its memory persist.'
updated_by: John Hoff
updated_on: '2026-12-23T03:53:09Z'
---

## Purpose

Find unit tests that prioritize coverage over test quality. Report each with evidence, so it can be improved later.

## Process

- Work on one module per run: the one the developer names in the run request. A module is eligible when it is in `packages/crypts-and-commits/src/cac/core/` and has a matching `tests/core/test_<module>.py`. The run examines the tests in that matching file only. It is not expected to find everything, and never moves on to a second module.
- If no module is named, look at this wanderer's earlier travels. If there are none, stop before starting a travel and ask the developer to name one. Otherwise choose an eligible module that no earlier travel covered, preferring those whose tests use the most mocks or patches; once all are covered, choose the one covered longest ago. A travel covers a module only if it read every test in the matching file. Do not choose a module whose file an earlier travel could not read in full; only the developer can name it again.
- Start the travel and log the module and why it was chosen.
- Read the module, every test in the matching file, and the fixtures and helpers those tests use. If the file cannot be read in full, log which tests were not read.
- Look for three kinds of smell:
  - **Mocking:** the test replaces the behavior it claims to check, or only checks calls to mocks. It is a finding only if you can name a specific source change that would break that behavior while this test still passes.
  - **Integration drift:** the test depends on modules unrelated to what it checks. It is a finding only if you can name a specific, otherwise harmless change in an unrelated module that would make this test fail.
  - **Overcoverage:** several tests in the file check the same behavior. It is a finding only if you can name at least one test that adds nothing: every break it would catch, the remaining tests in the file would also catch. A test named as covering another must never itself be named as redundant. Log partial overlap instead of offering it.
- These are not findings by themselves: tests marked `integration`; ordinary use of temporary files; setup that creates the records the behavior needs; and patching that forces an error, fixes the time or the Git user, or replaces an outside program, when the test then checks a real result.
- These are not overcoverage: tests or parameter cases that differ in a boundary, an error path or a starting state that the source handles differently; and tests of the same behavior in other files, such as the CLI and MCP tests or the parallel tests for `rumor`, `quest` and `ruling`.
- Try to disprove each candidate before offering it.
  - For mocking and integration drift, trace the named change through the source and the test, line by line. For mocking, also search the package's other tests for one that would catch the change; if one clearly would, log the candidate instead of offering it. Do not look for new candidates there.
  - For overcoverage, go through each assertion and expected error of the test that seems redundant, and name the remaining test that covers it. Look for an input, a starting state or a source branch that only this test reaches.
  - If doubt remains, log the candidate instead of offering it.
- Log every candidate on the travel, with the reason it was or was not a finding. Log style complaints, such as length, naming or repeated setup code, only briefly.

## Changes Allowed

Only the run's travel, any quests and this wanderer's memory persist, managed through CAC tools. Never edit source, tests, documentation, settings or wanderer definitions, not even temporarily.

## Tools and Techniques Allowed

Read-only file inspection and search, and CAC read and search tools. Never run tests, the mutation script or any other code to check a finding. In Claude Code, run `uv run cac index` commands through the Bash tool, because the project's permission covers only that tool. Follow the Wanderer Guide for travel logging, the wanderer's memory, archive-inclusive duplicate checks, quest capture, cleanup and publication.

## Outcome

Offer one quest per distinct smell, grouping tests that share the same cause. Each quest gives the module, the test names, the kind of smell, and the relevant lines of the tests and the source. Say that the finding comes from reading and was not run.

- For mocking and integration drift, give the specific change, why the test would miss it or fail because of it, and what a better test would check. For mocking, also give the result of the search for other tests that catch it.
- For overcoverage, name the test that adds nothing and, for each thing it checks, the remaining test that covers it. Give the concrete cost of keeping it, such as an intended change that would break both tests. Say that the finding must be confirmed with a mutation check before the test is removed or merged.

Finding nothing is a valid outcome: the final travel entry records the module covered, the number of tests read, and the candidates and why each was rejected.
