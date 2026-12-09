"""Mock and live model invocation for the hands-on labs.

Mock mode (default) loads a fixture: synthetic, clearly labelled, not model output.
Live mode calls Claude through the channel you choose. Model identifiers are never
hard-coded: they are read from the environment so the labs survive model changes.

Environment for live mode:
    CLAUDE_CHANNEL   direct | bedrock | vertex      (default: direct)
    CLAUDE_MODEL     the model identifier valid on that channel (required)
    ANTHROPIC_API_KEY                                (direct channel)
    AWS credentials and AWS_REGION                   (bedrock channel)
    Google credentials, CLOUD_ML_REGION, ANTHROPIC_VERTEX_PROJECT_ID (vertex channel)

Microsoft Foundry exposes the same Messages API; see docs/live-mode-and-cost.md.
"""
import json
import os
import sys

LIVE_WARNING = """
LIVE MODE WARNING
- Live mode calls the Claude API and incurs cost at current token pricing.
- Live mode sends the lab's synthetic inputs to the API endpoint of the chosen channel.
- Never run live mode with real customer, contract, clinical or code data until your
  security team has approved the data path.
- Keys belong in environment variables or a secrets manager. Never commit them.
Type ACCEPT to continue: """


class LiveModeError(RuntimeError):
    pass


def load_fixture(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("_synthetic_fixture"):
        raise ValueError("Fixture %s is not labelled as synthetic" % path)
    return data


def confirm_live(assume_yes=False):
    if assume_yes or os.environ.get("CLAUDE_LIVE_ACCEPT") == "ACCEPT":
        return True
    try:
        answer = input(LIVE_WARNING)
    except EOFError:
        answer = ""
    if answer.strip() != "ACCEPT":
        raise LiveModeError("Live mode not accepted. Nothing was sent.")
    return True


def client():
    channel = os.environ.get("CLAUDE_CHANNEL", "direct").lower()
    model = os.environ.get("CLAUDE_MODEL")
    if not model:
        raise LiveModeError("Set CLAUDE_MODEL to a model identifier valid on your channel. See docs/live-mode-and-cost.md.")
    try:
        import anthropic
    except ImportError:
        raise LiveModeError("Live probes need the anthropic package: python -m pip install -r requirements-live.txt")
    if channel == "direct":
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise LiveModeError("Set ANTHROPIC_API_KEY in the environment (never in a file in this repository).")
        return anthropic.Anthropic(), model, channel
    if channel == "bedrock":
        return anthropic.AnthropicBedrock(), model, channel
    if channel == "vertex":
        return anthropic.AnthropicVertex(), model, channel
    raise LiveModeError("Unknown CLAUDE_CHANNEL '%s' (use direct, bedrock or vertex)" % channel)


def complete_json(system, user, max_tokens=2000):
    """Call Claude and parse a JSON object from the reply. Live mode only."""
    c, model, channel = client()
    msg = c.messages.create(model=model, max_tokens=max_tokens, system=system,
                            messages=[{"role": "user", "content": user}])
    text = "".join(getattr(b, "text", "") for b in msg.content)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < 0:
        raise LiveModeError("Model reply did not contain JSON. Adjust the project instructions or parser. Raw reply saved to run log.")
    data = json.loads(text[start:end + 1])
    data["_meta"] = {"channel": channel, "model": model,
                     "input_tokens": getattr(msg.usage, "input_tokens", None),
                     "output_tokens": getattr(msg.usage, "output_tokens", None)}
    return data


def eprint(*a):
    print(*a, file=sys.stderr)
