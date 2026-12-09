# Lab 08 · Security assessment assistant

**Book:** *The Claude Enterprise Playbook*, Chapter 8 · Controls Before Connections  
**Type:** HYBRID  
**Time:** 90 minutes (mock)  
**Folder:** `labs/04-secure/ch08-security-assessment`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Maps OWASP ASI01 to ASI10 to Claude-side mechanisms and enterprise controls, checks every control has evidence on file, and shows a bounded loop being stopped.

## Run It

```
python3 src/security_assessment.py --mode mock
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Live Mode (optional)

Read `docs/live-mode-and-cost.md` first. Set `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and the channel credential in your environment, then:

```
python3 src/security_assessment.py --mode live
```

Live mode incurs cost and sends the synthetic inputs to the chosen endpoint. Never use real data until your security team has approved the data path.

## Break It Safely

Run the deliberate failure and watch the validator catch it:

```
python3 src/security_assessment.py --no-limits --output-dir /tmp/lab08-nolimits
python3 tools/validate_lab_output.py --output-dir /tmp/lab08-nolimits
```

Expected: the validator reports FAIL. Then rerun the normal command and confirm PASS.

## Evidence

Required in `lab-output/`: control-catalogue.md, evidence-index.md, kill-switch-test.md, agent-inventory.md, run-log.txt. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
