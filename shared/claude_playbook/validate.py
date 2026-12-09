"""Structural validator shared by every lab.

Each lab ships a lab.json that declares what its evidence pack must contain.
The validator checks structure and hygiene. It does not judge whether your
decision is right: that is the named reviewer's job.

Usage (from a lab folder):
    python3 tools/validate_lab_output.py --output-dir lab-output/
"""
import json
import os
import re
import sys
from datetime import datetime, timezone

EM_DASH = "\u2014"
PLACEHOLDER = re.compile(r"<<\s*fill|TODO|TBD|lorem ipsum", re.IGNORECASE)
SECRET_PATTERNS = [
    re.compile(r"sk-ant-[A-Za-z0-9_\-]{8,}"),           # Anthropic API key shape
    re.compile(r"AKIA[0-9A-Z]{16}"),                    # AWS access key id
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),  # private key block
    re.compile(r"(?i)(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]


class Result:
    def __init__(self):
        self.checks = []

    def add(self, ok, message):
        self.checks.append((bool(ok), message))

    @property
    def passed(self):
        return all(ok for ok, _ in self.checks)


def load_spec(lab_dir):
    with open(os.path.join(lab_dir, "lab.json"), encoding="utf-8") as f:
        return json.load(f)


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def validate(lab_dir, output_dir):
    spec = load_spec(lab_dir)
    res = Result()
    for fspec in spec["required_files"]:
        name = fspec["name"]
        path = os.path.join(output_dir, name)
        exists = os.path.isfile(path)
        res.add(exists, "file present: %s" % name)
        if not exists:
            continue
        text = _read(path)
        for h in fspec.get("headings", []):
            res.add(re.search(r"^#{1,4}\s+" + re.escape(h) + r"\s*$", text, re.M), "%s has heading '%s'" % (name, h))
        for rule in fspec.get("min_matches", []):
            n = len(re.findall(rule["pattern"], text, re.M))
            res.add(n >= rule["min"], "%s: %s (found %d, need %d)" % (name, rule["label"], n, rule["min"]))
        for rule in fspec.get("max_matches", []):
            n = len(re.findall(rule["pattern"], text, re.M))
            res.add(n <= rule["max"], "%s: %s (found %d, allowed %d)" % (name, rule["label"], n, rule["max"]))
        res.add(not PLACEHOLDER.search(text), "%s has no placeholder text" % name)
        res.add(EM_DASH not in text, "%s has no em dash" % name)
        res.add(not any(p.search(text) for p in SECRET_PATTERNS), "%s has no secret pattern" % name)
        if fspec.get("named_reviewer", False):
            m = re.search(r"^\**(Named reviewer|Reviewer|Signed off by)\**:\s*(.+)$", text, re.M | re.I)
            res.add(bool(m) and len(m.group(2).strip()) > 2, "%s names a reviewer" % name)
    return spec, res


def write_log(output_dir, spec, res, mode="concept"):
    os.makedirs(output_dir, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    status = "Validated (structure)" if res.passed else "Validation failed"
    lines = [
        "Lab: %s" % spec["id"],
        "Title: %s" % spec["title"],
        "Validated at: %s" % stamp,
        "Mode: %s" % mode,
        "Result: %s" % ("PASS" if res.passed else "FAIL"),
        "Status: %s" % status,
        "Note: structural validation only. A named reviewer still decides whether the content is right.",
        "",
    ]
    for ok, msg in res.checks:
        lines.append(("PASS  " if ok else "FAIL  ") + msg)
    with open(os.path.join(output_dir, "validation-log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main(lab_dir, argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="Validate a lab evidence pack")
    ap.add_argument("--output-dir", default="lab-output")
    ap.add_argument("--mode", default=None, help="recorded in validation-log.txt")
    args = ap.parse_args(argv)
    out = args.output_dir if os.path.isabs(args.output_dir) else os.path.join(os.getcwd(), args.output_dir)
    if not os.path.isdir(out):
        out = os.path.join(lab_dir, args.output_dir)
    spec, res = validate(lab_dir, out)
    mode = args.mode
    if mode is None:
        log = os.path.join(out, "run-log.txt")
        mode = "concept"
        if os.path.isfile(log):
            m = re.search(r"^Mode:\s*(\w+)", _read(log), re.M)
            mode = m.group(1) if m else "unknown"
    write_log(out, spec, res, mode)
    for ok, msg in res.checks:
        print(("PASS  " if ok else "FAIL  ") + msg)
    print("\nRESULT: %s (%d checks)" % ("PASS" if res.passed else "FAIL", len(res.checks)))
    return 0 if res.passed else 1


if __name__ == "__main__":
    sys.exit(main(os.getcwd()))
