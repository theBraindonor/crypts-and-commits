---
archived: false
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:53:42Z'
depends_on:
- e001-main-thread-review-response
kind: scripted
name: e002-per-note-review-response-gate
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T20:17:17Z'
---

## Requirements

Completes b020 on top of e001's ported handoffs (ruling c015-e001-port-codex-review-handoff-first). Part of the work was already applied directly to the templates before this encounter's review, under ruling c015-e002-tune-review-gate-templates-before-review (skill-behavior tuning: the behavior has to be deployed before it can be evaluated). This encounter accounts for that direct edit and finishes the rest.

**A. Already applied (uncommitted on the c015 branch; to be kept, adjusted only if review requires):** both campaign-manager templates (`templates/skills/{claude,codex}/campaign_manager/SKILL.md`), identical text apart from existing tool-name prefixes:

1. Step 4 ("Apply the review outcome from the main thread") of the `draft` → `reviewed` gate: the main thread first proposes one response to every finding and note, with a reason (change the draft; handle it during execution; record a rumor or ruling; defer it to planning), then gives its own overall recommendation for the encounter with a reason, even when it agrees with the reviewer. This applies to every outcome, including PASS-WITH-NOTES with PROCEED.
2. Auto-advance narrowed: only PASS-WITH-NOTES with PROCEED where none of the proposed responses changes the draft moves automatically to `reviewed`; any proposed draft change keeps the encounter in `draft`. New sub-bullet: if the developer declines a proposed draft change after PASS-WITH-NOTES with PROCEED, record the passing review and move to `reviewed` (an accepted change uses the existing revise path).
3. Step 5: after the lock, also record each response proposed as "handle during execution" with `encounter_record_message`, so it survives the lock.
4. `### Review handoff`: "Impact and response" names the per-note response and its four options; "State and recommendation" adds the main thread's own overall recommendation.
5. `tests/core/test_skills.py`: `test_campaign_review_recommendation_preserves_developer_choice` and `test_campaign_templates_carry_draft_and_review_handoffs` assert the new wording in both flavors.

**B. Remaining work:**

6. `development-workflow.md` describes the same gate (synchronized with the skills, `workflow-doc-source-of-truth`): "Review flow", "Encounter handoffs" ("After every review"), and step 5 of the worked example in "Agent planning and campaign workflow".
7. The shared "Actions not separately gated" paragraph changes identically in `development-workflow.md` and `planning-workflow.md` (synchronized shared rule).
8. `tests/core/test_docs.py` pins the new guide wording.
9. `docs/CHANGELOG.md` `[Unreleased]` → "Changed" gets one bullet.

Unchanged: steps 1-3 of the gate, the GM override, the reviewer subagent prompt template and its verdicts/recommended actions (b018), core code (the gate remains skill guidance), `tool-reference.md`. Deployed skill copies (`.claude/skills/`, `.agents/skills/`) are not edited by the agent; the developer has already redeployed them from the edited templates and their working-tree changes are the developer's redeploy output, not part of this encounter's edits.

## Rationale

b020: the reviewer is deliberately context-free, so its PROCEED judges lore conformance, not how this session should respond to each note. The templates asked for a proposed response only for outcomes that do not auto-advance. e001 ported the Codex Review handoff ("how each actionable finding should be addressed"), but that neither names the response options nor covers non-actionable notes, and does not touch the auto-advance. The planning decision (b020, 2026-12-20) is that a proposed draft change must block the auto-advance because `encounter_review` locks the sections; otherwise the auto-advance stays as today.

e002's first review under the redeployed e001 handoff showed the main thread giving per-note responses but no overall recommendation of its own until asked. That is why the direct edit (A) also requires an overall recommendation, beyond b020's literal per-note wording, and why the edit was applied before re-review (ruling c015-e002-tune-review-gate-templates-before-review). This re-review is itself the behavioral check of the edited gate. The guides lag the skills until B lands; this encounter closes that `workflow-doc-source-of-truth` gap.

## Plan

Paths are under `packages/crypts-and-commits/` unless noted. Part A is already in the working tree; at execution, confirm the two templates' step 4, step 5 and Review handoff differ only in tool-name prefixes and apply any change the review requires.

1. **`src/cac/core/templates/docs/development-workflow.md`:**
   - "Review flow", second paragraph: open with the rule that, after every review outcome including PASS-WITH-NOTES with PROCEED, the main thread proposes one response to every finding and note with a reason (the four options) and gives its own overall recommendation with a reason. Then: "Only PASS-WITH-NOTES with PROCEED with no proposed draft change moves automatically to reviewed." Keep the existing revise/abandon/unchanged-draft sentences and add the declined-change case (record the review and move to reviewed).
   - "Review flow", third paragraph: add that responses proposed as handle-during-execution are recorded as messages after the lock.
   - "Encounter handoffs", "After every review": add the per-note proposed response with its four options and the agent's own overall recommendation to the listed coverage.
   - Worked example step 5: "On PASS-WITH-NOTES with PROCEED and no proposed draft change, record ..."; state that the agent first proposes a response per note and its own recommendation.
   - "Actions not separately gated": "after PASS-WITH-NOTES with PROCEED," becomes "after PASS-WITH-NOTES with PROCEED and no proposed draft change,".
2. **`src/cac/core/templates/docs/planning-workflow.md`** "Actions not separately gated": the identical edit; no other planning change (planning does not describe the review procedure). The guides are already over the size budget (the size test only warns; tracked by b021); this adds a few dozen characters to planning and a few hundred to development.
3. **`tests/core/test_docs.py`:**
   - `test_phase_workflows_preserve_the_shared_authorization_exception`: assert "PASS-WITH-NOTES with PROCEED and no proposed draft change" (still identical across both guides).
   - Add assertions (in the existing review-flow/handoff doc test or a new one) that `development-workflow.md` states the per-note response with its four options, the overall recommendation, and the narrowed auto-advance.
4. **`docs/CHANGELOG.md`** (repository root), `[Unreleased]` → "Changed": one bullet saying the campaign-manager skills and development workflow now have the main thread propose a response to every review note and give its own recommendation after every review, and a proposed draft change keeps the encounter in draft.

## Verification

- `uv run pytest -q` passes; `uv run ruff check .` and `uv run ruff format --check .` are clean (`clean-tests-and-lint`).
- `git diff --stat` against the branch HEAD shows agent changes only in the two campaign-manager templates, `development-workflow.md`, `planning-workflow.md`, `tests/core/test_skills.py`, `tests/core/test_docs.py` and `docs/CHANGELOG.md`, plus the developer's redeployed `.claude/skills/` and `.agents/skills/` copies, which must match the templates (no hand edits).
- Diffing step 4, step 5 and the Review handoff between the two templates shows differences only in tool-name prefixes.
- The "Actions not separately gated" paragraph is byte-identical across both phase guides (existing test).
- Behavioral check (developer judgement): this encounter's own review handoff, given under the redeployed edited gate, shows a per-note response and an overall recommendation from the main thread without prompting.

## Log

### Review - 2026-12-20T19:56:01Z - John Hoff

PASS-WITH-NOTES, recommend PROCEED. The Plan honors workflow-doc-source-of-truth: it updates every development-guide passage that describes the review gate (Review flow paragraphs 2-3, Encounter handoffs "After every review", worked-example step 5), changes the shared "Actions not separately gated" rule identically in both phase guides, explicitly justifies leaving tool-reference.md unchanged, and correctly treats the guide budget as a warning-only release gate tracked by b021 without condensing. It honors skills-authored-only-in-templates: Part A edits only the two campaign-manager templates, whose step 4, step 5 and Review handoff are identical modulo tool-name prefixes; the deployed copies match the templates as the developer's redeploy, and the pre-review edit is covered by ruling c015-e002-tune-review-gate-templates-before-review. Verification satisfies clean-tests-and-lint. cli-mcp-parity and console-best-practices do not apply. Notes: (a) apply any ruff formatting before the --check gate; (b) the git diff --stat check should acknowledge the MCP-created .sourcebook records; (c) development-workflow.md may cross the 40,000-character warning, which is acceptable under the lore. Rationale: the change is a small, well-bounded doc catch-up to already-tested skill guidance, every owning passage is identified, and the notes are execution-time details that need no draft change.

### Message - 2026-12-20T19:56:04Z - John Hoff

Main-thread responses to review notes (all handle-during-execution or defer; none changes the draft, so review auto-advanced): (a) ruff: run `uv run ruff format .` and apply fixes before the `ruff format --check .` gate. (b) diff-stat check: read it as covering repository files only; the MCP-created .sourcebook encounter/ruling records are expected and excluded. (c) development-workflow.md size: defer to planning under existing b021; do not condense here. Minor note on "Other review outcomes leave the encounter in draft": re-read the shared paragraph after the edit to confirm the qualifier makes it unambiguous. Flagged migration-guide.md/branching-guide.md: grep both for any restatement of the review gate or auto-advance during execution; if found, update it in this encounter (workflow-doc-source-of-truth) and record the deviation.

### Opened - 2026-12-20T19:58:46Z - John Hoff

Opened with developer approval.

### Message - 2026-12-20T20:01:39Z - John Hoff

Execution: development-workflow.md updated (Review flow paragraphs 2-3, Encounter handoffs "After every review", worked-example step 5, Actions not separately gated); planning-workflow.md shared paragraph changed identically (both rewrapped the same way); test_docs.py pins the new wording (shared-paragraph test plus new test_development_workflow_review_flow_requires_main_thread_response and handoff assertions); CHANGELOG [Unreleased] Changed bullet added. Review notes: migration-guide/branching-guide/workflow/tool-reference grepped, no restatement of the gate, so no deviation. Shared paragraph re-read: the qualifier reads unambiguously. development-workflow stays under the 40,000-character gate (only the pre-existing planning-workflow warning remains, b021). Verification: ruff format applied (no changes), ruff check clean, format --check clean, pytest 1945 passed, 1 pre-existing size warning; templates' step 4/5/Review handoff identical modulo tool prefixes; deployed copies byte-identical to templates; diff limited to the planned files plus the developer's redeployed copies.

### Completed - 2026-12-20T20:17:17Z - John Hoff

Verification passed and the developer confirmed completion. Guides and skills agree on the per-note response, the overall recommendation and the narrowed auto-advance; tests and ruff are clean.
