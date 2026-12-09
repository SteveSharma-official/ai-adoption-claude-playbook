# Lab 13.1 Financial Services Regulator Gate

**Book:** Chapter 13, section "13.2 The Customer Detriment Line"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A customer detriment matrix that keeps high-detriment outcomes with an accountable officer, an explainability record that can reconstruct any decision, and a CPS 230 service-provider check.

## Why This Matters
When APRA or ASIC asks why, a raw log is not an answer. The record must show what the AI produced, what the officer checked and why they decided.

## Enterprise Scenario
Wattlemere's banking division lets Claude recommend hardship outcomes that staff approve in bulk.

## Learning Objectives
- Draw the customer detriment line
- Capture officer reasons in their own words
- Assess the AI provider under CPS 230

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
chapter-13/lab-01-fs-regulator-gate/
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
python shared/scripts/start-lab.py 13.1
cd workspace/lab-13.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Return hardship decisions to human authority and complete the record fields. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 13.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Records are immutable and access-controlled (CPS 234).
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A form redesign drops the free-text officer reasons field to save time.
```
python ../../shared/scripts/start-lab.py 13.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `explainability-gap`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 13.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[13.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (explainability-gap) |
| After remediation | PASS |

## Evidence
The matrix in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Bulk approval is automation in disguise.

## Security Considerations
Customer data stays synthetic in the lab.

## Enterprise Application
The record design is approved by credit risk.

## Production Considerations
Sample records monthly for reconstruction tests.

## Cleanup
Delete `workspace/lab-13.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a complaints-linkage field.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
