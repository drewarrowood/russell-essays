"""Same blind judging as judge.py, but against an OpenAI-compatible endpoint (default: Hugging Face
Inference Providers router). Same system prompt, same user prompt, temperature 0, same shuffle seed.
Reasoning models get a larger token allowance (their thinking is not part of the prompt).
Usage: HF_TOKEN=... judge_api.py MODEL_ID[:provider] [--max-tokens N] [--budget USD]
Appends to runs/<slug>__plain.jsonl and tracks token cost from the router's listed prices.
NOT RUN as of 6 Dec 2026: the box's HF token lacks the Inference Providers permission (see results.md)."""
import json, os, random, sys, time, pathlib, urllib.request
from items import ITEMS
from judge import SYSTEM, prompt, parse
URL = os.environ.get("JUDGE_URL", "https://router.huggingface.co/v1/chat/completions")
model = sys.argv[1]
args = dict(zip(sys.argv[2::2], sys.argv[3::2]))
max_tokens = int(args.get("--max-tokens", 120)); budget = float(args.get("--budget", 5))
price_in, price_out = float(args.get("--usd-per-mtok-in", 1)), float(args.get("--usd-per-mtok-out", 3))
slug = model.split("/")[-1].split(":")[0].lower()
items = list(ITEMS); random.Random(1905).shuffle(items)
out = pathlib.Path("runs"); out.mkdir(exist_ok=True)
done = set()
fn = out / f"{slug}__plain.jsonl"
if fn.exists(): done = {json.loads(l)["id"] for l in open(fn)}
cost = 0.0
with open(fn, "a") as f:
    for it in items:
        if it["id"] in done: continue
        body = dict(model=model, temperature=0, max_tokens=max_tokens, messages=[
            {"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt(it, "plain")}])
        req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json",
                                     "Authorization": "Bearer " + os.environ["HF_TOKEN"]})
        t0 = time.time(); r = json.load(urllib.request.urlopen(req, timeout=600))
        txt = r["choices"][0]["message"].get("content") or ""
        u = r.get("usage", {}); c = u.get("prompt_tokens", 0) * price_in / 1e6 + u.get("completion_tokens", 0) * price_out / 1e6
        cost += c
        rec = dict(model=slug, condition="plain", id=it["id"], verdict=parse(txt), seconds=round(time.time() - t0, 1),
                   finish=r["choices"][0].get("finish_reason"), raw=txt, served=r.get("model"), usage=u, est_usd=round(c, 6))
        f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
        print(slug, it["id"], rec["verdict"], f"${cost:.4f}", flush=True)
        if cost > budget: sys.exit(f"budget {budget} reached")
