# Case #03 — The Missing Disk Space

An engineer deleted a large log on a nearly full Linux filesystem. The directory looks almost empty, but the expected space did not come back.

Review the evidence below, then share your root cause, supporting evidence and recommended fix in the video's comments.

Explain the discrepancy and propose a way to recover the space without rebooting.

## Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

### Evidence A — Filesystem usage

The `df -h /mnt/case003` result still shows roughly 180 MiB of file data plus filesystem overhead in use.

### Evidence B — Visible directory usage

`du -sh /mnt/case003` reports little visible data. The old log is absent in the directory listing.

### Evidence C — Open files excerpt

```text
python3  ...  /mnt/case003/remediation.log (deleted)
```

### Evidence D — Owning process

The process command line identifies `remediation-worker.py`.

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
