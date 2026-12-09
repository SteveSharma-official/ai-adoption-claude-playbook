# Lab 4.1 Reasoning Workload Classification and Decision Ladder

**Book:** Chapter 4, section "4.6 Lab 04: Reasoning Workload Classification and Decision Ladder"  
**Difficulty:** Level 2 (Build)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
Ten tasks classified by reasoning type and placed on the Decision Ladder (Buy, Configure, Integrate, Build), with judgement kept human.

## Why This Matters
Building before classifying is the implementation trap. Every rung up the ladder adds cost, ownership and attack surface.

## Enterprise Scenario
Wattlemere's innovation team wants to build a custom agent for contract extraction that a configured Claude project already handles.

## Learning Objectives
- Classify by reasoning type
- Start at the lowest rung that safely meets the need
- Keep judgement with a human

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
chapter-04/lab-01-workload-classification-and-decision-ladder/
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
python shared/scripts/start-lab.py 4.1
cd workspace/lab-4.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Lower T01 to Configure and return T07 (sign or negotiate) to a human decision. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 4.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Host does not apply to Claude; the lab blocks it.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
An engineer proposes self-hosting the model for code review 'for sovereignty'.
```
python ../../shared/scripts/start-lab.py 4.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `host-not-applicable`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 4.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[4.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (host-not-applicable) |
| After remediation | PASS |

## Evidence
The classification table in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- Choosing Build because a tool is exciting.

## Security Considerations
Higher rungs need agent identity and an authority matrix (Chapter 7).

## Enterprise Application
The classification decides which architecture pattern Chapter 5 applies.

## Production Considerations
Re-classify when a task gains tool authority.

## Cleanup
Delete `workspace/lab-4.1`. No cloud resources are created by the local lab.

## Further Challenge
Add cost per rung.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
