# Lab 0.1 Deep-Work Starting Assessment

**Book:** Chapter 0, section "0.8 Lab 00: Your Deep-Work Starting Assessment"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 90 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A first adoption decision for one deep-work process: a named reviewer, a draft Human Review Threshold, a channel preference backed by facts, three OWASP ASI threats mapped to controls, and a pilot decision that starts with a baseline.

## Why This Matters
Deep-work pilots stall when nobody owns the read. The assessment makes the first decision defensible before anything is built.

## Enterprise Scenario
Wattlemere Group's legal team wants Claude on supplier contract review. Lawyers are already pasting clauses into a chat window, and nobody has agreed who must still read the agreement.

## Learning Objectives
- Name the person who must still read and sign
- Set a Human Review Threshold proportional to the cost of error
- Back the channel preference with facts from your environment

## Prerequisites
- Python 3.11 or later and `python -m pip install -r requirements.txt` from the repository root
- Chapter 0 read
- The book section above read first: the lab tests the decision, not the reading

## Architecture
Your inputs live in `config.yaml`. Overlays add numbered patch files (`patch-10` solution, `patch-20` break) that are merged in order, so each change is visible and reviewable. A shared engine in `shared/playbook/` applies the checks and writes evidence. The local path never calls Claude.
```
config.yaml + patch-*.yaml  -->  run.py  -->  shared/playbook engine  -->  evidence/result.json, report.md, manifest.json
```

## Repository Structure
```
chapter-00/lab-01-deep-work-starting-assessment/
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
python shared/scripts/start-lab.py 0.1
cd workspace/lab-0.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Name the reviewer, set the threshold, add two ASI mappings, supply channel facts and require a baseline. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 0.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
The lab also scans every file for key-shaped strings; keys live in environment variables, never in config.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
During a reorganisation the reviewer field is changed from a named lawyer to 'the legal team'.
```
python ../../shared/scripts/start-lab.py 0.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `reviewer-is-a-team`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 0.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[0.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (reviewer-is-a-team) |
| After remediation | PASS |

## Evidence
The assessment table and risk mapping in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- A team name is not a reviewer; name a person or role holder.

## Security Considerations
Do not paste real contracts into any tool while completing this lab.

## Enterprise Application
The assessment becomes the first page of the pilot charter (Lab 11.1).

## Production Considerations
Re-run the assessment when the process, reviewer or channel changes.

## Cleanup
Delete `workspace/lab-0.1`. No cloud resources are created by the local lab.

## Further Challenge
Assess a second process and compare.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
