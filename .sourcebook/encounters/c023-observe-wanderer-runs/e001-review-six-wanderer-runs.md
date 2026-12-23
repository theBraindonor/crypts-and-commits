---
archived: false
campaign: c023-observe-wanderer-runs
created_by: John Hoff
created_on: '2026-12-22T23:49:33Z'
depends_on: []
kind: scripted
name: e001-review-six-wanderer-runs
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T00:08:52Z'
---

# e001 Review the six wanderer runs

## Requirements

Achieve b025 (`boss_get("b025")`): the developer and the assistant review six completed wanderer runs together, and each distinct observation about the wandering that the developer agrees with is captured as a rumor.

| Wanderer | Travel (`travel_get`) | Quests, by their current numbers |
| --- | --- | --- |
| `documentation-consistency` | `documentation-consistency-20261222T205650Z` | q020-q022 |
| `documentation-consistency` | `documentation-consistency-20261222T224708Z` | q028 |
| `mutation-testing` | `mutation-testing-20261222T205634Z` | q014-q019 |
| `mutation-testing` | `mutation-testing-20261222T224726Z` | q024-q027 |
| `unit-test-smells` | `unit-test-smells-20261222T205717Z` | q023 |
| `unit-test-smells` | `unit-test-smells-20261222T224732Z` | q029 |

Some travels name an older number, because planning renumbered q020-q023, q028 and q029.

- Every run is discussed with the developer. For each, the developer's view of what was useful, what was noise and where the process got in the way is recorded.
- An observation is about how the wandering works: the definitions, the procedure, the choice of module, duplicate matching, or the quality of the findings. Faults in the product stay with their quests.
- Each agreed observation becomes one rumor. A run with nothing to report still counts.

Out of scope: new wanderer runs; changes to wanderer definitions, guides, skills, source or tests; re-triaging the quests; triaging the new rumors, which belongs to the next planning session.

## Rationale

The wanderers are new, and this repository tries CAC first. Six real runs exist, but nobody has looked at them together as evidence of how well wandering works. The usefulness of a finding is a judgment only the developer can make, so the review is a conversation and not a report.

One encounter covers all six runs because the last step compares them. Rumors, rather than fixes, keep the trial honest: planning decides later what is worth changing, with reports from other projects in view.

## Plan

1. **Prepare.** Read the three wanderer definitions (`wanderer_get`), the six travels and the 16 quests in the table. For background, read r023 and r026, which b025 came from, and r030, r031 and r032.
2. **Review `documentation-consistency`.** Summarize for the developer what each of its two runs did and found, what planning did with the quests, how the second run differed from the first, and where the process got in the way. Offer the assistant's own view of what was useful or noise, marked as such. Then ask for the developer's view and wait for it.
3. **Review `mutation-testing`** in the same way. Include how each run chose its module, how many surviving mutants became quests, and how the findings were grouped.
4. **Review `unit-test-smells`** in the same way. Include what was rejected or logged without being offered, and why.
5. **Compare the wanderers.** Discuss with the developer:
   - objective findings (a surviving mutant) against subjective ones (a judgment from reading);
   - overlap and variation between the two runs of each wanderer;
   - duplicate matching, which only `documentation-consistency` demonstrated;
   - runs choosing their own module;
   - quest number collisions in both parallel rounds;
   - observations left in a travel: r030 was dismissed when its only example (r031) was not worth acting on, and r032 is a second example that proved to be a real gap.
6. **Record as the review goes.** After each of steps 2 to 5, add an encounter message with the runs covered, the developer's view and the observations agreed so far.
7. **Capture rumors.** Present the final list of observations. For each one the developer confirms, search existing rumors for the same idea (`index_search` with `object_type="rumor"`), then create a rumor with the next free number. Its body gives the evidence with the travel or quest names, and its origin names c023/e001. If an earlier rumor covers the idea, the new one refers to it; similar rumors are never merged.
8. **Capture rulings.** If the developer confirms a decision along the way, record it as a ruling in the same exchange.

## Verification

- The encounter log has an entry for each wanderer and for the comparison, together covering all six travels, with the developer's view in each.
- Every observation the developer confirmed has exactly one rumor, and no rumor exists that the developer did not confirm. The final list is checked against `rumor_list`.
- The log states what the accepted runs left untested: repeat runs on the same module, and wanderer runs outside auto mode.
- `git status` and `git diff` against `main` show changes to sourcebook records only.
- `cac index status` reports fresh.
- The `clean-tests-and-lint` gate passes: `uv run pytest -q`, `uv run ruff check .` and `uv run ruff format --check .`. No code changes, so this only confirms that the branch is healthy.
- The developer confirms completion.

## Log

### Review - 2026-12-22T23:54:13Z - John Hoff

PASS-WITH-NOTES. Independent review against all five applicable lore entries found no conflicts. clean-tests-and-lint is met by the pytest and ruff checks in Verification; cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth are not triggered, because source, tests, skills, guides and wanderer definitions are out of scope. The six travels, the 16 renumbered quests and the r030-r032 history were checked and match the encounter, and the scope matches b025. Notes for execution: (1) no Plan step writes the "left untested" statement that Verification requires, so include it in the step 5 comparison message; (2) word it as operation outside auto mode not being demonstrated, since the runs' permission mode was not recorded; (3) consider asking for the developer's view before offering the assistant's, to avoid anchoring; (4) allocate rumor numbers from the archive-inclusive inventory plus known branch reservations. Recommendation: PROCEED, because the work is bounded, developer-led and verifiable, and every note can be handled during execution without changing the Plan.

### Message - 2026-12-22T23:54:17Z - John Hoff

Responses to the review notes, all proposed by the assistant for handling during execution: (1) the step 5 message will state what the accepted runs left untested; (2) it will say that running outside auto mode was not demonstrated and that the permission mode was not recorded; (3) in steps 2 to 4 the assistant presents the facts, asks for the developer's view, and only then gives its own, which changes the order written in the Plan; (4) rumor numbers are the maximum plus one over the archive-inclusive list plus rumors visible on known unmerged branches.

### Message - 2026-12-23T00:03:08Z - John Hoff

Step 2, documentation-consistency (travels documentation-consistency-20261222T205650Z and documentation-consistency-20261222T224708Z; quests q020-q022 and q028). The assistant presented the facts and asked for the developer's view first.

Developer's view, given for all the wanderers and not only this one: the individual findings are details, and what matters here is the shape. Each wanderer executed as desired and without interruption. The wanderers were deliberately kept loose and simple. A big question was how they would fit a system that deliberately encourages user prompts, and they worked. The wanderers themselves will improve over time. Whether a repeat run on unchanged text is worth it is hard to answer in general, but as the library becomes more stable, low-hanging fruit may still be worth checking. Nothing got in the way; the runs went very smoothly. The feature feels nearly ready to release into the developer's other projects.

No individual finding was called noise. No observation has been agreed for a rumor yet.

### Message - 2026-12-23T00:06:34Z - John Hoff

Step 3, mutation-testing (travels mutation-testing-20261222T205634Z and mutation-testing-20261222T224726Z; quests q014-q019 and q024-q027). No module was named, so the runs chose referrers and then recovery, as eligible, uncovered, small modules. They tried 32 mutants: 23 survived the focused checks and the full suite confirmed 13, which were grouped into 10 quests. All were promoted, to b030 and b031. Each travel records its own limits, and no check failed or hung.

Developer's view: the developer had answered for all three wanderers at once (see the step 2 entry) and had nothing specific to add about this one when asked. The runs executed as desired and without interruption.

### Message - 2026-12-23T00:06:36Z - John Hoff

Step 4, unit-test-smells (travels unit-test-smells-20261222T205717Z and unit-test-smells-20261222T224732Z; quests q023 and q029). No module was named, so the runs chose campaign_bosses and then index_snapshot, by counting mock and patch lines. Each offered one quest and logged many rejected candidates with reasons; both quests were promoted, to b030 and b031. Each run also logged observations outside its three smells without offering them. One of these, in the second run, became r032 after planning confirmed it.

Developer's view: the developer had answered for all three wanderers at once (see the step 2 entry) and had nothing specific to add about this one when asked. The runs executed as desired and without interruption.

### Message - 2026-12-23T00:06:40Z - John Hoff

Steps 5 and 7, comparison across all six travels and capture of rumors.

Comparison presented by the assistant: all 16 quests were promoted and none dismissed. Mutation-testing gives objective evidence, documentation-consistency quotes conflicting text, and unit-test-smells reasons from reading, and it rejected far more than it offered. The two runs of each wanderer varied by design, since two of the three chose new modules. Only documentation-consistency showed that it recognizes its own earlier findings. Quest numbers collided in both parallel rounds and 6 of 16 quests were renumbered; the assistant proposed no rumor for this, because planning handled it easily and b029 corrects the stated cause, and the developer did not ask for one.

Left untested by the accepted runs: repeat runs on the same module. Running outside auto mode was not demonstrated either; the travels do not record the permission mode.

Developer's view: wandering fits a system that encourages prompts, and the feature feels nearly ready for the developer's other projects. The developer accepted the two proposed observations by asking for "another rumor", and added the idea of a wanderer memory.

Observations captured: r033-try-wanderers-in-other-projects, r034-show-wanderer-side-observations (refers to r030, r031 and r032) and r035-wanderer-memory-between-runs. No earlier live rumor covers r033 or r035. No decision needed a ruling.

### Completed - 2026-12-23T00:08:52Z - John Hoff

Verified on 2026-12-22: 2181 tests passed (run in six parallel parts matching the full collection), ruff check and format clean, index fresh, only sourcebook records changed against main, and the open rumor list holds exactly the three captured rumors plus r016. The developer confirmed completion.
