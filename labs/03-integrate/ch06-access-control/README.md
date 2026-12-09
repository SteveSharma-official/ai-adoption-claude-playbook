# Lab 06 · Access-controlled knowledge retrieval

**Book:** *The Claude Enterprise Playbook*, Chapter 6 · What the AI Can See  
**Type:** HANDS-ON  
**Time:** 60 minutes (mock) / 90 minutes (live)  
**Folder:** `labs/03-integrate/ch06-access-control`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Proves that the pipeline, not the model, enforces the access boundary: documents above a persona's clearance are never sent to Claude.

## Run It

```
python3 src/access_test.py --mode mock
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Live Mode (optional)

Read `docs/live-mode-and-cost.md` first. Set `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and the channel credential in your environment, then:

```
python3 src/access_test.py --mode live
```

Live mode incurs cost and sends the synthetic inputs to the chosen endpoint. Never use real data until your security team has approved the data path.

## Break It Safely

Run the deliberate failure and watch the validator catch it:

```
python3 src/access_test.py --mode mock --break-filter --output-dir /tmp/lab06-broken
python3 tools/validate_lab_output.py --output-dir /tmp/lab06-broken
```

Expected: the validator reports FAIL. Then rerun the normal command and confirm PASS.

## Evidence

Required in `lab-output/`: access-test-results.md, run-log.txt. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
