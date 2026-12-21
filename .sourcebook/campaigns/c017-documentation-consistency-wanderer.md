---
archived: false
bosses:
- b022-documentation-consistency-wanderer
created_by: John Hoff
created_on: '2026-12-21T05:50:13Z'
name: c017-documentation-consistency-wanderer
status: draft
updated_by: John Hoff
updated_on: '2026-12-21T05:50:13Z'
---

# c017 Documentation consistency wanderer

## Objective

Complete b022 with the first read-only documentation consistency wanderer run in the crypts-and-commits region. Exercise setup, travel logging, duplicate-aware quest capture, cleanup, and publication against the integrated wanderer workflow. The run may publish only its travel and any quests.

## Tactics

1. **Define the wanderer.** Draft an encounter to create and enable the workload through world-manager. Bound the first pass to shared rules in the packaged planning and development guides, agreement between the Wanderer Guide and both wanderer skill flavors, and relevant Claude/Codex template agreement. Focus on procedural drift beyond existing doc and skill tests. State explicitly that no project-file edits persist.
2. **Integrate the definition before setup.** Plan a separately reviewed definition-only integration into main, with its own publication and merge authorization. Keep the open campaign and encounter records on the execution branch. Verify that the accepted merge target contains the enabled definition before setting up the long-lived wanderer worktree.
3. **Set up and run.** Under separate developer authorization, use the Wanderer Guide to set up the worktree and run from a checkout-local session. Record the travel, check for duplicate quests, and offer one quest per distinct finding. Each quest identifies the conflicting statements, cites both source documents, and suggests which document owns the rule. Record a clean outcome in the travel when there are no findings.
4. **Verify and close out.** Check the travel and any quest links, verify the run branch carries only the travel and quests, and confirm one PR into main with the documented merge-commit requirement. Record the outcome and any workflow gaps discovered during campaign oversight. Follow the project verification and encounter approval gates.

## Success conditions

- The enabled definition is integrated before its worktree is set up.
- A real run from the worktree produces a travel and, where applicable, deduplicated evidence-backed quests.
- The run publishes exactly one pull request containing only that travel and its quests.
- The read-only scope leaves product code, tests, and documentation free of run changes.
