# Case #03 — Official solution

Removing a directory entry does not reclaim the blocks while the process still holds the file open. Evidence C identifies the unlinked but open log; Evidence D identifies the owner. Have the worker reopen or close its logs, or restart only the affected service when safe. Check `df` afterwards.

[Back to the case](README.md) · [Evidence](README.md#evidence)
