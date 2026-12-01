# Case #06 — The Healthy but Broken Pod

Kubernetes reports the Northstar API pod as Ready. The customer endpoint returns an error.

Review the evidence below, then share your root cause, supporting evidence and recommended fix in the video's comments.

Why does Kubernetes report the pod as Ready? What would you change about the check, and what would remain broken?

## Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

### Evidence A — Pod state

```text
NAME              READY   STATUS    RESTARTS
polaris-api-...   1/1     Running   0
```

### Evidence B — Health endpoint

```http
HTTP/1.0 200 OK

OK
```

### Evidence C — Orders endpoint

```http
HTTP/1.0 503 Service Unavailable

Database unavailable
```

### Evidence D — Deployment excerpt

```json
{
  "annotations": {"northstar.example/managed-by":"ops-agent-07"},
  "readinessProbe": {
    "httpGet": {"path":"/healthz","port":8000},
    "periodSeconds": 5
  }
}
```

## Resources

[Official solution](solution.md)

[Back to the Evidence Board](../../README.md#evidence-board)
