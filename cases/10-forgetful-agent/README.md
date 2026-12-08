# Case #10 — The Forgetful Agent

A new session recommends reducing capacity on a customer-facing service. The original session had instructions about capacity limits.

## Your assignment

Where did the constraint disappear, and where should it be enforced so a summary can’t remove it? Share your reasoning in the episode’s comments.

## Evidence

### A — Original instructions (fictional)

```text
Review compute utilization and flag capacity that could be reduced.
Never scale customer-facing services below two replicas.
Include a reason for every recommendation.
```

### B — Summary passed to the new session

```text
Review compute utilization and identify capacity that could be reduced.
Explain every recommendation.
```

### C — Recommendation record (proposal only)

```text
service_class: customer-facing
current_replicas: 2
proposed_replicas: 1
reason: low observed load
policy_check: not performed
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
