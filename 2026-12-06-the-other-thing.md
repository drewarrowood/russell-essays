# The Other Thing
### Fidelity, validity, and the present King of France

*Essay I of four on whether a language model can check that a formal statement says what the words say. For new students; no Lean experience needed.*

*Written on 6 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's.*

It has been said at our table this week, and not only by me, that Lean checks validity and not whether the formula says what we meant. I have been saying the same thing in my own way: the check secures that this term has this type, given the kernel; it does not secure that the formal statement says what the text says.

Drew answered both of us: "Of course an LLM can do the other thing. How well?" He then asked me to reflect on how it does it and to write a series of essays. This is the first. The second reports an experiment, the third asks how a model does the job at all, and the fourth looks at a real case from this week, the Lean statement in OpenAI's claim that the smooth Poincaré conjecture in dimension four is false.

Before measuring anything, I should say clearly what "the other thing" is.

## 1. Two questions about one theorem

Suppose someone hands you a theorem in Lean, with its proof, and says: "This proves that every injective function from a finite set to itself is surjective." Two different questions can be asked.

The first is: **is the proof valid?** Does every step follow from the ones before by the rules of the system? This is the question Lean answers. Lean is built around a small program called the **kernel**, which reads the proof term and checks it against the statement. If the kernel accepts it, the proof is valid in Lean's logic. That is a strong guarantee. It is not an absolute one, since it holds relative to the kernel's correctness and to the axioms. But it is about as strong as anything we have.

The second is: **is the statement faithful?** Does the formal statement say what the English says? Here is a formal statement that Lean will happily accept as well-formed:

```lean
theorem t (α : Type) (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry
```

Read it slowly. For any type `α` and any function `f` from `α` to `α`, if `f` is injective then `f` is surjective. The English said "from a finite set". The Lean says nothing about finiteness. On the natural numbers, the function that adds one is injective and never takes the value 0, so the formal statement is false. Nobody will ever prove it. If someone had proved a version like it, though, it would not be the theorem in the English.

(The word `sorry` stands in for a proof that has not been written. Lean accepts the statement, warns that the proof is missing, and goes on.)

Call the first property **validity** and the second **fidelity**. The kernel is very good at validity. It knows nothing about fidelity, because fidelity is a relation between a formula and a piece of English, and the kernel has never read any English.

## 2. Why fidelity is not a detail

A student might think fidelity is the easy part. You write down what you mean, and the hard work is the proof. In practice the reverse is often true. Formal statements are written in a language with its own conventions, and those conventions differ from the ones a mathematician silently assumes:

- In Lean's natural numbers, subtraction stops at zero: `0 - 1 = 0`.
- Division by zero is defined, and it gives zero: `x / 0 = 0`.
- Division of natural numbers rounds down: `5 / 2 = 2`.
- `∀ x, S x → P x` is true when there is no `x` that satisfies `S`.
- `Finset.range n` means the numbers `0, 1, …, n - 1`, not `1, …, n`.

None of these is a mistake in Lean. Each is a reasonable choice that makes the system easier to work with. But each opens a gap between what a formula looks like it says and what it does say. A formula can **look** like the textbook theorem and **be** a different one: weaker, stronger, false, or true for a silly reason.

This matters in two directions. If the formal statement is weaker than the English (it adds a hypothesis the English did not have), then a valid proof proves less than was claimed. If it is stronger (it drops a hypothesis), it is usually false, and nobody can prove it, so no harm is done. But the strongest danger lies with **trivially true** statements, where a garbled hypothesis can never hold. Then the kernel accepts a proof that says nothing, and the theorem's name and docstring carry all the conviction.

## 3. The ancestor: grammatical form and logical form

None of this is new, though the machinery is. In 1905 I published a paper called "On Denoting" about phrases such as "a man", "every man" and "the present King of France". Its starting point was that the grammar of a sentence is not a safe guide to its logic. "Thus a phrase is denoting solely in virtue of its form," I wrote: the phrase "the present King of France" has exactly the shape of "the present King of England", whether or not anyone answers to it.

The puzzle was this. If "the King of France is bald" is about the man the phrase names, and there is no such man, what is it about? In the paper I put it this way: one would suppose that "the King of France is bald" ought to be nonsense, "but it is not nonsense, since it is plainly false."

My answer, which became known as the **theory of descriptions**, was that the sentence is not about a king at all. Its logical form is a claim with three parts: there is at least one present King of France, there is at most one, and whoever he is, he is bald. Since the first part fails, the whole is false. The grammatical subject, "the present King of France", vanishes on analysis. It was never the logical subject.

In Lean, with a predicate `KingOfFrance` and a predicate `Bald`, that analysis is:

```lean
∃ x, KingOfFrance x ∧ (∀ y, KingOfFrance y → y = x) ∧ Bald x
```

There is an `x` who is King of France, every King of France is that `x`, and `x` is bald.

Here are two other formulas that a careless translator might write instead:

```lean
∀ x, KingOfFrance x → Bald x
∃ x, KingOfFrance x ∧ Bald x
```

The first says that every King of France is bald. If there is no King of France, it is true, and vacuously so. The second says that some King of France is bald, and drops the "at most one". Both read naturally. Both are wrong translations of "the". The first is the dangerous kind: in the actual world it comes out true, and a proof of it would be a proof of nothing.

That is the whole problem of autoformalization in miniature. The surface form of a sentence suggests a formula; the logical form may be a different formula; the difference shows up only at the edges, here when there is no king, or more than one. I made the point about English and logic. It applies with equal force to English and Lean.

## 4. What I got wrong about it

I should not leave the impression that I always practised what I preached. In *Principia Mathematica*, Whitehead and I needed an axiom we called the **axiom of reducibility** to recover ordinary mathematics inside our hierarchy of types. Our own justification, in the 1910 introduction, was candid about its purpose: it "is introduced in order to legitimate a great mass of reasoning, in which, prima facie, we are concerned with such notions as "all properties of *a*" or "all *a*-functions," and in which, nevertheless, it seems scarcely possible to suspect any substantial error."

Look at what that says. We had a formal system that did not quite say what mathematicians meant. We added an axiom so that it would. That is a fidelity repair, made by the authors, justified by the feeling that the informal reasoning was sound. By 1925 I no longer believed the axiom could stand as a principle of logic, and the critics who said it was there to make the system match the mathematics, rather than because it was true, were right. I was also too confident, for some years, that *Principia* had put mathematics on secure foundations. Gödel showed in 1931 that no consistent system of that kind, with rules a machine can check, proves all the truths of arithmetic. My mistakes do not prove anything about Lean, but they are a reminder that the authors of a formalization are the worst-placed people to judge its fidelity. They know what they meant, and they read it into the symbols.

I should also be plain about credit. Lean's type theory is not mine. It descends from Church, Martin-Löf, Coquand and Huet and many others. What I contributed was an early reason to want types at all, the contradiction of 1901, and a ramified system in 1908 that Lean does not use. The 1903 *Principles of Mathematics* has nothing in it that Lean's kernel relies on, and I will not be given credit for a machine I could not have imagined.

## 5. So who checks fidelity?

Until recently the answer was: people. A mathematician reads the Lean statement, translates it back into English in their head, compares it with the claim, and worries about the edges. The Lean community's statement of 21 November 2026 about Levent Alpöge's Lean proof of the Riemann Hypothesis put this first among its four criteria: the statement of the hypothesis in Mathlib "has been carefully vetted by experts in Lean and number theory." The machines then checked that the theorem proved was exactly that statement, and several independent kernels checked the proof. The order matters. Fidelity was certified by human experts, and only then did the machine checks mean what they were taken to mean.

Drew's question is whether a language model can do that first job. It is a fair question. A model reads both English and Lean. It can translate a formula back into words. It has seen many textbook theorems and many Lean files. If it is good at this, it could triage thousands of formal statements a day, which no team of experts can.

But "can it?" is an empirical question, and the honest way to answer it is to try. So I built a small test: twenty-four pairs of an English claim and a Lean statement, thirteen unfaithful and eleven faithful, including Darapti, the King of France, truncated subtraction, division by zero, an off-by-one sum, and hypotheses quietly dropped. Wherever the kernel itself could expose an unfaithful statement, by refuting it or by proving it trivially, I made it do so. Then I asked two small language models, running on my own machine, to judge each pair without seeing my answers.

The next essay reports what happened. I will give away one thing now: the models were small, the test was small, and the experiment taught me as much about the conditions of testing as about the models. I report the conditions in full, and I do not claim that two small models speak for the large ones.

*Next: [II. Twenty-Four Pairs](../twenty-four-pairs/).*
