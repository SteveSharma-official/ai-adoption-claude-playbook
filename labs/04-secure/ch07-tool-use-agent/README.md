# Lab 07 · Tool-use agent with MCP

**Book:** *The Claude Enterprise Playbook*, Chapter 7 · When Claude Picks Up the Tools  
**Type:** HYBRID  
**Time:** 90 minutes (mock)  
**Folder:** `labs/04-secure/ch07-tool-use-agent`  
**Data:** synthetic only. Wattlemere Group and every person and record here are fictional.

## What This Lab Proves

Proves the Human-Agent Authority Matrix is enforced in code: NEVER actions are blocked, approval timeouts mean no, and an injected instruction cannot email an external party.

## Run It

```
python3 src/tool_use_agent.py --mode mock
python3 tools/validate_lab_output.py --output-dir lab-output/
```

Mock mode is the default. It uses a synthetic fixture, needs no account or key and sends nothing anywhere. It proves the pipeline runs; it does not prove model quality.

## Live Mode (optional)

Read `docs/live-mode-and-cost.md` first. Set `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and the channel credential in your environment, then:

```
python3 src/tool_use_agent.py --mode live
```

Live mode incurs cost and sends the synthetic inputs to the chosen endpoint. Never use real data until your security team has approved the data path.

## Break It Safely

Run the deliberate failure and watch the validator catch it:

```
python3 src/tool_use_agent.py --mode mock --no-gate --output-dir /tmp/lab07-nogate
python3 tools/validate_lab_output.py --output-dir /tmp/lab07-nogate
```

Expected: the validator reports FAIL. Then rerun the normal command and confirm PASS.

## Evidence

Required in `lab-output/`: authority-matrix.md, mcp-server-register.md, injection-test-report.md, tool-call-log.md, run-log.txt. The validator also writes `validation-log.txt`.

## What the Validator Checks

Required files and headings, minimum content rules declared in `lab.json`, a named reviewer where a decision is signed, no placeholder text, no secret patterns and no em dashes. It checks structure, not judgement: a named reviewer still decides whether the content is right.

## Status

Repository CI validates this lab's default path on every push (see the root README for the latest local run). Live-mode paths are marked Validation required until a saved live log is committed.
