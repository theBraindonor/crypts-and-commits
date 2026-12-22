---
archived: true
created_by: John Hoff
created_on: '2026-12-22T20:56:50Z'
name: documentation-consistency-20261222T205650Z
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
updated_by: John Hoff
updated_on: '2026-12-22T20:58:52Z'
wanderer: documentation-consistency
---

# Travel: documentation-consistency-20261222T205650Z

## Log

### Started - 2026-12-22T20:56:50Z - John Hoff

Started run at e2f3f96 after fast-forwarding to origin/main. No open pull request from this branch and no commits the merge target lacks.

### Progress - 2026-12-22T20:58:16Z - John Hoff

Compared the guides and templates. A line diff shows that paragraphs carried in both planning-workflow.md and development-workflow.md are identical apart from phase-specific text. wanderer-guide.md agrees with both wanderer templates on authorization, stop conditions, run steps, quest rules and integration; the Claude and Codex templates differ only in host-specific text. The findings of q001, q002 and q003 no longer reproduce and are pinned by tests in test_skills.py. Three new candidates, none covered by those tests: (1) the disclosure ladder's Go deeper step omits the Wanderer Guide in both phase guides and both world-manager templates; (2) the Wanderer Guide requires a definition to be integrated before worktree setup, but neither its setup steps nor either wanderer template says so; (3) two relative pointers in planning-workflow.md point at text that is not above them. Duplicate check: archive-inclusive quest searches for "disclosure ladder", "locks above", "worktree", "wanderer guide" and "merge target" returned only q001-q003, which cover different findings.

### Progress - 2026-12-22T20:58:52Z - John Hoff

Run complete. Quests offered: q014-disclosure-ladder-omits-wanderer-guide, q015-wanderer-setup-steps-omit-integration-precondition, q016-planning-guide-relative-pointers-miss-their-targets. Duplicates found: none. Cleanup: nothing to restore; only this travel and the three quests changed. The q015 failure scenario was derived from the text, not executed. Not run: the test suite (this run used read-only inspection of the tests). Not covered: tool-reference.md, migration-guide.md and the campaign-manager and world-planner templates were not compared, because they are outside this wanderer's Process.
