# Lab 05 · Architecture review assistant

**Book:** *The Claude Enterprise Playbook*, Chapter 5 · What You Actually Bought  
**Type:** HANDS-ON  
**Time:** 60 minutes (mock) / 90 minutes (live)  
**Folder:** `labs/02-build/ch05-architecture-review-assistant`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Proves the Long-Context Enterprise Architecture end to end: source document and standard in, a cited architecture note with uncertainty flags out, and a sign-off section for the named reviewer.

## Run It

```
python3 src/architecture_review.py --mode mock
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Live Mode (optional)

Read `docs/live-mode-and-cost.md` first. Set `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and the channel credential in your environment, then:

```
python3 src/architecture_review.py --mode live
```

Live mode incurs cost and sends the synthetic inputs to the chosen endpoint. Never use real data until your security team has approved the data path.

## Evidence

Required in `lab-output/`: architecture-note.md, run-log.txt. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
