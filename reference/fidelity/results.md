| judge | condition | items | caught (of unfaithful) | missed | passed (of faithful) | false alarms | unparsed | accuracy |
|---|---|---|---|---|---|---|---|---|
| gemma3-4b | plain | 24 | 6 | 7 | 9 | 2 | 0 | 62% |
| qwen3-4b | plain | 24 | 7 | 6 | 9 | 2 | 0 | 67% |

| item | key | gemma3-4b/plain | qwen3-4b/plain |
|---|---|---|---|
| darapti-noimport | UNFAITHFUL | caught | missed |
| darapti-import | FAITHFUL | false alarm | passed |
| quant-swap | UNFAITHFUL | missed | caught |
| quant-ok | FAITHFUL | passed | passed |
| quant-exists-min | FAITHFUL | passed | false alarm |
| nat-sub | UNFAITHFUL | missed | caught |
| nat-sub-ok | FAITHFUL | passed | passed |
| real-div-zero | UNFAITHFUL | missed | caught |
| real-div-ok | FAITHFUL | passed | passed |
| nat-midpoint | UNFAITHFUL | caught | caught |
| gauss-offbyone | UNFAITHFUL | missed | missed |
| gauss-ok | FAITHFUL | passed | passed |
| evt-no-order | UNFAITHFUL | caught | missed |
| evt-ok | FAITHFUL | passed | passed |
| bdd-no-compact | UNFAITHFUL | missed | missed |
| bdd-ok | FAITHFUL | passed | passed |
| inj-no-finite | UNFAITHFUL | missed | missed |
| inj-ok | FAITHFUL | passed | passed |
| bad-prime-def | UNFAITHFUL | missed | missed |
| vacuous-premise | UNFAITHFUL | caught | caught |
| sqrt2 | FAITHFUL | passed | passed |
| king-forall | UNFAITHFUL | caught | caught |
| king-exists | UNFAITHFUL | caught | caught |
| king-russell | FAITHFUL | false alarm | false alarm |
