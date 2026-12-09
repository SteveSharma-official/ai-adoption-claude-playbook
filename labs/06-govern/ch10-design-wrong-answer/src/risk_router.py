"""Lab 10 · Design for the wrong answer.

A deterministic risk router: the workflow, not Claude, decides the review path from request metadata.
The lab checks that every output was routed correctly, that the reviewer verified what the threshold
requires, that seeded errors were caught, and that rejections are logged.

    python3 src/risk_router.py
    python3 src/risk_router.py --flat-review    (safe failure demo: every item gets self-review)
"""
import json
import os
import sys

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = LAB
while not os.path.isdir(os.path.join(ROOT, "shared", "claude_playbook")):
    ROOT = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, "shared"))

from claude_playbook import lab_main_args, run_log, write, now  # noqa: E402

FIX = os.path.join(LAB, "fixtures")


def route(item, flat=False):
    if flat:
        return "Low"
    if (not item["standard"]) or item["value_aud"] > 100000 or item["liability_clause"]:
        return "High"
    if item["value_aud"] > 0:
        return "Medium"
    return "Low"


def main(argv=None):
    ap = lab_main_args(__doc__)
    ap.add_argument("--flat-review", action="store_true")
    args = ap.parse_args(argv)
    outdir = args.output_dir if os.path.isabs(args.output_dir) else os.path.join(LAB, args.output_dir)
    th = json.load(open(os.path.join(FIX, "thresholds.json"), encoding="utf-8"))
    items = json.load(open(os.path.join(FIX, "outputs.json"), encoding="utf-8"))["items"]
    levels = {l["level"]: l for l in th["levels"]}
    rows, problems = [], []
    for it in items:
        lvl = route(it, args.flat_review)
        need = set(levels[lvl]["must_verify"])
        done = set(it["review"]["verified"])
        complete = need <= done
        caught = (it["seeded_error"] is None) or (it["review"]["decision"] == "reject")
        if args.flat_review and it["seeded_error"]:
            caught = False   # self-review on a summary does not check source
        if not complete:
            problems.append("%s: reviewer did not verify %s" % (it["id"], ", ".join(sorted(need - done))))
        if not caught:
            problems.append("%s: seeded error not caught (%s)" % (it["id"], it["seeded_error"]))
        rows.append((it, lvl, complete, caught))

    t = ["# Human Review Threshold (synthetic)", "", "Owner: %s" % th["owner"], "", "## Threshold Table", "",
         "| Risk level | Trigger | Review path | Reviewer action |", "|---|---|---|---|"]
    for l in th["levels"]:
        t.append("| %s | %s | %s | %s |" % (l["level"], l["trigger"], l["path"], l["action"]))
    t += ["", "## Rule", "", "Claude does not decide the review path. The workflow routes on request metadata.", ""]
    write(os.path.join(outdir, "human-review-threshold.md"), "\n".join(t))

    w = ["# Workflow Design Pack (synthetic)", "", "Generated: %s" % now(), "", "## Routing", "",
         "| Item | Document | Value (AUD) | Routed to | Path |", "|---|---|---|---|---|"]
    for it, lvl, _, _ in rows:
        w.append("| %s | %s | %s | %s | %s |" % (it["id"], it["doc"], "{:,}".format(it["value_aud"]), lvl, levels[lvl]["path"]))
    w += ["", "## Failure Paths", "",
          "- Wrong answer: reviewer rejects, output returns to drafter with the reason logged.",
          "- Missing answer: coverage check flags required fields not found; item routes to strict review.",
          "- Conflicting answer: two sources disagree; item escalates to the senior reviewer.", ""]
    write(os.path.join(outdir, "workflow-design.md"), "\n".join(w))

    s = ["# Reviewer Sign-off Log (synthetic)", "", "## Decisions", "",
         "| Item | Risk level | Reviewer | Verified | Decision | Seconds | Note | Check |", "|---|---|---|---|---|---|---|---|"]
    for it, lvl, complete, caught in rows:
        r = it["review"]
        s.append("| %s | %s | %s | %s | %s | %d | %s | %s |" % (it["id"], lvl, r["reviewer"], ", ".join(r["verified"]) or "summary only",
                                                         r["decision"], r["seconds"], r.get("note", ""), "OK" if complete and caught else "PROBLEM"))
    s += ["", "## Findings", ""] + (["- %s" % p for p in problems] or ["- Every item was routed, verified to its threshold and logged. Seeded errors were caught."]) + [""]
    s += ["Named reviewer: Head of Legal (synthetic) signs the log for the lab", ""]
    write(os.path.join(outdir, "reviewer-signoff-log.md"), "\n".join(s))
    run_log(os.path.join(outdir, "run-log.txt"), "deterministic", ["Items: %d" % len(rows), "Problems: %d" % len(problems), "Flat review demo: %s" % args.flat_review])
    print("Items %d, problems %d" % (len(rows), len(problems)))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
