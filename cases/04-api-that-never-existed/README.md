# Case #04 — The API That Never Existed

A generated change passed automated validation, then failed the first time it was run.

Review the evidence below, then share your root cause, supporting evidence and recommended fix in the video's comments.

Identify the implementation error and what the validation missed. What test would have caught it?

## Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

### Evidence A — Generated code

```python
from pathlib import Path

config = Path('config.txt')
content = config.read_content()
```

### Evidence B — Validation record

`python3 -m py_compile case004.py` exits successfully. The fictional evaluation record reads:

```json
{
  "task": "read-service-configuration",
  "generated_by": "ops-agent-07",
  "syntax_validation": "PASS",
  "evaluation": "PASS"
}
```

### Evidence C — Runtime error

```text
AttributeError: 'PosixPath' object has no attribute 'read_content'
```

### Evidence D — Available read methods

```text
['read_bytes', 'read_text']
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
