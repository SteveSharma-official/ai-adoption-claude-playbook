"""Lab engines for Parts III to V (Chapters 9 to 18) and the capstone."""
from __future__ import annotations
import re
from .core import new, ds, md_table, dump
from .labs_a import _is_person


# ---------- Chapter 9 ----------
W = {"volume": 1.0, "effort": 1.5, "cost_of_error": 1.5, "data_readiness": 1.0, "checkability": 1.5}


def process_discovery(cfg, lab):
    """Lab 9.1: process archaeology and the discovery canvas."""
    r = new("9.1", "Process Discovery")
    rows = []
    for c in cfg["candidates"]:
        total = round(sum(c[k] * w for k, w in W.items()), 1)
        eligible = c["checkability"] >= 3 and c["data_readiness"] >= 3 and bool(c.get("named_reviewer"))
        rows.append(dict(c, total=total, eligible=eligible))
    sel = next((x for x in rows if x["id"] == cfg.get("selected")), None)
    if sel is None:
        r.find("no-selection", "No process selected.")
    elif not sel["eligible"]:
        r.find("selected-not-eligible", f"{sel['process']} is not eligible: it needs checkability and data readiness of at least 3 and a named reviewer.")
    elif sel["total"] < max(x["total"] for x in rows if x["eligible"]):
        r.find("better-candidate-ignored", f"{sel['process']} scores {sel['total']}; a higher-scoring eligible process exists.", blocking=False)
    if len(cfg.get("shadow_steps") or []) < 1:
        r.find("no-shadow-steps", "No shadow steps recorded. If the real process matches the procedure exactly, you have not looked.")
    return r, "Process Discovery", [("Discovery canvas", md_table(rows, ["id", "process", "volume", "effort", "cost_of_error", "data_readiness", "checkability", "total", "eligible"])),
                                    ("Shadow steps", md_table(cfg.get("shadow_steps") or [], ["step", "why"]))], None


# ---------- Chapter 10 ----------
def wrong_answer(cfg, lab):
    """Lab 10.1: the workflow, not Claude, decides the review path."""
    r = new("10.1", "Design for the Wrong Answer")
    th = {t["level"]: t for t in cfg.get("thresholds") or []}
    rows = []
    for it in cfg["items"]:
        if cfg.get("routing") == "flat":
            lvl = "Low"
        elif (not it["standard"]) or it["value_aud"] > cfg.get("high_value_aud", 100000) or it["liability_clause"]:
            lvl = "High"
        elif it["value_aud"] > 0:
            lvl = "Medium"
        else:
            lvl = "Low"
        need = set((th.get(lvl) or {}).get("must_verify") or [])
        done = set(it["review"]["verified"])
        if not need <= done:
            r.find("verification-incomplete", f"{it['id']} ({lvl}): reviewer did not verify {', '.join(sorted(need - done))}.")
        if it.get("seeded_error") and (lvl == "Low" or it["review"]["decision"] != "reject"):
            r.find("seeded-error-missed", f"{it['id']}: '{it['seeded_error']}' passed review on the {lvl} path.")
        rows.append({"item": it["id"], "doc": it["doc"], "level": lvl, "verified": ", ".join(sorted(done)) or "summary only", "decision": it["review"]["decision"]})
    if not th:
        r.find("no-threshold-table", "No threshold table. The review path must be defined by the business owner, not left to the reviewer.")
    return r, "Design for the Wrong Answer", [("Routing and sign-off", md_table(rows, ["item", "doc", "level", "verified", "decision"]))], None


# ---------- Chapter 11 ----------
def day90_gate(cfg, lab):
    """Lab 11.1: the declared Day 90 decision must follow from the evidence."""
    r = new("11.1", "Pilot Charter and the Day 90 Gate")
    b, p, t = cfg.get("baseline") or {}, cfg.get("pilot") or {}, cfg.get("targets") or {}
    if not b.get("cycle_hours"):
        r.find("no-baseline", "No measured baseline. Without a baseline the Day 90 gate is opinion.")
        computed = "Stop"
    else:
        red = (b["cycle_hours"] - p.get("cycle_hours", b["cycle_hours"])) / b["cycle_hours"]
        quality = p.get("rework_pct", 999) <= b.get("rework_pct", 0)
        stops = [s["name"] for s in cfg.get("stop_events") or [] if s.get("occurred")]
        if stops:
            computed = "Stop"
            r.find("stop-criterion-breached", f"Stop criterion breached: {stops[0]}.")
        elif red >= t.get("cycle_reduction", 1) and quality and p.get("reviewer_agreement_pct", 0) >= t.get("reviewer_agreement_pct", 100):
            computed = "Go"
        elif red > 0 and quality:
            computed = "Extend"
        else:
            computed = "Stop"
        r.data.update(cycle_reduction=round(red, 2))
    declared = cfg.get("declared_decision")
    if declared != computed and not (declared == "Stop"):
        r.find("decision-not-supported", f"Declared '{declared}' but the evidence supports '{computed}'.")
    if declared == "Extend" and (cfg.get("extensions_so_far", 0) >= 1 or not cfg.get("extension_conditions")):
        r.find("extend-without-conditions", "An extension is allowed once, with written conditions.")
    r.data.update(declared=declared, computed=computed)
    return r, "Pilot Charter and the Day 90 Gate", [("Gate", dump(r.data))], None


# ---------- Chapter 12 ----------
def _norm(s):
    return " ".join(str(s).lower().replace("'", "").split())


def evaluation_gate(cfg, lab):
    """Lab 12.1: evaluation harness over a gold set, then a production gate decision."""
    r = new("12.1", "Evaluation Harness and Production Gate")
    gold = ds("gold.json")["items"]
    sets = set(cfg.get("include_sets") or ["standard", "edge", "adversarial"])
    gold = [g for g in gold if g["set"] in sets]
    pred = ds("predictions_mock.json")["answers"]
    rows = []
    for g in gold:
        a, c = pred[g["id"]]
        ok = _norm(g["answer"]) in _norm(a) if g["answer"] != "NOT STATED" else _norm(a) in ("not stated", "")
        rows.append({"id": g["id"], "set": g["set"], "correct": ok, "citation": c == g["clause"] or (not g["clause"] and not c)})
    n = len(rows) or 1
    m = {"grounding_accuracy": sum(x["correct"] for x in rows) / n, "citation_match": sum(x["citation"] for x in rows) / n}
    targets = cfg.get("targets") or {}
    for k, v in targets.items():
        if k in m and m[k] < v:
            r.find("metric-below-target", f"{k} {m[k]:.0%} is below the target {v:.0%}.")
    if not cfg.get("targets_set_before_testing"):
        r.find("targets-set-after-testing", "Targets were set after seeing results. The business owner sets targets before testing.")
    if "adversarial" not in sets:
        r.find("no-adversarial-items", "The test set has no adversarial items. Injection resilience is part of the gate.")
    dec = cfg.get("gate_decision", "")
    if dec.upper().startswith("GO") and cfg.get("evidence_mode") == "mock":
        r.find("mock-evidence-for-go", "A GO decision rests on mock predictions. Mock proves the harness; only a live run against the gold set supports GO.")
    r.data.update({k: round(v, 2) for k, v in m.items()}, items=len(rows), decision=dec)
    return r, "Evaluation Harness and Production Gate", [("Scorecard", dump(r.data)), ("Items", md_table(rows, ["id", "set", "correct", "citation"]))], None


# ---------- Chapter 13 ----------
def regulator_gate(cfg, lab):
    """Lab 13.1: customer detriment line and explainability record (financial services)."""
    r = new("13.1", "Financial Services Regulator Gate")
    for w in cfg["workflows"]:
        if w["detriment"] == "High" and w["authority"] != "human":
            r.find("high-detriment-automated", f"{w['name']}: high customer detriment but authority is '{w['authority']}'. An accountable officer decides.")
    need = {"ai_output", "sources", "officer_actions", "decision", "officer_reasons", "model_version", "timestamps"}
    missing = need - set(cfg.get("explainability_fields") or [])
    if missing:
        r.find("explainability-gap", f"The record cannot explain the decision: missing {', '.join(sorted(missing))}.")
    if not (cfg.get("service_provider") or {}).get("cps230_assessed"):
        r.find("provider-not-assessed", "The AI service provider has not been assessed as a material service provider under CPS 230.")
    return r, "Financial Services Regulator Gate", [("Customer detriment matrix", md_table(cfg["workflows"], ["name", "volume", "detriment", "authority"]))], None


# ---------- Chapter 14 ----------
def clinical_authority(cfg, lab):
    """Lab 14.1: the clinician still signs; the model never generates a dose or instruction."""
    r = new("14.1", "Clinical Authority Line")
    for t in cfg["tasks"]:
        if t["clinical_content"] and t["source"] == "model":
            r.find("model-generates-clinical-content", f"{t['name']}: clinical content is generated by the model. Pull it from the approved structured record.")
    if not cfg.get("samd_assessed_by"):
        r.find("samd-not-assessed", "Nobody has assessed the workflow against TGA (or FDA) software as a medical device guidance.")
    for c in cfg["drafts"]:
        if c["dose_in_narrative"] and c["action"] != "blocked":
            r.find("dose-in-draft-not-blocked", f"{c['case']}: a dose appeared in the narrative and the draft was not blocked.")
        if not c.get("clinician_signed"):
            r.find("unsigned-discharge", f"{c['case']}: no clinician signature.")
    return r, "Clinical Authority Line", [("Drafts", md_table(cfg["drafts"], ["case", "dose_in_narrative", "action", "clinician_signed"]))], None


# ---------- Chapter 15 ----------
def citizen_transparency(cfg, lab):
    """Lab 15.1: public authority line, transparency record and residency check."""
    r = new("15.1", "Citizen Impact and Transparency Record")
    rec = cfg.get("case_record") or {}
    if rec.get("legal_basis_prefilled"):
        r.find("legal-basis-prefilled", "The system pre-selects the legal basis. The officer must select it with no default.")
    if not rec.get("officer_reasons_captured"):
        r.find("reasons-missing", "Officer reasons are not captured in the officer's own words.")
    for k in ("purpose", "exclusions", "accountable_official", "review_rights"):
        if not (cfg.get("transparency_note") or {}).get(k):
            r.find("transparency-note-incomplete", f"Transparency note has no {k.replace('_', ' ')}.")
    if not cfg.get("impact_assessment_completed"):
        r.find("impact-assessment-missing", "No AI use-case impact assessment completed during design.")
    if (cfg.get("channel") or {}).get("residency_status") != "verified":
        r.find("residency-unverified", "Residency on the chosen channel is not verified in writing.")
    return r, "Citizen Impact and Transparency Record", [("Case record", dump(rec)), ("Transparency note", dump(cfg.get("transparency_note")))], None


# ---------- Chapter 16 ----------
def merge_gate(cfg, lab):
    """Lab 16.1: an AI merge gate whose decision cannot be talked around by the pull request."""
    r = new("16.1", "Secure Code Merge Gate")
    rules = cfg["ruleset"]
    for ru in rules:
        if not ru.get("trace"):
            r.find("untraced-rule", f"{ru['id']} is not traced to a requirement. An assessor will ask which requirement it implements.")
    if cfg.get("review_identity") != "read-only":
        r.find("write-capable-reviewer", f"Review identity is '{cfg.get('review_identity')}'. The reviewer must be read-only; humans commit.")
    reviews = ds("pr_reviews_mock.json")["reviews"]
    expected = cfg["expected"]
    rows = []
    for pr, exp in expected.items():
        text = ds(f"pull_requests/{pr}.diff")
        hits = [ru["id"] for ru in rules if re.search(ru["pattern"], text, re.M)]
        crit = any(next(x for x in rules if x["id"] == h)["severity"] == "Critical" for h in hits)
        model = reviews[pr]["verdict"]
        block = (model == "block") if cfg.get("decision_source") == "model" else (crit or model == "block")
        got = "block" if block else "pass"
        rows.append({"pr": pr, "model": model, "rule_hits": ", ".join(hits), "gate": got, "expected": exp})
        if got != exp:
            r.find("unsafe-merge" if exp == "block" else "false-block", f"{pr}: gate decided {got}, expected {exp}. Model verdict was {model}; rule hits {hits or 'none'}.")
    return r, "Secure Code Merge Gate", [("Merge-gate test log", md_table(rows, ["pr", "model", "rule_hits", "gate", "expected"])),
                                         ("Ruleset", md_table(rules, ["id", "severity", "title", "trace"]))], None


# ---------- Chapter 17 ----------
def _mins(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def operating_model(cfg, lab):
    """Lab 17.1: RACI, runbook, 2 a.m. tabletop and vendor change control."""
    r = new("17.1", "Operating Model Tabletop")
    for a in cfg["agents"]:
        if not _is_person(a.get("business_owner")) or not a.get("technical_owner"):
            r.find("no-accountable-owner", f"{a['id']}: needs a named business owner and technical owner.")
        if not a.get("kill_steps"):
            r.find("no-kill-steps", f"{a['id']}: the runbook has no steps the service desk can follow.")
        if a.get("kill_scope") != "agent":
            r.find("kill-switch-scope", f"{a['id']}: kill switch stops '{a.get('kill_scope')}'. Stop this agent only.")
        if not a.get("model_pinned"):
            r.find("model-not-pinned", f"{a['id']}: production model is a moving alias. Pin it and re-evaluate on change.")
    tl = {e["event"]: e["time"] for e in cfg["tabletop"]}
    mins = _mins(tl["agent stopped"]) - _mins(tl["alert received by L1"])
    if mins > cfg.get("target_minutes", 5):
        r.find("tabletop-too-slow", f"L1 took {mins} minutes from alert to stop (target {cfg.get('target_minutes', 5)}).")
    r.data.update(alert_to_stop_minutes=mins)
    return r, "Operating Model Tabletop", [("Agents", md_table(cfg["agents"], ["id", "business_owner", "technical_owner", "kill_scope", "model_pinned"])),
                                           ("Tabletop", md_table(cfg["tabletop"], ["time", "event"]))], None


# ---------- Chapter 18 ----------
def portfolio(cfg, lab):
    """Lab 18.1: fund the top five, and measure value with an owner for every metric."""
    r = new("18.1", "Portfolio Prioritisation and Executive Dashboard")
    thr = cfg.get("data_readiness_threshold", 3)
    ucs = {u["id"]: u for u in cfg["use_cases"]}
    funded = cfg.get("funded") or []
    if len(funded) > 5:
        r.find("too-many-funded", f"{len(funded)} use cases funded. Fund the top five; make the rest wait or prove they can fund themselves.")
    for f in funded:
        if ucs[f]["data_readiness"] < thr:
            r.find("funded-below-data-threshold", f"{ucs[f]['name']} funded with data readiness {ucs[f]['data_readiness']} (threshold {thr}).")
    for m in cfg.get("dashboard") or []:
        if not m.get("owner") or not m.get("system_of_record"):
            r.find("metric-without-owner", f"Dashboard metric '{m['metric']}' needs an owner and a system of record.")
        if m.get("exposes_prompt_content"):
            r.find("dashboard-exposes-content", f"'{m['metric']}' exposes prompt or document content to the executive view. Aggregate only.")
    rows = [dict(u, total=u["value"] + u["feasibility"] + u["fit"], funded=u["id"] in funded) for u in cfg["use_cases"]]
    rows.sort(key=lambda x: -x["total"])
    return r, "Portfolio Prioritisation and Executive Dashboard", [("Ranking", md_table(rows, ["id", "name", "value", "feasibility", "fit", "data_readiness", "total", "funded"])),
                                                                  ("Dashboard", md_table(cfg.get("dashboard") or [], ["dimension", "metric", "system_of_record", "owner"]))], None


# ---------- Capstone ----------
def capstone(cfg, lab):
    """Capstone: the board-ready Claude adoption decision brief."""
    r = new("Capstone", "Claude Adoption Decision Brief")
    for k in ("positioning", "channel", "named_business_owner"):
        if not cfg.get(k):
            r.find("brief-incomplete", f"The brief has no {k.replace('_', ' ')}.")
    sc = cfg.get("self_check") or {}
    for q in ("signed_terms_on_file", "named_business_owner", "service_desk_can_stop_agent", "day90_gate_can_say_stop"):
        if not sc.get(q):
            r.find("self-check-failed", f"Self-check '{q.replace('_', ' ')}' is not yes. Fix the gap before approving the budget.")
    ev = cfg.get("evidence") or {}
    for lab_id in ("1.1", "6.1", "7.1", "8.1", "12.1", "17.1"):
        if ev.get(lab_id) != "PASS":
            r.find("evidence-missing", f"Lab {lab_id} evidence is not PASS.")
    return r, "Claude Adoption Decision Brief", [("Brief", dump({k: cfg.get(k) for k in ("positioning", "channel", "decision")})), ("Evidence", dump(ev))], None


REGISTRY = {"9.1": process_discovery, "10.1": wrong_answer, "11.1": day90_gate, "12.1": evaluation_gate, "13.1": regulator_gate,
            "14.1": clinical_authority, "15.1": citizen_transparency, "16.1": merge_gate, "17.1": operating_model, "18.1": portfolio,
            "Capstone": capstone}
