# Case #02 — The Function That Remembers

Three calls to a Python report function are supposed to produce independent reports. Instead, the later reports include earlier results.

Review the evidence below, then share your root cause, supporting evidence and recommended fix in the video's comments.

What state is shared across calls? Explain when Python creates it and how to make independent calls independent again.

## Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

### Evidence A — Intended output

```text
['api']
['worker']
['auth']
```

### Evidence B — Observed output

```text
['api']
['api', 'worker']
['api', 'worker', 'auth']
```

### Evidence C — Function and calls

```python
def create_report(service, findings=[]):
    findings.append(service)
    return findings

print(create_report('api'))
print(create_report('worker'))
print(create_report('auth'))
```

## Resources

[Official solution](solution.md) · [Runnable Python example](demo/case02.py)

[Back to the Evidence Board](../../README.md#evidence-board)
