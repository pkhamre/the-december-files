# Case #12 — The Query That Took Forever

A PostgreSQL lookup that used to be fast now scans the table. The query still returns the same row.

## Your assignment

What changed between the plans, and what would you verify before restoring the old behavior? Share your reasoning in the episode’s comments.

## Evidence

### A — Same lookup in both captures

```sql
SELECT payload FROM events WHERE event_key = 4242;
```

### B — Plans (illustrative excerpts)

```text
Earlier: Index Scan using events_event_key_idx on events
Current: Seq Scan on events
         Filter: (event_key = 4242)
         Rows Removed by Filter: 49999
```

### C — Index inventory and migration record (fictional)

```text
Earlier indexes: events_pkey, events_event_key_idx
Current indexes: events_pkey

change_ref: CHG-1224
actor: ops-agent-07
category: cost-optimization
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
