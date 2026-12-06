import json, glob, collections
from items import ITEMS
KEY = {i["id"]: i for i in ITEMS}
rows = []
for fn in sorted(glob.glob("runs/*.jsonl")):
    for line in open(fn):
        r = json.loads(line); rows.append(r)
def outcome(r):
    k = KEY[r["id"]]["key"]; v = r["verdict"]
    if v == "UNPARSED": return "unparsed"
    if k == "UNFAITHFUL": return "caught" if v == "UNFAITHFUL" else "missed"
    return "false alarm" if v == "UNFAITHFUL" else "passed"
tab = collections.defaultdict(collections.Counter)
for r in rows: tab[(r["model"], r["condition"])][outcome(r)] += 1
print("| judge | condition | items | caught (of unfaithful) | missed | passed (of faithful) | false alarms | unparsed | accuracy |")
print("|---|---|---|---|---|---|---|---|---|")
for (m, c), t in sorted(tab.items()):
    n = sum(t.values()); acc = (t["caught"] + t["passed"]) / n
    print(f"| {m} | {c} | {n} | {t['caught']} | {t['missed']} | {t['passed']} | {t['false alarm']} | {t['unparsed']} | {acc:.0%} |")
print()
ids = [i["id"] for i in ITEMS]
conds = sorted(tab)
print("| item | key | " + " | ".join(f"{m}/{c}" for m, c in conds) + " |")
print("|---|---|" + "---|" * len(conds))
idx = {(r["model"], r["condition"], r["id"]): outcome(r) for r in rows}
for i in ids:
    print(f"| {i} | {KEY[i]['key']} | " + " | ".join(idx.get((m, c, i), "–") for m, c in conds) + " |")
