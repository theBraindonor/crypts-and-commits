---
archived: false
campaign: c012-review-and-sqlite
created_by: John Hoff
created_on: '2026-12-20T03:51:27Z'
depends_on: []
kind: scripted
name: e002-review-recommendations-and-developer-input
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T04:10:37Z'
---

## Requirements

Complete b018 and apply ruling c012-e000-review-recommendations-and-developer-input. Each independent encounter review reports the lore verdict and ends with exactly one recommended action, PROCEED, REVISE, or ABANDON, with a short rationale tied to the findings. When the review calls for draft changes, the main agent must first report the findings, explain the proposed response, and wait for the developer's direction before editing. A recommendation to abandon likewise requires a developer decision.

## Rationale

Lore compliance and the practical next step answer different questions. A passing plan may still merit changes, and a rejected plan may have several valid remedies with different scope or cost. Automatic revision can commit the author to a remedy before the developer has a chance to weigh those choices. Keeping the draft editable preserves the chance to choose and discuss the response.

## Plan

1. Update both packaged campaign-manager skill templates at packages/crypts-and-commits/src/cac/core/templates/skills/{claude,codex}/campaign_manager/SKILL.md. Have the reviewer return findings, a lore verdict, a proposed review message, and a final recommended action with rationale. Permit PROCEED only with PASS-WITH-NOTES. REJECT and NOT-REVIEWABLE can recommend REVISE or ABANDON. Include the recommendation and rationale in the proposed review message for cases that reach reviewed.
2. Specify the author handoff for scripted and unscripted encounters. PASS-WITH-NOTES with PROCEED retains the existing automatic move to reviewed and separate approval to open. PASS-WITH-NOTES with REVISE or ABANDON stays in draft until the developer chooses. If the developer chooses to continue with that passing, unchanged draft, record the independent review and move to reviewed, then ask separately to open. On REJECT or NOT-REVIEWABLE, report the findings and wait. Apply an agreed revision only after the developer gives direction, then get fresh, separate approval for another independent review. Abandon only at the developer's direction. Keep the explicit, reasoned GM override for REJECT and the existing ruling capture. A NOT-REVIEWABLE verdict cannot be overridden. Preserve separate approvals to open and complete.
3. Synchronize the authoritative packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md review gates, handoff, and examples with both skill flavors. Update the “Actions not separately gated” sections in development-workflow.md and packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md and the “Developer approval handoffs” section in the Codex campaign-manager template. Check the remaining packaged mirrors for wording that assumes every passing verdict immediately moves to reviewed or that the agent automatically revises after a rejection. The workflow changes are skill and guide procedure, with no core, CLI, or MCP contract changes. After updating the packaged templates, ask the developer to run `cac bootstrap init` to redeploy the skills. Leave the deployed copies to that command.
4. Update the relevant approval-gate coverage in packages/crypts-and-commits/tests/core/test_skills.py for both flavors and add a short entry to docs/CHANGELOG.md. Make the recommendation choices and the requirement to get developer input before revision or abandonment testable in the packaged guidance.

## Verification

- Run the focused skill and packaged docs tests first. Walk through PASS with each recommendation, REJECT and NOT-REVIEWABLE, and the reasoned REJECT override. Confirm a reviewer recommendation never edits or abandons a draft, a revision requires developer direction, a fresh review requires separate approval, and a reviewed encounter still needs separate approval to open.
- Compare the packaged skill flavors and the owning guide and affected mirrors for procedure drift. Check the phase guide size limits and keep deployed artifacts out of the changes.
- Run `uv run ruff format .` before the final format check. Require the full suite via `uv run pytest -q` to pass, `uv run ruff check .` to report zero repository-wide lint errors, and `uv run ruff format --check .` to report no remaining formatting diffs.

## Log

### Review - 2026-12-20T03:59:07Z - John Hoff

PASS-WITH-NOTES. The plan meets all five applicable lore items. It keeps the change in packaged skill and guide procedure, assigns skill redeployment to the developer, preserves CLI and MCP contracts and console behavior, synchronizes the owning guide and affected mirrors, and requires full tests and clean Ruff checks. The plan preserves the separate encounter approvals and requires developer direction before revising or abandoning a draft. During verification, exercise the case where the developer chooses to proceed with an unchanged passing draft after a REVISE or ABANDON recommendation, including the separate opening approval. The boss and ruling records were outside the bounded review.

### Message - 2026-12-20T04:08:52Z - John Hoff

Implemented b018 in both packaged campaign-manager skills and synchronized the development and planning workflow guides. The verdict and recommended action are separate. Only PASS-WITH-NOTES with PROCEED automatically advances to reviewed. Other outcomes keep the draft editable while the developer chooses a response. The documented walkthrough covered proceeding with an unchanged passing draft, explicit revision or abandonment, fresh approval before re-review, the reasoned REJECT override, NOT-REVIEWABLE, and separate opening approval. Updated packaged-content regression coverage and the changelog. Focused skill and docs checks: 91 passed. Full pytest: 1,839 passed. Ruff lint, applied format and final format check, and git diff --check passed. The developer needs to run uv run cac bootstrap init to redeploy the updated skill templates.

### Completed - 2026-12-20T04:10:37Z - John Hoff

Developer confirmed completion. Both packaged campaign-manager flavors and phase guides now require developer direction before revision or abandonment and preserve separate opening approval. Verification passed: 91 focused tests, 1,839 full-suite tests, repository-wide Ruff lint and formatting checks, and git diff --check. Skill redeployment is developer-run.
