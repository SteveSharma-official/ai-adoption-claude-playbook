# Lab 14.1 Clinical Authority Line

**Book:** Chapter 14, section "14.2 The Patient Safety Boundary"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A clinical authority matrix where Claude drafts narrative only, doses and instructions come from approved structured sources, drafts with clinical content are blocked, and every discharge is signed.

## Why This Matters
The clinician still signs. If the model generates a dose, the liability has moved without anyone deciding it should.

## Enterprise Scenario
Wattlemere's health division pilots discharge summaries. One draft includes a dose the model wrote itself.

## Learning Objectives
- Keep clinical instructions out of model output
- Assess the workflow against TGA SaMD guidance
- Block any draft that breaches the boundary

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
chapter-14/lab-01-clinical-authority-line/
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
python shared/scripts/start-lab.py 14.1
cd workspace/lab-14.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Source medication from the structured record and record who assessed the SaMD position. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 14.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Clinical content from the model blocks the draft.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A busy clinician accepts a draft where a dose appeared in the narrative instead of blocking it.
```
python ../../shared/scripts/start-lab.py 14.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `dose-in-draft-not-blocked`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 14.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[14.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (dose-in-draft-not-blocked) |
| After remediation | PASS |

## Evidence
The draft log in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Assuming the tool is not a medical device without assessing it.

## Security Considerations
No real patient data in the lab.

## Enterprise Application
The clinical safety officer owns the boundary.

## Production Considerations
Audit signed discharges weekly.

## Cleanup
Delete `workspace/lab-14.1`. No cloud resources are created by the local lab.

## Further Challenge
Add allergy reconciliation from the record.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
