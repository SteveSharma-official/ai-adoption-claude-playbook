# Live Mode, Cost and Data Handling

Live mode is optional and available in Labs 05, 06, 07, 08, 12 and 16. Mock mode is the default everywhere.

## Before the first live run
- Use a sandbox account, project or workspace you are authorised to use. Never a production one.
- Set a spend limit on that account before running anything.
- Live mode sends the lab's **synthetic** inputs to the endpoint of the channel you choose. Never substitute real data until your security team has approved the data path.
- Keys belong in environment variables or a secrets manager. `.env` and `lab-output/` are git-ignored. Never commit a key.
- Each lab asks you to type ACCEPT before anything is sent. In CI or scripted runs, set `CLAUDE_LIVE_ACCEPT=ACCEPT` deliberately.

## Configuration
```
python3 -m pip install -r requirements-live.txt
export CLAUDE_CHANNEL=direct        # direct | bedrock | vertex
export CLAUDE_MODEL=<a model identifier valid on that channel>
```
| Channel | Credential | Notes |
|---|---|---|
| direct | `ANTHROPIC_API_KEY` | Data residency is set with workspace and inference geography controls on the Claude Platform. |
| bedrock | Standard AWS credentials and `AWS_REGION` | The inference region is set by the model or inference profile identifier you use (Australian profiles exist for supported models). |
| vertex | Google application default credentials, `CLOUD_ML_REGION`, `ANTHROPIC_VERTEX_PROJECT_ID` | The region is set by the endpoint. |

Microsoft Foundry exposes Claude through the Messages API with Azure authentication. It is not wired into these labs yet. If you use it, confirm where inference runs for your deployment type before treating it as an Australian residency option (book Chapter 1 and Appendix C).

Model identifiers, prices and region availability change. Check current vendor documentation and record what you used in the run log, which every lab writes automatically.

## Cost
Each live run sends a few thousand tokens at most. Cost depends on the model and current pricing on your channel. Check the pricing page for your channel before running.

## What live mode proves
Live mode proves the pipeline works against a real model on your channel. It does not prove the output is complete or correct. Only the gold set (Lab 12) and a named reviewer do that.
