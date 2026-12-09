# Lab 8.1 Security Control Catalogue and Kill Switch

**Book:** Chapter 8, section "8.5 The Control Catalogue and Evidence Index"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 90 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A control catalogue mapping OWASP ASI01 to ASI10 to Claude-side mechanisms and enterprise controls with evidence, and a simulated runaway loop that bounds must stop.

## Why This Matters
The CISO's 48-hour decision rests on evidence, not assurances. A loop with no bounds runs until a human notices.

## Enterprise Scenario
Wattlemere's CISO has two days to approve production access for the contract agent.

## Learning Objectives
- Map all ten ASI threats
- Attach evidence to every control
- Bound the loop and scope the kill switch to one agent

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
chapter-08/lab-01-security-control-catalogue-and-kill-switch/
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
python shared/scripts/start-lab.py 8.1
cd workspace/lab-8.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Add ASI05 and ASI07 and set step, rate and spend limits. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 8.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
The kill switch revokes one agent's identity, never the shared platform.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
To make the kill switch 'simple', operations wire it to stop the whole Claude platform rather than the failing agent.
```
python ../../shared/scripts/start-lab.py 8.1 --apply lab-changes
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
python ../../shared/scripts/start-lab.py 8.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[8.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (kill-switch-scope) |
| After remediation | PASS |

## Evidence
The control catalogue and kill-switch result in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- 'Not applicable' still needs a re-assessment trigger.

## Security Considerations
Test the kill switch in a sandbox.

## Enterprise Application
The catalogue becomes Appendix G for your organisation.

## Production Considerations
Re-test the kill switch every 90 days.

## Cleanup
Delete `workspace/lab-8.1`. No cloud resources are created by the local lab.

## Further Challenge
Add alerting latency to the test.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
