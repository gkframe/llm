"""Model calls for the playground.

There are two real backends. The Claude models go through the `claude` CLI in
headless mode (`claude -p`), which runs on the Claude plan this machine is logged in
to; no API key is involved. The local models (LOCAL) go to Minerva's `llm` service,
llama.cpp's OpenAI-compatible server, which holds one model in memory at a time.

Set PLAYGROUND_FAKE=1 to get canned answers instead, which exercises the engine
and the viewer without spending any plan usage.
"""
from __future__ import annotations

import contextvars
import http.client
import json
import os
import random
import shutil
import subprocess
import tempfile
import re
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# Local models on the `llm` service: our name -> the server's model id.
LOCAL = {"qwen": "qwen3.6-35b-a3b", "gemma": "gemma-4-26b-a4b", "flint": "flint-40b-a2.5b"}

# Tuned seats: the same server model, playing its decisions more carefully (`_decision`).
# Before the biggest decisions (a ballot, the jury vote, playing an idol, how hard to try
# in a challenge) it thinks for up to THINK_BUDGET tokens; on every choice from a list
# it samples cooler (DECISION_TEMPERATURE). Speech keeps the model's own settings.
TUNED = {"gemma+": "gemma-4-26b-a4b"}
LOCAL.update(TUNED)
THINK_FIELDS = {"vote", "idol", "effort"}
THINK_BUDGET = 300
DECISION_TEMPERATURE = 0.6

MODELS = ["haiku", "sonnet", "opus", "fable", *LOCAL]

# Who takes the turn when a model's safeguards decline a prompt twice running.
FALLBACK = {
    "haiku": ["sonnet"],
    "sonnet": ["opus", "haiku"],
    "opus": ["sonnet", "haiku"],
    "fable": ["opus", "haiku"],
}

FAKE = os.environ.get("PLAYGROUND_FAKE") == "1"
_FAKE_DELAY = float(os.environ.get("PLAYGROUND_FAKE_DELAY", "0.15"))
# Claude calls at once: enough for a whole 12-seat Outlast batch in one go.
_SEM = threading.BoundedSemaphore(int(os.environ.get("PLAYGROUND_PARALLEL", "12")))
_LOCAL_URL = os.environ.get("PLAYGROUND_LOCAL_URL", "http://127.0.0.1:8741/v1")

# Session variables of a parent Claude Code process; a child must not inherit them.
_STRIP = (
    "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SESSION_ID",
    "CLAUDE_CODE_CHILD_SESSION", "CLAUDE_CODE_MESSAGING_SOCKET",
    "CLAUDE_CODE_MESSAGING_TOKEN", "CLAUDE_PID", "CLAUDE_EFFORT",
    "CLAUDE_CODE_SESSION_ATTENDED", "CLAUDE_CODE_EXECPATH",
)

# An empty directory to run the CLI in, so it finds no project files.
_CWD = os.path.join(tempfile.gettempdir(), "agent-playground-cwd")


class LLMError(Exception):
    """A model call failed for good. `kind` is 'limit', 'refusal' or 'error'.
    For a usage limit, `resets_at` is when the limit lifts (epoch seconds), if the
    message said."""

    def __init__(self, kind: str, message: str, resets_at: float | None = None):
        super().__init__(message)
        self.kind = kind
        self.resets_at = resets_at


_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun",
           "jul", "aug", "sep", "oct", "nov", "dec"]
_RESETS = re.compile(
    r"resets\s+(?:(?P<mon>[A-Za-z]{3})[a-z]*\.?\s+(?P<day>\d{1,2}),?\s+(?:at\s+)?)?"
    r"(?P<h>\d{1,2})(?::(?P<m>\d{2}))?\s*(?P<ap>am|pm)\s*\((?P<tz>[^)]+)\)",
    re.IGNORECASE)


def resets_at(message: str, now: float | None = None) -> float | None:
    """When a usage limit lifts, from the CLI's message, as epoch seconds.

    Understands "resets 3:10am (America/New_York)", "resets 3pm (...)" and a
    leading date, "resets Nov 24, 3pm (...)". Without a date it is the next such
    time. None if the message names no time."""
    found = _RESETS.search(str(message or ""))
    if not found:
        return None
    try:
        zone = ZoneInfo(found["tz"].strip())
    except Exception:
        return None
    hour = int(found["h"]) % 12 + (12 if found["ap"].lower() == "pm" else 0)
    minute = int(found["m"] or 0)
    if hour > 23 or minute > 59:
        return None
    current = datetime.fromtimestamp(time.time() if now is None else now, zone)
    try:
        if found["mon"]:
            month = _MONTHS.index(found["mon"][:3].lower()) + 1
            when = current.replace(month=month, day=int(found["day"]), hour=hour,
                                   minute=minute, second=0, microsecond=0)
            if when < current - timedelta(days=180):   # a date early next year
                when = when.replace(year=when.year + 1)
        else:
            when = current.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if when <= current:
                when += timedelta(days=1)
    except ValueError:
        return None
    return when.timestamp()


def _claude_bin() -> str:
    found = os.environ.get("PLAYGROUND_CLAUDE") or shutil.which("claude")
    if found:
        return found
    local = os.path.expanduser("~/.local/bin/claude")
    if os.path.exists(local):
        return local
    raise LLMError("error", "The `claude` command was not found on this machine.")


def _run_cli(model, system, prompt, schema, effort, timeout):
    """One CLI call. Returns (kind, output_or_message, meta)."""
    os.makedirs(_CWD, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k not in _STRIP}
    # No telemetry, error reports or update checks: cuts start-up from ~0.85 s to ~0.3 s.
    env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    cmd = [
        _claude_bin(), "-p",
        "--model", model,
        "--effort", effort,
        "--system-prompt", system,
        "--tools", "",
        "--strict-mcp-config",
        "--disable-slash-commands",
        "--no-session-persistence",
        "--setting-sources", "",
        "--output-format", "json",
        "--json-schema", json.dumps(_uncapped(schema)),
    ]
    started = time.time()
    try:
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                              timeout=timeout, cwd=_CWD, env=env)
    except subprocess.TimeoutExpired:
        return "error", f"{model} took longer than {timeout}s", {}
    meta = {"model": model, "seconds": round(time.time() - started, 2)}
    try:
        data = json.loads(proc.stdout)
    except ValueError:
        tail = (proc.stderr or proc.stdout or "no output").strip()[-300:]
        return "error", f"{model}: unreadable reply ({tail})", meta
    meta["cost"] = data.get("total_cost_usd") or 0.0
    meta.update(_cli_stats(data))
    out = data.get("structured_output")
    if not data.get("is_error") and isinstance(out, dict):
        return "ok", out, meta
    message = str(data.get("result") or "no reply").strip()
    if data.get("stop_reason") == "refusal":
        return "refusal", f"{model}'s safeguards declined this turn", meta
    lowered = message.lower()
    if data.get("api_error_status") == 429 or "usage limit" in lowered or "rate limit" in lowered:
        return "limit", message[:300], meta
    return "error", f"{model}: {message[:300]}", meta


def _cli_stats(data: dict) -> dict:
    """Token counts and timings from the CLI's JSON reply, for the calls log."""
    usage = data.get("usage") or {}
    fresh = usage.get("input_tokens") or 0
    read = usage.get("cache_read_input_tokens") or 0
    written = usage.get("cache_creation_input_tokens") or 0
    stats = {"tokens_in": fresh + read + written, "tokens_cached": read,
             "cache_write": written, "tokens_out": usage.get("output_tokens") or 0}
    for key, name in (("duration_ms", "cli_seconds"), ("duration_api_ms", "api_seconds")):
        if isinstance(data.get(key), (int, float)):
            stats[name] = round(data[key] / 1000, 2)
    if data.get("num_turns"):
        stats["turns"] = data["num_turns"]
    return stats


def _local_stats(data: dict) -> dict:
    """Token counts and timings from the llm server's reply, for the calls log.
    `timings.cache_n` is the part of the prompt reused from the server's cache."""
    timings = data.get("timings") or {}
    usage = data.get("usage") or {}
    cached = timings.get("cache_n")
    if cached is None:
        cached = (usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0
    stats = {"tokens_in": usage.get("prompt_tokens") or
             (timings.get("prompt_n") or 0) + cached,
             "tokens_cached": cached,
             "tokens_out": usage.get("completion_tokens") or timings.get("predicted_n") or 0}
    for key, name in (("prompt_ms", "read_seconds"), ("predicted_ms", "write_seconds")):
        if isinstance(timings.get(key), (int, float)):
            stats[name] = round(timings[key] / 1000, 2)
    return stats


class _LocalGate:
    """Admits local calls so the server swaps models as seldom as possible.

    The server serves SLOTS requests at once and holds one model at a time. A call
    for the current model goes ahead while a slot is free. A call for another model
    waits until nothing is running and nobody is waiting for the current one, then
    that model becomes current. A step submits all its calls at once, so each
    model's calls run as one batch."""

    # `parallel` in the llm service's models.ini: keep the two equal.
    SLOTS = int(os.environ.get("PLAYGROUND_LOCAL_SLOTS", "2"))

    def __init__(self):
        self._cond = threading.Condition()
        self.current: str | None = None
        self.active = 0
        self.waiting: Counter = Counter()

    def _may_go(self, model: str) -> bool:
        if self.current == model:
            return self.active < self.SLOTS
        return self.active == 0 and not self.waiting[self.current]

    def acquire(self, model: str):
        with self._cond:
            self.waiting[model] += 1
            try:
                self._cond.wait_for(lambda: self._may_go(model))
            finally:
                self.waiting[model] -= 1
            self.current = model
            self.active += 1

    def release(self):
        with self._cond:
            self.active -= 1
            self._cond.notify_all()


_GATE = _LocalGate()


def _uncapped(schema):
    """`schema` without string length caps (`engine.upto`), which are for the local
    server's grammar; Claude keeps to the word limits in the instructions."""
    if isinstance(schema, dict):
        return {k: _uncapped(v) for k, v in schema.items() if k != "maxLength"}
    if isinstance(schema, list):
        return [_uncapped(v) for v in schema]
    return schema


# Reply tokens allowed per character of capped text: a token is rarely under two
# characters, so a reply can reach every cap and still close its JSON.
TOKENS_PER_CHAR = 0.5
UNCAPPED_TOKENS = 320    # a free-text field with no maxLength (none should be left)


def _reply_budget(schema: dict) -> int:
    """The most reply tokens a local call may use, from the reply's schema: every
    free-text field's cap (`engine.upto`), a few tokens for each choice, number and key,
    and a little for the JSON around them. A reply that runs away (reasoning leaking
    into the JSON, say) is stopped by its caps, and this budget lets the capped reply
    finish."""
    def size(s) -> float:
        if not isinstance(s, dict):
            return 0
        if "enum" in s:
            return 8
        kind = s.get("type")
        if kind == "string":
            return s["maxLength"] * TOKENS_PER_CHAR if "maxLength" in s else UNCAPPED_TOKENS
        if kind == "array":
            return s.get("maxItems", 6) * (size(s.get("items")) + 2)
        if kind == "object":
            return sum(4 + size(v) for v in (s.get("properties") or {}).values())
        return 4
    return min(2048, 32 + round(size(schema)))


def _decision(schema: dict) -> str | None:
    """What kind of decision a reply is, for tuned seats: "think" for the biggest ones
    (a field in THINK_FIELDS), "pick" for a choice from a list with nothing to say
    beyond a private thought or a reason, None for speech."""
    props = schema.get("properties") or {}
    if THINK_FIELDS & set(props):
        return "think"
    picks = [k for k, v in props.items() if isinstance(v, dict) and "enum" in v]
    talk = [k for k, v in props.items() if isinstance(v, dict) and v.get("type") == "string"
            and "enum" not in v and k not in ("private", "reason")]
    return "pick" if picks and not talk else None


def _run_local(model_id, system, prompt, schema, timeout, tuned=False):
    """One call to the local `llm` server. Returns (kind, output_or_message, meta)."""
    body = {
        "model": model_id,
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": prompt}],
        "response_format": {"type": "json_schema", "json_schema": {
            "name": "reply", "schema": schema, "strict": True}},
        # Thinking is slow here, and the schemas already ask for a private thought.
        # Flint's chat template ignores enable_thinking; a zero thinking budget stops it.
        "chat_template_kwargs": {"enable_thinking": False},
        "thinking_budget_tokens": 0,
        "max_tokens": _reply_budget(schema),
    }
    decision = _decision(schema) if tuned else None
    if decision:
        body["temperature"] = DECISION_TEMPERATURE
    if decision == "think":
        # The thinking counts against max_tokens, and comes back apart from the reply.
        body["chat_template_kwargs"] = {"enable_thinking": True}
        body["thinking_budget_tokens"] = THINK_BUDGET
        body["max_tokens"] += THINK_BUDGET + 64
    req = urllib.request.Request(
        _LOCAL_URL.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"})
    started = time.time()
    meta = {"model": model_id, "seconds": 0.0, "cost": 0.0}
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode(errors="replace").strip()
        try:
            detail = json.loads(detail)["error"]["message"]
        except Exception:
            pass
        return "error", f"{model_id}: HTTP {exc.code} {str(detail)[:300]}", meta
    except (urllib.error.URLError, ConnectionError) as exc:
        reason = getattr(exc, "reason", exc)
        return "error", f"the local model server is not reachable ({reason})", meta
    except http.client.HTTPException as exc:
        # The server accepted the call and then dropped the connection mid-reply, as
        # it does when it restarts (IncompleteRead, BadStatusLine).
        return "error", f"{model_id}: the server cut the reply off ({exc!r})", meta
    except TimeoutError:
        return "error", f"{model_id} took longer than {timeout}s", meta
    except ValueError:
        return "error", f"{model_id}: unreadable reply", meta
    meta["seconds"] = round(time.time() - started, 2)
    try:
        choice = data["choices"][0]
        if choice.get("finish_reason") == "length":
            return "error", f"{model_id}: the reply ran past {body['max_tokens']} tokens", meta
        out = json.loads(choice["message"]["content"])
    except (KeyError, IndexError, TypeError, ValueError, AttributeError):
        return "error", f"{model_id}: the reply was not the JSON asked for", meta
    meta.update(_local_stats(data))
    if decision:
        meta["decision"] = decision
        thought = choice["message"].get("reasoning_content")
        if thought:
            meta["thought_chars"] = len(thought)
    if not isinstance(out, dict):
        return "error", f"{model_id}: the reply was not a JSON object", meta
    return "ok", out, meta


def _ask_local(model, system, prompt, schema, timeout):
    # A cold model load comes on top of the call; waiting at the gate doesn't count.
    timeout = max(timeout, 300)
    waited = 0.0
    for attempt in range(2):
        queued = time.time()
        _GATE.acquire(LOCAL[model])   # by server model: gemma and gemma+ need no swap
        waited += time.time() - queued
        try:
            kind, out, meta = _run_local(LOCAL[model], system, prompt, schema, timeout,
                                         tuned=model in TUNED)
        finally:
            _GATE.release()
        if kind == "ok":
            meta["model"] = model
            meta["gate_wait"] = round(waited, 2)
            return out, meta
        if attempt == 0:
            time.sleep(2)
    raise LLMError("error", out)


# Who the call being made is for, as the game sets it around each call: {"step", "day",
# "actor"}. For tools that wrap `ask`, such as the llm repo's evals/capture_playground.py.
CALLER: contextvars.ContextVar = contextvars.ContextVar("caller", default={})


def ask(model: str, system: str, prompt: str, schema: dict,
        effort: str = "low", timeout: int = 120) -> tuple[dict, dict]:
    """Ask `model` for a JSON object matching `schema`.

    Returns (output, meta). meta["model"] is the model that answered, which
    differs from the one asked for when a safeguard refusal forced a fallback;
    meta["fallback_from"] is then set.
    """
    if FAKE:
        time.sleep(random.uniform(_FAKE_DELAY * 0.5, _FAKE_DELAY * 1.5))
        return _fake(schema), {"model": model, "seconds": _FAKE_DELAY, "cost": 0.0}
    if model in LOCAL:
        return _ask_local(model, system, prompt, schema, timeout)

    message = "no attempt made"
    for candidate in [model] + FALLBACK.get(model, []):
        for attempt in range(2):
            with _SEM:
                kind, out, meta = _run_cli(candidate, system, prompt, schema, effort, timeout)
            if kind == "ok":
                if candidate != model:
                    meta["fallback_from"] = model
                return out, meta
            message = out
            if kind == "limit":
                raise LLMError("limit", message, resets_at(message))
            if kind == "error" and attempt == 1:
                raise LLMError("error", message)
            if kind == "error":
                time.sleep(2)
        # Two refusals in a row from this model: let the next one take the turn.
    raise LLMError("refusal", message)


# ---------------------------------------------------------------- fake backend

_FAKE_LINES = [
    "Someone here is lying, and I mean to find out who.",
    "I was at the mill until late. Ask anyone.",
    "You have been very quiet today. Why is that?",
    "That does not add up with what you said this morning.",
    "I trust my gut, and my gut says look closer to home.",
    "Let us not rush this. A wrong vote kills one of our own.",
    "Keep calm. Say little. Watch who points first.",
    "If I push too hard they will turn on me next.",
]


def _fake(schema: dict):
    kind = schema.get("type")
    if "enum" in schema:
        return random.choice(schema["enum"])
    if kind == "object":
        return {key: _fake(spec) for key, spec in schema.get("properties", {}).items()}
    if kind == "array":
        return [_fake(schema.get("items", {"type": "string"})) for _ in range(3)]
    if kind == "integer":
        return random.randint(0, 10)
    return random.choice(_FAKE_LINES)
