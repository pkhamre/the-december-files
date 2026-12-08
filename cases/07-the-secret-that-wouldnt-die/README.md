# Case #07 — The Secret That Wouldn’t Die

An engineer removes an integration settings file in a new commit. The current branch no longer contains the file, but a repository scan still flags it.

## Your assignment

Why is the scanner still finding the credential, and what should the team do first if it was real? Share your reasoning in the episode’s comments.

## Evidence

### A — Branch snapshots

```text
Latest commit:   Remove integration settings
Previous commit: Add fictional integration settings

Latest tree:   README.md
Previous tree: README.md, demo.env
```

### B — Scanner finding (fictional)

```text
file: demo.env
finding: credential-like value
value: NOT_A_REAL_CREDENTIAL
location: previous commit
status: open
```

### C — Repository access record (fictional)

```text
repository: northstar/infrastructure
actor: ops-agent-07
operation: read
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
