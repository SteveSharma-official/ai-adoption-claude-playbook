# Troubleshooting

| Symptom | Fix |
|---|---|
| `PyYAML is required` | `python -m pip install -r requirements.txt` |
| `ModuleNotFoundError: playbook` | Run from inside the repository (run.py walks up to find `shared/playbook`) or set `PYTHONPATH=shared` |
| Result differs from README | Apply overlays in order: solution, lab-changes, then solution again. Check `Patches applied` in report.md |
| Still FAIL after remediation | Confirm `patch-20-break.yaml` was removed (solution/REMOVE.txt deletes it) |
| Workspace exists | Delete `workspace/lab-X.X` and start again |
| Live probe stops immediately | Set `CLAUDE_MODEL` and the channel credential, install `requirements-live.txt`, and type ACCEPT |
