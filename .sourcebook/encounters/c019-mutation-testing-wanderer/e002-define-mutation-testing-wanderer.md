---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T06:16:09Z'
depends_on:
- e001-mutant-check-script
kind: scripted
name: e002-define-mutation-testing-wanderer
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T06:43:59Z'
---

## Requirements

Create and enable a `mutation-testing` wanderer in the `crypts-and-commits` region, allow the commands it needs in the project's shared Claude Code settings, and integrate both into `main` together with the e001 script. All of it must be in `main` before the wanderer's worktree is set up, because the worktree is cut from there.

- The definition follows b017 and the c019 rulings: mutations only through the script's disposable copy, at most 20 mutants per run, a passing baseline first, full-suite confirmation of meaningful survivors, and only the travel and quests persist.
- The settings allow only the commands named in the Plan.
- The definition PR carries no campaign, encounter, boss or ruling records.

## Rationale

e001 built the script but nothing uses it yet. The wanderer's definition is what bounds an unattended run: what it may mutate, how many times, what counts as a finding and when to stop.

Two commands need project permissions. The wanderer skill deliberately does not pre-approve a workload's own tools, so the mutation script must be allowed by the project. The skill does pre-approve `cac index *`, but in this repository `cac` is only available as `uv run cac`, which that pattern does not cover; without a project entry, the index rebuild at the start of every run would stop for approval.

Allowing the script has a cost to accept knowingly. It runs whatever replacement text it is given as Python, with the developer's own access. The disposable copy protects the checkout from mutated source; it is not a sandbox. The definition therefore limits mutations to small logic changes and forbids adding file, network, process or environment operations. That is a rule the agent follows, not a technical barrier.

The permission is also wider than the wanderer. `.claude/settings.json` applies to every Claude Code session in this project, and sessions other than a wanderer run are not bound by the definition's rules. The developer accepted this: the worktree receives the shared settings from `main`, while a local settings file limited to the worktree would need manual setup and would not be tracked in Git.

The time limits need care too. Claude Code's Bash tool stops a command after 120 seconds by default, but the script allows 120 seconds for a module check and 300 seconds for each part of a full one, plus copying and cleanup. A hanging mutant could otherwise be cut off before the script reports `timeout`, losing the result and possibly leaving test processes and a temporary directory behind.

## Plan

1. **Create the wanderer** through world-manager with `wanderer_create`, using the developer-approved summary below, then enable it with `wanderer_enable`. Name: `mutation-testing`. Region: `crypts-and-commits` only.

   **Summary:** "Mutation-testing wanderer for cac.core modules in the crypts-and-commits region. Tries at most 20 small agent-written mutations per run through mutant_check.py, which changes only a disposable copy, and confirms meaningful survivors with the full suite. Offers one quest per distinct test gap. Only the travel and any quests persist."

   **Purpose:** Find behavior in `cac.core` that the `crypts-and-commits` tests do not protect. Report each gap with evidence, so a test can be added later.

   **Process:**
   - Work on one module per run: the one the developer names in the run request. A module is eligible when it is in `packages/crypts-and-commits/src/cac/core/` and has a matching `tests/core/test_<module>.py`.
   - If no module is named, look at this wanderer's earlier travels. If there are none, stop before starting a travel and ask the developer to name one. Otherwise choose an eligible module that no earlier travel covered, preferring small ones; once all are covered, choose the one covered longest ago. A travel covers a module only if it tried mutants on it, so a run that stopped earlier does not count.
   - Start the travel and log the module and why it was chosen.
   - Run `baseline MODULE`, then `baseline MODULE --full`. Both must report `survived`. Otherwise log the result, try no mutants and finish the run.
   - Read the module and its tests, then choose mutations that would break behavior a user or a record would notice: a guard, a status change, a boundary, an error path or data written to a record. Skip message wording, comments and changes with no observable effect.
   - Try each with `check MODULE --old=TEXT --new=TEXT`, changing one behavior at a time. Stop at 20 mutants, or earlier when no worthwhile candidate is left. A refused replacement does not count toward the 20, and neither does repeating a survivor with `--full`.
   - For each survivor, decide whether it breaks noticeable behavior. If so, repeat it with `--full`, one full check at a time. It is a finding only if that also reports `survived`.
   - `broken` and `timeout` results are not test gaps. Log them.
   - Log every mutant on the travel: function, change, result, and for a survivor why it was or was not a finding. Entries may group several mutants.
   - If the script exits with an error other than a refused replacement, is cut off before it reports, or reports a `cleanup_error`, log it, try no more mutants and finish the run. Never delete a leftover temporary directory.

   **Changes Allowed:** Only the run's travel and any quests persist, managed through CAC tools. Never edit source, tests, documentation, settings or wanderer definitions, not even temporarily: every mutation goes through the script. A mutation is a small logic change. It never adds file, network, process or environment operations, or anything that could act outside the test run.

   **Tools and Techniques Allowed:** Read-only file inspection; CAC read and search tools; and `uv run python packages/crypts-and-commits/tools/mutant_check.py`, run from the worktree root. In Claude Code, run it through the Bash tool in the foreground with a 600000 ms timeout. In any client, use a command limit of at least ten minutes and wait for each check to report before continuing, so the script's own time limits apply first. Follow the Wanderer Guide for travel logging, archive-inclusive duplicate checks, quest capture, cleanup and publication. No other test runner, script or mutation tool.

   **Outcome:** Offer one quest per distinct test gap, grouping mutants that expose the same missing check. Each quest gives the module and function, the exact original and replacement text, both survival results, the behavior that would break unnoticed, and the check a new test should make. Finding no gap is a valid outcome: the final travel entry records the module covered, the mutants tried and the count of each result.

2. **Allow the commands** in the shared `.claude/settings.json`, adding exactly two entries to `permissions.allow` and changing nothing else:
   - `Bash(uv run python packages/crypts-and-commits/tools/mutant_check.py *)`
   - `Bash(uv run cac index *)`

   `cac bootstrap init` in the new worktree merges into this file and only appends missing entries, so these are kept. Codex has no matching setting here, so a Codex run may still prompt.

3. **Integrate the definition.** Commit the wanderer record by itself on the execution branch. After separate developer authorization to publish, cut `c019-mutation-testing-definition` from a freshly fetched `main` and bring over only: the wanderer record (by cherry-picking its commit), `packages/crypts-and-commits/tools/mutant_check.py`, `packages/crypts-and-commits/tests/tools/test_mutant_check.py`, `CLAUDE.md` and `.claude/settings.json`. Push it and open a PR into `main` for the developer to merge. Afterwards, merge `main` into the execution branch and repeat the collision check.

   Run `uv run cac index rebuild` after every branch switch and after merging `main`. The definition branch does not contain c019's open campaign state or encounters, so record encounter messages only from the execution branch.

No skill template, packaged guide or `tool-reference.md` changes: the Wanderer Guide already says a workload's own tools come from the project's permission settings and that definitions change in a campaign encounter. No `cac` or MCP command changes.

## Verification

- `wanderer_get("mutation-testing")` shows it enabled, bounded to `crypts-and-commits` only, with the approved summary and all five sections as written above.
- `.claude/settings.json` is valid JSON and its diff is exactly the two added entries.
- From the repository root, the script runs in the form the definition gives, and `baseline travel` reports `survived`. Every module the definition calls eligible has a matching test file; `boss_provenance` does not and is therefore out of reach.
- Every test passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean, both on the execution branch and on the integration branch before its PR.
- The PR changes exactly the five paths listed in Plan step 3. After it merges, `origin/main` contains the enabled definition, the script and the settings.
- The search index reports fresh on the execution branch at the end.

Limits: whether the two permission entries let a run finish without prompts, including for multi-line replacement text, can only be shown by the live run. Setting up the worktree and running the wanderer are separate developer requests after this encounter, and the run is checked in the next one.

## Log

### Review - 2026-12-22T06:28:34Z - John Hoff

Independent review: PASS-WITH-NOTES. The Plan is consistent with all five applicable lore items: tests and ruff are gated on both branches, no CLI/MCP command, console output, skill template or packaged guide changes, and the reason for no doc updates is supported by the Wanderer Guide. The definition matches b017 and the c019 rulings, and its claims about mutant_check.py match the script; `baseline travel` reported `survived`. Non-blocking notes: (1) the `uv run cac index` permission is Bash-only, so a rebuild through PowerShell may still prompt; (2) the definition does not say whether `--timeout` may be used; (3) check the PR's content diff, not only its paths, in case `main` moves before the files are brought over. Unverified: the mid-campaign PR flow against the Branching Guide, multi-line permission matching, and whether the agent may make the settings edit itself. Recommendation: PROCEED, because no note conflicts with lore and the remaining uncertainty is about prompts and execution, which the live run and PR review will show.

### Message - 2026-12-22T06:28:37Z - John Hoff

Planned responses to the review notes, all handled during execution: (1) and (2) The wanderer record's Tools and Techniques Allowed section gets two sentences beyond the reviewed text: "In Claude Code, also run `uv run cac index` commands through the Bash tool, because the project's permission covers only that tool." and "Use the script's default time limits; do not pass `--timeout`." Everything else is written as reviewed, and Verification compares the record with the reviewed text plus these two sentences. (3) Before the PR, compare the full content diff against `origin/main`, not only the list of paths, and confirm it contains only this campaign's changes. Unverified points: the separate definition PR follows the pattern c017 used in PR #37, and the Wanderer Guide requires the definition to reach the merge target before setup. If the settings edit is blocked, the developer makes it; it is not worked around.

### Opened - 2026-12-22T06:38:27Z - John Hoff

Developer approved opening, including the two new permission entries in the shared settings and the two added sentences in the wanderer record.

### Message - 2026-12-22T06:39:43Z - John Hoff

Definition and settings are done on the execution branch. The `mutation-testing` wanderer is created and enabled, bounded to `crypts-and-commits`, with the approved summary; a text comparison confirms the record equals the reviewed text plus the two recorded sentences. `.claude/settings.json` is valid JSON and gained exactly the two planned entries. `baseline travel` reports `survived` (19 tests). All 2,109 tests pass, run as seven parallel parts, with the two known phase-guide size warnings; ruff check and format are clean. The search index is fresh. Remaining: the definition PR into `main`, which awaits the developer's authorization to publish, and the checks after it merges.

### Message - 2026-12-22T06:43:04Z - John Hoff

PR #48 merged into `main` (merge commit 9485380). It changed exactly the five planned paths, and all 2,109 tests, ruff check and ruff format passed on its branch before it was opened. `origin/main` now contains the enabled definition, the script with its tests, and both permission entries. `main` was merged into the execution branch; the resulting tree is identical to the commit tested earlier (551a469), so the full suite was not repeated. No duplicate boss, campaign, rumor, quest or encounter numbers were found, and b017 and c019 still link to each other. The search index is fresh and `baseline travel` still reports `survived`. Not covered: prompt-free operation, which only the live run can show.

### Completed - 2026-12-22T06:43:59Z - John Hoff

Developer confirmed completion. The mutation-testing wanderer, its script and both permission entries are in `main` through PR #48. Prompt-free operation remains to be shown by the live run.
