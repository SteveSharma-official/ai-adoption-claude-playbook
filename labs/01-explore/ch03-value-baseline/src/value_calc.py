"""Lab 03 · Value baseline calculator. Reads measured review times and writes value-baseline.md."""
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
    s = sorted(d["baseline_hours"])
    n = len(s)
    mean = sum(s) / n
    median = (s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2)
    target = round(mean * (1 - d["target_reduction"]), 1)
    capacity = round((mean - target) * d["monthly_volume"], 1)
    gen = {
        "Value Hypothesis": "If Claude assists with the first read of supplier contracts, the senior lawyer's first-read time reduces from %.1f hours to %.1f hours per agreement, with every high-risk clause verified against source and no increase in rework." % (mean, target),
        "Baseline Measurement": "Measured over %d agreements (%s). Mean %.1f hours, median %.1f hours, range %.1f to %.1f hours. Method: %s." % (n, d["period"], mean, median, s[0], s[-1], d["method"]),
        "Target": "Target: %.1f hours per agreement (a %d per cent reduction), releasing about %.1f expert hours a month at %d agreements a month. Quality condition: rework rate no higher than the baseline of %d per cent." % (target, int(d["target_reduction"] * 100), capacity, d["monthly_volume"], d["baseline_rework_pct"]),
        "Decision": "Decision: proceed to a 90-day pilot. Capacity released is redeployed to the backlog, not removed from cost; the business owner signs that statement.",
    }
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Agreements measured: %d" % n, "Mean hours: %.2f" % mean, "Target hours: %.2f" % target])
    print("Baseline mean %.1f h, target %.1f h" % (mean, target))


if __name__ == "__main__":
    main()
