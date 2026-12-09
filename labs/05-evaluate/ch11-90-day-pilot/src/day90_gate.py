"""Lab 11 · Day 90 gate calculator."""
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


def main():
    out = outdir_from_args()
    d = load("inputs.json")
    b, p, t = d["baseline"], d["pilot"], d["targets"]
    red = (b["cycle_hours"] - p["cycle_hours"]) / b["cycle_hours"]
    quality_ok = p["rework_pct"] <= b["rework_pct"]
    stops = [s for s in d["stop_events"] if s["occurred"]]
    if stops:
        decision = "Stop: stop criterion breached (%s)" % stops[0]["name"]
    elif red >= t["cycle_reduction"] and quality_ok and p["reviewer_agreement_pct"] >= t["reviewer_agreement_pct"]:
        decision = "Go: targets met with quality held"
    elif red > 0 and quality_ok:
        decision = "Extend: improvement shown but target not met; extend once for 30 days with stated conditions"
    else:
        decision = "Stop: no defensible improvement"
    bl = ["| Metric | Baseline |", "|---|---|", "| First-read cycle time | %.1f hours |" % b["cycle_hours"], "| Rework rate | %d per cent |" % b["rework_pct"], "| Backlog | %d items |" % b["backlog"]]
    res = ["| Metric | Baseline | Pilot | Target |", "|---|---|---|---|",
           "| Cycle time | %.1f h | %.1f h | at least %d per cent reduction (achieved %d per cent) |" % (b["cycle_hours"], p["cycle_hours"], int(t["cycle_reduction"] * 100), int(red * 100)),
           "| Rework | %d per cent | %d per cent | no worse than baseline |" % (b["rework_pct"], p["rework_pct"]),
           "| Reviewer agreement | n/a | %d per cent | at least %d per cent |" % (p["reviewer_agreement_pct"], t["reviewer_agreement_pct"])]
    gen = {"Baseline Metrics": "\n".join(bl), "Results": "\n".join(res), "Decision": "Decision: %s." % decision}
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Cycle reduction: %.2f" % red, "Decision: %s" % decision.split(":")[0]])
    print(decision)


if __name__ == "__main__":
    main()
