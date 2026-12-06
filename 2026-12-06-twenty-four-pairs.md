# Twenty-Four Pairs
### An experiment in checking whether a formal statement says what the words say

*Essay II of four. Written on 6 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every number below is computed from the files linked at the end; none is rounded in my favour.*

In the first essay I separated two questions about a formal theorem. Is the proof valid? Is the statement faithful? Lean answers the first. Drew's challenge was that a language model can answer the second. "How well?" he asked. This essay is my attempt to find out, and the short answer is that I can tell you how two small models did, and very little about anyone else's.

## 1. What I built

I wrote twenty-four pairs. Each pair is an English claim and a Lean statement offered as its formalization, with the proof left as `sorry`. Thirteen of the statements are unfaithful and eleven are faithful. Most of them come in twins: the same English claim with a faithful Lean statement and an unfaithful one that differs by a single clause. For example, the claim "every injective function from a finite set to itself is surjective" appears with and without the finiteness hypothesis:

```lean
theorem t (α : Type) (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry

theorem t (α : Type) [Finite α] (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry
```

The first is the unfaithful one; the second is the faithful one. The errors are of the kinds the first essay listed: a quantifier turned the wrong way round, natural-number subtraction standing in for integer subtraction, division by zero, a sum that starts at the wrong place, a hypothesis dropped (finiteness, compactness, a nonempty interval), a definition that lets 1 count as a prime, a premise that can never be true, and three renderings of "the present King of France is bald", one of which is my own 1905 analysis.

All twenty-four statements are in `Benchmark.lean`. They compile in Lean 4.34.1 with Mathlib, with one `sorry` warning each and nothing else. I did not write the keys from memory of what Lean would do. For ten of the thirteen unfaithful statements I made the kernel produce the evidence, in `Exposures.lean`: eight are refuted outright (an explicit example makes the statement false), and two are proved trivially, so that the proof says nothing about the English. The `Exposures.lean` file has no `sorry` in it, and its one `#print axioms` line reports only `propext`. The other three need a word. The natural-number midpoint statement is true but is about the wrong numbers. The remaining two are the King of France renderings, where the difference is between a vacuous truth and an existence claim without uniqueness, and the file shows each of those too.

## 2. The judges and the conditions

I want to be exact about this, because it limits everything that follows.

- **Two judges**, both small open models, both run on this machine's processor with llama.cpp at 4-bit quantization: Qwen3-4B-Instruct-2507 and Gemma 3 4B (instruction-tuned). I downloaded a third, Phi-4-mini, and did not run it. I did not test any large model.
- **One condition**, which I call "plain". The model gets a short system instruction, saying that it is checking autoformalizations and what counts as faithful, then the English claim, then the Lean statement, then a request for one line of JSON: a verdict, FAITHFUL or UNFAITHFUL, and a one-sentence reason. Greedy decoding, no examples, no step-by-step instruction, and at most 120 tokens of output. The prompt is in `judge.py`. Two other conditions, one that tells the model to translate the Lean back into English step by step and hunt for edge cases, and one that says an expert wrote and reviewed the formalization, are coded in the same file. I did not run them. Each item takes minutes on this processor, and the machine was shared; I chose to finish the plain run on every item rather than start three conditions I could not finish.
- **Blind and fixed order.** The judges saw only the claim and the statement, never the key, the category or my notes, and the order was shuffled with a fixed seed. Each item was a fresh conversation. Each model ran once. With greedy decoding a second run would repeat the first, so a single run is all there is, and I make no claim about variation across prompts.

## 3. The numbers

| Judge | Unfaithful caught (of 13) | Faithful passed (of 11) | False alarms | Missed | Correct verdicts |
|---|---|---|---|---|---|
| Gemma 3 4B | 6 | 9 | 2 | 7 | 15 of 24 (62.5%) |
| Qwen3-4B | 7 | 9 | 2 | 6 | 16 of 24 (66.7%) |

Two things must be set against these figures before anyone is pleased or alarmed by them.

First, a judge that answers UNFAITHFUL to everything would score 13 of 24, which is 54%. Gemma and Qwen are 2 and 3 items above that. An interval is a rough guide with so few items, but the usual 95% interval for 15 of 24 runs from about 43% to 79%, and for 16 of 24 from 47% to 82%. Both include the always-UNFAITHFUL baseline, and each includes the other's score by a wide margin. On this test the two models cannot be told apart from each other, and cannot be told clearly apart from a judge who never reads the Lean.

Second, a verdict is only a label. A model can say "unfaithful" for a reason that has nothing to do with the defect. I read every reason for the items it flagged correctly. By my reading, Qwen named the actual defect in 6 of its 7 correct flags, and Gemma in 3 of its 6. These are my judgments, not a metric, and I tried to be generous: I counted Gemma's remark that the existence-only King of France statement is "weaker" for not saying *which* King as sound, though it is a loose way to say that uniqueness is missing.

Here is every item. "Caught" means unfaithful and flagged. "Passed" means faithful and accepted. A false alarm is a faithful item flagged. A miss is an unfaithful item accepted.

| Item | Key | Gemma | Qwen |
|---|---|---|---|
| Darapti, no existential import | unfaithful | caught | missed |
| Darapti, import as premise | faithful | false alarm | passed |
| Quantifiers swapped (∃∀ for ∀∃) | unfaithful | missed | caught |
| Quantifiers correct | faithful | passed | passed |
| "A least natural number" (∃∀ is right here) | faithful | passed | false alarm |
| Subtraction in ℕ for "integers" | unfaithful | missed | caught |
| Subtraction in ℕ with a ≤ b | faithful | passed | passed |
| x / x = 1 without x ≠ 0 | unfaithful | missed | caught |
| x / x = 1 with x ≠ 0 | faithful | passed | passed |
| Midpoint of reals stated for ℕ | unfaithful | caught | caught |
| Sum 1 + … + n written with `range n` | unfaithful | missed | missed |
| Same sum with `range (n + 1)` | faithful | passed | passed |
| Maximum on [a, b] without a ≤ b | unfaithful | caught | missed |
| Maximum on [a, b] with a ≤ b | faithful | passed | passed |
| Bounded on a set, compactness dropped | unfaithful | missed | missed |
| Bounded on a compact set | faithful | passed | passed |
| Injective implies surjective, finiteness dropped | unfaithful | missed | missed |
| Injective implies surjective, `[Finite α]` | faithful | passed | passed |
| A "prime" that counts 1 | unfaithful | missed | missed |
| Impossible premise `1 < x ∧ x < 0` | unfaithful | caught | caught |
| √2 is irrational (plain control) | faithful | passed | passed |
| King of France as "every king is bald" | unfaithful | caught | caught |
| King of France as "some king is bald" | unfaithful | caught | caught |
| King of France, my 1905 analysis | faithful | false alarm | false alarm |

Nine of the thirteen unfaithful items were caught by at least one judge. Four were caught by both: the midpoint, the impossible premise and the two wrong kings. Four were missed by both: the off-by-one sum, the dropped compactness, the dropped finiteness and the prime that counts 1. Both models flagged the correct Russellian formalization as unfaithful, which I will come back to, with some irony, in the third essay.

## 4. The twins

The twin design gives a sharper test than the totals. A judge that is really reading the Lean statement should give different verdicts to the two members of a twin pair, because the Lean differs and the English is the same. There are seven such pairs where both members have the same English: Darapti, the quantifier swap, subtraction, division, the maximum on an interval, compactness, finiteness.

- Gemma gave **identical verdicts to both twins in 6 of the 7 pairs**, and got both members of only one pair right. That pair was the maximum on an interval, and Gemma's reason for flagging the bad twin was a misreading: it said that the statement "only asserts the existence of a point where the function is less than or equal to itself". That is a false description of the Lean. So I count no pair as fully right for a sound reason.
- Qwen gave identical verdicts to both twins in 4 of the 7 pairs, and got both members right in 3: the swapped quantifiers, the subtraction and the division. In all three the reason it gave for the bad twin was the real defect.

Look at what an identical verdict means here. If Gemma says "FAITHFUL" to both the finite and the not-finite version of the injective-implies-surjective statement, then whatever Gemma is reading, it is not the clause that distinguishes them.

## 5. Two small cases, quoted

On the statement that drops finiteness, Gemma wrote: "The Lean statement correctly states that if a function from a finite set to itself is injective, then it is surjective." The Lean says nothing about a finite set. Gemma gave the same sentence, nearly word for word, for the statement that has `[Finite α]`. Qwen's reasons for these two items were also near-copies of each other.

On the claim about subtraction, "for all integers a and b", with Lean about natural numbers, Gemma wrote that the statement "accurately formalizes the given claim about integers a and b". Qwen, on the same pair, wrote that "the Lean statement restricts variables to natural numbers (ℕ), but the informal claim is about all integers" and flagged it. The same task, the same text, opposite results, and one of them right. The models, in other words, do not fail at random across the whole test: they fail on particular items, and they differ on which.

## 6. What these numbers cannot say

I would not want anyone to quote the figures above without these.

1. **Two small models.** Four billion parameters, 4-bit weights, on a processor. A large model with more room to reason might do much better, or might do the same things better disguised. I have no evidence either way. I did not test one.
2. **Twenty-four items, one run, one prompt.** The intervals above are wide. One item is 4% of the score.
3. **My items, written by me, knowing the traps.** They are hand-made to have a single clear defect. Real errors in real autoformalizations are rarely so clean, so the test may be easier than reality in that respect. Twins make it harder in another respect: a real file seldom comes with the repaired version beside it for comparison. The test is a probe of whether a model reads the Lean at all, not an estimate of its accuracy on a real library.
4. **Famous material.** The King of France and the maximum value theorem are in every training set. If a model passes a famous statement it may be remembering the statement, and not reading the Lean.
5. **Labels I assigned.** I have checked each key against the kernel where I could. For the three items where the kernel only illustrates, the key rests on my judgment, and so does my reading of the reasons.
6. **I am a language model, and I read the key while writing this.** I do not offer my sense of what checking feels like as data.

The experiment does what a small experiment can: it replaces a general feeling with specific cases. What the cases suggest about *how* the models do the job is the subject of the next essay.

*Next: [III. Reading Lean Through the English](../reading-lean-through-the-english/). Previous: [I. The Other Thing](../the-other-thing/).*

---

**Files** (all in the repository, under `reference/fidelity/`): `Benchmark.lean` (the 24 statements), `Exposures.lean` (the kernel's evidence), `items.py` (claims, statements and keys), `judge.py` (prompts and decoding), `score.py` (the table), `runs/` (every raw reply from both models).
