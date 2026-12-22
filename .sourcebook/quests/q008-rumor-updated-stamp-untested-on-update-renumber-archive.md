---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:35Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:41Z'
name: q008-rumor-updated-stamp-untested-on-update-renumber-archive
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: 'No test checks that updating, renumbering or archiving a rumor refreshes
  updated_by and updated_on: removing the stamp from any one of the three operations
  passes the full suite.'
updated_by: John Hoff
updated_on: '2026-12-22T15:50:41Z'
wanderer: mutation-testing
---

# Updated stamps on rumor edits are untested

Module: `cac.core.rumor`. Functions: `_save` (used by `update_rumor`), `renumber` and `archive_rumor`.

## Mutants

Each removes one `stamp_updated` call. Surrounding lines are included because the call occurs more than once in the module.

1. `_save`
   - Original:
     ```python
         frontmatter_utils.stamp_updated(post, root)
         frontmatter_utils.write_post(root, path, post)
         return path


     def update_rumor
     ```
   - Replacement:
     ```python
         frontmatter_utils.write_post(root, path, post)
         return path


     def update_rumor
     ```
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).
2. `renumber`
   - Original:
     ```python
     post["name"] = new_name
         frontmatter_utils.stamp_updated(post, root)
     ```
   - Replacement: `post["name"] = new_name`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).
3. `archive_rumor`
   - Original:
     ```python
     post["archived"] = True
         frontmatter_utils.stamp_updated(post, root)
     ```
   - Replacement: `post["archived"] = True`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

The record would keep its old `updated_by` and `updated_on` after an edit, renumbering or archival, so it would misreport who last changed it and when. Search results show the same `updated_on`.

## Check a new test should make

For each operation, make the current time and Git user differ from those at creation (for example by patching `frontmatter_utils.utcnow` and `git_utils.current_git_user`), run it, and assert that `updated_on` and `updated_by` hold the new values. Changing the time matters: stamps have one-second precision, so a quick test could otherwise compare equal values.
