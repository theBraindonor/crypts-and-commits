---
archived: false
bosses:
- b017-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:01:20Z'
name: c019-mutation-testing-wanderer
status: open
updated_by: John Hoff
updated_on: '2026-12-22T05:19:26Z'
---

# c019 Mutation testing wanderer

## Objective

Complete b017: define a mutation-testing wanderer for the crypts-and-commits region, run it end to end from its own worktree, and confirm that any test gaps it reports are real. It is the first wanderer whose workload changes source and runs tests, so it also exercises cleanup, workload permissions and c018's leftover-run check, none of which a live run has tested.

The campaign proves the process. A run that works end to end succeeds even if it finds few test gaps or none.

## Decisions

Confirmed by the developer on 2026-12-21, on top of b017's decisions (agent-written mutations; one or a few `core/` modules per run; matching test module first, then the full suite on survivors):

- **Isolation: a disposable copy.** Mutations are applied only to a copy of the package, never to the worktree's tracked source. The worktree runs `cac` from its own source, so in-place mutations could make a `cac` command or MCP server restart write to the sourcebook with mutated code. Each run first proves that the tests import the copy; otherwise every mutant would falsely survive.
- **Helper script.** A small script makes the copy, applies one mutation, runs the tests and reports killed or survived. This keeps runs consistent and gives permissions a single command to approve. The agent still decides what to mutate.
- **Module choice.** The developer picks the module for the first run: a small one with its own test file, such as `rumor.py` or `travel.py`. Later runs choose modules that earlier travels have not covered.
- **Meaningful gap.** A quest needs a confirmed survivor that breaks behavior a user or a record would notice, such as a skipped guard or a wrong status change. Mutants that change nothing observable, or only message wording, are logged on the travel and never become quests.
- **Mutant cap: 20 per run.** The full-suite check runs only on survivors that look like meaningful gaps, with the suite split into parts that run at the same time.

## Tactics

1. **Build the helper script.** Draft an encounter for the script and its tests. It must tell a killed mutant from one that broke the test run itself (for example an import or collection error, or a timeout), check that the tests import the copy, and leave the worktree clean.
2. **Define the wanderer.** Draft an encounter, depending on the first, to create and enable the wanderer through world-manager. Its definition carries the decisions above and allows only the travel and quests to persist. Add the permission the script needs to the project's shared settings, so the worktree receives it.
3. **Integrate before setup.** As in c017, integrate the script, permission and definition into main separately, with their own publication and merge authorization, because the worktree is cut from main. Keep the open campaign and encounter records on the execution branch.
4. **Set up and run.** At the developer's request, set up the long-lived worktree, then run the wanderer from a session rooted there, following the Wanderer Guide.
5. **Verify and close out.** Draft an encounter to check that the run's pull request carries only its travel and quests, reproduce a sample of any reported survivors independently, and record workflow gaps as rumors.

## Settled in encounter design

- Where the script and the disposable copy live, and how the copy is cleaned up.
- How the full suite is split for survivor checks. Run whole, it takes about 4 minutes.
- The exact permission entry, and whether an unattended run needs any other.

## Out of scope

- Fixing the test gaps the run reports; its quests are triaged in planning.
- Changing the documentation-consistency wanderer, improving finding quality in general (r023), and the end-to-end test wanderer (r016).
- Release 0.5.0 readiness (b021).
- A recurring schedule, mutation scores and third-party mutation tools.

## Success conditions

- The script and the enabled definition are integrated into main before the worktree is set up.
- A real run from the worktree tries at most 20 mutants and produces a travel that records the modules covered, the mutants tried and their results.
- Each distinct, meaningful test gap yields one quest, and every reported survivor was confirmed against the full suite. If there are any, a sample is reproduced independently.
- The run publishes exactly one pull request containing only its travel and quests, and no mutation touches tracked source.
- `uv run pytest -q` passes and ruff is clean.
