"""Score every run in runs/ (100-item set) and, separately, the stored 24-item runs in runs-24/.
Prints markdown. Statistics: exact (Clopper-Pearson) 95% intervals for accuracy; exact two-sided
binomial test of accuracy against 50%; exact McNemar tests between each pair of judges and between
each judge and the always-UNFAITHFUL baseline (same items). Small samples: read the intervals."""
import json, glob, collections, itertools, math, sys
from items import ITEMS
KEY = {i["id"]: i for i in ITEMS}

def binom_cdf(k, n, p): return sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(k + 1))
def cp_interval(k, n, a=0.05):
    def solve(f, lo=0.0, hi=1.0):
        for _ in range(100):
            mid = (lo + hi) / 2
            if f(mid): hi = mid
            else: lo = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda p: 1 - binom_cdf(k - 1, n, p) >= a / 2)
    hi = 1.0 if k == n else solve(lambda p: binom_cdf(k, n, p) <= a / 2)
    return lo, hi
def binom_two_sided(k, n, p=0.5):
    pk = math.comb(n, k) * p**k * (1-p)**(n-k)
    return min(1.0, sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(n + 1)
                        if math.comb(n, i) * p**i * (1-p)**(n-i) <= pk * (1 + 1e-9)))
def mcnemar_exact(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * binom_cdf(min(b, c), n, 0.5))

def outcome(key, v):
    if v not in ("FAITHFUL", "UNFAITHFUL"): return "unparsed"
    if key == "UNFAITHFUL": return "caught" if v == "UNFAITHFUL" else "missed"
    return "false alarm" if v == "UNFAITHFUL" else "passed"

def load(pattern):
    runs = collections.defaultdict(dict)
    for fn in sorted(glob.glob(pattern)):
        for line in open(fn):
            r = json.loads(line)
            runs[(r["model"], r["condition"])][r["id"]] = r["verdict"]   # last reply wins
    return runs

def report(runs, ids, title):
    nU = sum(KEY[i]["key"] == "UNFAITHFUL" for i in ids); n = len(ids)
    print(f"### {title}\n")
    print(f"{n} items: {nU} unfaithful, {n - nU} faithful. Always-UNFAITHFUL baseline: {nU}/{n} = {nU/n:.0%}; "
          f"always-FAITHFUL: {n-nU}/{n} = {(n-nU)/n:.0%}.\n")
    print("| judge | judged | caught (of unfaithful) | missed | passed (of faithful) | false alarms | unparsed | correct | accuracy | exact 95% CI | p vs 50% | McNemar p vs always-UNFAITHFUL |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    correct = {}
    for (m, c), v in sorted(runs.items()):
        t = collections.Counter(outcome(KEY[i]["key"], v[i]) for i in ids if i in v)
        k = t["caught"] + t["passed"]; nj = sum(t.values())
        lo, hi = cp_interval(k, nj)
        # discordant with the baseline: judge right & baseline wrong = passed; judge wrong & baseline right = missed + unparsed-on-unfaithful
        c_wrong = t["missed"] + sum(1 for i in ids if i in v and KEY[i]["key"] == "UNFAITHFUL" and outcome("UNFAITHFUL", v[i]) == "unparsed")
        print(f"| {m} | {nj} | {t['caught']} | {t['missed']} | {t['passed']} | {t['false alarm']} | {t['unparsed']} | {k} | {k/nj:.0%} | "
              f"{lo:.0%}–{hi:.0%} | {binom_two_sided(k, nj):.3f} | {mcnemar_exact(t['passed'], c_wrong):.3f} |")
        correct[m] = {i: outcome(KEY[i]["key"], v[i]) in ("caught", "passed") for i in ids if i in v}
    pairs = list(itertools.combinations(sorted(correct), 2))
    if pairs:
        print("\nExact McNemar tests between judges (items judged by both; b = only the first right, c = only the second right):\n")
        print("| judge A | judge B | both right | only A | only B | both wrong | p |")
        print("|---|---|---|---|---|---|---|")
        for a, b in pairs:
            common = [i for i in ids if i in correct[a] and i in correct[b]]
            br = sum(correct[a][i] and correct[b][i] for i in common)
            oa = sum(correct[a][i] and not correct[b][i] for i in common)
            ob = sum(correct[b][i] and not correct[a][i] for i in common)
            bw = len(common) - br - oa - ob
            print(f"| {a} | {b} | {br} | {oa} | {ob} | {bw} | {mcnemar_exact(oa, ob):.3f} |")
    return correct

if __name__ == "__main__":
    ids = [i["id"] for i in ITEMS]
    runs = load("runs/*.jsonl")
    print("## Full set (100 items)\n")
    correct = report(runs, ids, "Per-judge results")
    # by category
    cats = collections.OrderedDict()
    for i in ITEMS: cats.setdefault(i["category"], []).append(i["id"])
    ms = sorted(correct)
    print("\n### Correct answers by category\n")
    print("| category | items (U/F) | " + " | ".join(ms) + " |")
    print("|---|---|" + "---|" * len(ms))
    for c, cid in cats.items():
        u = sum(KEY[i]["key"] == "UNFAITHFUL" for i in cid)
        print(f"| {c} | {len(cid)} ({u}/{len(cid)-u}) | " + " | ".join(f"{sum(correct[m].get(i, False) for i in cid)}/{len(cid)}" for m in ms) + " |")
    print("\n### Every item\n")
    print("| # | item | key | error tag | " + " | ".join(ms) + " |")
    print("|---|---|---|---|" + "---|" * len(ms))
    for k, i in enumerate(ids):
        print(f"| {k} | {i} | {KEY[i]['key']} | {KEY[i]['error']} | " + " | ".join(
            outcome(KEY[i]["key"], runs[(m, 'plain')].get(i, '–')) if i in runs[(m, 'plain')] else "–" for m in ms) + " |")
    old = load("runs-24/*.jsonl")
    if old:
        print("\n## Original 24-item run (stored replies, 6 Dec 2026, before enlargement)\n")
        report(old, ids[:24], "Per-judge results, first 24 items")
        print("\nAgreement of the new run with the stored run on the first 24 items (same prompt, greedy):\n")
        for (m, c), v in sorted(old.items()):
            nv = runs.get((m, c), {})
            same = sum(nv.get(i) == v[i] for i in ids[:24] if i in nv); tot = sum(i in nv for i in ids[:24])
            print(f"- {m}: {same}/{tot} identical verdicts")
