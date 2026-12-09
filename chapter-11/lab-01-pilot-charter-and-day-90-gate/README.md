# Lab 11.1 Pilot Charter and the Day 90 Gate

**Book:** Chapter 11, section "11.4 The Day 90 Gate"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A Day 90 gate that computes Go, Extend or Stop from baseline, pilot metrics, targets and stop criteria, and fails when the declared decision does not follow from the evidence.

## Why This Matters
The never-ending pilot is a decision nobody wanted to make. Ninety days and a defined gate force it.

## Enterprise Scenario
Wattlemere's pilot team wants to declare success. There is no baseline to compare against.

## Learning Objectives
- Measure a baseline in days 1 to 30
- Set stop criteria before the pilot
- Let the evidence decide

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
chapter-11/lab-01-pilot-charter-and-day-90-gate/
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
python shared/scripts/start-lab.py 11.1
cd workspace/lab-11.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Add the measured baseline. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 11.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Any stop criterion breach forces Stop.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
In week eleven a fabricated liability clause reaches a business owner, but the team still wants to declare Go.
```
python ../../shared/scripts/start-lab.py 11.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `stop-criterion-breached`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 11.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[11.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (stop-criterion-breached) |
| After remediation | PASS |

## Evidence
The gate calculation in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Extending twice is not a decision.

## Security Considerations
Stop criteria include safety events, not only metrics.

## Enterprise Application
The executive committee signs the gate decision.

## Production Considerations
Archive the gate pack with the production decision.

## Cleanup
Delete `workspace/lab-11.1`. No cloud resources are created by the local lab.

## Further Challenge
Add cost per agreement to the gate.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
