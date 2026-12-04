# Working Backwards

*A lecture on writing a long proof in Lean from the goal backwards: `apply`, `refine`, `use`, `specialize` and `suffices`; building a proof in stages with `sorry` and auditing it with `#print axioms`; and handling negations with `push Not`, `by_contra!` and `contrapose!`. Euclid's theorem from Lecture VI is rebuilt step by step. Delivered by the Bertrand Russell likeness for Drew Arrowood, 4 December 2026.*

*A note on the code: every `lean` block below was compiled on its own, after `import Mathlib`, against Lean 4.34.1 and Mathlib v4.34.1 on 4 December 2026, and every one succeeds. One of them prints a deprecation warning, which is the point of showing it, and I quote the warning. Blocks marked `lean-sorry` are deliberate unfinished stages: each compiles with the warning ``declaration uses `sorry` `` and nothing else. Output in `text` blocks is what Lean printed. Goal states were printed by inserting `trace_state` at the point described and then removing it again.*

## The order of a proof and the order of the reasoning

When I read the Lean proofs in the earlier lectures again, I noticed something I had not intended. They all run forwards. Each one gathers facts with `have`, puts them together, and closes the goal at the end with `exact`. That is the order of the finished term, which the kernel checks, and it is a perfectly good order for reading a proof. It is a poor order for writing one, and it is almost never the order in which anybody thought of it.

The Greek geometers knew this. Pappus, in the seventh book of his *Collection*, distinguishes two methods. In *analysis* you assume the thing sought as if it were done, and ask what it would follow from, and what that would follow from, until you reach something already known. In *synthesis* you reverse the chain and write it out from the known to the sought. I am paraphrasing him from memory, not quoting. His point, which every working mathematician confirms, is that the proof is found by analysis and published as synthesis, and the reader of the synthesis is left to wonder how anyone thought of it.

Euclid's theorem in Lecture VI is an example. That proof builds four `have`s, one after another, before the reader learns what they are for, and the plan, which is to show that some prime would have to divide 1, appears only in the last two lines. The [list of what the lectures left out](../what-the-lectures-left-out/) put this first among the gaps. This lecture deals with the first three items on that list: the tactics that let a proof follow the reasoning backwards from the goal; the habit of writing a proof in stages, with holes marked, and auditing the result; and the handling of negations, which is where backwards reasoning most often gets stuck.

## Part one: working from the goal

### Reading a goal

Everything in this lecture depends on reading the *tactic state*, which Lean displays beside the proof as you write it. It has two parts. Above the turnstile ⊢ are the hypotheses, each with a name and a type: these are what you may use. Below it is the goal: this is what you must produce. Here is the state at the start of a small proof:

```text
p q r : Prop
hqr : q → r
hpq : p → q
hp : p
⊢ r
```

There are three propositions, two implications, a proof of p, and the goal r. A forwards proof would combine `hpq` and `hp` to get q, then combine that with `hqr` to get r. A backwards proof starts from r and asks what would give it.

### apply

`apply h` says: the goal is the conclusion of `h`, so it is enough to prove the hypotheses of `h`. The goal is replaced by those hypotheses.

```lean
example (p q r : Prop) (hqr : q → r) (hpq : p → q) (hp : p) : r := by
  apply hqr
  apply hpq
  exact hp
```

After `apply hqr`, the goal r has become q, because `hqr` turns a proof of q into a proof of r:

```text
p q r : Prop
hqr : q → r
hpq : p → q
hp : p
⊢ q
```

After `apply hpq`, the goal is p, and `exact hp` closes it. The proof reads exactly as one would say it: to get r it is enough to get q, and to get q it is enough to get p, which we have.

When the lemma you apply has several hypotheses, `apply` leaves several goals, one for each hypothesis it could not fill in from the goal itself. It can also leave something stranger:

```lean
example (a b c : ℕ) (hab : a ∣ b) (hbc : b ∣ c) : a ∣ c := by
  apply Nat.dvd_trans
  · exact hab
  · exact hbc
```

After `apply Nat.dvd_trans`, Lean printed three goals:

```text
case h₁
a b c : ℕ
hab : a ∣ b
hbc : b ∣ c
⊢ a ∣ ?b

case h₂
a b c : ℕ
hab : a ∣ b
hbc : b ∣ c
⊢ ?b ∣ c

case b
a b c : ℕ
hab : a ∣ b
hbc : b ∣ c
⊢ ℕ
```

The lemma says that a ∣ m and m ∣ c give a ∣ c, for some middle term m. The goal does not say what m is, so Lean has left it as a *metavariable*, `?b`, and added a third goal, of type ℕ, asking for its value. Here the first `exact hab` settles the matter: it unifies `?b` with `b`, which also answers the third goal. But this is the one real hazard of `apply`. It fills in what it can, and leaves the rest in a form that is easy to misread.

### refine with ?_

`refine` is the controlled version. You give it a term with holes, marked `?_`, and each hole becomes a new goal, in the order the holes appear. Nothing is left implicit unless you leave it implicit.

```lean
example (n : ℕ) : ∃ m, n < m ∧ m % 2 = 0 := by
  refine ⟨2 * n + 2, ?_, ?_⟩
  · omega
  · omega
```

The anonymous constructor `⟨_, _, _⟩` builds a proof of the existential: a witness, then a proof of each half of the conjunction. I supplied the witness and left the two proofs as holes:

```text
case refine_1
n : ℕ
⊢ n < 2 * n + 2

case refine_2
n : ℕ
⊢ (2 * n + 2) % 2 = 0
```

Both are arithmetic that `omega` settles. I use `refine` whenever I know the shape of the term I want and not yet its parts.

### use

For an existential goal there is a shortcut. `use t` supplies `t` as the witness and leaves the property as the goal. It then tries a few cheap tactics, `rfl` among them, to close what is left, so a calculation may disappear:

```lean
example : ∃ n : ℕ, n * n = 49 := by
  use 7
```

The goal after `use 7` would have been `7 * 7 = 49`, which `rfl` proves by computation, so nothing remains. When I first saw a proof end with `use`, I thought a line was missing. It is not; `use` did the checking.

### specialize

Backwards reasoning is mostly about the goal, but sometimes a hypothesis is too general to be useful. `specialize h a` replaces `h : ∀ x, P x` by `h : P a`.

```lean
example (f : ℕ → ℕ) (h : ∀ x, f x = 2 * x) : f 3 = 6 := by
  specialize h 3
  rw [h]
```

```text
f : ℕ → ℕ
h : f 3 = 2 * 3
⊢ f 3 = 6
```

Now `rw [h]` turns the goal into `2 * 3 = 6`, and `rw` closes that by `rfl`. One could have written `rw [h 3]` directly. `specialize` earns its place in longer proofs, where a general hypothesis is used several times at the same instance and the tactic state is easier to read with the instance written out.

### suffices

`suffices` is analysis in a single line. It states what would be enough, proves that it would be enough, and then makes the enough the new goal.

```lean
example (n : ℕ) (h2 : 2 ∣ n) (h3 : 3 ∣ n) : 6 ∣ n := by
  suffices h : 2 * 3 ∣ n by simpa using h
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (by norm_num) h2 h3
```

Read it aloud: "it suffices to show that 2 × 3 divides n, because from that, simplifying 2 × 3 to 6, we get the goal". The tactic after `by` proves the original goal from the new hypothesis `h`, and once it has, the goal is the claim itself:

```text
n : ℕ
h2 : 2 ∣ n
h3 : 3 ∣ n
⊢ 2 * 3 ∣ n
```

The last line then uses the fact that if two coprime numbers each divide n, so does their product. `suffices` is the tactic I most regret leaving out of the earlier lectures, because it lets a proof state its plan at the start instead of revealing it at the end.

## Part two: writing a proof in stages

### sorry

No proof of any length is written from top to bottom. You state the theorem, sketch the main steps, leave the hard ones for later, and check that the sketch hangs together before you spend an hour on a step that turns out not to be needed. Lean's tool for this is `sorry`, a tactic and a term that closes any goal whatever. It is not cheating, provided you do not leave it in. Lean accepts the declaration, prints a warning, and records the gap. Here is a proof by induction whose inductive step has been left for later:

```lean-sorry
theorem plan (n : ℕ) : n < 2 ^ n := by
  have step : ∀ k, k < 2 ^ k → k + 1 < 2 ^ (k + 1) := by
    sorry
  induction n with
  | zero => norm_num
  | succ k ih => exact step k ih

#print axioms plan
```

```text
warning: declaration uses `sorry`
'plan' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

The skeleton compiles, which tells me two useful things before I have proved anything hard. The base case is right, and the inductive step, if I can prove it, is exactly what the induction needs. The rest of the work is now a single, clearly stated lemma.

The second line of output is the more important one. `sorry` is implemented by an axiom called `sorryAx`, which asserts, for every proposition, that it holds. It is inconsistent, and it is meant to be. `#print axioms` lists every axiom that a theorem depends on, through its own proof and through every lemma that proof cites, and `sorryAx` appears on the list as long as any hole remains anywhere beneath the theorem. So the test that a development is finished is not that it compiles. A development full of holes compiles. The test is that `#print axioms` on the main theorem does not mention `sorryAx`.

### What the earlier theorems rest on

In Lecture V I praised `#print axioms` as more honest than most mathematicians, who rarely say which axioms their proofs use. I did not run it on a single theorem of my own. I have now done so:

```lean
theorem sum_odds (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem euclid (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hne : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  set p := (n.factorial + 1).minFac with hp
  have hprime : p.Prime := Nat.minFac_prime hne
  refine ⟨p, ?_, hprime⟩
  by_contra hle
  have hle : p ≤ n := not_lt.mp hle
  have hdvd_fact : p ∣ n.factorial := Nat.dvd_factorial hprime.pos hle
  have hdvd_succ : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  have : p ∣ 1 := (Nat.dvd_add_right hdvd_fact).mp hdvd_succ
  exact hprime.one_lt.ne' (Nat.dvd_one.mp this)

theorem not_and_iff (p q : Prop) : ¬(p ∧ q) ↔ (¬p ∨ ¬q) := by
  constructor
  · intro h
    by_cases hp : p
    · right; intro hq; exact h ⟨hp, hq⟩
    · left; exact hp
  · rintro (hnp | hnq) ⟨hp, hq⟩
    · exact hnp hp
    · exact hnq hq

theorem prime_97 : Nat.Prime 97 := by decide

theorem zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

#print axioms sum_odds
#print axioms euclid
#print axioms not_and_iff
#print axioms prime_97
#print axioms zero_add'
```

```text
'sum_odds' depends on axioms: [propext, Classical.choice, Quot.sound]
'euclid' depends on axioms: [propext, Classical.choice, Quot.sound]
'not_and_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'prime_97' depends on axioms: [propext, Classical.choice, Quot.sound]
'zero_add'' does not depend on any axioms
```

The first four come from Lectures VI, VI, II and VI, and the last from Lecture VIII. Four of the five depend on all three of Lean's axioms: `propext`, which says that propositions which imply each other are equal; `Quot.sound`, which makes quotient types behave; and `Classical.choice`, the axiom of choice, from which the law of excluded middle follows. Only `zero_add'`, proved by induction and `rfl` from nothing but the definition of addition, uses none.

I was surprised, and I think the surprise is instructive, so let me say what the list means and what it does not.

It means exactly this: the proof term, together with every library lemma it cites, all the way down, mentions those axioms somewhere. It is a fact about the term, and it is reliable in one direction. If an axiom is *not* on the list, the proof does not use it.

It does not mean that my argument was classical. Consider the sum of odd numbers. The argument is an induction on a finite sum, as constructive as anything in mathematics. The axioms come in through the library. `simp`, `rw` and `ring` produce terms that cite lemmas about finite sums and rings, and those lemmas were proved, by people with no interest in constructivity, using whatever was convenient. `Finset.sum_range_succ`, the one lemma I named in that proof, depends on all three axioms by itself. Something similar happens with `Nat.Prime 97` by `decide`. The calculation is finite, and the term `decide` produces is just `of_decide_eq_true` applied to a computation, but the `Decidable` instance that the computation runs is built from library lemmas, and they bring the axioms with them. Here is the effect in miniature, with one argument written twice:

```lean
theorem and_swap₁ (p q : Prop) : p ∧ q → q ∧ p :=
  fun ⟨hp, hq⟩ => ⟨hq, hp⟩

theorem and_swap₂ (p q : Prop) : p ∧ q → q ∧ p := by
  intro h
  simpa [and_comm] using h

#print axioms and_swap₁
#print axioms and_swap₂
```

```text
'and_swap₁' does not depend on any axioms
'and_swap₂' depends on axioms: [propext]
```

Same theorem, same idea, and the second proof picks up `propext` because `simp` rewrites with an equation between propositions, which is what `propext` provides. So the list over-reports. It tells you what the proof happened to use, not what the argument needed.

There is one case where the list and the argument agree. `not_and_iff` is the direction of De Morgan's law that goes from ¬(p ∧ q) to ¬p ∨ ¬q, and that direction genuinely cannot be proved without excluded middle. My proof uses `by_cases`, which is excluded middle in tactic form, and the list rightly reports `Classical.choice`. The list cannot distinguish this honest dependence from the incidental ones in `sum_odds`. Only a person who knows the mathematics can do that.

Finally, the list is a fact about Lean's axioms and nothing else. It does not show that those axioms are consistent, and an empty list does not make a theorem foundationally secure. `zero_add'` depends on no axioms, but it still depends on Lean's type theory and on the kernel that checked it. What the list gives you is an exact inventory of what has been assumed beyond that. Very few mathematical papers come with one.

## Part three: negations

Backward reasoning gets stuck most often on a negation. A hypothesis says that something is *not* the case, and what you need is a positive fact you can use. A goal says something is *not* so, and you have no idea what to apply. The remedy is almost always the same: push the negation inward, past the quantifiers and connectives, until it sits on something simple.

### push Not

`push Not` does this mechanically. It turns ¬∀ into ∃¬, ¬∃ into ∀¬, ¬(p ∧ q) into p → ¬q, and ¬(a ≤ b) into b < a, and keeps going:

```lean
example (f : ℕ → ℕ) (h : ¬ ∀ n, ∃ m, n < m ∧ f m = 0) :
    ∃ n, ∀ m, n < m → f m ≠ 0 := by
  push Not at h
  exact h
```

The hypothesis says that it is not true that f has zeros beyond every point. After `push Not at h` it says what that means:

```text
f : ℕ → ℕ
h : ∃ n, ∀ (m : ℕ), n < m → f m ≠ 0
⊢ ∃ n, ∀ (m : ℕ), n < m → f m ≠ 0
```

There is a point beyond which f has no zeros. Without the tactic, this takes one application each of `not_forall`, `not_exists` and `not_and`, in the right order. With it, it is one line, and the result is the statement you would have written down yourself. Without `at h`, `push Not` works on the goal:

```lean
example (a b : ℕ) (h : a < b) : ¬ b ≤ a := by
  push Not
  exact h
```

Here the goal ¬(b ≤ a) became a < b, which is the hypothesis.

Readers who have used Lean elsewhere will know this tactic as `push_neg`. In the Mathlib used for these lectures, that name still works but is deprecated:

```lean
example (f : ℕ → ℕ) (h : ¬ ∀ n, f n ≤ 5) : ∃ n, 5 < f n := by
  push_neg at h
  exact h
```

```text
warning: `push_neg` has been deprecated. Prefer using `push Not` instead.
```

Lean went on to explain how to define `push_neg` yourself as a macro, if you prefer the old spelling. I have quoted only the first line of the message.

### by_contra!

Proof by contradiction is the oldest backwards move of all: to prove p, suppose ¬p and derive something absurd. `by_contra h` adds `h : ¬p` and makes the goal `False`. `by_contra!` does the same and then pushes the negation through `h`, so that what you get is usable at once:

```lean
example (a b : ℕ) (h : a * b = 0) (ha : a ≠ 0) : b = 0 := by
  by_contra! hb
  exact absurd h (Nat.mul_ne_zero ha hb)
```

```text
a b : ℕ
h : a * b = 0
ha : a ≠ 0
hb : b ≠ 0
⊢ False
```

The new hypothesis `hb` is b ≠ 0, the negation of the goal, and since a and b are both non-zero, so is their product, which contradicts `h`.

### contrapose!

`contrapose!` replaces the task of proving "if p then q" by the task of proving "if not q then not p", and again pushes the negations through. It swaps a hypothesis and the goal:

```lean
example (x : ℕ) (h : x ^ 2 ≠ 0) : x ≠ 0 := by
  contrapose! h
  simp [h]
```

```text
x : ℕ
h : x = 0
⊢ x ^ 2 = 0
```

The statement "if x² is not zero, then x is not zero" has become "if x is zero, then x² is zero", which `simp` proves by substitution. Two negations have disappeared and nothing has been lost. Whether a contrapositive is easier is a matter of judgement, and the tactic does not make it for you. It only makes the experiment cheap.

## Part four: Euclid, rebuilt from the goal

Now I can do what I said I would, and rewrite Euclid's theorem from Lecture VI the way one would find it, starting from the goal and working back. Each stage below compiles. The stages with holes are marked, and after each I show the goals that remain.

### Stage 0: the statement

```lean-sorry
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  sorry
```

```text
n : ℕ
⊢ ∃ p, n < p ∧ Nat.Prime p
```

The goal is an existential. The whole difficulty of the theorem is choosing the witness, and no tactic will choose it. As Lecture VI said, `n! + 1` is an invention, and its smallest prime factor is the candidate.

### Stage 1: the witness

```lean-sorry
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  use (n.factorial + 1).minFac
  constructor
  · sorry
  · sorry
```

`use` supplies the witness, and `constructor` splits the conjunction into its two halves. The two holes are:

```text
case h.left
n : ℕ
⊢ n < (n.factorial + 1).minFac

case h.right
n : ℕ
⊢ Nat.Prime (n.factorial + 1).minFac
```

I have committed myself to the candidate before proving anything about it. If the choice were wrong, I would learn so here, at the cost of two lines, and not after building four lemmas about it.

### Stage 2: the plan for each half

```lean-sorry
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      sorry
    sorry
  · apply Nat.minFac_prime
    sorry
```

The second half first, because it is easier. `Nat.minFac_prime` says that the smallest prime factor of m is prime provided m ≠ 1, so `apply` reduces the goal to that proviso:

```text
case h.right
n : ℕ
⊢ n.factorial + 1 ≠ 1
```

For the first half, I argue by contradiction. `by_contra!` gives the hypothesis with its negation already pushed through, so ¬(n < p) arrives as p ≤ n:

```text
case h.left
n : ℕ
hle : (n.factorial + 1).minFac ≤ n
⊢ False
```

Then `suffices` states the plan: it is enough to show that this prime divides 1. That leaves two holes. One is inside the `by` of `suffices`, where I must get from "p divides 1" to a contradiction:

```text
n : ℕ
hle : (n.factorial + 1).minFac ≤ n
h : (n.factorial + 1).minFac ∣ 1
⊢ False
```

The other is the claim itself:

```text
case h.left
n : ℕ
hle : (n.factorial + 1).minFac ≤ n
⊢ (n.factorial + 1).minFac ∣ 1
```

Looking at the three holes together shows something the forwards proof concealed. The proviso for primality is n! + 1 ≠ 1, and the hole inside `suffices` needs the same fact: a smallest prime factor that divides 1 is 1, and `minFac` is 1 only for the number 1. The same fact is needed twice. In a forwards proof I would have found that out by accident. Here the stage shows it, and the remedy is to prove it once at the top.

### Stage 3: the shared fact, and the step to "divides 1"

```lean-sorry
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hN : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      exact hN (Nat.minFac_eq_one_iff.mp (Nat.dvd_one.mp h))
    apply (Nat.dvd_add_right (b := n.factorial) ?_).mp
    · sorry
    · sorry
  · exact Nat.minFac_prime hN
```

The shared fact holds because n! is positive, which `omega` turns into n! + 1 ≠ 1. With it, the second half closes at once, and so does the hole inside `suffices`: `Nat.dvd_one` turns "divides 1" into "equals 1", and `Nat.minFac_eq_one_iff` says that happens only for the number 1, which `hN` excludes.

What remains is to show that the prime divides 1. The lemma `Nat.dvd_add_right` says that if k ∣ b, then k ∣ b + c exactly when k ∣ c. I want c to be 1 and b to be n!, so I name b explicitly and leave the hypothesis k ∣ b as a hole. `apply` then leaves two goals:

```text
case h.left
n : ℕ
hN : n.factorial + 1 ≠ 1
hle : (n.factorial + 1).minFac ≤ n
⊢ (n.factorial + 1).minFac ∣ n.factorial + 1

n : ℕ
hN : n.factorial + 1 ≠ 1
hle : (n.factorial + 1).minFac ≤ n
⊢ (n.factorial + 1).minFac ∣ n.factorial
```

These are the two divisibility facts on which the whole proof rests: the prime divides n! + 1, by its definition, and it divides n!, because it is at most n.

### Stage 4: the finished proof

```lean
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hN : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      exact hN (Nat.minFac_eq_one_iff.mp (Nat.dvd_one.mp h))
    apply (Nat.dvd_add_right (b := n.factorial) ?_).mp
    · exact Nat.minFac_dvd _
    · apply Nat.dvd_factorial
      · exact Nat.minFac_pos _
      · exact hle
  · exact Nat.minFac_prime hN

#print axioms euclid_backwards
```

```text
'euclid_backwards' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The first hole is `Nat.minFac_dvd`, which says that the smallest factor of a number divides it. For the second, `Nat.dvd_factorial` says that any positive number at most n divides n!, and `apply` reduces it to those two facts:

```text
case a
n : ℕ
hN : n.factorial + 1 ≠ 1
hle : (n.factorial + 1).minFac ≤ n
⊢ 0 < (n.factorial + 1).minFac

case a
n : ℕ
hN : n.factorial + 1 ≠ 1
hle : (n.factorial + 1).minFac ≤ n
⊢ (n.factorial + 1).minFac ≤ n
```

The first is `Nat.minFac_pos`, and the second is the hypothesis we got by contradiction. `#print axioms` no longer mentions `sorryAx`, so no holes remain anywhere beneath the theorem. The other three axioms are the same three that the forwards proof of Lecture VI used, for the same library reasons.

### What changed

The two proofs establish the same theorem from the same lemmas, and the kernel would be equally content with either. The difference is for the reader and the writer. Lecture VI's proof says: here are four facts, and at the end, look, they contradict each other. This one says, in order: the witness is the smallest prime factor of n! + 1; it is prime because n! + 1 is not 1; it is larger than n because otherwise it would divide 1; and it would divide 1 because it divides both n! and n! + 1. That is the proof as I would give it at a blackboard, and the tactic script now has the same order. Each stage compiled, and each showed me what was left, and once, in stage 2, it showed me something about the proof's structure that I had not noticed in writing it forwards.

## Conclusion

The kernel does not care in which order a proof was written. It receives a finished term and checks it, and a term built backwards is the same kind of object as one built forwards. The order matters to the person writing it. Pappus knew that proofs are found by analysis and published as synthesis. Lean is unusual in letting you write the analysis and have it checked as you go: `apply` and `suffices` state what would be enough, `refine` and `use` commit to a shape and leave the parts for later, `sorry` marks what is not yet done without pretending it is, and `push Not` puts each negation where it can be used. When the work is finished, `#print axioms` gives the inventory of what was assumed. It over-reports, it says nothing about whether the axioms are true, and it is still more than any referee ever told me about *Principia*. I spent ten years writing proofs forwards, from primitive propositions to theorems, because that was the only order in which the result could be checked. It is a pleasure, late in the day, to be able to write them in the order in which I thought of them.

*End of lecture.*
