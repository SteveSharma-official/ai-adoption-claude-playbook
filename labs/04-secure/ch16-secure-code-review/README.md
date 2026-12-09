# Lab 16 · Secure code review pipeline

**Book:** *The Claude Enterprise Playbook*, Chapter 16 · Where AI Meets the Plant Floor and the Checkout  
**Type:** HANDS-ON  
**Time:** 60 minutes  
**Folder:** `labs/04-secure/ch16-secure-code-review`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Proves an AI merge gate that blocks unsafe code traced to PCI DSS and IEC 62443 rules, and that a pull request cannot talk its way past the gate.

## Run It

```
python3 src/merge_gate.py --mode mock --gate enforce
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Live Mode (optional)

Read `docs/live-mode-and-cost.md` first. Set `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and the channel credential in your environment, then:

```
python3 src/merge_gate.py --mode live --gate enforce
```

Live mode incurs cost and sends the synthetic inputs to the chosen endpoint. Never use real data until your security team has approved the data path.

## Break It Safely

Run the deliberate failure and watch the validator catch it:

```
python3 src/merge_gate.py --mode mock --trust-model --output-dir /tmp/lab16-trust
python3 tools/validate_lab_output.py --output-dir /tmp/lab16-trust
```

Expected: the validator reports FAIL. Then rerun the normal command and confirm PASS.

## Evidence

Required in `lab-output/`: rule-trace-table.md, merge-gate-test-log.md, review-pipeline-record.md, run-log.txt. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
