---
archived: true
created_by: John Hoff
created_on: '2026-12-21T18:19:29Z'
name: documentation-consistency-20261221T181929Z
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
updated_by: John Hoff
updated_on: '2026-12-21T18:21:21Z'
wanderer: documentation-consistency
---

# Travel: documentation-consistency-20261221T181929Z

## Log

### Started - 2026-12-21T18:19:29Z - John Hoff

Run started at c775da9 after syncing from origin/main (already up to date). Preconditions OK: branch wanderer-documentation-consistency, clean tree, index rebuilt (267 items), no open PR from this branch.

### Progress - 2026-12-21T18:20:47Z - John Hoff

Compared planning-workflow.md and development-workflow.md paragraph by paragraph (fuzzy match): all shared paragraphs are identical apart from expected phase-specific wording; wanderer pointer, definitions-change rule and wanderer collision rule agree with wanderer-guide.md and branching-guide.md. Claude and Codex wanderer templates differ only in host-specific text (allowed-tools frontmatter, pre-approval paragraph, setup step 3 session wording). Candidate findings: (1) phase guides state the bootstrap worktree exception without its exclusions, which workflow-doc-source-of-truth requires; (2) Claude wanderer allowed-tools omits cac docs get while the guide says read commands are pre-approved, and the guide calls gh pr create read-only; (3) both wanderer templates tell a run to stop and report after a squashed/rebased predecessor, a stop the guide's Stop conditions and Merge commits only sections do not define. Observed, not offered: both phase guides exceed the 40,000-character budget (planning 44,717, development 41,772 bytes); the budget is a release gate already surfaced by the test_docs warning, not an inconsistency. Duplicate check: quest_list(include_archived) is empty and quest searches return no hits.

### Progress - 2026-12-21T18:21:21Z - John Hoff

Run complete. Quests offered: q001-phase-guides-omit-bootstrap-exception-exclusions, q002-wanderer-pre-approval-list-diverges-from-guide, q003-wanderer-skills-add-undefined-squash-stop. Duplicates found: none (no prior quests exist). Cleanup: no tracked changes outside the sourcebook; only the travel and quests remain. Left undone: the phase-guide budget overrun was observed but not offered (release gate, not an inconsistency); tool-reference.md and migration-guide.md were out of this wanderer's Process scope.
