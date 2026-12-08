# Case #08 — Official solution

By default Bash uses the last command’s status for a pipeline. Here the collector returned 42 and the formatter returned 0, so checking the pipeline alone reported success. The partial output proves the formatter got data; it doesn’t prove the collector finished.

Enable Bash’s `set -o pipefail` before running the pipeline and explicitly handle a nonzero status. With `pipefail`, the pipeline returns the rightmost nonzero stage status, or zero when all stages succeed. If you need attribution, capture `${PIPESTATUS[@]}` immediately after the pipeline.

[Back to the case and evidence](README.md#evidence)
