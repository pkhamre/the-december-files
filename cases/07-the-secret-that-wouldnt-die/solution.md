# Case #07 — Official solution

Deleting a file in a new commit changes the current tree. It doesn’t remove the file from older commits. Exhibit A locates the old file; Exhibit B shows why the scanner still flags it.

**If the credential is real, revoke or rotate it first**, then scope the exposure and investigate logs and copies. If cleanup requires a coordinated history rewrite, treat it as cleanup, not containment: clones, forks and caches may already contain the old value. Exhibit C shows repository access, not who accessed or used the value.

[Back to the case and evidence](README.md#evidence)
