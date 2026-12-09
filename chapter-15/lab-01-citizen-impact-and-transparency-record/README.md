# Lab 15.1 Citizen Impact and Transparency Record

**Book:** Chapter 15, section "15.4 The Transparency Record and the Commonwealth AI Policy"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A public authority line where Claude prepares and the officer decides, a case-level transparency record, a public transparency note and a residency check.

## Why This Matters
When AI drafts the decision, the citizen still holds the rights. An agency that can show its working wins the appeal.

## Enterprise Scenario
Wattlemere Shire (fictional) processes social services appeals with an eighteen-month backlog and an ombudsman review.

## Learning Objectives
- Remove the pre-filled legal basis
- Capture officer reasons
- Publish a complete transparency note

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
chapter-15/lab-01-citizen-impact-and-transparency-record/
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
python shared/scripts/start-lab.py 15.1
cd workspace/lab-15.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Remove the default legal basis, capture reasons, complete the note and the impact assessment. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 15.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Residency is verified in writing for the chosen channel.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
The agency switches channel mid-pilot and records residency as 'assumed' pending paperwork.
```
python ../../shared/scripts/start-lab.py 15.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `residency-unverified`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 15.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[15.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (residency-unverified) |
| After remediation | PASS |

## Evidence
The case record and note in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- A perfect draft invites rubber-stamping; force engagement.

## Security Considerations
Citizen data stays synthetic.

## Enterprise Application
Aligns with the DTA Policy for the responsible use of AI in government v2.0.

## Production Considerations
Test reconstruction of a random case monthly.

## Cleanup
Delete `workspace/lab-15.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a plain-language explanation for the citizen.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
