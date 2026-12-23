---
created_by: John Hoff
created_on: '2026-12-22T06:38:36Z'
enabled: true
memory: 'Covered so far: rumor, referrers, recovery, campaign_bosses (2026-12-23,
  19 mutants, q030-q032).

  Next small uncovered modules: git_utils, paths, skills (32-44 lines, little logic),
  then frontmatter_utils, docs, index_snapshot. frontmatter_utils and index_snapshot
  look richest.

  Tips: focused checks can be sent as separate parallel commands, 3-6 at a time (16-21
  s each). Run full checks one at a time: each already runs 8 parallel parts (45-121
  s).

  Fruitful: guards with several conditions, sort keys, and tests whose bad input is
  refused by a different check than the intended one.

  Dead ends: when mutating a guard or sort, keep null and wrong-type inputs failing
  as before, or an existing null case kills the mutant for the wrong reason. campaign_bosses.store
  re-validates lists already validated, so mutating it shows nothing.'
name: mutation-testing
regions:
- crypts-and-commits
summary: Mutation-testing wanderer for cac.core modules in the crypts-and-commits
  region. Tries at most 20 small agent-written mutations per run through mutant_check.py,
  which changes only a disposable copy, and confirms meaningful survivors with the
  full suite. Offers one quest per distinct test gap. Only the travel, any quests
  and its memory persist.
updated_by: John Hoff
updated_on: '2026-12-23T04:08:42Z'
---

## Purpose

Find behavior in `cac.core` that the `crypts-and-commits` tests do not protect. Report each gap with evidence, so a test can be added later.

## Process

- Work on one module per run: the one the developer names in the run request. A module is eligible when it is in `packages/crypts-and-commits/src/cac/core/` and has a matching `tests/core/test_<module>.py`.
- If no module is named, look at this wanderer's earlier travels. If there are none, stop before starting a travel and ask the developer to name one. Otherwise choose an eligible module that no earlier travel covered, preferring small ones; once all are covered, choose the one covered longest ago. A travel covers a module only if it tried mutants on it, so a run that stopped earlier does not count.
- Start the travel and log the module and why it was chosen.
- Run each baseline, check and full check as its own command. Never combine several in one command, loop or wrapper function. Write travel entries between checks, not while one is running.
- Run `baseline MODULE`, then `baseline MODULE --full`. Both must report `survived`. Otherwise log the result, try no mutants and finish the run.
- Read the module and its tests, then choose mutations that would break behavior a user or a record would notice: a guard, a status change, a boundary, an error path or data written to a record. Skip message wording, comments and changes with no observable effect.
- Try each with `check MODULE --old=TEXT --new=TEXT`, changing one behavior at a time. Stop at 20 mutants, or earlier when no worthwhile candidate is left. A refused replacement does not count toward the 20, and neither does repeating a survivor with `--full`.
- For each survivor, decide whether it breaks noticeable behavior. If so, repeat it with `--full`, one full check at a time. It is a finding only if that also reports `survived`.
- `broken` and `timeout` results are not test gaps. Log them.
- Log every mutant on the travel: function, change, result, and for a survivor why it was or was not a finding. Entries may group several mutants.
- If the script exits with an error other than a refused replacement, is cut off before it reports, or reports a `cleanup_error`, log it, try no more mutants and finish the run. Never delete a leftover temporary directory.

## Changes Allowed

Only the run's travel, any quests and this wanderer's memory persist, managed through CAC tools. Never edit source, tests, documentation, settings or wanderer definitions, not even temporarily: every mutation goes through the script. A mutation is a small logic change. It never adds file, network, process or environment operations, or anything that could act outside the test run.

## Tools and Techniques Allowed

Read-only file inspection; CAC read and search tools; and `uv run python packages/crypts-and-commits/tools/mutant_check.py`, run from the worktree root. In Claude Code, run it through the Bash tool in the foreground with a 600000 ms timeout. In any client, use a command limit of at least ten minutes and wait for each check to report before continuing, so the script's own time limits apply first. Use the script's default time limits; do not pass `--timeout`. In Claude Code, also run `uv run cac index` commands through the Bash tool, because the project's permission covers only that tool. Follow the Wanderer Guide for travel logging, the wanderer's memory, archive-inclusive duplicate checks, quest capture, cleanup and publication. No other test runner, script or mutation tool.

## Outcome

Offer one quest per distinct test gap, grouping mutants that expose the same missing check. Each quest gives the module and function, the exact original and replacement text, both survival results, the behavior that would break unnoticed, and the check a new test should make. Finding no gap is a valid outcome: the final travel entry records the module covered, the mutants tried and the count of each result.
