# Lab 18.1 Portfolio Prioritisation and Executive Dashboard

**Book:** Chapter 18, section "18.2 Prioritising the Next Five Use Cases"  
**Difficulty:** Level 8 (Scale)  
**Effort:** 60 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A portfolio ranking that funds the top five eligible use cases, and an executive dashboard where every metric has an owner and a system of record and no prompt content reaches the board.

## Why This Matters
Scaling by handing out API keys creates shadow AI at enterprise scale. The portfolio is funded on evidence and measured on value.

## Enterprise Scenario
After the first win, every Wattlemere business unit wants its own agent, and the CIO promised fifty by year end.

## Learning Objectives
- Fund at most five, above the data-readiness threshold
- Give every metric an owner and system of record
- Keep content out of the executive view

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
chapter-18/lab-01-portfolio-prioritisation-and-dashboard/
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
python shared/scripts/start-lab.py 18.1
cd workspace/lab-18.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Defund U5 and name the cost metric owner. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 18.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Executive views are aggregate only.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
An executive asks to 'see what people are asking Claude', and raw prompts are added to the board dashboard.
```
python ../../shared/scripts/start-lab.py 18.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `dashboard-exposes-content`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 18.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[18.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (dashboard-exposes-content) |
| After remediation | PASS |

## Evidence
The ranking and dashboard in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Funding on enthusiasm instead of data readiness.

## Security Considerations
Prompt content is sensitive business data.

## Enterprise Application
The dashboard goes to the board each quarter.

## Production Considerations
Tie platform cost allocation to the dashboard.

## Cleanup
Delete `workspace/lab-18.1`. No cloud resources are created by the local lab.

## Further Challenge
Add a tiered governance column (Chapter 18.4).

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
