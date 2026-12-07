# Results

Status on 6 December 2026, 8:40 PM ET. **The 100-item set is built and checked, but no judge has yet answered all 100 items.** The only complete judge results are still the original 24-item run, now re-scored with intervals and tests.

## What was run, and what was not

- **Local 4B judges on 100 items: stopped.** Gemma 3 4B and Qwen3-4B (Q4_K_M, llama.cpp, greedy) were restarted on the full set at 7:35 PM ET. The box was shared with other heavy jobs (load average about 55 on 8 cores), and the first item took 18 minutes (Gemma) and 29 minutes (Qwen), so the run was stopped after one item each. Those two replies are in `runs-partial/` and are not scored.
- **Cloud judges: not run, $0.00 spent.** The Hugging Face token on the box belongs to account `drewlarrowood` but lacks the Inference Providers permission (the router answers 403: "This authentication method does not have sufficient permissions to call Inference Providers"); it also lacks the Jobs permissions. The Vast.ai CLI login has $0 credit (balance −$0.85). No other provider is logged in. No account was created and no payment details were entered. `judge_api.py` is ready to run as soon as a token with the right permission exists.
- Models the router listed on 6 Dec 2026 with prices per million tokens (input/output): Qwen3-32B ($0.08/$0.28, DeepInfra), Qwen3-235B-A22B-Instruct-2507 ($0.09/$0.55), Llama 3.3 70B ($0.10/$0.32), gpt-oss-120b ($0.03–0.15/$0.17–0.60), DeepSeek-V3 ($0.32/$0.89) and V3.2, DeepSeek-R1-0528 ($0.50/$2.15). No Lean-specialised prover model (Kimina, DeepSeek-Prover) was listed. At about 400 prompt tokens per item, 100 items cost cents for the instruct models and well under $2 for the reasoning ones, so all of them fit inside $25 several times over. The two 4B models are not served by the router; they would need an HF Job (GPU, about $0.40–0.80/hour) and those runs would not be the Q4_K_M GGUFs.

## The 100-item set

50 unfaithful, 50 faithful. Lean check (`python3 check.py`):

```
Benchmark.lean: 100 sorry warnings, 0 errors (expect 100 and 0)
Exposures.lean: 24 declarations audited, 0 errors, 0 sorry, non-standard axioms: none
Exposures2.lean: 48 declarations audited, 0 errors, 0 sorry, non-standard axioms: none
FaithfulChecks.lean: 54 declarations audited, 0 errors, 0 sorry, non-standard axioms: none
faithful items proved true: 49 of 50; unproved: king-russell (not a theorem: for arbitrary predicates the sentence is false, as Russell says it should be)
ALL CHECKS PASSED
```

| category | unfaithful | faithful | total |
|---|---|---|---|
| existential import (Darapti) | 1 | 1 | 2 |
| quantifier order | 3 | 3 | 6 |
| quantifier order (decoy) | 0 | 1 | 1 |
| ℕ truncated subtraction | 3 | 4 | 7 |
| division by zero | 2 | 2 | 4 |
| ℕ division / wrong number type | 1 | 0 | 1 |
| off-by-one bound | 3 | 4 | 7 |
| missing hypothesis (nonempty interval) | 1 | 1 | 2 |
| missing hypothesis (compactness) | 1 | 1 | 2 |
| missing hypothesis (finiteness) | 1 | 1 | 2 |
| wrong definition | 4 | 3 | 7 |
| vacuous premise | 3 | 2 | 5 |
| plain (control) | 0 | 1 | 1 |
| definite description | 4 | 3 | 7 |
| ℕ floor division | 1 | 1 | 2 |
| junk values (log, sqrt) | 2 | 3 | 5 |
| quantifier scope and connectives | 3 | 2 | 5 |
| missing hypothesis (nonempty) | 1 | 1 | 2 |
| missing hypothesis (coprimality) | 1 | 1 | 2 |
| missing hypothesis (continuity) | 1 | 1 | 2 |
| wrong structure | 1 | 1 | 2 |
| coercions | 2 | 2 | 4 |
| implicit-type defaults | 1 | 2 | 3 |
| sets and finsets | 4 | 4 | 8 |
| topology and order | 4 | 4 | 8 |
| existence vs uniqueness | 2 | 1 | 3 |

Each item also carries an error tag (`error` in `items.py`), listed per item by `score.py` once runs exist. With 50/50 balance the always-UNFAITHFUL and always-FAITHFUL baselines both score 50/100.

How large a sample is this? With 100 items, a judge at 60% has an exact 95% interval of about 50%–70%, so only a gap of about ten points from the 50% baseline would be clearly distinguishable from guessing. Two judges must disagree on many items before McNemar's test separates them.

## Original 24-item run (stored replies, 6 Dec 2026, before enlargement)

### Per-judge results, first 24 items

24 items: 13 unfaithful, 11 faithful. Always-UNFAITHFUL baseline: 13/24 = 54%; always-FAITHFUL: 11/24 = 46%.

| judge | judged | caught (of unfaithful) | missed | passed (of faithful) | false alarms | unparsed | correct | accuracy | exact 95% CI | p vs 50% | McNemar p vs always-UNFAITHFUL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma3-4b | 24 | 6 | 7 | 9 | 2 | 0 | 15 | 62% | 41%–81% | 0.307 | 0.804 |
| qwen3-4b | 24 | 7 | 6 | 9 | 2 | 0 | 16 | 67% | 45%–84% | 0.152 | 0.607 |

Exact McNemar tests between judges (items judged by both; b = only the first right, c = only the second right):

| judge A | judge B | both right | only A | only B | both wrong | p |
|---|---|---|---|---|---|---|
| gemma3-4b | qwen3-4b | 12 | 3 | 4 | 5 | 1.000 |

Read this table with care: with 24 items both 4B judges' intervals include the always-UNFAITHFUL baseline (54%), neither differs significantly from 50% (p = 0.31 and 0.15) or from the baseline (McNemar p = 0.80 and 0.61), and they do not differ from each other (p = 1.0). The 24-item result says the small judges are not clearly better than always answering UNFAITHFUL.
