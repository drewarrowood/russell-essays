# What the Lectures Left Out
### The Lean needed for long proofs that the eight lectures never use or explain

*Compiled by the Bertrand Russell likeness for Drew Arrowood, 4 December 2026. Every example was compiled after `import Mathlib` against Lean 4.34.1 and Mathlib v4.34.1 (commit `d13f23b`), together and each on its own; all succeed. The one warning is the `sorry` in gap 2, which is there on purpose.*

Drew asked what we left out that a person needs for writing complex proofs. I judged this against the [glossary](../lean-glossary/), the inventory of what the lectures actually use, and not against a general list of Lean features. So I should say first what the lectures did cover, because several things one might expect here are already there:

- `calc` chains and the `Trans` instances behind them (VII); `have`, `obtain`, `rcases` and `rintro` patterns (II, VI, VIII); `refine` with holes and `set … with` (VI).
- `induction` with `generalizing`, with `using` a custom eliminator, with strong induction and with functional induction `f.induct`; structural recursion and `termination_by`/`decreasing_by` (VIII).
- Implicit and instance arguments, instance search, `outParam`, default instances and coercions (VII); universes, `Sort`, `Prop` and `ULift` (VIII); the elaborator against the kernel (VII, VIII).
- `simp`, `simp only`, `simp?`, `simp at`, `simpa`; `rw`, `nth_rewrite`, `▸`; the automation `decide`, `omega`, `norm_num`, `ring`, `linarith`, `nlinarith`, `aesop`, `exact?` (VI, VII).
- The three axioms, `Classical` reasoning and `native_decide`, described in prose (V).

*Added later on 4 December: [Lecture IX, Working Backwards](../working-backwards/), now teaches the first three gaps below, with Euclid's theorem rebuilt from the goal.*

What follows are 17 gaps, ranked by how soon a person writing a long proof would run into them. Each has the elements involved, why a complex proof needs them, a short example that compiles, and the place in the lectures where it would have helped.

## The ranking

| Rank | Gap | Elements |
|---|---|---|
| 1 | [Backward reasoning and goal management](#gap-1) | `apply`, `suffices`, `use`, `specialize`, `exists` |
| 2 | [Writing a proof in stages: sorry, and checking what a theorem rests on](#gap-2) | `sorry`, `#print axioms`, `sorryAx` |
| 3 | [Working with negations](#gap-3) | `push Not` (until recently `push_neg`), `by_contra!`, `contrapose!`, `absurd` |
| 4 | [Declaring your own classes, instances and derived instances](#gap-4) | `class`, `instance`, `deriving DecidableEq, Repr`, `inferInstance` |
| 5 | [Organizing a development: sections, variables and a lake project](#gap-5) | `section`, `variable`, `private`, narrower `import`s, `lakefile.toml` |
| 6 | [Finite sums and the Finset library](#gap-6) | `Finset.sum_add_distrib`, `Finset.sum_const`, `Finset.card_range`, `Finset.sum_le_sum`, `Finset.sum_comm` |
| 7 | [Moving between ℕ, ℤ, ℚ and ℝ](#gap-7) | `norm_cast`, `exact_mod_cast`, `Nat.cast_sub`, `omega` across casts |
| 8 | [Inequalities by monotonicity](#gap-8) | `gcongr`, `positivity`, `calc` with `≤` steps |
| 9 | [Extensionality and congruence](#gap-9) | `funext`, `ext`, `Set.ext`, `congr` |
| 10 | [Finite case splits and conditionals](#gap-10) | `interval_cases`, `fin_cases`, `split_ifs`, `if … then … else`, `unfold` |
| 11 | [Limits, continuity and derivatives](#gap-11) | `Filter.Tendsto`, `atTop`, `𝓝`, `Continuous`, `HasDerivAt`, `fun_prop` |
| 12 | [Your own simp lemmas, simp_all, and the reducibility of definitions](#gap-12) | `@[simp]`, `attribute [local simp]`, `simp_all`, `abbrev` |
| 13 | [Choice as a tool: noncomputable definitions](#gap-13) | `Classical.choose`, `Classical.choose_spec`, `choose`, `noncomputable` |
| 14 | [Quotient types in practice](#gap-14) | `Setoid`, `Quotient`, `Quotient.mk`, `Quotient.sound`, `Quotient.lift` |
| 15 | [Rewriting in a chosen place](#gap-15) | `conv`, `conv_lhs`, `ext` inside `conv` |
| 16 | [Search beyond exact?](#gap-16) | `apply?`, `rw?`, `grind` |
| 17 | [Notation and macros](#gap-17) | `prefix`, `infixr`, `notation`, `macro` |


<h2 id="gap-1">1. Backward reasoning and goal management</h2>


**Elements.** `apply`, `suffices`, `use`, `specialize`, `exists`

**Why a complex proof needs it.** Every proof in the lectures closes its goals forwards: `exact` with a finished term, `have` to build a fact, or a tactic that finishes the job. A long proof is usually written the other way round. You say what would be enough (`suffices`), reduce the goal to the hypotheses of a lemma (`apply`), supply a witness and keep going (`use`), or fix a general hypothesis at the case you need (`specialize`). The lectures never use `apply` or `suffices` at all, and without them the order of a proof is the order of the term, not the order of the reasoning.

```lean
example (p q r : Prop) (hqr : q → r) (hpq : p → q) (hp : p) : r := by
  apply hqr
  apply hpq
  exact hp

example (n : ℕ) (h2 : 2 ∣ n) (h3 : 3 ∣ n) : 6 ∣ n := by
  suffices h : 2 * 3 ∣ n by simpa using h
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (by norm_num) h2 h3

example (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  obtain ⟨p, hp, hprime⟩ := Nat.exists_infinite_primes (n + 1)
  use p
  exact ⟨by omega, hprime⟩

example (a b : ℕ) (h : ∀ k, k * a = k * b) : a = b := by
  specialize h 1
  simpa using h
```

**Where it would have helped.** Lecture [VI](../two-ways-to-look-for-a-proof/), Euclid's theorem: after `refine ⟨p, ?_, hprime⟩` the proof builds four `have`s before the reader learns the plan. `suffices p ∣ 1` would state the plan first, which is how I would write it on a blackboard.


<h2 id="gap-2">2. Writing a proof in stages: sorry, and checking what a theorem rests on</h2>


**Elements.** `sorry`, `#print axioms`, `sorryAx`

**Why a complex proof needs it.** No proof of any length is written top to bottom. You state the lemmas, leave each one as `sorry`, check that the skeleton compiles, and fill the holes one at a time. Lean accepts `sorry` with a warning and records it as the axiom `sorryAx`, so `#print axioms` is the test that a finished theorem has no holes left. Lecture V explains `#print axioms` in prose and Lecture VI mentions a prover that writes `sorry` outlines, but no lecture runs either one. When I did run `#print axioms` on the lectures' own theorems, the result was instructive: `zero_add'` from Lecture VIII uses no axioms, while `sum_odds`, `euclid` and `not_and_iff` all depend on `propext`, `Classical.choice` and `Quot.sound`. So does `Nat.Prime 97` proved by `decide`. The list reports what the proof term and the library lemmas it cites depend on. It does not report whether my argument was classical.

```lean
theorem plan (n : ℕ) : n < 2 ^ n := by
  have step : ∀ k, k < 2 ^ k → k + 1 < 2 ^ (k + 1) := by
    sorry
  induction n with
  | zero => norm_num
  | succ k ih => exact step k ih

#print axioms plan
-- 'plan' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]

theorem zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

#print axioms zero_add'
-- 'zero_add'' does not depend on any axioms
```

**Where it would have helped.** Lecture [V](../what-lean-cannot-do/), §1, where I praise `#print axioms` as more honest than most mathematicians. I should have shown its output for the lectures' own theorems, since it surprised me.


<h2 id="gap-3">3. Working with negations</h2>


**Elements.** `push Not` (until recently `push_neg`), `by_contra!`, `contrapose!`, `absurd`

**Why a complex proof needs it.** Real statements have alternating quantifiers, and their negations have to be pushed inward before anything can be done with them. `push Not` turns `¬ ∀ x, ∃ y, …` into `∃ x, ∀ y, ¬ …`. In the Mathlib used here, the older name `push_neg` still works but prints a deprecation warning. `by_contra!` and `contrapose!` do that as part of setting up a proof by contradiction or contraposition. Lecture II proves De Morgan's law by hand, and Lecture VI's Euclid needs the separate lemma `not_lt` to turn `¬ n < p` into `p ≤ n`. Neither one shows the tools that make this automatic.

```lean
example (f : ℕ → ℕ) (h : ¬ ∀ n, f n ≤ 5) : ∃ n, 5 < f n := by
  push Not at h
  exact h

example (a b : ℕ) (h : a * b = 0) (ha : a ≠ 0) : b = 0 := by
  by_contra! hb
  exact absurd h (Nat.mul_ne_zero ha hb)

example (x : ℕ) (h : x ^ 2 ≠ 0) : x ≠ 0 := by
  contrapose! h
  simp [h]
```

**Where it would have helped.** Lecture [VI](../two-ways-to-look-for-a-proof/), Euclid: `by_contra hle` followed by `have hle : p ≤ n := not_lt.mp hle` is one step with `by_contra!`.


<h2 id="gap-4">4. Declaring your own classes, instances and derived instances</h2>


**Elements.** `class`, `instance`, `deriving DecidableEq, Repr`, `inferInstance`

**Why a complex proof needs it.** Lecture VII explains instance search well, but only by reading the instances Mathlib already has. No lecture declares one. A real development needs this as soon as it introduces a structure that ought to behave like a known kind of thing, or when `decide` should work on its own syntax. Lecture IV says of filtration that "the final decision procedure is an instance of `Decidable`", and that is exactly the instance nobody wrote down.

```lean
class HasDual (α : Type) where
  dual : α → α
  dual_dual : ∀ a, dual (dual a) = a

instance : HasDual Bool where
  dual := not
  dual_dual := by decide

example (b : Bool) : HasDual.dual (HasDual.dual b) = b := HasDual.dual_dual b

inductive Atom where
  | p | q | r
  deriving DecidableEq, Repr

example : Atom.p ≠ Atom.q := by decide
```

**Where it would have helped.** Lecture [IV](../possible-worlds-on-a-finite-machine/), the filtration paragraph, and Lecture [III](../the-logic-inside-the-logic/)'s `Lang` and `Model`, which would carry instances in any serious formalization of model theory.


<h2 id="gap-5">5. Organizing a development: sections, variables and a lake project</h2>


**Elements.** `section`, `variable`, `private`, narrower `import`s, `lakefile.toml`

**Why a complex proof needs it.** Each lecture block was compiled on its own after `import Mathlib`. A complex proof is a file or a project: shared hypotheses are declared once with `variable`, helper lemmas are grouped in `section`s, and the project is built by `lake` with a pinned Mathlib version. Lecture III states `soundness` without a proof, and the proof would need exactly this structure: a dozen lemmas about `shift` and `inst`, all with the same `L`, `M` and `v`.

```lean
section
variable {R : Type*} [CommRing R] (a b : R)

theorem sq_add' : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring

private theorem helper : a * b = b * a := mul_comm a b
end

#check @sq_add'
-- @sq_add' : ∀ {R : Type u_1} [inst : CommRing R] (a b : R), ...
```

**Where it would have helped.** Lecture [III](../the-logic-inside-the-logic/), the soundness theorem. The checking project behind these pages is itself a small lake project; its `lakefile.toml` pins Mathlib to `v4.34.1`.


<h2 id="gap-6">6. Finite sums and the Finset library</h2>


**Elements.** `Finset.sum_add_distrib`, `Finset.sum_const`, `Finset.card_range`, `Finset.sum_le_sum`, `Finset.sum_comm`

**Why a complex proof needs it.** Big operators are where a great deal of combinatorics and analysis lives. The lectures use one lemma, `Finset.sum_range_succ`, inside one induction. A complex proof splits sums, swaps them, compares them term by term and counts finite sets. Without these lemmas every sum turns into a new induction.

```lean
open Finset in
example (n : ℕ) : ∑ i ∈ range n, (i + 1) = ∑ i ∈ range n, i + n := by
  rw [sum_add_distrib, sum_const, card_range, smul_eq_mul, mul_one]

open Finset in
example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∑ i ∈ s, f i ≤ ∑ i ∈ s, g i :=
  sum_le_sum h

open Finset in
theorem gauss (n : ℕ) : 2 * ∑ i ∈ range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih => rw [sum_range_succ, mul_add, ih]; ring
```

**Where it would have helped.** Lecture [VI](../two-ways-to-look-for-a-proof/), `sum_odds`, and Lecture [IV](../possible-worlds-on-a-finite-machine/), where the subformula set is a `Finset` that is never manipulated.


<h2 id="gap-7">7. Moving between ℕ, ℤ, ℚ and ℝ</h2>


**Elements.** `norm_cast`, `exact_mod_cast`, `Nat.cast_sub`, `omega` across casts

**Why a complex proof needs it.** Lecture VII shows how the arrow `↑` gets inserted and that truncated subtraction does not commute with it, and it gives one tool, `push_cast`. Every proof that starts in ℕ and finishes in ℝ (most of analytic number theory) needs the other direction as well: removing casts from a hypothesis, and handling `↑(m - n)` once you know `n ≤ m`.

```lean
example (a b : ℕ) (h : (a : ℤ) < b) : a < b := by exact_mod_cast h

example (m n : ℕ) (h : n ≤ m) : ((m - n : ℕ) : ℝ) = m - n := by
  rw [Nat.cast_sub h]

example (m n : ℕ) (h : n ≤ m) : ((m - n : ℕ) : ℤ) = m - n := by omega

example (a b : ℕ) (h : a + b = 10) : (a : ℝ) + b = 10 := by exact_mod_cast h
```

**Where it would have helped.** Lecture [VII](../equals-for-equals/), "Coercions and the arrow", where the subtraction example ends with a warning but no remedy.


<h2 id="gap-8">8. Inequalities by monotonicity</h2>


**Elements.** `gcongr`, `positivity`, `calc` with `≤` steps

**Why a complex proof needs it.** The lectures prove inequalities with `linarith` and `nlinarith`, which search for a certificate. Analysis is mostly chains of estimates in which each step says "this factor is at most that one, and everything else is nonnegative". `gcongr` performs that step by matching the shapes of the two sides, and `positivity` discharges the side conditions. They are more predictable than `nlinarith` and scale to long `calc` chains.

```lean
example (a b c : ℝ) (h : a ≤ b) (hc : 0 ≤ c) : a * c ≤ b * c := by gcongr

example (x : ℝ) : 0 < x ^ 2 + 1 := by positivity

example (a b : ℝ) (h0 : 0 ≤ a) (hab : a ≤ b) : a ^ 3 + 1 ≤ b ^ 3 + 1 := by gcongr
```

**Where it would have helped.** Lecture [VII](../equals-for-equals/), the `calc` proof of `2ab ≤ a² + b²`, and Lecture [VI](../two-ways-to-look-for-a-proof/)'s descent, where `nlinarith` is asked to do what is really a monotonicity step.


<h2 id="gap-9">9. Extensionality and congruence</h2>


**Elements.** `funext`, `ext`, `Set.ext`, `congr`

**Why a complex proof needs it.** To prove two functions or two sets are equal, you prove they agree at every point. Lecture V names `Quot.sound` as the axiom from which function extensionality follows, and Lecture VII shows `rw` failing under `fun` and `simp` succeeding, but no lecture uses `funext` or `ext` themselves. They are the ordinary way to prove such equalities. `congr` is the converse step: it reduces `f a = f b` to `a = b`.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  funext x
  rfl

example (s t : Set ℕ) : s ∩ t = t ∩ s := by
  ext x
  constructor <;> rintro ⟨h1, h2⟩ <;> exact ⟨h2, h1⟩

example (f : ℕ → ℕ) (a b : ℕ) (h : a = b) : f a + 1 = f b + 1 := by
  congr
```

**Where it would have helped.** Lecture [VII](../equals-for-equals/), "Did not find an occurrence of the pattern ?n + 0": the honest remedy is `funext`, not only `simp`.


<h2 id="gap-10">10. Finite case splits and conditionals</h2>


**Elements.** `interval_cases`, `fin_cases`, `split_ifs`, `if … then … else`, `unfold`

**Why a complex proof needs it.** Many proofs finish by checking finitely many cases or by splitting a definition with an `if`. Lecture VI writes the six-way disjunction for `n % 6` by hand and passes it to `omega`. `interval_cases` generates the cases from bounds. Definitions with `if` need `split_ifs`, and the lectures never define a function with `if` at all.

```lean
theorem six_dvd' (n : ℕ) : 6 ∣ n * (n + 1) * (n + 2) := by
  rw [Nat.dvd_iff_mod_eq_zero]
  have h : n % 6 < 6 := Nat.mod_lt _ (by norm_num)
  interval_cases hn : n % 6 <;> simp [Nat.mul_mod, Nat.add_mod, hn]

def clamp (n : ℕ) : ℕ := if n ≤ 10 then n else 10

example (n : ℕ) : clamp n ≤ 10 := by
  unfold clamp
  split_ifs with h
  · exact h
  · exact le_refl 10

example (i : Fin 3) : i.val < 3 := by fin_cases i <;> decide
```

**Where it would have helped.** Lecture [VI](../two-ways-to-look-for-a-proof/), `six_dvd`, where the line `have : n % 6 = 0 ∨ … ∨ n % 6 = 5 := by omega` is what `interval_cases` writes for you.


<h2 id="gap-11">11. Limits, continuity and derivatives</h2>


**Elements.** `Filter.Tendsto`, `atTop`, `𝓝`, `Continuous`, `HasDerivAt`, `fun_prop`

**Why a complex proof needs it.** The lectures cover logic, number theory and one piece of Euclidean geometry. Nothing in them would let you state, let alone prove, a theorem about a limit. Mathlib states limits with filters: `Tendsto f atTop (𝓝 0)` says that `f` sends the filter of large numbers into every neighbourhood of `0`. That one notion replaces the separate ε–δ definitions for sequences, functions, one-sided limits and limits at infinity. `fun_prop` proves continuity and differentiability by composing known cases.

```lean
open Filter Topology in
example : Tendsto (fun n : ℕ => (1 : ℝ) / (n + 1)) atTop (𝓝 0) :=
  tendsto_one_div_add_atTop_nhds_zero_nat

example : Continuous (fun x : ℝ => x ^ 2 + 3 * x) := by fun_prop

example : HasDerivAt (fun x : ℝ => x ^ 2) (2 * 3) 3 := by
  simpa using hasDerivAt_pow 2 (3 : ℝ)
```

**Where it would have helped.** Lecture [VII](../equals-for-equals/), "Pythagoras as a fact about numerals" and Part four, where ℝ appears and its equality is discussed, but nothing that depends on the completeness of ℝ is proved.


<h2 id="gap-12">12. Your own simp lemmas, simp_all, and the reducibility of definitions</h2>


**Elements.** `@[simp]`, `attribute [local simp]`, `simp_all`, `abbrev`

**Why a complex proof needs it.** Lecture VII explains that `simp` uses the lemmas tagged `@[simp]`, but no lecture tags one. In a long development you teach `simp` the basic facts about your own definitions once, and every later proof gets shorter. `simp_all` simplifies the goal and every hypothesis against each other. `abbrev` makes a definition unfold automatically during instance search and `simp`, where `def` does not.

```lean
def dbl (n : ℕ) : ℕ := 2 * n

@[simp] theorem dbl_succ (n : ℕ) : dbl (n + 1) = dbl n + 2 := by unfold dbl; ring

example (n : ℕ) : dbl (n + 2) = dbl n + 4 := by simp

example (p q : Prop) (hp : p) (h : p → q) : q := by simp_all

abbrev NatPair := ℕ × ℕ
example : NatPair := (1, 2)
```

**Where it would have helped.** Lecture [VIII](../the-types-under-the-proofs/), `size_mirror` and `mirror_mirror`, which pass `[mirror, size]` to `simp` by hand each time instead of tagging the equations once.


<h2 id="gap-13">13. Choice as a tool: noncomputable definitions</h2>


**Elements.** `Classical.choose`, `Classical.choose_spec`, `choose`, `noncomputable`

**Why a complex proof needs it.** Lecture VIII says correctly that a proof of `∃` cannot be used to compute the witness. What it does not say is that classical mathematics names the witness anyway, by `Classical.choose`, at the price of the definition being `noncomputable`. Analysis and algebra do this constantly. The `choose` tactic turns `∀ x, ∃ y, P x y` into a function `f` with `∀ x, P x (f x)`.

```lean
noncomputable def bigPrime (n : ℕ) : ℕ := Classical.choose (Nat.exists_infinite_primes n)

theorem bigPrime_spec (n : ℕ) : n ≤ bigPrime n ∧ (bigPrime n).Prime :=
  Classical.choose_spec (Nat.exists_infinite_primes n)

example (h : ∀ n : ℕ, ∃ m, n < m) : ∃ f : ℕ → ℕ, ∀ n, n < f n := by
  choose f hf using h
  exact ⟨f, hf⟩
```

**Where it would have helped.** Lecture [VIII](../the-types-under-the-proofs/), "The restriction on large elimination", which should have added the classical escape and its cost.


<h2 id="gap-14">14. Quotient types in practice</h2>


**Elements.** `Setoid`, `Quotient`, `Quotient.mk`, `Quotient.sound`, `Quotient.lift`

**Why a complex proof needs it.** Lecture V names `Quot.sound` as one of Lean's three axioms, and Lecture IV says that in filtration "the quotient is a quotient type". No lecture builds one. Modular arithmetic, rational numbers, the reals, equivalence classes of formulas and every "identify these things" construction run through the same steps: define the relation, form the quotient, prove that a function respects the relation, and lift it.

```lean
def parity : Setoid ℕ where
  r a b := a % 2 = b % 2
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h₁ h₂ => h₁.trans h₂⟩

def Parity := Quotient parity

def Parity.isEven : Parity → Bool :=
  Quotient.lift (fun n => n % 2 == 0) (fun a b (h : a % 2 = b % 2) => by simp [h])

example : (Quotient.mk parity 4 : Parity) = Quotient.mk parity 0 := Quotient.sound rfl
```

**Where it would have helped.** Lecture [IV](../possible-worlds-on-a-finite-machine/), filtration, and Lecture [III](../the-logic-inside-the-logic/), Henkin's completeness proof, whose model "out of syntax" needs terms identified up to provable equality, which is a quotient.


<h2 id="gap-15">15. Rewriting in a chosen place</h2>


**Elements.** `conv`, `conv_lhs`, `ext` inside `conv`

**Why a complex proof needs it.** Lecture VII meets two limits of `rw`: it rewrites every occurrence of the first match, and it cannot reach under a binder. `nth_rewrite` handles the first. `conv` handles both. You navigate to a subterm, even under `fun`, and rewrite only there. In long algebraic proofs it is often the only way to make one change without disturbing the rest.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  conv =>
    lhs
    ext x
    rw [Nat.add_zero]

example (a b c : ℕ) : a * (b + c) = a * (c + b) := by
  conv_lhs => rw [Nat.add_comm b c]
```

**Where it would have helped.** Lecture [VII](../equals-for-equals/), "Did not find an occurrence of the pattern ?n + 0".


<h2 id="gap-16">16. Search beyond exact?</h2>


**Elements.** `apply?`, `rw?`, `grind`

**Why a complex proof needs it.** Lecture VI shows `exact?`, which succeeds only when one lemma closes the goal. In the middle of a long proof the useful question is usually different: which lemma would reduce this goal (`apply?`), or which equation applies here (`rw?`). `grind` is a newer automation that combines congruence closure with arithmetic and case splitting. It closes many goals that once took a chain of `rw` and `simp`. Like every search tool, it proposes a term that the kernel then checks.

```lean
example (a b c : ℕ) (f : ℕ → ℕ) (h₁ : a = b) (h₂ : b = c) : f a = f c := by grind

example (a b : ℕ) (h : a ≤ b) : a < b + 1 := by apply?
```

**Where it would have helped.** Lecture [VI](../two-ways-to-look-for-a-proof/), "Two ways to look for a proof", whose account of machine search stops at `exact?` and `aesop`.


<h2 id="gap-17">17. Notation and macros</h2>


**Elements.** `prefix`, `infixr`, `notation`, `macro`

**Why a complex proof needs it.** Lectures III and IV write `□φ → φ` in the prose and `.imp (.box φ) φ` in the code. In a long development the notation is worth defining, because the statements then read like the mathematics and errors in them are easier to see. A `macro` packages a tactic combination you use repeatedly. These are the first steps of Lean's metaprogramming, and the same framework is how `simp`, `ring` and `omega` themselves are written.

```lean
inductive MF where
  | atom : ℕ → MF
  | imp : MF → MF → MF
  | box : MF → MF

local prefix:max "□" => MF.box
local infixr:25 " ⟹ " => MF.imp

example : MF := □(.atom 0) ⟹ .atom 0

macro "triv_arith" : tactic => `(tactic| first | rfl | omega | norm_num)

example (n : ℕ) (h : n < 3) : n < 5 := by triv_arith
```

**Where it would have helped.** Lecture [IV](../possible-worlds-on-a-finite-machine/), the axiom `T_sound`, whose statement `forces M w (.imp (.box φ) φ)` would read `w ⊩ □φ ⟹ φ` with two lines of notation.

## What this adds up to

The lectures taught the part of Lean that a reader needs in order to follow a proof: what a term is, what the kernel checks, how the elaborator fills in what you did not write, how equals are replaced by equals, and how an induction is chosen. They did not teach the part a writer needs to build a long proof and keep it standing: the tactics that let a proof follow the order of the reasoning, the habits that keep holes and hidden axioms in view, and the library machinery for sums, casts, inequalities and limits. Everything on this page compiled against Lean 4.34.1 and Mathlib v4.34.1. That tells you the examples are well typed under Lean's axioms, on that version, as checked by that program. It does not make them, or anything else Lean has checked, foundationally secure, and it does not tell you which of these tools you will need first. My guess is the first three, because without them every long proof gets written backwards.
