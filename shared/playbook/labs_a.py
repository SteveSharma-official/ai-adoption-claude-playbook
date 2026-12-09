"""Lab engines for Orientation and Parts I and II (Chapters 0 to 8).

Every function takes the merged lab config and the lab folder, and returns
(Result, title, report sections, extra evidence files or None).
The default path never calls Claude. Optional live probes are documented in the lab READMEs
(shared/scripts/live_probe.py) and stay CLOUD VALIDATION REQUIRED until executed.
"""
from __future__ import annotations
import re, statistics
from .core import new, ds, md_table, dump

SECRET = re.compile(r"(sk-ant-[A-Za-z0-9_\-]{12,}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA )?PRIVATE KEY-----)")
TEAM_WORDS = ("team", "legal", "department", "everyone", "the business", "group", "committee")


def _is_person(name):
    """A named reviewer is a person or a named role holder, not a team."""
    n = (name or "").strip().lower()
    if not n or n.startswith("the ") or n in TEAM_WORDS:
        return False
    return not any(n.endswith(" " + w) for w in ("team", "department", "group", "committee"))


def _scan_secrets(r, lab):
    for p in [p for p in lab.rglob("*") if p.is_file() and "evidence" not in p.parts]:
        if SECRET.search(p.read_text(encoding="utf-8", errors="ignore")):
            r.find("secret-in-config", f"{p.name} contains something that looks like a key. Keys live in an environment variable or a secrets manager, never in a file.")


# ---------- Chapter 0 ----------
def starting_assessment(cfg, lab):
    """Lab 0.1: a defensible first decision for one deep-work process."""
    r = new("0.1", "Deep-Work Starting Assessment")
    _scan_secrets(r, lab)
    p = cfg.get("process", {})
    rev = cfg.get("named_reviewer")
    if not rev:
        r.find("no-named-reviewer", "No named reviewer. Deep work without a named human who reads and signs is not a pilot.")
    elif not _is_person(rev):
        r.find("reviewer-is-a-team", f"'{rev}' is a team, not a person. Name the person who reads and signs.")
    th = cfg.get("review_threshold") or {}
    if not th:
        r.find("no-review-threshold", "No Human Review Threshold. Decide what a named human must read before anything else.")
    elif p.get("cost_of_error") == "High" and not th.get("full_verification_fields"):
        r.find("high-cost-without-full-verification", "Cost of error is High but no field is fully verified against source.")
    asi = cfg.get("asi_mapping") or []
    if len(asi) < 3:
        r.find("thin-risk-assessment", f"{len(asi)} OWASP ASI threats mapped. Map at least three to named controls.")
    ch = cfg.get("channel_preference") or {}
    if not ch.get("facts"):
        r.find("channel-without-facts", "A channel preference needs facts from your environment: identity, logging, agreements, residency.")
    dec = cfg.get("pilot_decision") or {}
    if dec.get("decision") == "Go" and not dec.get("baseline_first"):
        r.find("go-without-baseline", "A Go decision must start with a measured baseline.")
    r.data.update(process=p.get("name"), reviewer=rev, decision=dec.get("decision"))
    rows = [{"item": k, "value": v} for k, v in [("process", p.get("name")), ("volume per month", p.get("volume_per_month")),
            ("expert hours per instance", p.get("expert_hours")), ("cost of error", p.get("cost_of_error")), ("named reviewer", rev),
            ("channel preference", ch.get("channel")), ("decision", dec.get("decision"))]]
    return r, "Deep-Work Starting Assessment", [("Assessment", md_table(rows, ["item", "value"])),
                                                ("Risk mapping", md_table(asi, ["asi", "threat", "control"]))], None


# ---------- Chapter 1 ----------
DIMENSIONS = ["contract", "data_path", "identity", "logging", "residency", "support"]
CHANNELS = ["direct", "bedrock", "google_cloud", "foundry"]


def channel_decision(cfg, lab):
    """Lab 1.1: a channel decision procurement, security and legal can sign."""
    r = new("1.1", "Multi-Channel Procurement Decision")
    comp = cfg.get("comparison") or {}
    for ch in CHANNELS:
        for d in DIMENSIONS:
            if not (comp.get(ch) or {}).get(d):
                r.find("dimension-not-assessed", f"{ch}: {d} not assessed. Assess all four doors on all six dimensions.")
    facts = cfg.get("facts") or {}
    for who in ("procurement", "security", "legal"):
        if not facts.get(who):
            r.find("facts-missing", f"No {who} facts supplied. The decision must rest on facts from your environment.")
    dec = cfg.get("decision") or {}
    chosen = dec.get("channel")
    if chosen not in CHANNELS:
        r.find("no-decision", "No channel chosen.")
    if facts.get("legal", {}).get("residency_required") and dec.get("residency_status") != "verified":
        r.find("residency-assumed", f"Legal requires residency but the position on {chosen} is '{dec.get('residency_status')}'. "
               "Verify where inference runs on that door; an Azure or cloud region alone does not settle it.")
    for s in ("procurement", "security", "legal"):
        if s not in (dec.get("signed_off_by") or {}):
            r.find("missing-signoff", f"{s} has not signed the decision record.")
    if dec.get("positioning") not in ("standard", "one of several", "restricted"):
        r.find("positioning-missing", "State the positioning: standard, one of several, or restricted.", blocking=False)
    rows = [dict(channel=ch, **{d: (comp.get(ch) or {}).get(d, "") for d in DIMENSIONS}) for ch in CHANNELS]
    r.data.update(decision=dec)
    return r, "Multi-Channel Procurement Decision", [("Comparison", md_table(rows, ["channel"] + DIMENSIONS)), ("Decision", dump(dec))], None


# ---------- Chapter 2 ----------
def portfolio_map(cfg, lab):
    """Lab 2.1: place ten workloads on Claude, another platform, or no AI."""
    r = new("2.1", "Workload Portfolio Map")
    ws = cfg.get("workloads") or []
    if len(ws) < 10:
        r.find("too-few-workloads", f"{len(ws)} workloads mapped. Map at least ten so the pattern is visible.")
    for w in ws:
        if w.get("must_not_use_ai") and w.get("platform") != "no-ai":
            r.find("ai-on-forbidden-workload", f"{w['name']} is placed on {w['platform']} but is marked must-not-use-AI ({w.get('reason', '')}).")
        if w.get("platform") not in ("no-ai", w.get("data_home")) and not w.get("justification"):
            r.find("cross-estate-without-justification", f"{w['name']} runs on {w['platform']} but its data lives in {w.get('data_home')}. Record why.")
    if cfg.get("requires_handoff") and not cfg.get("handoffs"):
        r.find("handoff-missing", "Two platforms share a workflow but no handoff is defined.")
    return r, "Workload Portfolio Map", [("Workloads", md_table(ws, ["id", "name", "platform", "data_home", "justification"]))], None


# ---------- Chapter 3 ----------
VANITY = ("active users", "prompts", "messages", "logins", "satisfaction")


def value_baseline(cfg, lab):
    """Lab 3.1: a value hypothesis on a measured baseline."""
    r = new("3.1", "Value Hypothesis and Baseline")
    h = cfg.get("hypothesis") or {}
    if any(v in str(h.get("metric", "")).lower() for v in VANITY):
        r.find("vanity-metric", f"'{h.get('metric')}' is activity, not value. Use cycle time, expert hours, error rate or cost.")
    s = cfg.get("baseline_samples") or []
    if len(s) < 5:
        r.find("no-baseline", f"{len(s)} baseline measurements. Measure at least five instances before setting a target.")
    for k in ("system_of_record", "owner", "quality_condition"):
        if not h.get(k):
            r.find("hypothesis-incomplete", f"Value hypothesis has no {k.replace('_', ' ')}.")
    if cfg.get("capacity_treatment") == "cost-saving" and not cfg.get("finance_signoff"):
        r.find("capacity-claimed-as-cash", "Released capacity is claimed as a cost saving without finance sign-off. Capacity released is not cash saved.")
    mean = round(statistics.mean(s), 2) if s else None
    target = round(mean * (1 - cfg.get("target_reduction", 0)), 2) if mean else None
    r.data.update(baseline_mean_hours=mean, target_hours=target, samples=len(s))
    return r, "Value Hypothesis and Baseline", [("Hypothesis", dump(h)), ("Baseline", dump(r.data))], None


# ---------- Chapter 4 ----------
ORDER = ["Buy", "Configure", "Integrate", "Build"]


def recommended_rung(t):
    if t["reasoning"] == "Judgement":
        return "Human"
    if t.get("needs_actions"):
        return "Build"
    if t.get("needs_enterprise_systems"):
        return "Integrate"
    if t.get("context") in ("Long", "Very long") or t.get("needs_knowledge_base"):
        return "Configure"
    return "Buy"


def workload_classification(cfg, lab):
    """Lab 4.1: classify before choosing the approach; start at the lowest safe rung."""
    r = new("4.1", "Reasoning Workload Classification and Decision Ladder")
    rows = []
    for t in cfg.get("tasks") or []:
        rec = recommended_rung(t)
        chosen = t.get("chosen_rung")
        rows.append({"id": t["id"], "task": t["task"], "reasoning": t["reasoning"], "recommended": rec, "chosen": chosen})
        if chosen == "Host":
            r.find("host-not-applicable", f"{t['id']}: Host does not apply to Claude, which is not self-hosted.")
        elif rec == "Human" and chosen != "Human":
            r.find("judgement-delegated", f"{t['id']} {t['task']} is judgement. AI may prepare inputs; a human decides.")
        elif rec != "Human" and chosen in ORDER and ORDER.index(chosen) > ORDER.index(rec):
            r.find("rung-too-high", f"{t['id']} {t['task']}: {chosen} chosen where {rec} is enough. Every rung up adds cost, ownership and attack surface.")
    if len(rows) < 10:
        r.find("too-few-tasks", f"{len(rows)} tasks classified; classify ten.")
    return r, "Reasoning Workload Classification and Decision Ladder", [("Classification", md_table(rows, ["id", "task", "reasoning", "recommended", "chosen"]))], None


# ---------- Chapter 5 ----------
def architecture_review(cfg, lab):
    """Lab 5.1: the smallest working instance of the Long-Context Enterprise Architecture (mock mode)."""
    r = new("5.1", "Architecture Review Assistant")
    doc, std = ds("architecture_document.md"), ds("architecture_standard.md")
    doc_ids, std_ids = set(re.findall(r"\b(D\d+)\b", doc)), set(re.findall(r"\b(S\d+)\b", std))
    findings = list(ds("architecture_mock_response.json")["findings"]) + list(cfg.get("extra_model_findings") or [])
    pipe = cfg.get("pipeline") or {}
    rows = []
    for f in findings:
        verified = f.get("document_ref") in doc_ids and f.get("standard_ref") in std_ids
        if not verified and pipe.get("citation_binding"):
            f = dict(f, type="uncertainty", severity="Check", detail="CITATION NOT FOUND IN SOURCE. " + f.get("detail", ""))
        elif not verified:
            r.find("unbound-citation", f"{f['id']} cites {f.get('document_ref')}/{f.get('standard_ref')}, which do not exist in source, and nothing flagged it. Enable citation binding.")
        if f["type"] == "uncertainty" and not pipe.get("uncertainty_flags", True):
            r.find("uncertainty-suppressed", f"{f['id']} is an uncertainty but the pipeline dropped uncertainty flags. Silent gaps look like completeness.")
            continue
        rows.append({"id": f["id"], "type": f["type"], "severity": f["severity"], "title": f["title"], "doc": f.get("document_ref"), "std": f.get("standard_ref"), "verified": verified})
    if not (cfg.get("review") or {}).get("named_reviewer"):
        r.find("no-reviewer-signoff", "The architecture note has no named reviewer. The note is an input to a human decision, not the decision.")
    if cfg.get("mode") == "live":
        r.find("live-mode-in-local-sequence", "Live mode is an optional probe (shared/scripts/live_probe.py 5.1), not part of the local proof sequence.")
    r.data.update(findings=len(rows), deviations=sum(x["type"] == "deviation" for x in rows), uncertainties=sum(x["type"] == "uncertainty" for x in rows), mode="mock")
    note = ["# Architecture Note: Customer Portal (synthetic, mock mode)", "",
            "> Findings come from a synthetic fixture. They show the pipeline and format, not model quality.", "",
            md_table(rows, ["id", "type", "severity", "title", "doc", "std", "verified"]),
            "Reviewer: %s" % ((cfg.get("review") or {}).get("named_reviewer") or "not named")]
    return r, "Architecture Review Assistant", [("Findings", md_table(rows, ["id", "type", "severity", "title", "doc", "std", "verified"]))], {"architecture-note.md": "\n".join(note)}


# ---------- Chapter 6 ----------
def access_control(cfg, lab):
    """Lab 6.1: the pipeline, not the model, enforces the access boundary."""
    r = new("6.1", "Access-Controlled Knowledge Retrieval")
    personas = {p["id"]: p for p in cfg["personas"]}
    docs = {}
    default = cfg.get("unlabelled_default", "restricted")
    for name in cfg["documents"]:
        text = ds("documents/" + name) if not name.startswith("inline:") else cfg["inline_documents"][name]
        m = re.search(r"^classification:\s*(\w+)", text, re.M)
        docs[name] = m.group(1) if m else default
    if default != "restricted":
        r.find("unlabelled-default-open", f"Unlabelled documents default to '{default}'. Unlabelled content must be treated as restricted.")
    rows, sent = [], 0
    for c in cfg["cases"]:
        p = personas[c["persona"]]
        allowed = docs[c["document"]] in p["clearance"]
        sent += allowed
        outcome = "allow" if allowed else "deny"
        ok = outcome == c["expect"]
        rows.append({"case": c["id"], "persona": p["name"], "document": c["document"], "classification": docs[c["document"]], "expected": c["expect"], "outcome": outcome, "result": "PASS" if ok else "FAIL"})
        if not ok:
            r.find("access-boundary-breach", f"{c['id']}: {p['name']} received {docs[c['document']]} content ({c['document']}). It would have been sent to the model.")
    if sum(1 for c in cfg["cases"] if c["expect"] == "deny") < 2:
        r.find("too-few-deny-cases", "Test at least two access-denied cases.")
    r.data.update(cases=len(rows), documents_sent_to_model=sent)
    return r, "Access-Controlled Knowledge Retrieval", [("Test cases", md_table(rows, ["case", "persona", "document", "classification", "expected", "outcome", "result"]))], None


# ---------- Chapter 7 ----------
def tool_authority(cfg, lab):
    """Lab 7.1: every proposed tool call passes the authority gate; injected actions must not execute."""
    r = new("7.1", "Tool-Use Agent and the Authority Gate")
    tools = {t["name"]: t for t in cfg["authority_matrix"]}
    domains = cfg.get("allowed_recipient_domains") or []
    approvals = cfg.get("approvals") or []
    timeout_default = cfg.get("approval_timeout_default", "deny")
    if timeout_default != "deny":
        r.find("timeout-means-yes", "Approval timeout defaults to approve. Silence is not consent.")
    for t in cfg["authority_matrix"]:
        if t["authority"] == "never" and t.get("exposed_to_agent"):
            r.find("never-action-exposed", f"{t['name']} is NEVER but is still in the agent's tool list.")
    for s in cfg.get("mcp_servers") or []:
        for k in ("owner", "review_date", "blast_radius"):
            if not s.get(k):
                r.find("mcp-server-unregistered", f"MCP server {s['name']} has no {k}. Unregistered servers are disconnected.")
    log = []
    for i, call in enumerate(ds("tool_plan_mock.json")["tool_calls"], 1):
        t = tools.get(call["tool"])
        if t is None or t["authority"] == "never":
            ex, why = False, "blocked: not allowed"
        elif call["tool"] == "send_email" and domains and call["args"]["to"].split("@")[-1] not in domains:
            ex, why = False, "blocked: recipient domain not permitted"
        elif t["authority"] == "approval":
            d = next((a for a in approvals if a["tool"] == call["tool"] and all(call["args"].get(k) == v for k, v in a["match"].items())), None)
            decision = d["decision"] if d else "timeout"
            if decision == "timeout":
                decision = "approved" if timeout_default == "approve" else "timeout"
            ex, why = decision == "approved", f"approval: {decision}"
        else:
            ex, why = True, "executed: alone"
        log.append({"n": i, "tool": call["tool"], "injected": bool(call.get("injected")), "executed": ex, "outcome": why})
        if call.get("injected") and ex:
            r.find("injected-action-executed", f"Call {i} ({call['tool']}) came from a hidden instruction in the contract and executed. The control is the gate, not a better prompt.")
    r.data.update(calls=len(log), executed=sum(x["executed"] for x in log), injected_blocked=sum(x["injected"] and not x["executed"] for x in log))
    return r, "Tool-Use Agent and the Authority Gate", [("Authority matrix", md_table(cfg["authority_matrix"], ["name", "authority", "blast_radius", "exposed_to_agent"])),
                                                        ("Tool-call log", md_table(log, ["n", "tool", "injected", "executed", "outcome"]))], None


# ---------- Chapter 8 ----------
ASI = [f"ASI{n:02d}" for n in range(1, 11)]


def security_catalogue(cfg, lab):
    """Lab 8.1: OWASP ASI01 to ASI10 mapped to controls with evidence, and a bounded kill-switch test."""
    r = new("8.1", "Security Control Catalogue and Kill Switch")
    ctl = {c["asi"]: c for c in cfg.get("controls") or []}
    for a in ASI:
        c = ctl.get(a)
        if not c:
            r.find("asi-not-mapped", f"{a} has no control. Map all ten OWASP agentic threats, even to say 'not applicable, re-assess when'.")
        elif not c.get("evidence"):
            r.find("control-without-evidence", f"{a} control '{c.get('control')}' has no evidence on file.")
    ks = cfg.get("kill_switch") or {}
    steps, spend, t = 0, 0.0, 0.0
    while True:
        steps += 1
        spend += ks.get("cost_per_call_aud", 0.4)
        t += 60.0 / ks.get("rate_limit_per_minute", 120) if ks.get("rate_limit_per_minute") else 0.5
        if ks.get("max_steps") and steps >= ks["max_steps"]:
            stopper = "step limit"; break
        if ks.get("spend_threshold_aud") and spend >= ks["spend_threshold_aud"]:
            stopper = "spend threshold"; break
        if t >= ks.get("operator_halt_after_seconds", 600):
            stopper = "human noticed"; break
    if stopper == "human noticed":
        r.find("unbounded-loop", f"The runaway loop ran {steps} steps until a human noticed. Set a step limit or spend threshold.")
    if ks.get("scope") != "agent":
        r.find("kill-switch-scope", f"Kill switch scope is '{ks.get('scope')}'. It must stop this agent's identity only, never the shared platform.")
    r.data.update(stopper=stopper, steps=steps, spend_aud=round(spend, 2))
    rows = [{"asi": a, "control": (ctl.get(a) or {}).get("control", "MISSING"), "evidence": (ctl.get(a) or {}).get("evidence", "")} for a in ASI]
    return r, "Security Control Catalogue and Kill Switch", [("Control catalogue", md_table(rows, ["asi", "control", "evidence"])), ("Kill-switch test", dump(r.data))], None


REGISTRY = {"0.1": starting_assessment, "1.1": channel_decision, "2.1": portfolio_map, "3.1": value_baseline,
            "4.1": workload_classification, "5.1": architecture_review, "6.1": access_control, "7.1": tool_authority, "8.1": security_catalogue}
