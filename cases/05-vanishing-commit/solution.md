# Case #05 — Official solution

The reset moved the branch back to the previous commit. The reflog shows `Configure deployment capacity` at `HEAD@{1}` in this snapshot. Inspect that entry and create a recovery branch at the verified hash while Git still retains the object. Cherry-pick onto a target branch only after reviewing the recovered change.

[Back to the case](README.md) · [Evidence](README.md#evidence)
