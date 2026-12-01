# Case #05 — The Vanishing Commit

A developer remembers committing a replica-count change, but it does not appear in the current file or branch log.

Review the evidence below, then share your root cause, supporting evidence and recommended fix in the video's comments.

What moved the branch? Is the commit still recoverable, and how would you preserve it without rewriting other changes?

## Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

### Evidence A — Current configuration

```yaml
change_ref: CHG-1224
```

### Evidence B — Current branch history

```text
a3f21a0 Register approved operational change
7ce011a Initial repository
```

### Evidence C — Working tree

`git status --short` produces no output.

### Evidence D — Local reference history

```text
a3f21a0 HEAD@{0}: reset: moving to HEAD~1
b94cd37 HEAD@{1}: commit: Configure deployment capacity
a3f21a0 HEAD@{2}: commit: Register approved operational change
7ce011a HEAD@{3}: commit (initial): Initial repository
```

The short hashes here are illustrative.

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
