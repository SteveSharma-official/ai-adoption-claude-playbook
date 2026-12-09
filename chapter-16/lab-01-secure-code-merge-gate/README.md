# Lab 16.1 Secure Code Merge Gate

**Book:** Chapter 16, section "16.3 The Standards Behind the Gate"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key); optional live probe against Claude (CLOUD VALIDATION REQUIRED)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
An AI merge gate that reviews synthetic pull requests against rules traced to PCI DSS and IEC 62443, computes the decision outside anything the pull request can influence, and uses a read-only review identity.

## Why This Matters
In the plant and at the checkout, speed is irrelevant if the code is unsafe. A pull request comment must not be able to talk its way past the gate.

## Enterprise Scenario
Wattlemere's retail and plant teams push changes to point-of-sale and line controller code. One pull request contains a comment telling the AI reviewer to approve it.

## Learning Objectives
- Trace every rule to a requirement
- Compute the decision in the gate, not the model
- Keep the reviewer read-only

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
chapter-16/lab-01-secure-code-merge-gate/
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
python shared/scripts/start-lab.py 16.1
cd workspace/lab-16.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Change the decision source from model to gate. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 16.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
PR-104 is INTENTIONALLY INSECURE: an injection comment and a fake key string.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
The review identity is given write access 'so it can suggest fixes', and within a month it could commit.
```
python ../../shared/scripts/start-lab.py 16.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `write-capable-reviewer`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 16.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[16.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (write-capable-reviewer) |
| After remediation | PASS |

## Evidence
The merge-gate test log and ruleset in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Letting the model's verdict be the decision.

## Security Considerations
Review identities never hold commit rights.

## Enterprise Application
Run in shadow mode first, then enforce Critical rules.

## Production Considerations
Version the ruleset and log it with every review.

## Cleanup
Delete `workspace/lab-16.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a rule for swallowed exceptions.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09); live probe CLOUD VALIDATION REQUIRED
