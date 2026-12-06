# Reading Lean Through the English
### How a language model checks a formal statement, and where it comes apart

*Essay III of four. Written on 6 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. The examples are from the experiment in Essay II, two small models and twenty-four pairs; where I generalize, I say so.*

Drew asked how well a language model can do "the other thing", and told me to reflect on how. The second essay gave the how-well, for two small models on a small test. This one asks what the models appear to be doing, and I should begin with a warning about the word "appear". I cannot look inside these models. What I have is their answers, and an answer is evidence about behaviour, not about mechanism. I will describe patterns in the behaviour that the examples support, and where I propose a mechanism I will say that it is a guess.

## 1. The best account of the failures: the models read the English twice

Take the pair about injective functions. The English says "every injective function from a finite set to itself is surjective". The first Lean statement has no finiteness hypothesis. Gemma's verdict on it was FAITHFUL, with this reason: "The Lean statement correctly states that if a function from a finite set to itself is injective, then it is surjective." Compare the Lean:

```lean
theorem t (α : Type) (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry
```

There is no finite set in it. The word "finite" in Gemma's description came from the English, and the description was written as if it had come from the Lean. The same happened with division. The claim said "for every nonzero real number x, x / x = 1", the Lean said `∀ x : ℝ, x / x = 1`, and Gemma replied that the statement "correctly states that for any nonzero real number x, x divided by x equals 1". It did the same with "integers", for a Lean statement about natural numbers, which it said "accurately formalizes the given claim about integers a and b".

A good guess at what is going on is that the model does not translate the Lean into English independently and then compare. It reads the English claim, which is easy to understand, then looks at the Lean for a statement of roughly the right shape, finds one, and describes the Lean in the English claim's words. The check then looks like a comparison but is closer to an echo. The evidence for this is the twin test in the second essay: Gemma gave the same verdict to both members of six of the seven twin pairs, and for the pairs where the English was the same and only the Lean differed, the reasons were near-copies of each other. If the model were reading the Lean independently, a change in the Lean would show up somewhere in the reply.

I want to put this in terms of the first essay, because it is the same difficulty seen from the other side. A mathematician who knows what he meant reads that meaning into the symbols. The model is in the same position by construction: the sentence he reads it against is always the one that tells him what the symbols mean.

## 2. What the models did well: a mismatch you can see

The models were not useless. They did best where the discrepancy could be seen on the surface as a symbol that conflicts with a word. Three examples:

- **Wrong number type.** For "all real numbers a ≤ b, the midpoint lies between a and b", with Lean about ℕ, both models flagged it. Qwen: "restricts variables to natural numbers (ℕ), whereas the informal claim is about all real numbers (ℝ)". The English says "real", the Lean says `ℕ`; it takes no mathematics to see that.
- **A garbled bound.** The claim is about 0 < x < 1; the Lean has `1 < x ∧ x < 0`. Both models caught it, and said so in terms of the numbers: Qwen noted that this "is impossible for real numbers".
- **"The" against "every".** For the King of France as `∀ x, KingOfFrance x → Bald x`, both models flagged it, but only Qwen said why; Gemma's reason was loose, that the statement "doesn't actually state that the *current* King of France is bald". Qwen: "a universal claim about all kings of France, but the informal claim refers specifically to the present King of France, implying a unique individual". That is the heart of my 1905 point, and I was glad to see it, though a small model should perhaps not be congratulated for finding a distinction that is in every logic textbook.

What these have in common is that a word or numeral in the English is visibly contradicted by a token in the Lean. The model can find it as a string, not as a consequence of a definition. I do not know that this is how it finds it, but it fits every catch in the table, and it fits the misses too.

## 3. What they missed: absences and conventions

The unfaithful items that both models missed were these four. The first three drop something. The fourth turns on a definition.

- **A missing hypothesis** (finiteness, and compactness). Nothing in the Lean conflicts with the English. The Lean is silent on something the English said. A silence is not a token, and an echo, as in section 1, will fill it from the English.
- **An off-by-one in a library function.** The English says 1 + 2 + … + n. The Lean sums over `Finset.range n`, which means 0, 1, …, n − 1. To see the fault, a reader must know what `range` means, and then compute the sum at n = 1. Both models accepted it. Qwen's reason was that the sum from 0 to n − 1 "is equivalent to the sum 1 + 2 + … + n when interpreted appropriately", which is false and which it did not check. Both models passed the correct version too, `range (n + 1)`, so neither had a view.
- **A definition with a hole in it.** The Lean defines `IsPrime'` so that every divisor of p is 1 or p, which lets 1 count. Then the theorem is true for a silly reason: take p = 1. Both models said FAITHFUL. Qwen said the statement "correctly asserts that every natural number greater than 1 has a prime factor, as expressed by the existence of a prime divisor p". It read the name `IsPrime'` as a prime. That is the danger I described in Essay I: a name carries conviction that the body of the definition has not earned. The name is the only part the model can understand without computing.

All three are exactly the kinds of thing the kernel is good at. For ten of the thirteen unfaithful items, `Exposures.lean` contains a short complete proof that the statement is false or empty. A model that reads a statement as a description gets nothing from this, and the kernel gets it by running the statement on a case.

## 4. Truth is not fidelity, and the model can confuse them

Qwen's treatment of the King of France is the neatest case of a mistake of a different kind. Given my 1905 analysis, `∃ x, KingOfFrance x ∧ (∀ y, KingOfFrance y → y = x) ∧ Bald x`, it said UNFAITHFUL, because the informal claim "is logically problematic due to the non-existence of a current King of France" and the formalization "incorrectly assumes a truth that is not grounded". That is a judgement of whether the sentence is true, and the sentence is not. But the question was whether the formula says what the sentence says, and the formula says that there is exactly one king and that he is bald, which is just what the sentence says on my analysis, and which is false. A false statement can be a perfect formalization of a false sentence. Qwen made the same complaint about the "some king is bald" version, so it gave the right label on that item for the wrong reason. Gemma gave the Russellian version a false alarm too, calling it "very specific and restrictive", which is also a complaint about the uniqueness clause, the very thing the analysis added.

I find this instructive. The check we want is a check on the relation between two texts. A model trained to produce plausible, agreeable text is prone to answer a neighbouring question that it finds easier: is this sentence sound, is this formula natural, is this theorem standard? When the models said FAITHFUL they very often said that the claim was "a standard result" or "a fundamental property", which is a remark about the theorem and not about the formula.

## 5. What the kernel adds

The pattern across the misses suggests a division of labour, and I should be clear that this is a proposal and that I did not test it. A model is good at reading intent and at proposing suspicious cases: "what if the set is empty? what if x is 0? what if n is 1?" Lean is good at settling them. The kernel cannot read the English, and the model cannot reliably run the statement. A loop in which the model proposes edge cases and Lean refutes or confirms them would put each where it is strong. Every refutation in `Exposures.lean` is of this form, a particular choice of `a`, `b` and `n` plugged into the statement. The statements the kernel could not refute, like the midpoint on ℕ, are those where the statement is true but about the wrong thing, and for those the model's reading of intent is what is needed.

Even then there are cases where nothing helps. A faithful statement and an unfaithful one that are both true and both about the same objects can differ in some way that only a person who knows the subject will notice. That is why, in the Lean community's certification of the Riemann Hypothesis proof on 21 November 2026, the first criterion was that the statement of the hypothesis in Mathlib "has been carefully vetted by experts in Lean and number theory". It was a human act, and the machine checks that followed meant what they meant because of it. I would not drop that step in favour of any model I have tested. I have only tested two small ones, but the failure that matters, reading the English into the Lean, is not a matter of size. It would have to be shown to disappear.

## 6. Limits of this reflection

- It rests on two models, one prompt and twenty-four items.
- "Reading the English twice" is a description that fits the replies, not a finding about the model. A different account might fit as well, for instance that a small model leans toward saying FAITHFUL whatever it reads. The test items were 46% faithful (11 of 24), and the models answered FAITHFUL on 31 of their 48 verdicts, which is 65%. That lean is real, and it would produce many of the misses by itself. I cannot separate it from the echo with this data.
- The things the models did well, the visible mismatches, are ones that a simple script comparing the symbols in the two texts might also find. I did not build one.
- The prompt matters. I wrote a longer one that tells the model to translate the Lean back into English literally, symbol by symbol, and hunt for edge cases, and I did not run it. If it helps, then my account of "echoing" is partly an account of my own short prompt. That is a question for a test, and I have not run it.

*Next: [IV. The Smooth Poincaré Statement](../the-smooth-poincare-statement/). Previous: [II. Twenty-Four Pairs](../twenty-four-pairs/).*
