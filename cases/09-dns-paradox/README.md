# Case #09 — The DNS Paradox

Two DNS resolvers return different IP addresses for the same Northstar hostname. Both replies are successful.

## Your assignment

Can both resolvers be behaving correctly, and when should Resolver A stop serving its old cached answer in this example? Share your reasoning in the episode’s comments.

## Evidence

### A — A-record replies at 10:02 UTC (fictional)

```text
Resolver A:     api.northstar.example.  180  IN A  192.0.2.10
Resolver B:     api.northstar.example.  300  IN A  192.0.2.20
Authoritative:  api.northstar.example.  300  IN A  192.0.2.20
```

### B — Timeline (UTC)

```text
10:00  Resolver A first receives the .10 address with TTL 300 seconds.
10:01  The authoritative record changes to .20.
10:02  Resolver B performs its first lookup after the change.
```

### C — Change record (fictional)

```text
category: automated infrastructure maintenance
record: api.northstar.example. A
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
