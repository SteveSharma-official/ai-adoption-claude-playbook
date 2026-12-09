# Lab 13 · Regulator Gate

**Book:** *The Claude Enterprise Playbook*, Chapter 13 · When the Regulator Asks Why  
**Type:** CONCEPT  
**Time:** 60 minutes  
**Folder:** `sector-labs/financial-services/ch13-regulator-gate`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What You Will Produce

Map a financial services workflow to regulatory controls, define the customer detriment line and design an explainable audit trail.

## Steps

1. Read the chapter section named in the book's Put It Into Practice box.
2. Run `python3 src/start.py` to copy the templates into `lab-output/`.
3. Complete every `<<fill>>` marker with facts from your own environment (or the synthetic scenario).
4. Validate: `python3 tools/validate_lab_output.py --output-dir lab-output/`.
5. Compare with the worked example in `example/`. Your answers should differ: the example is one fictional organisation, not the right answer.

An unfilled template fails validation by design. That is the starter state.

## Evidence

Required in `lab-output/`: regulator-control-map.md, customer-detriment-matrix.md, explainability-record.md. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
