# Incident Runbook (synthetic worked example)

## Triggers

Tool-call volume over 200 per hour; spend over AUD 50 per hour; any NEVER-action attempt; unauthorised recipient domain.

## Kill Switch Steps

1. Open the agent record in ITSM. 2. Revoke the agent's role or rotate its key using the documented procedure. 3. Confirm calls have stopped. 4. Page the technical owner.

## Authority

The L1 responder may stop this agent without manager approval. They may not stop the shared platform.

## Tabletop Result

| Time | Event |
|---|---|
| 02:14 | anomalous tool-call volume begins |
| 02:15 | alert received by L1 |
| 02:16 | runbook opened in ITSM |
| 02:17 | agent stopped |
| 02:40 | technical owner online, logs preserved |
| 08:30 | business owner decides restart after fix |

Result: PASS. Alert to stop: 2 minutes (target 5). Shared platform stopped: no.
