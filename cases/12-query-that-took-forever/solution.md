# Case #12 — Official solution

The index on `event_key` was removed. Exhibit C confirms it is absent; Exhibit B shows the resulting sequential scan and filter. The remaining primary key is on a different column. A sequential scan alone wouldn’t establish that an index was dropped, since PostgreSQL can choose one even when an index exists.

Check the migration, table statistics, and query workload. Test restoring the index in a representative environment and compare the plans and buffers. Account for index storage and write cost, and plan the production migration for minimal disruption before applying it.

[Back to the case and evidence](README.md#evidence)
