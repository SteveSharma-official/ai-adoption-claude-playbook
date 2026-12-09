"""Each break-it-safely overlay must fail for the reason its README names (lab-index.json break_rule)."""
import json, os, shutil, subprocess, sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
INDEX = json.loads((ROOT / "lab-index.json").read_text())


def overlay(src, dst):
    for f in src.rglob("*"):
        if f.is_file() and f.name != "REMOVE.txt":
            t = dst / f.relative_to(src); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, t)


@pytest.mark.parametrize("lab", INDEX, ids=[l["id"] for l in INDEX])
def test_break_names_its_rule(lab, tmp_path):
    src = ROOT / lab["folder"]
    work = tmp_path / "w"
    shutil.copytree(src / "starter", work)
    overlay(src / "solution", work)
    overlay(src / "lab-changes", work)
    env = dict(os.environ, PYTHONPATH=str(ROOT / "shared"))
    subprocess.run([sys.executable, "run.py"], cwd=work, env=env, capture_output=True, text=True, timeout=120)
    res = json.loads((work / "evidence" / "result.json").read_text())
    rules = {f["rule"] for f in res["findings"] if f["blocking"]}
    assert lab["break_rule"] in rules, rules
