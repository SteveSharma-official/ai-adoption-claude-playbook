# Lab 9.1 Process Discovery

**Book:** Chapter 9, section "9.4 The Selection Decision"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A discovery canvas scoring four candidate processes, a record of shadow steps, and a selection that favours deep-work value over visibility.

## Why This Matters
The obvious process is rarely the valuable one. Meeting summaries are visible; contract first reads are expensive.

## Enterprise Scenario
Wattlemere's executive team wants AI meeting summaries first because everyone will see them.

## Learning Objectives
- Score candidates on the canvas
- Record at least one shadow step
- Select an eligible process with a named reviewer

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
chapter-09/lab-01-process-discovery/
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
python shared/scripts/start-lab.py 9.1
cd workspace/lab-9.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Select P1 and record the shadow steps found in interviews. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 9.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
A process without a named reviewer is not eligible.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
The senior lawyer who would review the pilot leaves, and nobody is named in their place.
```
python ../../shared/scripts/start-lab.py 9.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `selected-not-eligible`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 9.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[9.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (selected-not-eligible) |
| After remediation | PASS |

## Evidence
The canvas and shadow steps in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Choosing for visibility rather than value.

## Security Considerations
Interview notes may contain personal information; summarise.

## Enterprise Application
The selection feeds the pilot charter.

## Production Considerations
Revisit the canvas each quarter.

## Cleanup
Delete `workspace/lab-9.1`. No cloud resources are created by the local lab.

## Further Challenge
Weight the canvas for your own priorities.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
