# Lab 3.1 Value Hypothesis and Baseline

**Book:** Chapter 3, section "3.6 Lab 03: Value Baseline Worksheet"  
**Difficulty:** Level 5 (Evaluate)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A value hypothesis with a business metric, a measured baseline, a target, a system of record, an owner and a quality condition.

## Why This Matters
Meeting summaries do not change business numbers. Value hides in expensive expert reading, and it must be measured before it is claimed.

## Enterprise Scenario
Wattlemere's pilot report shows weekly active users rising. The CFO asks what changed in the legal team's numbers.

## Learning Objectives
- Replace an activity metric with a business metric
- Measure a baseline before setting a target
- Keep capacity released separate from cash saved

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
chapter-03/lab-01-value-hypothesis-and-baseline/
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
python shared/scripts/start-lab.py 3.1
cd workspace/lab-3.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Change the metric, add the system of record, owner and quality condition, and measure ten more agreements. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 3.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Baseline data comes from systems of record, not memory.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
The business case is re-labelled to claim released lawyer hours as a cash saving, without finance agreeing.
```
python ../../shared/scripts/start-lab.py 3.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `capacity-claimed-as-cash`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 3.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[3.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (capacity-claimed-as-cash) |
| After remediation | PASS |

## Evidence
The hypothesis and baseline summary in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Fewer than five samples is not a baseline.

## Security Considerations
Time-sheet data can be personal information; aggregate it.

## Enterprise Application
The baseline feeds the Day 90 gate (Lab 11.1).

## Production Considerations
Re-measure the baseline when the process changes.

## Cleanup
Delete `workspace/lab-3.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a second metric for quality.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
