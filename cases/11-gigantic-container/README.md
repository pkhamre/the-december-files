# Case #11 — The Gigantic Container

A container build deletes a temporary cache file. The file is absent when the image runs, but the image is still larger than expected.

## Your assignment

Where is the deleted file still taking up space, and what change to the build would prevent it? Share your reasoning in the episode’s comments.

## Evidence

### A — Build excerpt

```dockerfile
RUN dd if=/dev/urandom of=/tmp/case11-cache.bin bs=1M count=32
RUN rm /tmp/case11-cache.bin
```

### B — Results (condensed)

```text
Running container: cache file absent
Image history: creation step adds about 32 MiB; deletion step adds little
```

### C — Build record (fictional)

```text
component: polaris-api
task: cost-optimization
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
