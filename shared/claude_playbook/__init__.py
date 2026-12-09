"""Shared helpers for The Claude Enterprise Playbook labs."""
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if "\u2014" in text:
        raise ValueError("Em dash found in generated output: %s" % path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def run_log(path, mode, lines):
    head = ["Run at: %s" % now(), "Mode: %s" % mode]
    if mode == "mock":
        head.append("Note: mock mode uses a synthetic fixture. It proves the pipeline runs. It is not model output and is not evidence of model quality.")
    write(path, "\n".join(head + list(lines)) + "\n")


def lab_main_args(desc):
    import argparse
    ap = argparse.ArgumentParser(description=desc)
    ap.add_argument("--mode", choices=["mock", "live"], default="mock")
    ap.add_argument("--output-dir", default="lab-output")
    ap.add_argument("--yes", action="store_true", help="accept the live-mode warning non-interactively")
    return ap
