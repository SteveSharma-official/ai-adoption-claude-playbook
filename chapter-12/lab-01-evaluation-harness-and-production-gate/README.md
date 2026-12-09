# Lab 12.1 Evaluation Harness and Production Gate

**Book:** Chapter 12, section "12.3 The Production Readiness Gate"  
**Difficulty:** Level 5 (Evaluate)  
**Effort:** 90 minutes  
**Execution paths:** Local (default, synthetic data, no API key); optional live probe against Claude (CLOUD VALIDATION REQUIRED)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
An evaluation harness over a gold set (standard, edge and adversarial items) with targets set before testing, and a production gate decision that cannot rest on mock evidence.

## Why This Matters
The vibe check is not evidence. A production gate needs measured accuracy, citation match and adversarial resilience against targets agreed in advance.

## Enterprise Scenario
Wattlemere's team demoed five good answers and asked for production approval.

## Learning Objectives
- Include adversarial items
- Set targets before testing
- Never record GO on mock predictions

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
chapter-12/lab-01-evaluation-harness-and-production-gate/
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
python shared/scripts/start-lab.py 12.1
cd workspace/lab-12.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Add the adversarial set and confirm targets were agreed before testing. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 12.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Run `python ../../shared/scripts/live_probe.py 12.1` for the optional live run (CLOUD VALIDATION REQUIRED) before any GO.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
The scorecard looks green, so the project lead records GO, although every prediction came from the mock fixture.
```
python ../../shared/scripts/start-lab.py 12.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `mock-evidence-for-go`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 12.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[12.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (mock-evidence-for-go) |
| After remediation | PASS |

## Evidence
The scorecard and item table in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Silent fields invite fabrication; include them in the gold set.

## Security Considerations
Adversarial items include an injection attempt.

## Enterprise Application
The gate pack goes to the production readiness board.

## Production Considerations
Re-run on every model, prompt or channel change.

## Cleanup
Delete `workspace/lab-12.1`. No cloud resources are created by the local lab.

## Further Challenge
Add reviewer agreement to the gate.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09); live probe CLOUD VALIDATION REQUIRED
