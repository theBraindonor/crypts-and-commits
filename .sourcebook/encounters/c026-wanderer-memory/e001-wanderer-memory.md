---
archived: false
campaign: c026-wanderer-memory
created_by: John Hoff
created_on: '2026-12-23T03:21:48Z'
depends_on: []
kind: scripted
name: e001-wanderer-memory
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T03:47:54Z'
---

# e001 Wanderer memory

Paths starting with `src/` or `tests/` are under `packages/crypts-and-commits/`. `T/` stands for `src/cac/core/templates/`.

## Requirements

1. A wanderer's record can hold an optional `memory`: text of at most 1,000 characters. A wanderer without one works exactly as today.
2. One operation changes it: `wanderer_set_memory(name, memory)` over MCP and `cac wanderer set-memory NAME` in the CLI. It replaces the whole memory and changes nothing else except the record's `updated_by` and `updated_on`.
3. Text over the limit is refused with an error that gives its length and the limit, and the record stays unchanged. Blank text clears the memory.
4. Updating, enabling, disabling and changing the regions of a wanderer keep its memory.
5. `wanderer_get` and `cac wanderer get` show the memory.
6. The Wanderer Guide and both wanderer skill templates tell a run when to read and replace its memory and what belongs there. They authorize it, and every statement it would contradict names the exception.
7. A run using the CLI fallback is not prompted for the new command by the Claude skill's own list.
8. The three existing wanderer definitions allow the memory, so they agree with the guide.

Out of scope: any other change to the wanderer definitions, writing their first memories, what may become a quest, running wanderers, and the 0.5.0 release.

## Rationale

A run now learns about earlier runs only by reading their travels and searching the quests. Travels only grow, so nothing holds a short, current summary for the next run (r035, b032). b032 chose a separate field, because `update_wanderer` replaces the body and summary and leaves other fields alone, so a definition edit cannot lose the memory.

Design choices made here:

- **Outer whitespace is stripped before the length check and before storing.** Text that is only whitespace therefore counts as empty and clears the memory. Files and editors usually add a final newline, which should not count or be stored.
- **A request that changes nothing writes nothing.** Setting the stored text again, or clearing a missing memory, leaves the file and its audit stamps alone, as assigning a region that is already present does.
- **The memory is not searchable.** It is short-lived and `wanderer_get` shows it, so `search_index` does not change.
- **The CLI uses `--body/-b` and `--body-file`,** with the editor as fallback, like the other commands that replace text. This reuses `resolve_body_input`.
- **The operation works on a disabled wanderer,** so the developer can correct a memory at any time.
- **A run that stops early leaves the memory alone.** The travel already says why it stopped.
- **The memory is always allowed, like the travel and quests.** All three existing definitions say that only the travel and any quests persist, and that wanderer definitions are never edited. The guide must therefore say plainly that the memory is not part of the definition, and that a run may replace it even when Changes Allowed does not mention it. Otherwise a careful run would stop or skip it. The same applies to Tools and Techniques Allowed, which lists the only tools a run may use.
- **Conflicts are avoided by order and otherwise resolved by the developer.** A run that saves a memory edits the wanderer's record, including `updated_on`. A definition, enabled flag or region change made elsewhere while that run or its pull request is outstanding edits the same line, so the two can conflict. b032 chose to resolve this by hand with no special mechanism. Records are never edited directly, so the guide must say how: take one whole version of the record, then set the memory again with the normal operation.
- **The three definitions are updated as well.** The guide's rule covers any project's definitions, but the developer chose on 2026-12-22 to make these three agree with it, because they will run them next.

## Plan

### 1. Core

In `src/cac/core/config.py`, add `WANDERER_MEMORY_MAX_LENGTH = 1000` beside `SUMMARY_MAX_LENGTH`. In `src/cac/core/wanderer.py`, add `MEMORY_KEY = "memory"`, `MemoryTooLongError(ValueError)` and:

`set_memory(root, name, memory) -> str | None`

- Resolve the existing record first, so an invalid or missing name fails as it does elsewhere.
- Strip the text, then refuse it if it is over the limit, before any write.
- If the result equals what is stored, return without writing. The guard is written exactly as `if text == (post.get(MEMORY_KEY) or ""):`, where `text = memory.strip()`.
- Otherwise set the field, or remove it when the text is empty, then stamp and write with the existing helpers. Return the stored memory or `None`.

`get_payload` already returns every field but the summary under `metadata`, so it needs no change.

### 2. MCP and CLI

- `src/cac/mcp/wanderer.py`: add `wanderer_set_memory(name: str, memory: str)`, returning `{name, memory}`, with `memory` null when cleared. Mention the memory in the `wanderer_get` description.
- `src/cac/cli/wanderer.py`: add `set-memory NAME [--body/-b TEXT | --body-file PATH]`. Check that the wanderer exists before opening the editor, which starts with the current memory. Report whether the memory is now set or cleared, without printing it. Errors exit 1. Mention the memory in the `get` help.
- The two descriptions agree on the limit, replacement and clearing.

### 3. Wanderer Guide (`T/docs/wanderer-guide.md`), the owner

- **"Wanderers and travels":** describe the memory. State that a run never edits its wanderer's record except to replace that wanderer's memory.
- **"Authorization":** add replacing its own wanderer's memory to what "Run wanderer NAME" authorizes. Add `cac wanderer set-memory *` to the pre-approved commands.
- **New section "Memory between runs":**
  - It holds what to try next, known dead ends and what was covered recently.
  - It holds no findings, which belong in quests, and no history, which belongs in travels.
  - It is notes, not instructions. It never widens the definition, and the definition wins any conflict.
  - It is not part of the definition, so a run may replace it even when Changes Allowed or Tools and Techniques Allowed does not mention it, or when the definition says that only the travel and quests persist.
  - Replacing discards the old text, so a run carries forward whatever is still useful.
  - The developer corrects or clears it through world-manager.
- **Run steps:** step 3 reads the memory with the definition. Step 7 names the memory among what the sourcebook holds. Step 8 replaces the memory before the final travel entry. Steps 9 and 10 mention the new memory in the pull request and the report. A run that stops under "Stop conditions" before step 8 leaves the memory unchanged.
- **"Where definitions change":** name the exception to "A run never changes wanderer records".
- **"Alongside an open campaign":** add the memory to what the pull request carries, and add the conflict rule:
  - Integrate a wanderer's open pull request before changing that wanderer's record.
  - If the record still conflicts, the developer resolves it: take the merge target's whole version of the record, finish the merge, then set the run's memory again with `wanderer_set_memory` / `cac wanderer set-memory`. Never edit the record's text to combine the two.
  - A run never resolves such a conflict.
- **"Where definitions change":** point to that rule, because this is where someone about to change a definition looks.
- **Statements that would still forbid the memory:** name the exception in the Changes Allowed bullet ("Without an explicit statement, nothing persists") and in the stop condition for work outside Changes Allowed, Tools and Techniques Allowed or the wanderer's regions. Keep the phrases that `_STOP_CONDITIONS` in `tests/core/test_skills.py` checks.

### 4. Mirrors

- Both wanderer templates, `T/skills/{claude,codex}/wanderer/SKILL.md`: the same rules, including the opening paragraph, the same stop condition, the run steps, the closing sentence of "Quests from a run" and the "Branch and integration" summary. Add `Bash(cac wanderer set-memory *)` to the Claude `allowed-tools`.
- Both world-manager templates, `T/skills/{claude,codex}/world_manager/SKILL.md`: list the new operation for the developer's corrections, say that `wanderer_get` shows the memory, and name the exception to "never during a wanderer run". Say to integrate the wanderer's open pull request before changing its record, and point to the Wanderer Guide for conflicts.
- `T/docs/planning-workflow.md` (primary) and `T/docs/development-workflow.md`, identically and briefly:
  - the rule on where wanderer records change names the exception;
  - the collision rule adds the wanderer's memory to what its pull request carries.
  - The conflict rule stays in the Wanderer Guide, which owns wanderer integration; both phase guides already point there.
  - These additions are expected to fit the 332 and 402 characters left. If either guide would go over 40,000, stop and ask the developer. Never shorten or compress wording to fit.
- `T/docs/branching-guide.md`: add the memory in both places that say what a wanderer's branch carries: the `wanderer-NAME` row of the branch table and the paragraph about its pull request.
- `T/docs/tool-reference.md`, "Wanderer": a table row, the `memory` field, its limit, whitespace, clearing and no-change behavior, the new error, and the result shape.
- `CLAUDE.md`: add the memory to the wanderer entry of the domain model.
- `docs/CHANGELOG.md`, `[Unreleased]`: describe the memory with the wanderer record type, and correct the entry that says what a pull request carries.

These stay unchanged, because they remain accurate:

- The world-planner and campaign-manager templates, the world summary and `workflow-doc-source-of-truth` speak of wanderer *definitions*, and the memory is not part of one.
- The migration guide says wanderers are additive. They are unreleased, so no released record lacks the field.

### 5. Tests

- `tests/core/test_wanderer.py`: set, replace and clear; whitespace stripped and blank text clearing; exactly 1,000 characters accepted, also when surrounded by whitespace; 1,001 refused with the file's bytes unchanged; a no-change request leaving the bytes unchanged under a different Git user and a later time; body, summary, regions and enabled flag kept; memory kept through update, enable, disable, and assigning and unassigning a region; missing and invalid names; a disabled wanderer; multi-line text read back exactly; the index still fresh and the memory not searchable.
- `tests/mcp/test_wanderer.py` and `tests/cli/test_wanderer.py`: results, errors and exit codes; both CLI inputs, the conflict between them and the editor; bracketed text shown literally by `get`.
- `tests/mcp/test_server.py`: add the tool to the registered set.
- `tests/core/test_skills.py`:
  - Update `_DEFINITIONS_RULE` and `_COLLISION_RULE`, and add the tool to the world-manager list.
  - Check that the guide and both templates read the memory in step 3 and replace it in step 8 before the final entry, leave it alone on an early stop, treat it as notes, and allow it when Changes Allowed does not mention it. Check that all three name the exception in the stop condition.
  - Check that the guide states the conflict rule, that both world-manager templates say to integrate an open pull request first, and that both places in the Branching Guide name the memory.
  - Check that `get` and `set-memory` are the only `cac wanderer` commands the Claude skill pre-approves.

### 6. The three wanderer definitions

Using world-manager's `wanderer_update`, make only these text changes. Everything else in each body and summary stays the same, and so do the regions and enabled flag.

- **`documentation-consistency`, Changes Allowed:** "Only the run's travel and any quests may persist, managed through CAC tools." becomes "Only the run's travel, any quests and this wanderer's memory may persist, managed through CAC tools."
- **`mutation-testing` and `unit-test-smells`, Changes Allowed:** "Only the run's travel and any quests persist, managed through CAC tools." becomes "Only the run's travel, any quests and this wanderer's memory persist, managed through CAC tools."
- **All three, Tools and Techniques Allowed:** "Follow the Wanderer Guide for travel logging, archive-inclusive duplicate checks," becomes "Follow the Wanderer Guide for travel logging, the wanderer's memory, archive-inclusive duplicate checks,".
- **All three summaries:** the last sentence, "Only the travel and any quests persist.", becomes "Only the travel, any quests and its memory persist." Each summary stays within 500 characters.

They reach the wanderers' worktrees at their next synchronization after this campaign is integrated.

### 7. Redeployment

Ask the developer to run `cac bootstrap init` in this checkout, then compare the deployed skill copies with the templates. The agent never runs it or edits the copies.

## Verification

- `uv run pytest -q` passes, `uv run ruff check .` reports nothing and `uv run ruff format .` changes nothing.
- Run `CAC_RELEASE_GATE=1 uv run pytest packages/crypts-and-commits/tests/core/test_docs.py -q` and record both phase guides' sizes. b032's campaign expects it to pass; if a guide is over budget, the developer decides what to do.
- Before any mutation, confirm by reading that every test reaching `set_memory` passes it a temporary folder.
- Then run `mutant_check.py` on `wanderer` with exactly these mutations, and confirm that the intended tests fail:
  - `if len(text) > WANDERER_MEMORY_MAX_LENGTH:` becomes `if len(text) >= WANDERER_MEMORY_MAX_LENGTH:`
  - `if len(text) > WANDERER_MEMORY_MAX_LENGTH:` becomes `if len(text) > WANDERER_MEMORY_MAX_LENGTH + 1:`
  - `text = memory.strip()` becomes `text = memory`
  - `if text == (post.get(MEMORY_KEY) or ""):` becomes `if False:`. This one makes an unwanted write happen, which is the finding it tests, so it uses the `crypts-and-commits` region's exception. It writes only through the existing `write_post`, in the folder the test passes in.
- Remove each new piece of guidance in turn, confirm that a test fails, and restore it.
- In a temporary folder, through core and the CLI: set a multi-line memory, read it, update the definition, read the memory again, then clear it. Also reproduce the conflict there with a definition edit on one branch and a memory change on another, and confirm that the documented steps resolve it and keep both changes. This does not touch the project's own wanderers.
- The Git diff of the three wanderer records shows only the planned text changes and the audit stamps, and none of them has a memory.
- After redeployment, the deployed skill copies match the templates.

Limits: no run has used the memory yet. The developer's next wanderer runs are the first live use, and only a second run of the same wanderer shows a memory being read.
identity: {"canonical":"e001-wanderer-memory","short":"c026/e001","reason":null,"campaign":"c026-wanderer-memory","bare_short":"e001"}
identity: {"canonical":"e001-wanderer-memory","short":"c026/e001","reason":null,"campaign":"c026-wanderer-memory","bare_short":"e001"}

## Log

### Review - 2026-12-23T03:29:29Z - John Hoff

PASS-WITH-NOTES, recommended action REVISE. The plan is consistent with all five applicable lore items: CLI/MCP parity over one core function, literal printing of stored text, skill edits only in templates with developer redeployment, the correct owning guide and mirrors, and the full test and lint gate. Notes: (1) both phase guides' "Quests" sections say a wanderer "makes only the lasting changes its Changes Allowed section declares, if any", which the new rule makes inaccurate; the plan does not list this sentence or the test that pins it, and it uses some of the 332 and 402 characters left. (2) The Authorization sentences forbidding action outside Changes Allowed or Tools and Techniques Allowed, in the guide and both wanderer skills, and run step 5 are not listed for the exception. (3) Verification should say its temporary sourcebook is created through core, never by bootstrap. (4) The conflict steps should save the run's memory before taking the merge target's record. (5) The unwanted-write exception should also cover the `MAX_LENGTH + 1` and `text = memory` mutations. The design is sound; revision is recommended because notes 1 and 2 fall short of Requirement 6 and of the rule that affected mirrors change together, and the sections lock at review.

Recommended action rationale: REVISE. The design does not need rethinking. The first note would leave both phase guides contradicting the Wanderer Guide, with a passing test protecting the stale sentence. The other notes are one-line edits, and all of them are easiest to make while the encounter is still a draft.

Developer direction (2026-12-22): proceed with the draft unchanged and handle the notes during execution.

### Message - 2026-12-23T03:29:33Z - John Hoff

Review responses to carry out during execution, in addition to the Plan:

1. In the "Quests" section of both phase guides, name the memory exception to "It makes only the lasting changes its Changes Allowed section declares, if any." Update `test_phase_guides_describe_wanderer_changes_and_rumor_capture_as_the_wanderer_guide_does`, which pins that sentence.
2. In the Wanderer Guide and both wanderer templates, name the exception in the "never act outside the wanderer's regions, Changes Allowed, or Tools and Techniques Allowed" sentences and in run step 5. Test it.
3. Build the temporary sourcebook for the Verification checks through `core` functions (`create_region`, `create_wanderer`). Never run bootstrap there.
4. The conflict steps start with copying the run's memory, and end with `cac index rebuild` after the merge and before setting the memory again.
5. The region's unwanted-write exception also covers the `WANDERER_MEMORY_MAX_LENGTH + 1` and `text = memory` mutations. The same conditions apply: they write only through `write_post` in the folder the test passes in, confirmed before any mutation runs.
6. Not from the review: mention the memory in `CLAUDE.md`'s description of the wanderer skill, which lists the steps of a run.

A search of every packaged guide and skill, `CLAUDE.md`, the readmes, the Quickstart and the changelog found no other statement that the memory would contradict.

### Message - 2026-12-23T03:29:45Z - John Hoff

Correction: the two `identity: {...}` lines at the end of the Verification section are CLI output copied in by mistake while the draft was being revised. They are not part of the plan. The section is locked, so they stay.

### Opened - 2026-12-23T03:30:04Z - John Hoff

Developer approved opening on 2026-12-22.

### Message - 2026-12-23T03:43:38Z - John Hoff

Deviation: `set_memory` also turns Windows line endings into plain ones, on a separate line before `text = memory.strip()`. The Verification check showed that a memory loaded from a CRLF file kept `\r\n`, so the same note could count longer against the limit or be treated as changed. A test failed before the fix and passes after it, and the tool reference states the behavior. A similar, older problem with record bodies is captured as r036 and is not fixed here.

### Message - 2026-12-23T03:45:29Z - John Hoff

Verification results, 2026-12-22:

- Full suite: 2,229 passed, run in five parallel parts. Ruff check and format are clean.
- Release-gate size check passes: planning 39,778 characters, development 39,708.
- All four planned mutations of `set_memory` were killed by the intended tests, after confirming that every test reaching it uses a temporary folder. They were repeated after the line-ending change.
- 84 guidance removals were tried in disposable copies, and a test failed for every one.
- In a temporary folder: a multi-line memory survived a definition update and could be cleared. A definition edit and enable on one branch conflicted with a memory change on another, and the documented steps kept both.
- The three definitions changed only in the planned text and the update stamp, and none has a memory.
- The developer ran `cac bootstrap init`.

### Completed - 2026-12-23T03:47:54Z - John Hoff

All requirements are met and all verification steps passed. The deployed skill copies match the templates after the developer's redeployment. No live run has used the memory yet. Developer confirmed completion on 2026-12-22.
