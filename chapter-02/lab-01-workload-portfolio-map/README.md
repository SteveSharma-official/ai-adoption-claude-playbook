# Lab 2.1 Workload Portfolio Map

**Book:** Chapter 2, section "2.6 Lab 02: Workload Portfolio Map"  
**Difficulty:** Level 3 (Integrate)  
**Effort:** 45 minutes  
**Execution paths:** Local (default, synthetic data, no API key)  
**API key needed:** No (local path)  
**Data:** synthetic only (Wattlemere Group is fictional; domain wattlemere.example)

## What You Will Build
A portfolio map that places ten workloads on Claude, another platform you already own, or no AI, with a justification wherever a workload leaves its data's home.

## Why This Matters
Claude is not your whole AI strategy. Workloads belong where their data and controls already live unless there is a written reason.

## Enterprise Scenario
Wattlemere runs Copilot, an Agentforce pilot and Claude. Three teams have bought overlapping tools and nobody can say which work belongs where.

## Learning Objectives
- Place every workload, including the ones that must not use AI
- Justify every cross-estate placement
- Define the handoff where two platforms share a workflow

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
chapter-02/lab-01-workload-portfolio-map/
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
python shared/scripts/start-lab.py 2.1
cd workspace/lab-2.1
```
This copies `starter/` into a workspace folder that git ignores, so you can break things freely.

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. That failure is the finding you will fix.

### Step 3. Build
Move fraud detection back to no AI, justify contract review, and define the Agentforce to Claude handoff. Compare with `solution/`.
```
python ../../shared/scripts/start-lab.py 2.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md` and `evidence/result.json`.

### Step 5. Secure
Workloads marked must-not-use-AI fail the lab if any AI platform is assigned.
Confirm `evidence/manifest.json` lists a SHA-256 hash for every evidence file.

### Step 6. Break It Safely
A business unit moves real-time fraud detection onto Claude because the demo looked good.
```
python ../../shared/scripts/start-lab.py 2.1 --apply lab-changes
```
Anything marked INTENTIONALLY INSECURE is for lab use only.

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `ai-on-forbidden-workload`. Read the message: it names what changed and why it matters.

### Step 8. Remediate
Apply `solution/` again. Its `REMOVE.txt` deletes the break patch.
```
python ../../shared/scripts/start-lab.py 2.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[2.1]"
```

## Expected Results
| Stage | Expected status |
|---|---|
| Starter | FAIL |
| After your build or the solution | PASS |
| After lab-changes (break it safely) | FAIL (ai-on-forbidden-workload) |
| After remediation | PASS |

## Evidence
The workload table in report.md. Keep the whole `evidence/` folder: the manifest lets a reviewer confirm nothing was edited after the run.

## Common Problems
- A 'Claude for everything' map fails the justification rule.

## Security Considerations
Data-home mismatches are where shadow integrations appear.

## Enterprise Application
The architecture board reviews the map quarterly.

## Production Considerations
Add the map to the AI portfolio register (Chapter 18).

## Cleanup
Delete `workspace/lab-2.1`. No cloud resources are created by the local lab.

## Further Challenge
Add cost per workload.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-09)
