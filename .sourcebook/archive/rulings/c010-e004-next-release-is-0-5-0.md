---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T01:19:57Z'
encounter: e004-mcp-launcher-upgrade-docs
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: release numbering is not lore; the migration
    guide already uses 0.5.0. No record change needed.'
  'on': '2026-12-20T02:36:44Z'
name: c010-e004-next-release-is-0-5-0
origin: Developer (John Hoff), c010/e004 draft discussion, 2026-12-19
resolution: 'Planning session 2026-12-19: release numbering is not lore; the migration
  guide already uses 0.5.0. No record change needed.'
status: noted
summary: The next release is 0.5.0. Documentation may use that number now, e.g. the
  migration guide's "Upgrading from 0.4.0 to 0.5.0" section, rather than an "unreleased"
  placeholder; the release tag and publication will use 0.5.0.
updated_by: John Hoff
updated_on: '2026-12-20T02:36:57Z'
---

## Decision

The next release of crypts-and-commits is **0.5.0**. Documentation written now uses that number: for example, the migration guide's version-specific section is headed `Upgrading from 0.4.0 to 0.5.0`, not an "unreleased" placeholder. When the developer cuts the release tag and publishes, the version will be 0.5.0.

## Context

e004's draft labeled the migration-guide section "next release (unreleased)" because no number had been chosen and the package still declares 0.4.0. The developer settled the number.

## Consequences

- e004 uses 0.5.0 in the migration-guide heading and text.
- This ruling does not change the package version in `pyproject.toml`, or the CHANGELOG's `[Unreleased]` heading. Both are release-time steps for the developer.
