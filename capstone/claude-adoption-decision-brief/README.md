# Capstone Claude Adoption Decision Brief

**Book:** Closing Executive Brief, section "Closing Executive Brief · If You Are the CIO"  
**Difficulty:** Level 8 (Scale)  
**Effort:** Self-paced  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A board-ready decision brief that only says Go when the four self-check questions are yes and the key labs have passing evidence.

## Why This Matters
Fund the programme, not the pilot, and only when the gaps are closed.

## Enterprise Scenario
Wattlemere's CIO takes the Claude decision to the budget committee.

## Learning Objectives
- Answer the four self-check questions
- Link evidence from Labs 1.1, 6.1, 7.1, 8.1, 12.1 and 17.1
- Make the decision follow the evidence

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
capstone/claude-adoption-decision-brief/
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
python shared/scripts/start-lab.py capstone
cd workspace/lab-capstone
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Close the 2 a.m. gap and record the passing Lab 17.1 evidence. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py capstone --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Signed terms must be on file before Go.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
Renewal moves to a new contract and the signed retention and training terms are not yet on file.
```
python ../../shared/scripts/start-lab.py capstone --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `self-check-failed`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py capstone --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[Capstone]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (self-check-failed) |
| After remediation | PASS |

## Evidence
The brief and evidence map in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Approving the budget before the self-check passes.

## Security Considerations
Keep the brief free of confidential contract terms.

## Enterprise Application
The brief is the CIO's next-budget-cycle decision.

## Production Considerations
Refresh the brief each budget cycle.

## Cleanup
Delete `workspace/lab-capstone`. No cloud resources are created by the local lab.

## Further Challenge
Add a portfolio view from Lab 18.1.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
