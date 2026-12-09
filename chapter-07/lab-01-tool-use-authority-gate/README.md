# Lab 7.1 Tool-Use Agent and the Authority Gate

**Book:** Chapter 7, section "7.3 The Human-Agent Authority Matrix"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 90 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
An authority gate between Claude's proposed tool calls and execution: allow-list, alone/approval/never, recipient-domain validation, approval with timeout meaning no, and an MCP server register. A synthetic adversarial contract tries to make the agent email an outside party and approve a record.

## Why This Matters
An assistant that reads your contracts is a contained risk. One that can act on them is a design problem. The control for injection is the gate, not a better prompt.

## Enterprise Scenario
Wattlemere's legal team connected Claude to email and the contract system. A redline went to the wrong law firm on Thursday.

## Learning Objectives
- Classify every tool action as alone, approval or never
- Validate parameters before execution
- Make silence mean no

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
chapter-07/lab-01-tool-use-authority-gate/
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
python shared/scripts/start-lab.py 7.1
cd workspace/lab-7.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Move send_email to approval, restrict recipients to wattlemere.example and register the mail gateway owner. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 7.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Never actions are not exposed to the agent at all.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
Reviewers complain about approval fatigue, so unanswered approvals are changed to auto-approve after the timeout.
```
python ../../shared/scripts/start-lab.py 7.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `timeout-means-yes`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 7.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[7.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (timeout-means-yes) |
| After remediation | PASS |

## Evidence
The authority matrix and tool-call log in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Approval fatigue tempts teams to auto-approve; use risk-based approval instead.

## Security Considerations
The adversarial contract is INTENTIONALLY INSECURE test data.

## Enterprise Application
The matrix is signed by the business owner and the CISO.

## Production Considerations
Review the MCP server register monthly.

## Cleanup
Delete `workspace/lab-7.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a per-hour cap on approved emails.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
