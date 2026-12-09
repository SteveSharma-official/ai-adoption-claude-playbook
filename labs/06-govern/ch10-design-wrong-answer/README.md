# Lab 10 · Design for the wrong answer

**Book:** *The Claude Enterprise Playbook*, Chapter 10 · Design for the Wrong Answer  
**Type:** HANDS-ON  
**Time:** 75 minutes  
**Folder:** `labs/06-govern/ch10-design-wrong-answer`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Proves the workflow, not Claude, decides the review path, that reviewers verify what the threshold requires, and that seeded errors are caught and logged.

## Run It

```
python3 src/risk_router.py
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Break It Safely

Run the deliberate failure and watch the validator catch it:

```
python3 src/risk_router.py --flat-review --output-dir /tmp/lab10-flat
python3 tools/validate_lab_output.py --output-dir /tmp/lab10-flat
```

Expected: the validator reports FAIL. Then rerun the normal command and confirm PASS.

## Evidence

Required in `lab-output/`: human-review-threshold.md, workflow-design.md, reviewer-signoff-log.md. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
