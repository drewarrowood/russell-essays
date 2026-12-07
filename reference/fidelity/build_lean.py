"""Regenerate Benchmark.lean from items.py (B00..B23 are byte-identical to the original 24)."""
from items import ITEMS
s = 'import Mathlib\nset_option linter.unusedVariables false\n'
for k, i in enumerate(ITEMS):
    s += f'\nnamespace B{k:02d} -- {i["id"]}\n{i["lean"]}\nend B{k:02d}\n'
open("Benchmark.lean", "w").write(s)
print(len(ITEMS), "items written")
