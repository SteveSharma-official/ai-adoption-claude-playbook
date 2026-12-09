# Lab 10.1 Design for the Wrong Answer

**Book:** Chapter 10, section "10.2 The Review Threshold Model"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 75 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A deterministic risk router that sends each Claude output to self, standard or strict review from request metadata, and checks that reviewers verified what the threshold requires.

## Why This Matters
The plausibility trap: a fluent, nearly right answer is accepted. The workflow, not Claude, must decide how hard a human looks.

## Enterprise Scenario
Wattlemere's contracts team reviews every Claude output the same way, so seeded errors in high-value agreements slip through.

## Learning Objectives
- Route by risk, not by habit
- Verify every high-risk field against source
- Log rejections as evidence of oversight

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
chapter-10/lab-01-design-for-the-wrong-answer/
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
python shared/scripts/start-lab.py 10.1
cd workspace/lab-10.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Switch routing from flat to risk-based. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 10.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Claude never chooses its own review path.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
Under backlog pressure the senior lawyer approves the master supply agreement after checking only parties and dates.
```
python ../../shared/scripts/start-lab.py 10.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `verification-incomplete`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 10.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[10.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (verification-incomplete) |
| After remediation | PASS |

## Evidence
The routing and sign-off table in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Flat review overwhelms reviewers or under-protects high-risk work.

## Security Considerations
Reviewer logs show whether oversight was substantive.

## Enterprise Application
The threshold table is owned by the business owner and risk lead.

## Production Considerations
Track time-on-review per risk level.

## Cleanup
Delete `workspace/lab-10.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a conflicting-sources failure path.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
