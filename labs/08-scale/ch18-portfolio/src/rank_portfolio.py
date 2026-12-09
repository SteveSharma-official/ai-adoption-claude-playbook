"""Lab 18 · Portfolio prioritisation."""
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
    ucs = d["use_cases"]
    for u in ucs:
        u["total"] = u["value"] + u["feasibility"] + u["fit"]
        u["eligible"] = u["data_readiness"] >= d["data_readiness_threshold"]
    ucs.sort(key=lambda u: (-u["eligible"], -u["total"]))
    rows = ["| ID | Use case | Value | Feasibility | Fit | Data readiness | Total | Status |", "|---|---|---|---|---|---|---|---|"]
    funded = [u for u in ucs if u["eligible"]][:5]
    for u in ucs:
        st = "Funded" if u in funded else ("Deferred: data readiness below threshold" if not u["eligible"] else "Deferred: below the top five")
        rows.append("| %s | %s | %d | %d | %d | %d | %d | %s |" % (u["id"], u["name"], u["value"], u["feasibility"], u["fit"], u["data_readiness"], u["total"], st))
    gen = {"Ranking": "\n".join(rows),
           "Funded": "Funded: %s. Deferred use cases receive written feedback on what must change to be reconsidered next quarter." % ", ".join(u["name"] for u in funded)}
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Use cases: %d" % len(ucs), "Funded: %d" % len(funded)])
    print("Funded %d of %d" % (len(funded), len(ucs)))


if __name__ == "__main__":
    main()
