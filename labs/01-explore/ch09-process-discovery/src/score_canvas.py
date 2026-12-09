"""Lab 09 · Discovery canvas scorer."""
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

W = {"volume": 1.0, "effort": 1.5, "cost_of_error": 1.5, "data_readiness": 1.0, "checkability": 1.5}


def main():
    out = outdir_from_args()
    cands = load("inputs.json")["candidates"]
    for c in cands:
        c["total"] = round(sum(c[k] * w for k, w in W.items()), 1)
        c["eligible"] = c["checkability"] >= 3 and c["named_reviewer"] != "" and c["data_readiness"] >= 3
    cands.sort(key=lambda c: (-c["eligible"], -c["total"]))
    rows = ["| ID | Process | Volume | Effort | Cost of error | Data readiness | Checkability | Weighted | Eligible |", "|---|---|---|---|---|---|---|---|---|"]
    for c in cands:
        rows.append("| %s | %s | %d | %d | %d | %d | %d | %.1f | %s |" % (c["id"], c["process"], c["volume"], c["effort"], c["cost_of_error"], c["data_readiness"], c["checkability"], c["total"], "Yes" if c["eligible"] else "No"))
    best = cands[0]
    gen = {"Scores": "\n".join(rows) + "\n\nWeights: effort, cost of error and checkability count 1.5; volume and data readiness count 1.0. A process is eligible only with checkability and data readiness of at least 3 and a named reviewer.",
           "Selection": "Selected: %s (%s), weighted score %.1f, named reviewer %s. The obvious candidate, %s, was not selected: %s." % (best["id"], best["process"], best["total"], best["named_reviewer"], cands[-1]["process"], cands[-1]["note"])}
    render(out, gen)
    run_log(os.path.join(out, "run-log.txt"), "calculator", ["Candidates: %d" % len(cands), "Selected: %s" % best["id"]])
    print("Selected %s" % best["process"])


if __name__ == "__main__":
    main()
