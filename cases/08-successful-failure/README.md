# Case #08 — The Successful Failure

An automated snapshot job writes an error to the terminal. Its report still says `evaluation: PASS`.

## Your assignment

Where did the failure status go, and how would you make the job report it correctly? Share your reasoning in the episode’s comments.

## Evidence

### A — Job source excerpt

```bash
collect_snapshot | format_snapshot
status=$?
```

### B — Job run (abridged)

```text
collector: snapshot incomplete
[snapshot] partial snapshot
stage statuses: 42 0
pipeline status: 0
evaluation: PASS
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
