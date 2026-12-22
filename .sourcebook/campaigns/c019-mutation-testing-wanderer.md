---
archived: false
bosses:
- b017-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:01:20Z'
name: c019-mutation-testing-wanderer
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T05:01:20Z'
---

# c019 Mutation testing wanderer

## Objective

Complete b017: define a mutation-testing wanderer for the crypts-and-commits region, run it end to end from its own worktree, and confirm that the test gaps it reports are real. It is the first wanderer whose workload edits source and runs tests, so it also exercises cleanup, workload permissions and c018's leftover-run check, none of which a live run has tested.

This is a registration draft. The developer will refine the tactics before any encounter is created.

## Tactics

1. **Define the wanderer.** Draft an encounter to create and enable the wanderer through world-manager, settling the open choices below. Follow b017's decisions: the agent writes the mutations, each run covers one or a few `core/` modules, each mutant runs against the matching test module, and survivors are confirmed with the full suite.
2. **Integrate the definition before setup.** As in c017, integrate the definition (and any supporting configuration) into main separately, with its own publication and merge authorization, because the worktree is cut from main. Keep the open campaign and encounter records on the execution branch.
3. **Set up and run.** At the developer's request, set up the long-lived worktree, then run the wanderer from a session rooted there, following the Wanderer Guide.
4. **Verify and close out.** Draft an encounter to check that the run's pull request carries only its travel and quests, reproduce a sample of the reported survivors independently, and record workflow gaps as rumors.

## Open choices

- **Isolation.** The worktree runs `cac` from its own source, so mutating `core/` in place also mutates the tool that manages the run's records: a `cac` command or MCP server restart could write to the sourcebook with mutated code. Either mutate a disposable copy (recommended; requires proof that the tests import the copy, or every mutant would falsely survive), or mutate in place with a strict rule to restore the source before any `cac` call.
- **Mutant cap.** Proposed start: about 20 mutants on one module per run.
- **Permissions.** The shared `.claude/settings.json` allows only the CAC MCP server. Decide how an unattended run is allowed its test command and its edits or copies.

## Out of scope

- Fixing the test gaps the run reports; its quests are triaged in planning.
- Changing the documentation-consistency wanderer, improving finding quality in general (r023), and the end-to-end test wanderer (r016).
- Release 0.5.0 readiness (b021).
- A recurring schedule.

## Success conditions

- The enabled definition is integrated into main before its worktree is set up.
- A real run from the worktree produces a travel that records the modules covered, and one quest per distinct, meaningful test gap.
- Every reported survivor was confirmed against the full suite, and a sample is reproduced independently.
- The run publishes exactly one pull request containing only its travel and quests; no mutation reaches a commit.
- `uv run pytest -q` passes and ruff is clean.
