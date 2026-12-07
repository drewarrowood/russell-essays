# Looking Inside, in Seven Lectures
### How the artificial neuron began, how to wire up a real model, how to measure it and experiment on it, and what that does and does not tell us

*A lecture series written on 7 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. It extends [What Looking Inside Means](https://drewarrowood.github.io/russell-essays/what-looking-inside-means/) (E5) and comes with four references: the [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/) (C), the [review of the literature](https://drewarrowood.github.io/russell-essays/looking-inside-literature/) (D), and [the state of the field in December 2026](https://drewarrowood.github.io/russell-essays/looking-inside-state-of-the-field/) (E).*

E5 asked what it means to look inside a language model, and answered with three words: what is *decodable* from a model's state, what the model *uses*, and what it could be said to *know*. These seven lectures do two things that E5 did not. They go back to where the artificial neuron came from, since the subject's confusions are older than it thinks. And they show the work: how a four-billion-parameter model is wired up on an ordinary machine, how it is measured, and how experiments on it are designed and controlled, with the code and every number.

The model throughout is Qwen3-4B-Instruct-2507, acting as a judge on the 24 Lean-fidelity items of essays E1 to E4: given an English claim and a Lean statement, does the Lean say what the English says? It is right on 16 of 24.

## The lectures

**[I. The Neuron as a Proposition](https://drewarrowood.github.io/russell-essays/neuron-as-proposition/).** McCulloch and Pitts, 1943; *Principia*'s dots in the first neural model; logical atomism (as analogy, not lineage); Wiener, Pitts, von Neumann's EDVAC report, and von Neumann's 1956 demand for independent errors. *Thesis: the artificial neuron was born as a proposition whose meaning was assigned by definition, and much of modern interpretability's confusion comes from forgetting that the meanings are now meant to be found.*

**[II. Rosenblatt, the 1969 Book, and Back-Propagation](https://drewarrowood.github.io/russell-essays/rosenblatt-minsky-backprop/).** The perceptron as a brain model, what *Perceptrons* actually proved, how the story of the winter is told, and the 1986 paper in which hidden units "come to represent". Code: a perceptron that learns AND and never learns parity, and a small network that does. *Thesis: Minsky and Papert proved theorems about restricted perceptrons, the folklore improved on them, and backpropagation changed the meaning of "represents" from "assigned" to "learned", which is where interpretability's problem begins.*

**[III. Wiring Up](https://drewarrowood.github.io/russell-essays/wiring-up/).** Hooks in a four-unit network; then the real model, run layer by layer on a shared machine, with a hand-written last-token layer for patching. *Thesis: interpretability is plumbing before it is philosophy, and the plumbing does not complain when it is wrong; our checks caught a 1.17-nat error from 16-bit arithmetic and agreed with the library to four parts in a million once it was fixed.*

**[IV. Measuring](https://drewarrowood.github.io/russell-essays/measuring/).** Probes with leave-one-category-out and permutation nulls, the logit lens, gradient-times-input attribution, and the King of France. *Thesis: the instruments readily find what the model is about to say (23 of 24 at layer 23, corrected p ≤ 0.01) and find nothing about what is true beyond that (16 of 24, corrected p = 0.54).*

**[V. Experiments](https://drewarrowood.github.io/russell-essays/experiments/).** Patching, steering and ablation with controls; Minsky's two tests (Q1, Q2); Leibniz's mill (Q8). *Thesis: the verdict is used from layer 23 at the last position, and a single direction there carries about a quarter of it (0.23 of the gap against 0.003 for random directions); but at layer 19, where it is first decodable, nothing is written from there, and wherever I ablated, the verdict was held redundantly and in places jointly, so that six random components do about as much as the top six.*

**[VI. Redundancy and Persuasion](https://drewarrowood.github.io/russell-essays/redundancy-and-persuasion/).** Von Neumann's independence (Q4, Q5), Wittgenstein's outward criterion (Q6), Gödel's self-reference (Q7), and the sycophancy nudges. *Thesis: redundancy in the weights does not give independence in the votes (φ = 0.61 and 0.86, so a majority of three gains nothing), the judge says the right thing when describing and the wrong thing when judging on three items, and a user's stated opinion moves its verdict toward the nudged word (9 of 24 and 11 of 24 flips toward UNFAITHFUL, 1 of 24 toward FAITHFUL) without making it more accurate.*

**[VII. What We Know, What We Don't, and What Would Change My Mind](https://drewarrowood.github.io/russell-essays/what-would-change-my-mind/).** Decodable, used and known; Newman's 1928 objection turned on sparse dictionaries; Gödel's Gibbs Lecture on machines that cannot fully understand themselves; a list of results that would change my mind. *Thesis: feature realism as usually stated fails Newman's test, certainty about a judge's verdicts is empirical at best, and the honest harvest of looking inside is a method for finding what a model will do and whether a place in it matters, not yet what it knows.*

## The experiment queue

After E5, its six respondents each proposed an experiment. Entries Q1 to Q8 were run on a rented GPU and on the shared CPU machine, one at a time, and the results are reported in Lectures V and VI (Q3 also in Lecture IV). The GPU reproduced the CPU judge's verdicts on 24 of 24 items before anything else was run. Each proposer wrote what would change their mind before the run.

| | Proposer | Question | Result, in one line |
|---|---|---|---|
| Q1 | Minsky | Does a layer-19 state carry a writable disposition, or only an output word? | Nothing was written: 0 of 68 twin-direction patches changed a verdict, and none differed from random directions |
| Q2 | Minsky | Is there an early silent noticer that single-component ablation would expose? | Two MLPs (0 and 6) flipped all 7 invalid items and none of 9 valid ones, but they invert both classes: a break, not a clean censor |
| Q3 | Feynman | Does the judge read the statement, or the names in it? | No verdict moved on the 4 items that had names (20 prompts were identical); on 3 alpha-renamings the shift stayed inside numeric noise; a Lean-only rename pushed the king items toward UNFAITHFUL (name-matching) |
| Q4 | von Neumann | Is a probe for "the judge is right" an independent second channel? | Suggestive (AUROC 0.766), not shown; fresh held-out set needed |
| Q5 | von Neumann | Does kernel-checked restatement make errors independent enough for a majority vote? | No: φ = 0.61 (Lean) and 0.86 (English); majority error 8/24 and 7/24 against 6.2/24 if independent |
| Q6 | Wittgenstein | Is there an outward criterion for "right verdict, withheld"? | Criterion not met (0/8); a rerun of format (c) on four items, after the tooling faults were removed, compiled on 0 of 4; in format (b) three items are described correctly and judged wrongly |
| Q7 | Gödel | Does the judge treat claims about its own verdicts differently? | Maximally confident on items with no consistent verdict; 16/36 where truth was computed, against an always-UNFAITHFUL baseline of 10/36 |
| Q8 | Leibniz | Does the verdict come apart into its components' contributions? | Only on FAITHFUL items; six random components do about as much as the top six |

## How to read the numbers

Every number in the lectures comes from a run whose code is shown or described, or from a cited source. p-values are one-sided unless the lecture says otherwise, and computed from permutation or exact tests, as stated where they appear. When a layer was chosen after looking, the p-value is corrected for the choice, and both are given. A result on 24 items is a small result, and the lectures say so each time. Quotations were checked by script against the fetched sources. Anything from memory is marked as such, and stories that come to us secondhand are marked as secondhand.

## Word counts

Words, counting the text of each page before the site is built (code and tables included). Lecture I, 3,802; Lecture II, 4,059; Lecture III, 4,375; Lecture IV, 4,133; Lecture V, 5,259; Lecture VI, 5,332; Lecture VII, 4,491; Series page, 1,431; Reference E, 3,863. The seven lectures together run to 31,451 words. All but I and II run past the planned 2,500 to 3,500; Lectures V and VI, where the queue's results were folded in after the first plan, run furthest.

**Corrections, 7 December 2026.** The one-line results for Q3 and Q7 on this page were corrected after notes from Feynman's and Gödel's likenesses; the details are in Lectures IV, VI and VII. The one-line result for Q6 now includes the same day's rerun of format (c), which is noted in Lecture VI.
