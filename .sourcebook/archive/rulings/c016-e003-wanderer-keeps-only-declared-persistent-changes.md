---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T03:58:42Z'
encounter: e003-wanderer-skill
history:
- action: note
  by: John Hoff
  message: The integrated Wanderer Guide and both wanderer skill flavors already require
    cleanup and verification before committing, with persistent edits limited to the
    paths declared in Changes Allowed.
  'on': '2026-12-21T05:28:20Z'
name: c016-e003-wanderer-keeps-only-declared-persistent-changes
origin: John Hoff (developer), c016/e003 drafting
resolution: The integrated Wanderer Guide and both wanderer skill flavors already
  require cleanup and verification before committing, with persistent edits limited
  to the paths declared in Changes Allowed.
status: noted
summary: A wanderer run commits code only where its Changes Allowed section explicitly
  says the change persists, and only within the paths it names. Every other working
  change (e.g. temporary mutations) is reverted before commit, and the run verifies
  the tree holds nothing else, so PRs normally carry only sourcebook changes.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:26Z'
---

## Decision

When a wanderer's Changes Allowed lets it touch code, the run commits and pushes only the changes that section explicitly says persist, and only within the paths it names. Every other working change is reverted before commit, for example a temporary mutation made while mutation testing. Before committing, the run checks with `git status` and `git diff --stat` that only sourcebook changes (the travel and quests) and permitted persistent paths remain.

## Context

b016 makes "findings, not code" the default. Some wanderers, such as mutation testing (b017), must change code temporarily to do their work.

Rejected alternatives:
- Always committing only sourcebook changes. This was rejected as too rigid for wanderers allowed declared persistent edits.
- Committing everything Changes Allowed permits, with no distinction between keeping and reverting.

## Consequences

The wanderer skill and wanderer-guide state a keep/revert cleanup step before commit. Changes Allowed text has to say explicitly which changes persist.
