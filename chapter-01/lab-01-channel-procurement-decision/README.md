# Lab 1.1 Multi-Channel Procurement Decision

**Book:** Chapter 1, section "1.6 Lab 01: Multi-Channel Procurement Worksheet"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A channel decision record comparing the four doors (direct, Amazon Bedrock, Google Cloud, Microsoft Foundry) on six dimensions, with facts from procurement, security and legal and three sign-offs.

## Why This Matters
The channel is the first decision that touches procurement, security and legal at once. Residency must be verified on the door you choose, not assumed from a region name.

## Enterprise Scenario
Wattlemere's engineering group wants Claude for architecture review. The CFO says use the AWS credits, the CISO wants Microsoft Foundry, and legal asks whether the data leaves Australia.

## Learning Objectives
- Assess all four channels on all six dimensions
- Base the decision on facts each signatory supplies
- Verify residency rather than assume it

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
chapter-01/lab-01-channel-procurement-decision/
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
python shared/scripts/start-lab.py 1.1
cd workspace/lab-1.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Complete the missing Google Cloud residency assessment, verify residency for the chosen door and add legal's sign-off. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 1.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Keep the residency evidence with the decision record so an assessor can trace it.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A procurement shortcut records residency as settled because the Azure resource sits in Australia East, without checking where Claude inference actually runs.
```
python ../../shared/scripts/start-lab.py 1.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `residency-assumed`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 1.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[1.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (residency-assumed) |
| After remediation | PASS |

## Evidence
The comparison table and decision record in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Choosing on model or price, then discovering identity or residency do not fit.

## Security Considerations
Re-check vendor residency documentation at signing; it changes.

## Enterprise Application
The decision record is the input to the architecture review in Chapter 5.

## Production Considerations
Record the residency evidence date and re-verify at renewal.

## Cleanup
Delete `workspace/lab-1.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a fifth dimension your organisation cares about, such as exit cost.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
