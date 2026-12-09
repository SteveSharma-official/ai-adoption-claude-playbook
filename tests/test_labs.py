"""Proof sequence for every lab: the default path passes, the deliberate failure fails, templates fail until completed."""
import json
import os
import subprocess
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "shared"))
from claude_playbook.validate import validate  # noqa: E402

LABS = json.load(open(os.path.join(ROOT, "lab-index.json"), encoding="utf-8"))
HANDS_ON = {
    "labs/02-build/ch05-architecture-review-assistant": (["src/architecture_review.py", "--mode", "mock"], None),
    "labs/03-integrate/ch06-access-control": (["src/access_test.py", "--mode", "mock"], ["--break-filter"]),
    "labs/04-secure/ch07-tool-use-agent": (["src/tool_use_agent.py", "--mode", "mock"], ["--no-gate"]),
    "labs/04-secure/ch08-security-assessment": (["src/security_assessment.py", "--mode", "mock"], ["--no-limits"]),
    "labs/06-govern/ch10-design-wrong-answer": (["src/risk_router.py"], ["--flat-review"]),
    "labs/05-evaluate/ch12-production-gate": (["src/evaluate.py", "--mode", "mock"], None),
    "labs/04-secure/ch16-secure-code-review": (["src/merge_gate.py", "--mode", "mock", "--gate", "enforce"], ["--trust-model"]),
}


def run(lab, args, out):
    return subprocess.run([sys.executable] + args + ["--output-dir", str(out)], cwd=os.path.join(ROOT, lab), capture_output=True, text=True)


@pytest.mark.parametrize("lab", sorted(HANDS_ON))
def test_hands_on_default_passes(lab, tmp_path):
    args, _ = HANDS_ON[lab]
    run(lab, args, tmp_path)
    spec, res = validate(os.path.join(ROOT, lab), str(tmp_path))
    assert res.passed, [m for ok, m in res.checks if not ok]


@pytest.mark.parametrize("lab", sorted(k for k, v in HANDS_ON.items() if v[1]))
def test_hands_on_break_is_caught(lab, tmp_path):
    args, brk = HANDS_ON[lab]
    run(lab, args + brk, tmp_path)
    _, res = validate(os.path.join(ROOT, lab), str(tmp_path))
    assert not res.passed, "the deliberate failure was not detected"


CONCEPT = [l["path"] for l in LABS if l["path"] not in HANDS_ON]


@pytest.mark.parametrize("lab", CONCEPT)
def test_worked_example_passes(lab):
    _, res = validate(os.path.join(ROOT, lab), os.path.join(ROOT, lab, "example"))
    assert res.passed, [m for ok, m in res.checks if not ok]


@pytest.mark.parametrize("lab", CONCEPT)
def test_unfilled_template_fails(lab):
    _, res = validate(os.path.join(ROOT, lab), os.path.join(ROOT, lab, "templates"))
    assert not res.passed


def test_live_mode_refuses_without_model(monkeypatch):
    monkeypatch.delenv("CLAUDE_MODEL", raising=False)
    from claude_playbook import llm
    with pytest.raises(llm.LiveModeError):
        llm.client()


def test_no_em_dash_or_key_in_repository():
    bad = []
    for d, _, files in os.walk(ROOT):
        if any(p in d for p in (".git", "lab-output", "__pycache__", ".pytest_cache")):
            continue
        for f in files:
            if f.endswith((".py", ".md", ".json", ".diff", ".txt", ".yml")):
                t = open(os.path.join(d, f), encoding="utf-8").read()
                if "\u2014" in t or "sk-ant-" + "api" in t:
                    bad.append(os.path.join(d, f))
    assert not bad, bad
