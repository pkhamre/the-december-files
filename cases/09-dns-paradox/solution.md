# Case #09 — Official solution

Resolver A cached the old record at 10:00 with a 300-second TTL. By 10:02, 120 seconds have passed and the remaining TTL is 180 seconds. It can serve that cached answer until **10:05 UTC** in this reconstruction. Resolver B had no old cached answer and learned the new record. The authoritative change doesn’t invalidate existing caches.

Confirm the authoritative answer and watch the recursive resolver’s TTL decline. Before a planned cutover, lower the TTL far enough in advance for the previous TTL to expire. Actual behavior can differ if a resolver is configured to serve stale answers or a client maintains its own cache.

[Back to the case and evidence](README.md#evidence)
