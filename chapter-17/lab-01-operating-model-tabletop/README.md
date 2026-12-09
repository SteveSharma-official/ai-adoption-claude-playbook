# Lab 17.1 Operating Model Tabletop

**Book:** Chapter 17, section "17.2 Designing the Kill Switch and Escalation Runbook"  
**Difficulty:** Level 7 (Deploy)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
An operating model with named business and technical owners per agent, kill-switch steps the service desk can follow, a five-minute 2 a.m. tabletop, and pinned model identifiers for vendor change control.

## Why This Matters
Who owns the agent at 2 a.m.? If the service desk cannot stop it, it is an orphan. If the model changes silently, the scorecard no longer describes what is running.

## Enterprise Scenario
At 2:14 a.m. Wattlemere's contract agent loops on a poisoned document and starts hammering an external API.

## Learning Objectives
- Name owners for every agent
- Stop one agent in five minutes without stopping the platform
- Pin model identifiers

## Prerequisites
- Python 3.11 or later and `python -m pip install -r requirements.txt` from the repository root
- Lab 0.1 completed (you know how to read an evidence pack)
- The book section above read first: the lab tests the decision, not the reading

## Architecture
Your inputs live in `config.yaml`. Overlays add numbered patch files (`patch-10` solution, `patch-20` break) that are merged in order, so each change is visible and reviewable. A shared engine in `shared/playbook/` applies the checks and writes evidence. The local path never calls Claude.
```
config.yaml + patch-*.yaml  -->  run.py  -->  shared/playbook engine  -->  evidence/result.json, report.md, manifest.json
```

## Repository Structure
```
chapter-17/lab-01-operating-model-tabletop/
  README.md
  lab.json
  starter/
    config.yaml
    run.py
  solution/
    patch-10-solution.yaml
    REMOVE.txt
  lab-changes/
    patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
From the repository root:
```
python shared/scripts/start-lab.py 17.1
cd workspace/lab-17.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Name AGT-002's owner, write its kill steps, pin its model and rerun the tabletop. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 17.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
The kill switch revokes one agent's identity only.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A platform change routes AGT-002's kill switch to the shared Claude gateway, so stopping it would stop every agent.
```
python ../../shared/scripts/start-lab.py 17.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `kill-switch-scope`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 17.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[17.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (kill-switch-scope) |
| After remediation | PASS |

## Evidence
The agent table and tabletop timeline in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Assigning ownership to the platform team that provisioned the environment.

## Security Considerations
Run tabletops at 2 p.m. pretending it is 2 a.m.

## Enterprise Application
Agents join the service catalogue like any other production service.

## Production Considerations
Every new agent passes the 2 a.m. test before go-live.

## Cleanup
Delete `workspace/lab-17.1`. No cloud resources are created by the local lab.

## Further Challenge
Add supplier incident notification terms.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
