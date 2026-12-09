"""Lab 04 · Reasoning Workload Classification and Decision Ladder."""
import json
import os
import sys

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = LAB
while not os.path.isdir(os.path.join(ROOT, "shared", "claude_playbook")):
    ROOT = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, "shared"))

from claude_playbook import write, run_log, now  # noqa: E402

FIX = os.path.join(LAB, "fixtures")


def load(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as f:
        return json.load(f)


def render(outdir, generated):
    """Write every deliverable in heading order, using the worked example for static sections."""
    ex = load("worked_example.json")
    for fname, sections in ex["files"].items():
        out = ["# %s (synthetic worked example)" % sections["title"], ""]
        for h, body in sections["sections"]:
            out += ["## %s" % h, "", generated.get(h, body) if body == "GENERATED" else body, ""]
        write(os.path.join(outdir, fname), "\n".join(out))


def outdir_from_args():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default="lab-output")
    a = ap.parse_args()
    return a.output_dir if os.path.isabs(a.output_dir) else os.path.join(LAB, a.output_dir)


def rung(t):
    if t["reasoning"] == "Judgement":
        return "Human (AI may prepare inputs only)"
    if t["needs_actions"]:
        return "Build"
    if t["needs_enterprise_systems"]:
        return "Integrate"
    if t["context"] in ("Long", "Very long") or t["needs_knowledge_base"]:
        return "Configure"
    return "Buy"


def main():
    out = outdir_from_args()
    tasks = load("inputs.json")["tasks"]
    rows = ["| ID | Task | Reasoning | Context | Cost of error | Rung |", "|---|---|---|---|---|---|"]
    for t in tasks:
        t["rung"] = rung(t)
        rows.append("| %s | %s | %s | %s | %s | %s |" % (t["id"], t["task"], t["reasoning"], t["context"], t["cost_of_error"], t["rung"]))
    first = next(t for t in tasks if t["id"] == load("inputs.json")["first_use_case"])
    gen = {
        "Tasks": "\n".join(rows),
        "Decision Tree": "1. Judgement stays human; AI may prepare inputs.\n2. Needs to take actions through tools: Build.\n3. Needs enterprise systems or volume pipelines: Integrate.\n4. Long context or a knowledge base: Configure.\n5. Otherwise: Buy.\nHost does not apply to Claude in this book.",
        "First Use Case": "%s (%s): %s. Reason: %s work over long documents with a checkable output; the rung is the lowest that safely meets the need." % (first["id"], first["task"], first["rung"], first["reasoning"].lower()),
    }
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Tasks classified: %d" % len(tasks)])
    print("Classified %d tasks" % len(tasks))


if __name__ == "__main__":
    main()
