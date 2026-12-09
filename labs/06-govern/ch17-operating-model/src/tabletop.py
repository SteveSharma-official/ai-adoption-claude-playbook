"""Lab 17 · 2 a.m. tabletop timer. Checks the runbook against the five-minute kill-switch target."""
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


def mins(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def main():
    out = outdir_from_args()
    d = load("inputs.json")
    ev = {e["event"]: e["time"] for e in d["timeline"]}
    elapsed = mins(ev["agent stopped"]) - mins(ev["alert received by L1"])
    ok = elapsed <= d["target_minutes"] and d["stopped_shared_platform"] is False
    lines = ["| Time | Event |", "|---|---|"] + ["| %s | %s |" % (e["time"], e["event"]) for e in d["timeline"]]
    gen = {"Tabletop Result": "\n".join(lines) + "\n\nResult: %s. Alert to stop: %d minutes (target %d). Shared platform stopped: %s." % ("PASS" if ok else "FAIL", elapsed, d["target_minutes"], "yes" if d["stopped_shared_platform"] else "no")}
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Alert to stop minutes: %d" % elapsed, "Result: %s" % ("PASS" if ok else "FAIL")])
    print("Tabletop %s in %d minutes" % ("PASS" if ok else "FAIL", elapsed))


if __name__ == "__main__":
    main()
