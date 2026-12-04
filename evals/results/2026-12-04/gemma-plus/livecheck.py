"""Live checks for agent-playground's outlast-tuning branch, on synthetic captured prompts:
1) gemma+ thinking on a ballot with a strict schema; 2) length caps' grammar cost."""
import gzip, json, os, sys, time, urllib.request
sys.path.insert(0, os.path.expanduser("~/src/agent-playground"))
from playground import llm
from playground.games import engine

URL = "http://127.0.0.1:8741/v1/chat/completions"
recs = [json.loads(l) for l in gzip.open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "replay", "capture-o12-day1.jsonl.gz"), "rt")]

def post(body):
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    t = time.time()
    with urllib.request.urlopen(req, timeout=600) as r:
        d = json.load(r)
    return d, round(time.time() - t, 1)

def body(rec, schema, think=False, temp=None, max_tokens=None):
    b = {"model": "gemma-4-26b-a4b",
         "messages": [{"role": "system", "content": rec["system"]},
                      {"role": "user", "content": rec["prompt"]}],
         "response_format": {"type": "json_schema", "json_schema": {
             "name": "reply", "schema": schema, "strict": True}},
         "chat_template_kwargs": {"enable_thinking": think},
         "thinking_budget_tokens": llm.THINK_BUDGET if think else 0,
         "max_tokens": max_tokens or llm._reply_budget(schema)}
    if temp is not None:
        b["temperature"] = temp
    return b

out = {}
votes = [r for r in recs if r["step"] == "vote" and "vote" in r["schema"]["properties"]][:4]
res = []
for r in votes:
    schema = json.loads(json.dumps(r["schema"]))
    schema["properties"]["private"] = engine.PRIVATE      # as the branch sends it
    mt = llm._reply_budget(schema) + llm.THINK_BUDGET + 64
    d, s = post(body(r, schema, think=True, temp=0.6, max_tokens=mt))
    m = d["choices"][0]["message"]
    try:
        ok = isinstance(json.loads(m["content"]), dict)
    except Exception:
        ok = False
    res.append({"seconds": s, "finish": d["choices"][0]["finish_reason"], "valid": ok,
                "completion_tokens": d["usage"]["completion_tokens"],
                "reasoning_chars": len(m.get("reasoning_content") or ""),
                "content_has_think_tags": "<" in (m["content"] or "")[:20],
                "content": (m["content"] or "")[:200]})
out["think_ballots"] = res

# grammar cost: journals with and without caps, thinking off
jr = [r for r in recs if r["step"] == "journals"][:2]
cmp = []
for r in jr:
    plain = r["schema"]
    capped = json.loads(json.dumps(plain))
    capped["properties"]["journal"] = engine.upto(140)
    if "game" in capped["properties"]:
        capped["properties"]["game"] = engine.upto(60)
    if "private" in capped["properties"]:
        capped["properties"]["private"] = engine.PRIVATE
    for label, sch in (("uncapped", plain), ("capped", capped)):
        d, s = post(body(r, sch))
        t = d.get("timings", {})
        cmp.append({"label": label, "seconds": s, "tok_s": round(t.get("predicted_per_second", 0), 1),
                    "tokens": d["usage"]["completion_tokens"],
                    "finish": d["choices"][0]["finish_reason"]})
out["caps"] = cmp
print(json.dumps(out, indent=1))
