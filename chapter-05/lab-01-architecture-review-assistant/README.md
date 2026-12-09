# Lab 5.1 Architecture Review Assistant

**Book:** Chapter 5, section "5.6 Lab 05: Architecture Review Assistant"  
**Difficulty:** Level 2 (Build)  
**Effort:** 60 minutes (local) / 90 minutes (with optional live probe)  
**Execution paths:** Local (default, synthetic data, no API key); optional live probe against Claude (CLOUD VALIDATION REQUIRED)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
The smallest working instance of the Long-Context Enterprise Architecture: a synthetic architecture document and standard go through a mock pipeline that binds every citation to source and produces an architecture note with uncertainty flags and a reviewer sign-off.

## Why This Matters
A finding that cites a paragraph that does not exist is worse than no finding. Citation binding and uncertainty flags are the controls that make the pipeline defensible.

## Enterprise Scenario
Wattlemere's architects review customer-facing designs against a cloud security standard. The pipeline must say what it found, where, and what it is unsure about.

## Learning Objectives
- Bind every finding to a real document paragraph and standard clause
- Keep uncertainty flags visible
- Route the note to a named reviewer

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
chapter-05/lab-01-architecture-review-assistant/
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
python shared/scripts/start-lab.py 5.1
cd workspace/lab-5.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Enable citation binding and name the reviewer. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 5.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Run `python ../../shared/scripts/live_probe.py 5.1` only if you want the optional live probe (CLOUD VALIDATION REQUIRED); see docs/live-mode-and-cost.md.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
To make the note 'cleaner' for executives, someone turns off uncertainty flags, so silent gaps look like completeness.
```
python ../../shared/scripts/start-lab.py 5.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `uncertainty-suppressed`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 5.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[5.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (uncertainty-suppressed) |
| After remediation | PASS |

## Evidence
report.md, result.json and architecture-note.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Mock findings are fixture behaviour, not model quality.

## Security Considerations
Live mode sends the synthetic inputs to your chosen channel; never real designs before the data path is approved.

## Enterprise Application
The pattern scales to contract, policy and code review.

## Production Considerations
Log mode, model and channel for every run.

## Cleanup
Delete `workspace/lab-5.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a coverage check for clauses the standard has but the note never mentions.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09); live probe CLOUD VALIDATION REQUIRED
