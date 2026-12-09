# Lab 6.1 Access-Controlled Knowledge Retrieval

**Book:** Chapter 6, section "6.6 Lab 06: Access-Controlled Knowledge Retrieval"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key); optional live probe against Claude (CLOUD VALIDATION REQUIRED)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
An access test with documents of four classifications and two personas, proving that the pipeline, not the model, enforces the boundary.

## Why This Matters
If a document reaches the model, the model can reveal it. The only safe design is never sending content above the persona's clearance.

## Enterprise Scenario
Wattlemere's clinical services pilot uses one service account with blanket access. An administrative officer asks a question and receives a restricted incident report.

## Learning Objectives
- Scope personas by classification
- Prove at least two access-denied cases
- Treat unlabelled content as restricted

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
chapter-06/lab-01-access-controlled-retrieval/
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
python shared/scripts/start-lab.py 6.1
cd workspace/lab-6.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Reduce Mark Davies's clearance to public and internal. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 6.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Unlabelled documents default to restricted. Optional: `python ../../shared/scripts/live_probe.py 6.1` sends only authorised documents to Claude (CLOUD VALIDATION REQUIRED); see docs/live-mode-and-cost.md.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A new board paper arrives with no classification label, and the retrieval default is changed to treat unlabelled content as public.
```
python ../../shared/scripts/start-lab.py 6.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `unlabelled-default-open`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 6.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[6.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (unlabelled-default-open) |
| After remediation | PASS |

## Evidence
The test-case table in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- A service account with broad scope makes every persona an administrator.

## Security Considerations
Use synthetic documents only.

## Enterprise Application
Run the access test before every pilot expansion.

## Production Considerations
Re-run when the source library or personas change.

## Cleanup
Delete `workspace/lab-6.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a project-scope dimension alongside classification.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09); live probe CLOUD VALIDATION REQUIRED
