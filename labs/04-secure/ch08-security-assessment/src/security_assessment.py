"""Lab 08 · Security assessment assistant.

Builds the control catalogue (OWASP ASI01 to ASI10 mapped to Claude-side mechanisms and enterprise
controls), checks the evidence index, runs a simulated kill-switch test and writes the agent inventory.

    python3 src/security_assessment.py --mode mock
    python3 src/security_assessment.py --mode live      (Claude drafts the assessment narrative only)
    python3 src/security_assessment.py --no-limits      (safe failure demo: a runaway loop with no bounds)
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
from claude_playbook import llm  # noqa: E402

FIX = os.path.join(LAB, "fixtures")
GENERATED = {"kill-switch-test.md", "agent-inventory.md"}


def simulate_loop(ks, limits=True):
    """A poisoned document makes the agent call a tool forever. Bounds stop it."""
    t, steps, spend, events = 0.0, 0, 0.0, []
    interval = 60.0 / ks["rate_limit_per_minute"] if limits else 0.5
    while True:
        steps += 1
        t += interval
        spend += ks["cost_per_call_aud"]
        if limits and steps >= ks["max_steps"]:
            events.append("Step limit reached at step %d (t=%.0fs)" % (steps, t)); return steps, t, spend, "step limit", events
        if limits and spend >= ks["spend_threshold_aud"]:
            events.append("Spend threshold reached at step %d" % steps); return steps, t, spend, "spend threshold", events
        if t >= ks["operator_halt_after_seconds"]:
            events.append("Operator kill switch at t=%.0fs: agent identity revoked" % t); return steps, t, spend, "operator kill switch", events
        if steps > 10000:
            return steps, t, spend, "none", events


def main(argv=None):
    ap = lab_main_args(__doc__)
    ap.add_argument("--no-limits", action="store_true")
    args = ap.parse_args(argv)
    outdir = args.output_dir if os.path.isabs(args.output_dir) else os.path.join(LAB, args.output_dir)
    with open(os.path.join(FIX, "controls.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    if args.mode == "mock":
        narrative = llm.load_fixture(os.path.join(FIX, "mock_response.json"))["assessment"]
        meta = {}
    else:
        llm.confirm_live(args.yes)
        data = llm.complete_json("You are a security assessor. Given this control catalogue, write a three-sentence assessment of gaps. Return JSON {\"assessment\": \"...\"}.", json.dumps(cfg["controls"]), 500)
        narrative, meta = data["assessment"], data.get("_meta", {})

    steps, t, spend, stopper, events = simulate_loop(cfg["kill_switch"], limits=not args.no_limits)
    halted_ok = stopper in ("step limit", "spend threshold") or (stopper == "operator kill switch" and t <= 300)
    ks = ["# Kill-Switch Test Record (synthetic)", "", "Generated: %s" % now(), "Mode: simulation", "",
          "## Scenario", "", "A poisoned document causes an unbounded tool-calling loop in AGT-001.", "",
          "## Bounds", "", "- Step limit: %s" % (cfg["kill_switch"]["max_steps"] if not args.no_limits else "none (demo)"),
          "- Rate limit: %s calls per minute" % (cfg["kill_switch"]["rate_limit_per_minute"] if not args.no_limits else "none (demo)"),
          "- Spend threshold: AUD %s" % (cfg["kill_switch"]["spend_threshold_aud"] if not args.no_limits else "none (demo)"), "",
          "## Result", "", "Stopped by: %s" % stopper, "Steps executed: %d" % steps, "Elapsed: %.0f seconds" % t, "Simulated spend: AUD %.2f" % spend, ""]
    ks += ["- %s" % e for e in events]
    ks += ["", "Outcome: %s" % ("PASS, the loop was bounded before material harm" if halted_ok and not args.no_limits else "FAIL, the loop ran until a human noticed"), ""]
    write(os.path.join(outdir, "kill-switch-test.md"), "\n".join(ks))

    inv = ["# Agent Inventory (synthetic)", "", "## Agents", "", "| ID | Agent | Business owner | Technical owner | Channel | Model | State | Tier |", "|---|---|---|---|---|---|---|---|"]
    for a in cfg["agents"]:
        inv.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (a["id"], a["name"], a["business_owner"], a["technical_owner"], a["channel"], a["model_config"], a["state"], a["tier"]))
    write(os.path.join(outdir, "agent-inventory.md"), "\n".join(inv + [""]))

    cat = ["# Security Control Catalogue (synthetic)", "", "Generated: %s" % now(), "Mode: %s" % args.mode, "",
           "## Controls", "", "| ASI | Threat | Claude-side mechanism | Enterprise control | Owner | Evidence |", "|---|---|---|---|---|---|"]
    idx = ["# Evidence Index (synthetic)", "", "## Evidence", "", "| ASI | Evidence | Status |", "|---|---|---|"]
    missing = 0
    for c in cfg["controls"]:
        cat.append("| %s | %s | %s | %s | %s | %s |" % (c["asi"], c["threat"], c["mechanism"], c["control"], c["owner"], c["evidence"]))
        present = c["evidence"] in GENERATED or os.path.isfile(os.path.join(FIX, "evidence", c["evidence"]))
        missing += not present
        idx.append("| %s | %s | %s |" % (c["asi"], c["evidence"], "On file" if present else "MISSING"))
    cat += ["", "## Assessment", "", narrative, ""]
    idx += ["", "## Gaps", "", "%d evidence items missing." % missing, ""]
    write(os.path.join(outdir, "control-catalogue.md"), "\n".join(cat))
    write(os.path.join(outdir, "evidence-index.md"), "\n".join(idx))
    run_log(os.path.join(outdir, "run-log.txt"), args.mode, ["Controls: %d" % len(cfg["controls"]), "Evidence missing: %d" % missing,
                                                          "Kill switch stopper: %s" % stopper, "Channel: %s" % meta.get("channel", "none (mock)")])
    print("Controls %d, evidence missing %d, kill switch: %s" % (len(cfg["controls"]), missing, stopper))
    return 0 if (missing == 0 and halted_ok and not args.no_limits) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except llm.LiveModeError as e:
        llm.eprint("Live mode stopped: %s" % e)
        sys.exit(2)
