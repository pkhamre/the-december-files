# Case #06 — Official solution

The configured readiness probe checks `/healthz`, which returns 200 even when the application cannot serve `/v1/orders`. Readiness should reflect whether the instance can accept traffic. Test relevant dependencies in a way that avoids cascading removal of otherwise useful endpoints. Fixing routing does not repair the database dependency.

[Back to the case](README.md) · [Evidence](README.md#evidence)
