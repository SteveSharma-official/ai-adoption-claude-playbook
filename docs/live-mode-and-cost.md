# Live Probes, Cost and Data Handling

The local proof sequence never calls Claude. Four labs offer an optional live probe: 5.1 (architecture review), 6.1 (authorised-document summaries after the access filter), 12.1 (gold-set answers) and 16.1 (pull request review). They stay CLOUD VALIDATION REQUIRED until a run is recorded.

## Before the first probe
- Use a sandbox account, project or workspace you are authorised to use, with a spend limit.
- Probes send the repository's **synthetic** inputs to the endpoint of the channel you choose. Never substitute real data until your security team has approved the data path.
- Keys live in environment variables or a secrets manager. Never commit them.
- The probe asks you to type ACCEPT before anything is sent.

## Configuration
```
python -m pip install -r requirements-live.txt
export CLAUDE_CHANNEL=direct        # direct | bedrock | vertex
export CLAUDE_MODEL=<a model identifier valid on that channel>
python shared/scripts/live_probe.py 5.1
```
| Channel | Credential | Residency note |
|---|---|---|
| direct | `ANTHROPIC_API_KEY` | Workspace and inference geography controls on the Claude Platform |
| bedrock | AWS credentials and `AWS_REGION` | The model or inference profile identifier sets the region (Australian profiles exist for supported models) |
| vertex | Google application default credentials, `CLOUD_ML_REGION`, `ANTHROPIC_VERTEX_PROJECT_ID` | The endpoint sets the region |

Microsoft Foundry exposes Claude through the Messages API with Azure authentication but is not wired into the probe. Confirm where inference runs for your deployment type before treating it as an Australian residency option (book Chapter 1 and Appendix C).

## What a probe proves
That the pipeline works against a real model on your channel. It does not prove completeness or correctness. The gold set and a named reviewer do that.
