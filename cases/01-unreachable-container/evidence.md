# Case #01 — Evidence

These are exhibits from a fictional incident. Output is condensed for the investigation.

## Evidence A — Podman container status

```text
NAMES         STATUS   PORTS
polaris-api   Up       127.0.0.1:8080->8000/tcp
```

## Evidence B — Host connection test

A request to `http://127.0.0.1:8080/` connects but fails before receiving an HTTP response:

```text
curl: (56) Recv failure: Connection reset by peer
```

## Evidence C — Container labels

```json
{"com.northstar.managed-by":"ops-agent-07"}
```

## Evidence D — Application logs

```text
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```
