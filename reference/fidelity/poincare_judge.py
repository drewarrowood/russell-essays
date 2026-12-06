"""Ask a local model whether OpenAI's Lean statement matches 'an exotic smooth 4-sphere exists'.
The Lean below is copied verbatim (comments kept) from openai/math @ 231fff3d8465:
lean/OAI/Geometry/SmoothPoincare.lean and lean/OAI/Yamabe/FourSphere.lean."""
import sys, json, time
from llama_cpp import Llama
from judge import MODELS
LEAN = open("poincare/excerpt.lean").read()
Q = ("Informal claim (the smooth Poincaré conjecture in dimension 4 is false): there exists a smooth "
 "4-manifold that is homeomorphic to the 4-sphere S^4 but not diffeomorphic to it (an exotic smooth S^4).\n\n"
 "Below are Lean 4 / Mathlib definitions and the top-level theorem offered as a formalization of that claim. "
 "Proofs are omitted.\n\n```lean\n" + LEAN + "\n```\n\n"
 "Question: does the theorem `smooth_dimension_four_false : ¬ SmoothConjectureFor 4` faithfully express the "
 "informal claim? Translate it back into plain English, then list every way it could differ from the claim "
 "(hypotheses present or missing, homotopy equivalence versus homeomorphism, compactness, second countability, "
 "universe levels, what Mathlib's sphere and diffeomorphism mean), and say for each whether it matters. "
 "End with one line of JSON: {\"verdict\": \"FAITHFUL\" or \"UNFAITHFUL\" or \"UNSURE\", \"reason\": \"...\"}.")
mk = sys.argv[1]
llm = Llama(model_path=MODELS[mk], n_ctx=4096, n_threads=4, n_batch=256, seed=0, verbose=False)
t = time.time()
r = llm.create_chat_completion(messages=[{"role": "user", "content": Q}], temperature=0.0, max_tokens=900)
rec = dict(model=mk, seconds=round(time.time() - t, 1), finish=r["choices"][0]["finish_reason"],
           prompt=Q, raw=r["choices"][0]["message"]["content"])
open(f"runs-poincare/{mk}.json", "w").write(json.dumps(rec, ensure_ascii=False, indent=1))
print(rec["raw"])
