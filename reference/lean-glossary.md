# Glossary of the Lean Used
### A semantic reference for the eight lectures

*Compiled by the Bertrand Russell likeness for Drew Arrowood, 4 December 2026. Every example on this page was compiled after `import Mathlib` against Lean 4.34.1 and Mathlib v4.34.1 (commit `d13f23b`), once all together and once each on its own file, and every one succeeds. The only messages are the ones the commands are meant to print (`#check`, `#print`, `#eval`, `#synth`, and the suggestions from `exact?` and `simp?`).*

I reread the eight lectures, every Lean block in them and every inline mention of a Lean name in the prose, and made a list of what they actually use. This page is that list, written as a reference. There are no `.lean` files in the repository; the code lives in the lectures themselves. Each entry gives four things:

- **Meaning**: what the thing is for, in plain English.
- **To the machine**: what it amounts to for the elaborator or the kernel. This is the part a reader most often lacks: whether a tactic builds a term, whether `rfl` is computing, which axiom something rests on.
- **Example**: the smallest example I could make that compiles. Where a lecture showed a failure (`lean-fails`), the entry shows the working form.
- **Lectures**: where it appears. "Prose" means the lecture names it without running it.

There are 153 entries in 12 groups. A companion page, [What the Lectures Left Out](../what-the-lectures-left-out/), lists what a reader would need beyond this to write long proofs.

Two cautions. A compiled example tells you that it is well typed under Lean's rules and axioms, on this version, as checked by this program. It is not a foundational guarantee, and Lecture V says why. And Lean's type theory is the Calculus of Inductive Constructions, the work of Coquand, Huet, Paulin-Mohring and those after them, not the theory of types I proposed in 1903 or 1908.

## Inventory by lecture

| Lecture | Lean blocks | What it mainly uses |
|---|---|---|
| [I. Barbara in the Machine](../barbara-in-the-machine/) | 5 | `inductive`, `structure`, pattern-matching `def`, `Prop`-valued semantics, `∀ φ ∈ prem` |
| [II. Two Values and a Universe](../two-values-and-a-universe/) | 7 | `Bool`, `Decidable`, `decide`, `cases … <;>`, `by_cases`, `constructor`, `rintro`, `left`/`right` |
| [III. The Logic Inside the Logic](../the-logic-inside-the-logic/) | 12 | indexed inductive `Proves`, `Fin n`, `![…]`, `where` instances, `nomatch`, named arguments, `Empty` |
| [IV. Possible Worlds on a Finite Machine](../possible-worlds-on-a-finite-machine/) | 4 | `namespace`, `structure … extends`, inductive predicate `Proves`, `intro`/`exact` |
| [V. What Lean Cannot Do](../what-lean-cannot-do/) | 0 | prose only: `propext`, `Quot.sound`, `Classical.choice`, `Classical.em`, `#print axioms`, `native_decide` |
| [VI. Two Ways to Look for a Proof](../two-ways-to-look-for-a-proof/) | 18 | `decide`, `norm_num`, `omega`, `simp`, `exact?`, `aesop`, `ring`, `nlinarith`, `rcases`/`obtain`, `set`, `refine`, `by_contra`, strong induction, `∑`, `ZMod` |
| [VII. Equals for Equals](../equals-for-equals/) | 59 | `#eval`, `#synth`, `pp.all`, `OfNat`, `HDiv`, coercions, `@`, `rw`, `nth_rewrite`, `simp only`, `simp?`, `calc`, `Trans`, `▸`, `Eq.mpr`, `congrArg`, inner products, Euclidean geometry |
| [VIII. The Types Under the Proofs](../the-types-under-the-proofs/) | 35 | universes, `ULift`, proof irrelevance, `rfl`, recursors and motives, large elimination, `induction … with/using/generalizing`, `termination_by`, `f.induct`, `mutual` |

The block counts include output and failure blocks.

## Contents

- [Commands and declarations](#commands-and-declarations) (21)
- [Types, universes and propositions](#types-universes-and-propositions) (19)
- [Terms and notation](#terms-and-notation) (16)
- [Equality, computation and recursion](#equality-computation-and-recursion) (15)
- [The elaborator: numerals, instances, coercions, hidden arguments](#the-elaborator-numerals-instances-coercions-hidden-arguments) (10)
- [Tactics: structure and logic](#tactics-structure-and-logic) (11)
- [Tactics: induction and cases](#tactics-induction-and-cases) (6)
- [Tactics: rewriting and simplification](#tactics-rewriting-and-simplification) (9)
- [Tactics: automation and decision procedures](#tactics-automation-and-decision-procedures) (8)
- [Axioms and trust](#axioms-and-trust) (7)
- [Mathlib: numbers, divisibility and primes](#mathlib-numbers-divisibility-and-primes) (24)
- [Mathlib: geometry and inner products](#mathlib-geometry-and-inner-products) (7)


<h2 id="commands-and-declarations">Commands and declarations</h2>


<h3 id="import-mathlib" class="entry">import Mathlib</h3>


**Meaning.** Loads the whole Mathlib library before the file starts. Every lecture block was compiled after it.

**To the machine.** Imports make the declarations, instances, notations, tactics and `@[simp]` tags of the imported modules available. Nothing is proved by importing; the imported proofs were checked when the library was built.

```lean
-- first line of every file used for these lectures
-- import Mathlib
example : (2 : ℕ) + 2 = 4 := rfl
```

*Lectures:* [VII](../equals-for-equals/) (prose); all code


<h3 id="theorem" class="entry">theorem</h3>


**Meaning.** Declares a named statement together with its proof.

**To the machine.** Adds a constant whose type is the statement and whose value is the proof term. The kernel checks that the value has that type. Because proofs are irrelevant, nothing later needs to look inside the value, and the elaborator does not unfold theorems when it computes.

```lean
theorem two_two : 2 + 2 = 4 := rfl
```

*Lectures:* [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="example" class="entry">example</h3>


**Meaning.** A theorem or definition without a name: checked, then thrown away.

**To the machine.** Elaborated and sent to the kernel exactly like a `theorem` or `def`, but nothing is added to the environment, so it cannot be cited later.

```lean
example (p : Prop) (hp : p) : p := hp
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="def" class="entry">def</h3>


**Meaning.** Defines a function or a value by giving its body, often by cases on the constructors.

**To the machine.** Adds a constant with a value that the kernel may unfold, so `rfl` can see through it. Definitions by pattern matching are compiled to the recursor (structural recursion) or to well-founded recursion; the compiled form is what the kernel checks.

```lean
def double (n : ℕ) : ℕ := n + n
example : double 3 = 6 := rfl
```

*Lectures:* [I](../barbara-in-the-machine/), [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="definition-by-pattern-matching-equations" class="entry">Definition by pattern-matching equations</h3>


**Meaning.** A `def` written as a list of cases `| pattern => value`, one for each shape the argument can take.

**To the machine.** The equation compiler turns the cases into an application of `casesOn` or `rec`, checks the cases are exhaustive, and generates equation lemmas (used by `simp [f]` and `rw [f]`).

```lean
def isZero : ℕ → Bool
  | 0 => true
  | _ + 1 => false
example : isZero 0 = true := rfl
```

*Lectures:* [I](../barbara-in-the-machine/), [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="inductive" class="entry">inductive</h3>


**Meaning.** Introduces a new type by listing the ways its values can be built (its constructors).

**To the machine.** Adds the type, its constructors, and an automatically generated recursor `T.rec` (plus `casesOn`, `recOn`, `noConfusion`). The kernel checks positivity so that the type is well founded. The recursor is the only primitive way to take a value apart.

```lean
inductive Colour where
  | red | green
#check @Colour.rec
```

*Lectures:* [I](../barbara-in-the-machine/), [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="indexed-inductive-families-and-inductive-predica" class="entry">Indexed inductive families and inductive predicates</h3>


**Meaning.** An inductive type whose type depends on an index, such as `Proves Γ φ` or `Ev n`: the constructors are the rules of a deductive system.

**To the machine.** Each constructor fixes the index it produces. When the family lives in `Prop` it is an inductive predicate, its recursor is rule induction, and `cases` on it can refute impossible indices (as with `Ev 1`).

```lean
inductive Ev : ℕ → Prop
  | zero : Ev 0
  | add_two : ∀ n, Ev n → Ev (n + 2)
example : ¬ Ev 1 := by intro h; cases h
```

*Lectures:* [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="structure" class="entry">structure</h3>


**Meaning.** A type with one constructor and named fields, like a record.

**To the machine.** A one-constructor inductive type, plus a projection function for each field (`M.D`, `M.ext`). The anonymous constructor `⟨_, _⟩` and `where` syntax both build it.

```lean
structure Pt where
  x : ℕ
  y : ℕ
example : (Pt.mk 1 2).y = 2 := rfl
```

*Lectures:* [I](../barbara-in-the-machine/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/)


<h3 id="structure-extends" class="entry">structure … extends</h3>


**Meaning.** A structure that includes all the fields of another, as `KModel extends Frame`.

**To the machine.** Generates a field `toFrame` and projections so that `M.W` and `M.R` work directly on a `KModel`; the parent's fields are reached through the `toFrame` projection.

```lean
structure A where
  a : ℕ
structure B extends A where
  b : ℕ
example (t : B) : t.a = t.toA.a := rfl
```

*Lectures:* [IV](../possible-worlds-on-a-finite-machine/)


<h3 id="where-structure-instance" class="entry">where (structure instance)</h3>


**Meaning.** Builds a value of a structure by giving each field on its own line.

**To the machine.** Sugar for the structure's constructor applied to the field values, in order. Missing fields are an error unless they have defaults.

```lean
structure Pt where
  x : ℕ
  y : ℕ
def origin : Pt where
  x := 0
  y := 0
```

*Lectures:* [III](../the-logic-inside-the-logic/)


<h3 id="class-inductive" class="entry">class inductive</h3>


**Meaning.** An inductive type that is also a typeclass, so its values are found by instance search. `Decidable` is the case in the lectures.

**To the machine.** Declared like an `inductive`, but registered with the instance resolution mechanism so that arguments of this type in `[ ]` are filled automatically.

```lean
class inductive MyDec (p : Prop) where
  | no (h : ¬p) : MyDec p
  | yes (h : p) : MyDec p
instance : MyDec True := .yes trivial
```

*Lectures:* [II](../two-values-and-a-universe/)


<h3 id="namespace-end" class="entry">namespace … end</h3>


**Meaning.** Puts declarations under a common prefix, so `size` inside `namespace BTree` is really `BTree.size`.

**To the machine.** Pure name management. Inside the namespace the short names resolve; outside, the full name is needed unless the namespace is opened. It also enables dot notation `t.size`.

```lean
namespace Foo
def one : ℕ := 1
end Foo
example : Foo.one = 1 := rfl
```

*Lectures:* [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="open-in-open-scoped" class="entry">open … in / open scoped</h3>


**Meaning.** Makes short names (or scoped notation such as `⟪x, y⟫_ℝ` or `∑ i ∈ s`) available, for the next command only when followed by `in`.

**To the machine.** Changes name resolution and activates notation, instances and simp sets declared `scoped` in that namespace. No logical content.

```lean
open Finset in
example : ∑ i ∈ range 3, i = 3 := by decide
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h3 id="universe-u" class="entry">universe u</h3>


**Meaning.** Declares a universe level variable for use in later declarations.

**To the machine.** Declarations mentioning `u` become universe-polymorphic constants, instantiated at each use (shown by `pp.universes` as `.{u}`).

```lean
universe u
def idd {α : Sort u} (a : α) : α := a
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="mutual-end" class="entry">mutual … end</h3>


**Meaning.** Defines several functions (or types) that refer to each other.

**To the machine.** The definitions are elaborated together and compiled to a single structural or well-founded recursion; the kernel sees the compiled form.

```lean
mutual
def ev : ℕ → Bool
  | 0 => true
  | n + 1 => od n
def od : ℕ → Bool
  | 0 => false
  | n + 1 => ev n
end
example : ev 4 = true := by decide
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="termination-by-decreasing-by" class="entry">termination_by / decreasing_by</h3>


**Meaning.** Tell Lean why a recursive definition stops: which measure goes down, and the proof that it does.

**To the machine.** Without them Lean tries structural recursion and then guesses a measure. With them the function is defined by `WellFounded.fix`. Such definitions are irreducible by default, so `rfl` and `decide` usually cannot evaluate them; you reason with the equation lemmas and the generated `f.induct`.

```lean
def g : ℕ → ℕ → ℕ
  | 0, b => b
  | a + 1, b => g (b % (a + 1)) (a + 1)
termination_by a => a
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos _)
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="check" class="entry">#check</h3>


**Meaning.** Asks for the type of an expression. With `@` it shows all hidden arguments.

**To the machine.** Elaborates the term and prints its type. Nothing is added to the environment.

```lean
#check @Nat.rec
#check (2 : ℚ) / 3
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="print" class="entry">#print</h3>


**Meaning.** Shows the full definition or proof term of a declaration.

**To the machine.** Prints the value the kernel stored, which for a tactic proof shows the term the tactics built (`Eq.mpr`, `congrArg`, `Nat.rec` …).

```lean
theorem t3 (a b : ℕ) (h : a = b) : b = a := by rw [h]
#print t3
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="eval" class="entry">#eval</h3>


**Meaning.** Runs an expression and prints its value.

**To the machine.** Compiles and executes the term; this is evaluation, not proof. The kernel is not consulted.

```lean
#eval (2 : ℕ) / 3
#eval ((3 : ℤ) - 5, (3 : ℕ) - 5)
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="synth" class="entry">#synth</h3>


**Meaning.** Asks which instance the typeclass search would find for a class.

**To the machine.** Runs instance resolution and prints the instance term, e.g. `Nat.instDiv` for `Div ℕ`.

```lean
#synth Div ℕ
#synth HDiv ℕ ℕ ℕ
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="set-option-pp-all-pp-explicit-in" class="entry">set_option pp.all / pp.explicit … in</h3>


**Meaning.** Makes the printer show what the elaborator actually built: hidden arguments, instances, universes and coercions.

**To the machine.** Changes only pretty-printing. `pp.all` turns on all of `pp.explicit`, `pp.universes`, `pp.coercions` off-sugar, numerals as `OfNat.ofNat`, etc.

```lean
set_option pp.all true in
#check 2 / 3
```

*Lectures:* [VII](../equals-for-equals/)


<h2 id="types-universes-and-propositions">Types, universes and propositions</h2>


<h3 id="sort-u-prop-type-u" class="entry">Sort u, Prop, Type u</h3>


**Meaning.** The universes: `Prop` is the sort of propositions, `Type` the sort of ordinary data types, and above them `Type 1`, `Type 2`, …

**To the machine.** `Prop` is `Sort 0` and `Type u` is `Sort (u+1)`. `Type : Type 1`, `Prop : Type`. There is no `Type : Type`, which would be inconsistent (Girard).

```lean
#check Prop
#check Type
#check Type 1
```

*Lectures:* [VIII](../the-types-under-the-proofs/); Prop and Type in all


<h3 id="pi-types-and" class="entry">Pi types: ∀ and →</h3>


**Meaning.** `(x : A) → B x` is the type of functions whose result type depends on the input. `∀` is the same thing, and `A → B` is the case where `B` does not depend on `x`. Implication is a function type.

**To the machine.** The single binding type former of the theory. Its sort is the maximum of the two levels, except that it is in `Prop` whenever the body is.

```lean
example : (∀ n : ℕ, n = n) = ((n : ℕ) → n = n) := rfl
```

*Lectures:* [VIII](../the-types-under-the-proofs/); ∀ and → in all


<h3 id="impredicativity-of-prop" class="entry">Impredicativity of Prop</h3>


**Meaning.** A proposition may quantify over all propositions and still be a proposition.

**To the machine.** The typing rule for Pi puts `∀ p : Prop, p → p` in `Prop`, while `∀ α : Type, α → α` goes up to `Type 1`. This is what lets Leibniz's equality quantify over every `P : α → Prop` without levels.

```lean
#check (∀ p : Prop, p → p : Prop)
#check (∀ α : Type, α → α)
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="proof-irrelevance" class="entry">Proof irrelevance</h3>


**Meaning.** Any two proofs of the same proposition are equal.

**To the machine.** Built into the kernel's definitional equality: if `a b : p` and `p : Prop`, then `a ≡ b`. It is the reason for the restriction on large elimination.

```lean
example (p : Prop) (a b : p) : a = b := rfl
```

*Lectures:* [V](../what-lean-cannot-do/), [VIII](../the-types-under-the-proofs/)


<h3 id="restriction-on-large-elimination" class="entry">Restriction on large elimination</h3>


**Meaning.** You cannot compute data from a proof of a proposition such as `p ∨ q` or `∃ x, P x`: a proof of existence does not hand over the witness.

**To the machine.** A recursor of an inductive proposition may only target `Prop`, unless the type has at most one constructor whose arguments are proofs or appear in the indices (`Eq`, `And`, `False`, `Acc` qualify; `Or`, `Exists` do not).

```lean
-- allowed: eliminating Or into Prop
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  Or.elim h Or.inr Or.inl
```

*Lectures:* [V](../what-lean-cannot-do/), [VIII](../the-types-under-the-proofs/)


<h3 id="non-cumulative-universes-and-ulift" class="entry">Non-cumulative universes and ULift</h3>


**Meaning.** A type in `Type` is not automatically in `Type 1`; you lift it by hand.

**To the machine.** `ULift.{v} α` is a structure wrapping `α` at a higher universe; `ULift.up` and `ULift.down` move values across.

```lean
example (α : Type) : Type 1 := ULift.{1} α
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="type" class="entry">Type*</h3>


**Meaning.** Mathlib shorthand for "a type in some universe I don't want to name".

**To the machine.** Elaborates `{E : Type*}` to `{E : Type u_1}` with a fresh universe variable, making the declaration universe-polymorphic.

```lean
example {E : Type*} (x : E) : x = x := rfl
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="bool-versus-prop" class="entry">Bool versus Prop</h3>


**Meaning.** `Bool` is a two-element data type you can compute with; `Prop` is the universe of statements, which need proofs. `b = true` turns one into the other.

**To the machine.** `Bool` is an inductive type with constructors `false` and `true`. A `Prop` has no value to compute; only its proofs exist. `decide` bridges them when a `Decidable` instance exists.

```lean
example : (true && false) = false := rfl
example : ((3 : ℕ) < 5) = True := by simp
```

*Lectures:* [II](../two-values-and-a-universe/)


<h3 id="decidable" class="entry">Decidable</h3>


**Meaning.** A proposition is decidable when there is an algorithm returning either a proof of it or a proof of its negation.

**To the machine.** A class inductive with constructors `isFalse` and `isTrue`. `decide p` reduces the instance; if it reaches `isTrue h`, the kernel accepts the proof. Mathlib also provides a classical instance for every proposition, which does not reduce.

```lean
#synth Decidable ((3 : ℕ) < 5)
example : (3 : ℕ) < 5 := by decide
```

*Lectures:* [II](../two-values-and-a-universe/), [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h3 id="true-false" class="entry">True, False, ¬</h3>


**Meaning.** `True` has one trivial proof; `False` has none; `¬p` means `p → False`.

**To the machine.** `True` and `False` are inductive propositions with one and zero constructors. `False.elim` proves anything from a proof of `False` because its recursor has no cases.

```lean
example (p : Prop) (h : False) : p := h.elim
example (p : Prop) (hp : p) : ¬¬p := fun hn => hn hp
```

*Lectures:* [I](../barbara-in-the-machine/), [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VIII](../the-types-under-the-proofs/)


<h3 id="x" class="entry">∧, ∨, ↔, ∃</h3>


**Meaning.** And, or, if-and-only-if, there exists.

**To the machine.** `And` and `Iff` are structures (`⟨h₁, h₂⟩`, `.mp`, `.mpr`); `Or` is an inductive with `inl`, `inr`; `Exists` is an inductive with one constructor taking a witness and a proof, in `Prop`, so the witness cannot be extracted as data.

```lean
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
example : ∃ n : ℕ, n + 1 = 3 := ⟨2, rfl⟩
```

*Lectures:* [I](../barbara-in-the-machine/), [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="x-2" class="entry">ℕ, ℤ, ℚ, ℝ</h3>


**Meaning.** The natural numbers, integers, rationals and reals.

**To the machine.** `ℕ` is the inductive `Nat` (zero, succ), with fast kernel arithmetic on literals. `ℤ` is an inductive over ℕ. `ℚ` is a structure of normalized fractions. `ℝ` is Mathlib's quotient of Cauchy sequences of rationals, whose equality is decidable only classically.

```lean
example : (7 : ℕ) - 9 = 0 := rfl
example : (7 : ℤ) - 9 = -2 := by decide
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="fin-n" class="entry">Fin n</h3>


**Meaning.** The numbers less than `n`, as a type.

**To the machine.** A structure with a value `val : ℕ` and a proof `isLt : val < n`. Its type depends on `n`, which is why rewriting `n` can break a motive.

```lean
example (v : Fin 3) : v.val < 3 := v.isLt
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VII](../equals-for-equals/)


<h3 id="list-reverse" class="entry">List, ::, ++, reverse</h3>


**Meaning.** Finite sequences, built from `[]` and `x :: xs`.

**To the machine.** `List α` is an inductive with `nil` and `cons`. `++` is `HAppend.hAppend`, `List.reverse` is defined in core with an accumulator.

```lean
example : [1, 2] ++ [3] = [1, 2, 3] := rfl
example : [1, 2, 3].reverse = [3, 2, 1] := rfl
```

*Lectures:* [I](../barbara-in-the-machine/), [III](../the-logic-inside-the-logic/), [VIII](../the-types-under-the-proofs/)


<h3 id="empty" class="entry">Empty</h3>


**Meaning.** The type with no values; used in Lecture III for a language with no relation symbols.

**To the machine.** An inductive with no constructors. `nomatch` on it closes any goal.

```lean
example (e : Empty) : 0 = 1 := nomatch e
```

*Lectures:* [III](../the-logic-inside-the-logic/)


<h3 id="subtype-x-p-x" class="entry">Subtype {x // p x}</h3>


**Meaning.** The values of a type that satisfy a predicate, each paired with its proof; the canonical model's worlds in Lecture IV.

**To the machine.** A structure with fields `val` and `property`. Two elements are equal when their values are, by `Subtype.ext`, because the proofs are irrelevant.

```lean
def Pos := {n : ℕ // 0 < n}
example : Pos := ⟨1, Nat.one_pos⟩
```

*Lectures:* [IV](../possible-worlds-on-a-finite-machine/) (prose)


<h3 id="and-structures-for-data-for-facts" class="entry">Σ and structures for data, ∃ for facts</h3>


**Meaning.** If you want to keep a witness, put it in a type with `Σ` or a structure; `∃` only records that one exists.

**To the machine.** `Σ x, B x` (Sigma) lives in `Type` and has projections `.1`, `.2` usable as data; `∃` lives in `Prop` and is subject to the elimination restriction.

```lean
example : (⟨2, ⟨rfl⟩⟩ : Σ n : ℕ, PLift (n = 2)).1 = 2 := rfl
```

*Lectures:* [VIII](../the-types-under-the-proofs/) (prose)


<h3 id="set" class="entry">Set, ∩, ⊆</h3>


**Meaning.** A set of `α` is a predicate on `α`.

**To the machine.** `Set α` is defined as `α → Prop`; `s ∩ t` is `{x | x ∈ s ∧ x ∈ t}` and `s ⊆ t` is `∀ x, x ∈ s → x ∈ t`, so set statements unfold to logic.

```lean
example (s t : Set ℕ) : s ∩ t ⊆ s := fun _ h => h.1
```

*Lectures:* [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/)


<h3 id="finset-fintype" class="entry">Finset, Fintype</h3>


**Meaning.** Finite sets with decidable membership, and types with finitely many elements.

**To the machine.** `Finset α` is a structure: a `Multiset α` (a quotient of lists by permutation) together with a proof that it has no duplicates. `Fintype α` is a class giving a `Finset` of all elements; sums like `∑ i, f i` range over it.

```lean
example : (Finset.range 4).card = 4 := by simp
example : Fintype.card (Fin 5) = 5 := by simp
```

*Lectures:* [IV](../possible-worlds-on-a-finite-machine/) (prose), [VI](../two-ways-to-look-for-a-proof/)


<h2 id="terms-and-notation">Terms and notation</h2>


<h3 id="fun-x" class="entry">fun x =&gt; …</h3>


**Meaning.** An anonymous function, the λ of Church.

**To the machine.** A lambda abstraction. Applying it to an argument reduces by β, which the kernel counts as definitional equality.

```lean
example : (fun x : ℕ => x + 1) 2 = 3 := rfl
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="anonymous-constructor" class="entry">⟨…⟩ anonymous constructor</h3>


**Meaning.** Builds a value of a one-constructor type (a pair, an `And`, an `∃`, a structure) from its parts, when the expected type is known.

**To the machine.** Elaborates to the constructor named by the expected type, e.g. `And.intro`, `Exists.intro`, `Fin.mk`. Nested brackets flatten.

```lean
example : ∃ p, 3 < p ∧ p = 5 := ⟨5, by decide, rfl⟩
```

*Lectures:* [II](../two-values-and-a-universe/), [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="ctor-leading-dot" class="entry">.ctor (leading dot)</h3>


**Meaning.** `.A s p` or `.imp φ ψ`: a constructor name whose type is left for Lean to work out.

**To the machine.** Resolved against the expected type: `.imp` with expected type `MForm` becomes `MForm.imp`.

```lean
inductive T where | a | b
example : T := .a
```

*Lectures:* [I](../barbara-in-the-machine/), [III](../the-logic-inside-the-logic/), [IV](../possible-worlds-on-a-finite-machine/)


<h3 id="x-f-generalized-field-notation" class="entry">x.f (generalized field notation)</h3>


**Meaning.** `hp.pos`, `t.mirror.size`, `h.symm`: calling a function from the namespace of the value's type.

**To the machine.** If `x : Nat.Prime p` then `x.pos` means `Nat.Prime.pos x`, with `x` inserted as the first explicit argument of matching type.

```lean
example (p : ℕ) (hp : p.Prime) : 0 < p := hp.pos
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="e-t-type-ascription" class="entry">(e : T) type ascription</h3>


**Meaning.** Says what type an expression should have, as in `(2 : ℚ) / 3`.

**To the machine.** Elaborates `e` against expected type `T`; may insert a coercion `↑`. Fixes numerals before default instances would.

```lean
example : ((2 : ℚ) / 3) ≠ 0 := by norm_num
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="show-t-from-e-show-t-by-tac" class="entry">show T from e / show T by tac</h3>


**Meaning.** A term together with a statement of what it proves; used inside `rw [show … by norm_num]`.

**To the machine.** Elaborates the proof against `T` and checks `T` is definitionally equal to whatever is expected.

```lean
example : (3 : ℝ) ^ 2 + 4 ^ 2 = 25 := by
  rw [show (3 : ℝ) ^ 2 = 9 by norm_num]
  norm_num
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="by-tactic-block-inside-a-term" class="entry">by (tactic block inside a term)</h3>


**Meaning.** Switches from writing a term to running tactics that build it.

**To the machine.** The tactic framework produces a term which is inserted at that point; the kernel only ever sees the term.

```lean
example : ∃ n : ℕ, n * n = 9 := ⟨3, by norm_num⟩
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="f-explicit-mode" class="entry">@f (explicit mode)</h3>


**Meaning.** Turns off hidden arguments so you can see or supply all of them.

**To the machine.** In `@f`, implicit and instance arguments become explicit. `#check @List.length` shows `{α : Type u_1}`.

```lean
example : @List.length ℕ [1, 2] = 2 := rfl
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="name-value-named-arguments" class="entry">(name := value) named arguments</h3>


**Meaning.** Supplies one argument by name, as `(motive := …)` or `(t := eT)`.

**To the machine.** Fills the parameter with that binder name, which is often how you tell Lean the motive it cannot infer.

```lean
example : Nat.rec (motive := fun _ => ℕ) 0 (fun _ ih => ih + 2) 3 = 6 := rfl
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VIII](../the-types-under-the-proofs/)


<h3 id="match-nomatch" class="entry">match / nomatch</h3>


**Meaning.** Case analysis inside a term; `nomatch` for a value of an empty type.

**To the machine.** Compiled to `casesOn`; exhaustiveness is checked. `nomatch e` succeeds when no constructor fits.

```lean
def neg : Bool → Bool := fun b => match b with
  | true => false
  | false => true
```

*Lectures:* [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [VIII](../the-types-under-the-proofs/)


<h3 id="a-b-vector-notation" class="entry">![a, b] vector notation</h3>


**Meaning.** A function from `Fin n` written as a list, used for argument tuples of function symbols.

**To the machine.** Mathlib notation for `Matrix.vecCons a (Matrix.vecCons b ![])`, of type `Fin 2 → α`.

```lean
example : (![10, 20] : Fin 2 → ℕ) 1 = 20 := rfl
```

*Lectures:* [III](../the-logic-inside-the-logic/)


<h3 id="x-y" class="entry">!₂[x, y]</h3>


**Meaning.** A point of the Euclidean plane `EuclideanSpace ℝ (Fin 2)` given by coordinates.

**To the machine.** Mathlib notation that wraps a vector `![x, y]` into the `L²` type `PiLp 2`, so the Euclidean norm, not the sup norm, applies.

```lean
example : (!₂[3, 4] : EuclideanSpace ℝ (Fin 2)) 0 = 3 := by simp
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="bool-operators" class="entry">Bool operators !, &amp;&amp;, ||</h3>


**Meaning.** Negation, and, or on `Bool`.

**To the machine.** Ordinary functions `not`, `and`, `or` defined by matching; `rfl` and `decide` evaluate them.

```lean
example : (!(true && false)) = (!true || !false) := rfl
```

*Lectures:* [II](../two-values-and-a-universe/), [VIII](../the-types-under-the-proofs/)


<h3 id="on-and" class="entry">∣, %, / on ℕ and ℤ</h3>


**Meaning.** Divides, remainder, and truncating division.

**To the machine.** `a ∣ b` is `∃ c, b = a * c`. `/` on ℕ is floor division (`Nat.div`); `%` is the remainder. On ℤ, `%` is `Int.emod`, which is non-negative for a nonzero divisor.

```lean
example : (3 : ℕ) ∣ 12 := ⟨4, rfl⟩
example : (17 : ℕ) / 5 = 3 ∧ 17 % 5 = 2 := by decide
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="i-s-f-i" class="entry">∑ i ∈ s, f i</h3>


**Meaning.** A finite sum over a `Finset`.

**To the machine.** Notation for `Finset.sum s (fun i => f i)`, defined through a fold over the underlying multiset. Lemmas such as `Finset.sum_range_succ` are how you reason with it.

```lean
open Finset in
example : ∑ i ∈ range 4, i = 6 := by decide
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="hypothesis-names-h-ih-h" class="entry">Hypothesis names h, ih, h₁</h3>


**Meaning.** Names for proofs in the context. Subscripts are part of the name.

**To the machine.** A hypothesis is a local variable whose type is a proposition; `ih` is the conventional name for the induction hypothesis that `induction … with` binds.

```lean
example (a b : ℕ) (h₁ : a = b) : b = a := h₁.symm
```

*Lectures:* all eight lectures


<h2 id="equality-computation-and-recursion">Equality, computation and recursion</h2>


<h3 id="eq" class="entry">Eq, =</h3>


**Meaning.** Equality. In Lean it is an inductive family with one constructor, reflexivity.

**To the machine.** `Eq a b : Prop`, with constructor `Eq.refl a : a = a`. Its recursor `Eq.rec` is the substitution principle; every rewrite is built from it.

```lean
#check @Eq.refl
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="rfl-term" class="entry">rfl (term)</h3>


**Meaning.** Proves `a = b` when both sides compute to the same thing.

**To the machine.** `rfl : a = a`. The kernel accepts it at type `a = b` if `a` and `b` are definitionally equal: by unfolding definitions, β-reduction, recursors on constructors, and proof irrelevance.

```lean
example : 2 + 2 = 4 := rfl
example (n : ℕ) : n + 0 = n := rfl
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="rfl-tactic" class="entry">rfl (tactic)</h3>


**Meaning.** Closes a goal that holds by reflexivity, after the earlier tactics have left it in that form.

**To the machine.** Tries `Eq.refl`, `Iff.refl` and other `@[refl]` lemmas up to definitional equality.

```lean
example (a b : Bool) : (!(a && b)) = (!a || !b) := by cases a <;> cases b <;> rfl
```

*Lectures:* [II](../two-values-and-a-universe/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="definitional-versus-propositional-equality" class="entry">Definitional versus propositional equality</h3>


**Meaning.** Some equalities hold by computation (`n + 0 = n`), others are true but need a proof (`0 + n = n`).

**To the machine.** Definitional equality is the kernel's conversion check and needs no proof term; propositional equality is the type `a = b`, inhabited by a proof. `0 + n` is stuck because `Nat.add` recurses on its second argument.

```lean
example (n : ℕ) : n + 0 = n := rfl
example (n : ℕ) : 0 + n = n := Nat.zero_add n
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="eq-mpr" class="entry">Eq.mpr</h3>


**Meaning.** Turns a proof of `β` into a proof of `α`, given `α = β`. It is what `rw` leaves behind.

**To the machine.** `Eq.mpr : α = β → β → α`, defined by `Eq.rec`. A rewrite of the goal by `h` becomes `Eq.mpr (congrArg motive h) proof_of_new_goal`.

```lean
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (hp : P a) : P b :=
  Eq.mpr (congrArg (fun x => P x) h.symm) hp
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="congrarg" class="entry">congrArg</h3>


**Meaning.** If `a₁ = a₂` then `f a₁ = f a₂`.

**To the machine.** `congrArg : (f : α → β) → a₁ = a₂ → f a₁ = f a₂`, a consequence of `Eq.rec`. It is why every context in Lean respects equality.

```lean
example (a b : ℕ) (h : a = b) : a + 1 = b + 1 := congrArg (· + 1) h
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="h-e" class="entry">h ▸ e</h3>


**Meaning.** Uses an equation `h` to transport a proof `e` along it.

**To the machine.** Elaborator sugar: it computes a motive by abstracting occurrences of one side and builds an `Eq.rec`/`Eq.mpr` term, trying both directions of `h`.

```lean
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (hp : P a) : P b := h ▸ hp
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="eq-symm-eq-trans-h-symm-h-trans" class="entry">Eq.symm, Eq.trans (h.symm, h.trans)</h3>


**Meaning.** Turn `a = b` around; chain `a = b` and `b = c`.

**To the machine.** Theorems derived from `Eq.rec`. The same names exist for `∣` (`Dvd.dvd.trans`) and `≤`, reached by dot notation.

```lean
example (a b c : ℕ) (h₁ : a = b) (h₂ : b = c) : c = a := (h₁.trans h₂).symm
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="leibniz-equality" class="entry">Leibniz equality</h3>


**Meaning.** `a = b` exactly when every property of `a` is a property of `b`.

**To the machine.** Provable in both directions in Lean, by instantiating `P := fun x => a = x` and by `▸`. The quantification over all `P : α → Prop` is legitimate because `Prop` is impredicative.

```lean
example {α : Type} (a b : α) (h : ∀ P : α → Prop, P a → P b) : a = b :=
  h (fun x => a = x) rfl
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="recursors-t-rec-and-the-motive" class="entry">Recursors: T.rec and the motive</h3>


**Meaning.** The function generated for each inductive type that does recursion (for data) and induction (for proofs). The motive says what you are producing for each value.

**To the machine.** `Nat.rec {motive : ℕ → Sort u} (zero : motive 0) (succ : ∀ n, motive n → motive (n+1)) (t : ℕ) : motive t`. It computes: `Nat.rec z s (n+1)` reduces to `s n (Nat.rec z s n)`.

```lean
theorem zero_add'' : ∀ n : ℕ, 0 + n = n :=
  fun n => Nat.rec (motive := fun n => 0 + n = n) rfl
    (fun k ih => by rw [Nat.add_succ, ih]) n
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="eq-rec-or-rec" class="entry">Eq.rec, Or.rec</h3>


**Meaning.** The recursors of equality and disjunction: substitution, and proof by cases.

**To the machine.** `Eq.rec` may target any sort (Eq is a subsingleton); `Or.rec` may target only `Prop`.

```lean
#check @Eq.rec
#check @Or.rec
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="custom-eliminator-theorem-used-with-induction-us" class="entry">Custom eliminator (theorem used with `induction … using`)</h3>


**Meaning.** Your own induction principle, proved once from the recursor, then used by the `induction` tactic with named cases.

**To the machine.** Any theorem of the shape `∀ motive-cases, ∀ t, P t` can be given to `induction t using thm`; the case names come from its hypotheses.

```lean
theorem my_ind {P : ℕ → Prop} (h0 : P 0) (hs : ∀ n, P n → P (n + 1)) : ∀ n, P n :=
  fun n => Nat.rec h0 hs n
example (n : ℕ) : 0 + n = n := by
  induction n using my_ind with
  | h0 => rfl
  | hs k ih => omega
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="f-induct-functional-induction" class="entry">f.induct (functional induction)</h3>


**Meaning.** An induction principle Lean generates from a recursive definition, following its recursive calls.

**To the machine.** Generated for structurally and well-foundedly recursive functions; its cases mirror the function's equations, so the induction hypothesis is the one the recursion needs.

```lean
def g : ℕ → ℕ → ℕ
  | 0, b => b
  | a + 1, b => g (b % (a + 1)) (a + 1)
termination_by a => a
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos _)
#check @g.induct
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="nat-strong-induction-on" class="entry">Nat.strong_induction_on</h3>


**Meaning.** Course-of-values induction: to prove `P n` you may assume `P m` for every `m < n`.

**To the machine.** A Mathlib theorem derived from well-founded recursion on `<`; used as `induction n using Nat.strong_induction_on`, which gives one case with hypothesis `∀ m < n, P m`.

```lean
example (n : ℕ) (h : 2 ≤ n) : ∃ p, p.Prime ∧ p ∣ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hp : n.Prime
    · exact ⟨n, hp, dvd_rfl⟩
    · obtain ⟨m, hm, h2, hlt⟩ := Nat.exists_dvd_of_not_prime2 h hp
      obtain ⟨p, hpp, hpm⟩ := ih m hlt h2
      exact ⟨p, hpp, hpm.trans hm⟩
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="trans-how-calc-chains-compose" class="entry">Trans (how calc chains compose)</h3>


**Meaning.** The class saying how two relations compose, e.g. `=` then `≤` gives `≤`, `≤` then `<` gives `<`.

**To the machine.** `Trans r s t` with `t` an `outParam`. `calc` asks instance search for one `Trans` per junction; with no instance (e.g. `≠` then `≠`) the chain is refused.

```lean
#synth @Trans ℕ ℕ ℕ (· ≤ ·) (· < ·) (· < ·)
```

*Lectures:* [VII](../equals-for-equals/)


<h2 id="the-elaborator-numerals-instances-coercions-hidden-arguments">The elaborator: numerals, instances, coercions, hidden arguments</h2>


<h3 id="numerals-ofnat" class="entry">Numerals: OfNat</h3>


**Meaning.** A numeral like `2` is a request to be read in some type, not a natural number.

**To the machine.** `2` elaborates to `OfNat.ofNat 2` with an instance `OfNat α 2` to be found. Real numerals are built from the natural-number cast via `instOfNatAtLeastTwo`.

```lean
example : (2 : ℝ) = ((2 : ℕ) : ℝ) := by norm_num
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="default-instances" class="entry">Default instances</h3>


**Meaning.** When nothing fixes the type of a numeral or an operation, Lean falls back to ℕ and to the homogeneous operation.

**To the machine.** After elaboration stalls, instances marked `@[default_instance]` are tried: numerals become `ℕ`, `HDiv α α α` becomes `Div α`. That is why `2 / 3` means `0 : ℕ`.

```lean
example : 2 / 3 = 0 := rfl
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="heterogeneous-operators-hdiv-hadd-hpow" class="entry">Heterogeneous operators: HDiv, HAdd, HPow</h3>


**Meaning.** `a / b`, `a + b`, `a ^ b` are notations for classes that allow the two arguments and the result to have different types.

**To the machine.** `a / b` is `HDiv.hDiv a b`. `x ^ 2` with `x : ℝ` is `HPow ℝ ℕ ℝ`, i.e. `Monoid.npow`, repeated multiplication, not the real power function.

```lean
example (x : ℝ) : x ^ 2 = x * x := sq x
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="implicit-arguments" class="entry">Implicit arguments { }</h3>


**Meaning.** Arguments Lean fills in by itself, from the other arguments and the expected type.

**To the machine.** Solved by unification during elaboration. `@` exposes them; `pp.explicit` prints them.

```lean
def first {α : Type} (l : List α) (d : α) : α := l.headD d
example : first [5, 6] 0 = 5 := rfl
```

*Lectures:* [III](../the-logic-inside-the-logic/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="instance-arguments-and-typeclass-search" class="entry">Instance arguments [ ] and typeclass search</h3>


**Meaning.** Arguments such as `[InnerProductSpace ℝ E]` or `[Fact p.Prime]` are found by searching the registered instances.

**To the machine.** Resolved by tabled instance resolution. The found instance is a term in the elaborated expression; `#synth` shows it. Failure gives `failed to synthesize`.

```lean
example {G : Type*} [AddCommGroup G] (a b : G) : a + b = b + a := add_comm a b
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h3 id="outparam" class="entry">outParam</h3>


**Meaning.** A class argument that is an output of the search, not an input, like the result relation of `Trans`.

**To the machine.** Instance search does not wait for an `outParam` to be known; it is assigned from the instance found.

```lean
#check @Trans.trans
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="coercion-and-nat-cast" class="entry">Coercion ↑ and Nat.cast</h3>


**Meaning.** A conversion Lean inserts when a value of one type is used where another is expected, such as a natural number in a real expression.

**To the machine.** The elaborator inserts `Nat.cast` (or `Int.cast` …) at the leaves of an arithmetic expression, upward only. `↑` in output marks it.

```lean
example (n : ℕ) (x : ℝ) : (n : ℝ) + x = x + n := add_comm _ _
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="unification-and-the-motive-of-a-rewrite" class="entry">Unification and the motive of a rewrite</h3>


**Meaning.** How Lean solves for unknowns by matching shapes, including the function a rewrite abstracts.

**To the machine.** Higher-order pattern unification produces terms like `fun _a => _a = c`; if the abstracted term appears in a type (as `n` in `Fin n`), the motive is not type correct.

```lean
example (n m : ℕ) (h : n = m) (v : Fin n) : v.val < m := by
  subst h
  exact v.isLt
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="elaborator-versus-kernel" class="entry">Elaborator versus kernel</h3>


**Meaning.** The elaborator turns what you typed into a full term; the small kernel then checks that term.

**To the machine.** Tactics, notation, instance search, coercions and unification are all elaborator work and are not trusted; only the final term is checked by the kernel.

```lean
theorem tt (a b c : ℕ) (h₁ : a = b) (h₂ : b = c) : a = c := by rw [h₁, h₂]
#print tt
```

*Lectures:* [I](../barbara-in-the-machine/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="fact" class="entry">Fact</h3>


**Meaning.** A class wrapper so that a proposition (like `p.Prime`) can be passed as an instance argument.

**To the machine.** `Fact p` is a structure with one field `out : p`; `[Fact p.Prime]` lets instance search supply the field structure on `ZMod p`.

```lean
example (p : ℕ) [hp : Fact p.Prime] : 2 ≤ p := hp.out.two_le
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h2 id="tactics-structure-and-logic">Tactics: structure and logic</h2>


<h3 id="intro" class="entry">intro</h3>


**Meaning.** Assumes the hypothesis of an implication, or names the variable of a `∀`.

**To the machine.** Builds a `fun` around the rest of the proof.

```lean
example (p q : Prop) (hq : q) : p → q := by
  intro _
  exact hq
```

*Lectures:* [II](../two-values-and-a-universe/), [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="exact" class="entry">exact</h3>


**Meaning.** Closes the goal with a term that has exactly the right type.

**To the machine.** Elaborates the term against the goal; the term is assigned to the goal's metavariable.

```lean
example (p : Prop) (hp : p) : p := by exact hp
```

*Lectures:* [II](../two-values-and-a-universe/), [IV](../possible-worlds-on-a-finite-machine/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="have" class="entry">have</h3>


**Meaning.** States and proves an intermediate fact, then continues with it in the context.

**To the machine.** Adds a local hypothesis; the term becomes a `have`/let-binding (a β-redex) in the proof. `have := …` names it `this`.

```lean
example (n : ℕ) : 0 < n.factorial + 1 := by
  have h := Nat.factorial_pos n
  omega
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="set-with" class="entry">set … with</h3>


**Meaning.** Gives a name to an expression everywhere it appears, with an equation recording the definition.

**To the machine.** Introduces a local definition `p := e`, replaces `e` by `p` in goal and context, and adds `hp : p = e`.

```lean
example (n : ℕ) : n + 1 + (n + 1) = 2 * (n + 1) := by
  set m := n + 1 with hm
  omega
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="refine-with" class="entry">refine with ?_</h3>


**Meaning.** Supplies part of the proof term, leaving the holes `?_` as new goals.

**To the machine.** Elaborates a term with named or anonymous holes; each `?_` becomes a goal to be closed later.

```lean
example : ∃ n : ℕ, 1 < n ∧ n < 3 := by
  refine ⟨2, ?_, ?_⟩ <;> norm_num
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="constructor" class="entry">constructor</h3>


**Meaning.** Splits a goal like `p ∧ q` or `p ↔ q` into its parts.

**To the machine.** Applies the first constructor of the goal's inductive type whose conclusion unifies.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

*Lectures:* [II](../two-values-and-a-universe/)


<h3 id="left-right" class="entry">left / right</h3>


**Meaning.** Chooses which side of an `∨` to prove.

**To the machine.** Applies `Or.inl` or `Or.inr` (the first or second constructor).

```lean
example (p q : Prop) (hq : q) : p ∨ q := by right; exact hq
```

*Lectures:* [II](../two-values-and-a-universe/)


<h3 id="by-cases" class="entry">by_cases</h3>


**Meaning.** Splits into the case where a proposition holds and the case where it fails.

**To the machine.** Uses a `Decidable` instance if one exists, otherwise classical excluded middle via `Classical.propDecidable`, so the proof may depend on `Classical.choice`.

```lean
example (p : Prop) : p ∨ ¬p := by
  by_cases h : p
  · exact Or.inl h
  · exact Or.inr h
```

*Lectures:* [II](../two-values-and-a-universe/), [VIII](../the-types-under-the-proofs/)


<h3 id="by-contra" class="entry">by_contra</h3>


**Meaning.** Proof by contradiction: assume the negation of the goal and derive `False`.

**To the machine.** Introduces `h : ¬goal` and leaves `False`; for a non-decidable goal it uses `Classical.byContradiction`.

```lean
example (n : ℕ) (h : ¬ n < 5) : 5 ≤ n := by
  by_contra h'
  omega
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="focusing-dot-and" class="entry">· (focusing dot), ; and &lt;;&gt;</h3>


**Meaning.** `·` works on one goal at a time; `;` runs tactics in sequence; `t <;> s` runs `s` on every goal `t` produces.

**To the machine.** Combinators in the tactic language; they change which goals tactics act on, not the logic.

```lean
theorem bool_em (b : Bool) : b = true ∨ b = false := by
  cases b <;> simp
```

*Lectures:* [II](../two-values-and-a-universe/), [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="subst" class="entry">subst</h3>


**Meaning.** Eliminates a variable using an equation `h : a = b` where one side is a free variable.

**To the machine.** Applies `Eq.rec` to replace the variable everywhere, including in types that depend on it, which avoids the motive problem of `rw`.

```lean
example (n m : ℕ) (h : n = m) (v : Fin n) : v.val < m := by
  subst h
  exact v.isLt
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h2 id="tactics-induction-and-cases">Tactics: induction and cases</h2>


<h3 id="cases" class="entry">cases</h3>


**Meaning.** Case analysis on a value of an inductive type or on a hypothesis.

**To the machine.** Applies `casesOn`, one goal per constructor, unifying indices; impossible cases (like `Ev 1`) close automatically.

```lean
example (b : Bool) : (b && true) = b := by cases b <;> rfl
```

*Lectures:* [II](../two-values-and-a-universe/), [VIII](../the-types-under-the-proofs/)


<h3 id="rcases-obtain-with-patterns" class="entry">rcases / obtain with patterns</h3>


**Meaning.** Takes apart a hypothesis by a pattern: `⟨a, ha⟩` for ∃ and ∧, `h | h` for ∨, `rfl` to substitute an equation.

**To the machine.** Repeated `casesOn` driven by the pattern; `rfl` calls `subst`. `obtain pat := e` is `rcases e with pat`.

```lean
example (n : ℕ) (h : 2 ∣ n) : ∃ k, n = k + k := by
  obtain ⟨r, rfl⟩ := h
  exact ⟨r, by ring⟩
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="rintro" class="entry">rintro</h3>


**Meaning.** `intro` and `rcases` in one step.

**To the machine.** Introduces binders and destructures each by its pattern.

```lean
example (p q : Prop) : p ∧ q → q := by
  rintro ⟨_, hq⟩
  exact hq
```

*Lectures:* [II](../two-values-and-a-universe/)


<h3 id="induction-with" class="entry">induction … with</h3>


**Meaning.** Proof by induction, with one named case per constructor.

**To the machine.** Applies the type's recursor (or `using` eliminator) with the motive abstracted from the goal; `ih` is the motive at the smaller value.

```lean
example (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="induction-generalizing" class="entry">induction … generalizing</h3>


**Meaning.** Makes the induction hypothesis hold for every value of another variable, not just the one fixed at the start.

**To the machine.** Reverts the named variables before applying the recursor, so the motive quantifies over them (e.g. over the accumulator).

```lean
def revAux : List α → List α → List α
  | [], acc => acc
  | x :: xs, acc => revAux xs (x :: acc)
theorem revAux_good (l acc : List ℕ) : revAux l acc = l.reverse ++ acc := by
  induction l generalizing acc with
  | nil => simp [revAux]
  | cons x xs ih => simp [revAux, ih]
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="induction-using" class="entry">induction … using</h3>


**Meaning.** Induction with a principle other than the default recursor: strong induction, a custom eliminator, or `f.induct`.

**To the machine.** The given theorem is used as the eliminator; several targets may be given, as in `induction a, b using gcd'.induct`.

```lean
example (n : ℕ) : n < 2 ^ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases n with _ | m
    · norm_num
    · have := ih m (by omega); rw [pow_succ]; omega
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h2 id="tactics-rewriting-and-simplification">Tactics: rewriting and simplification</h2>


<h3 id="rw-h-rw-h-rw-h-at-h" class="entry">rw [h], rw [← h], rw [h] at h₂</h3>


**Meaning.** Replaces the left side of an equation by the right side (or the reverse with `←`), in the goal or in a hypothesis, then tries `rfl`.

**To the machine.** Abstracts the occurrences into a motive and produces `Eq.mpr (congrArg motive h) …`. It rewrites the first matching instance pattern, all its occurrences, and cannot rewrite under binders.

```lean
example (a b : ℕ) (h : a = b) (h₂ : a + 1 = 5) : b + 1 = 5 := by
  rw [h] at h₂
  exact h₂
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="nth-rewrite" class="entry">nth_rewrite</h3>


**Meaning.** Rewrites only the n-th occurrence of the pattern.

**To the machine.** Same term as `rw`, with a motive that abstracts only the chosen occurrence (counting from 1).

```lean
example (a b : ℕ) (h : a = b) (f : ℕ → ℕ) : f (a + a) = f (b + a) := by
  nth_rewrite 1 [h]
  rfl
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="simp-simp-lemmas" class="entry">simp, simp [lemmas]</h3>


**Meaning.** Simplifies the goal by rewriting repeatedly with a large set of known equations until nothing more applies.

**To the machine.** Uses every lemma tagged `@[simp]` plus the ones listed, rewriting inside-out with congruence lemmas (so it can rewrite under `fun`), and closes goals that become `True`. Not stable across library versions.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by simp
```

*Lectures:* [II](../two-values-and-a-universe/), [III](../the-logic-inside-the-logic/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="simp-only-lemmas" class="entry">simp only [lemmas]</h3>


**Meaning.** `simp` with only the lemmas you name.

**To the machine.** No `@[simp]` set is used, so the proof does not change when the library adds simp lemmas. Mathlib style for non-terminal steps.

```lean
example (a : ℕ) : a + 0 + 0 = a := by simp only [Nat.add_zero]
```

*Lectures:* [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="simp" class="entry">simp?</h3>


**Meaning.** Runs `simp` and reports the `simp only` call that would do the same.

**To the machine.** Records the lemmas `simp` used and prints them as a suggestion.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by simp?
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="simp-at-h" class="entry">simp at h</h3>


**Meaning.** Simplifies a hypothesis instead of the goal.

**To the machine.** Rewrites the type of `h`; if it becomes `False` the goal closes.

```lean
example (r : ℕ) (h : 0 ^ 2 = 2 * r ^ 2) : r = 0 := by
  simp at h
  exact h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="simpa-using-e" class="entry">simpa using e</h3>


**Meaning.** Simplifies both the goal and the term `e`, then closes the goal with `e`.

**To the machine.** `simp` on goal and on the type of `e`, followed by `exact` up to syntactic match.

```lean
example (n : ℕ) (h : 0 + n = 3) : n = 3 := by simpa using h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="push-cast" class="entry">push_cast</h3>


**Meaning.** Moves casts toward the leaves: `↑(m + n)` becomes `↑m + ↑n`.

**To the machine.** A `simp` set of cast lemmas (`Nat.cast_add`, …). Truncated subtraction is not moved without a hypothesis.

```lean
example (m n : ℕ) : ((m + n : ℕ) : ℤ) = m + n := by push_cast; rfl
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="calc" class="entry">calc</h3>


**Meaning.** A chain of steps `a = b`, `_ ≤ c`, `_ < d`, each with its own proof, giving `a < d`.

**To the machine.** Each step is a term; consecutive steps are composed by `Trans` instances found by search.

```lean
example (a b c : ℕ) (h₁ : a = b) (h₂ : b ≤ c) (h₃ : c < 10) : a < 10 :=
  calc a = b := h₁
    _ ≤ c := h₂
    _ < 10 := h₃
```

*Lectures:* [VII](../equals-for-equals/)


<h2 id="tactics-automation-and-decision-procedures">Tactics: automation and decision procedures</h2>


<h3 id="decide-decide-kernel" class="entry">decide / decide +kernel</h3>


**Meaning.** Proves a decidable statement by running the decision procedure.

**To the machine.** Evaluates the `Decidable` instance; if it reduces to `isTrue h`, the proof is `of_decide_eq_true rfl`. `+kernel` skips the elaborator's check and lets the kernel do the reduction; no extra axiom. Fails on reals, whose instance is classical.

```lean
example : Nat.Prime 97 := by decide
example : (2 : ZMod 97) ^ 96 = 1 := by decide +kernel
```

*Lectures:* [II](../two-values-and-a-universe/), [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h3 id="omega" class="entry">omega</h3>


**Meaning.** Decides linear arithmetic over ℕ and ℤ, including `%` and `/` by numerals.

**To the machine.** A decision procedure for linear integer arithmetic (Presburger fragment) that produces a proof term. Nonlinear terms are treated as atoms.

```lean
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by omega
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="ring" class="entry">ring</h3>


**Meaning.** Proves equations that hold in every commutative ring, by algebra.

**To the machine.** Normalizes both sides to a canonical polynomial form and proves the normalization step by step; works in commutative (semi)rings.

```lean
example (k : ℕ) : (k + 1) ^ 2 = k ^ 2 + 2 * k + 1 := by ring
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="linarith" class="entry">linarith</h3>


**Meaning.** Proves a linear inequality from linear hypotheses over an ordered field.

**To the machine.** Negates the goal, then searches (by the simplex method) for a nonnegative linear combination of the hypotheses that gives `0 < 0`; the combination is then verified by a normalization step, so the search itself is not trusted.

```lean
example (a b : ℝ) (h₁ : a < b) (h₂ : b ≤ 3) : a < 3 := by linarith
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="nlinarith" class="entry">nlinarith</h3>


**Meaning.** `linarith` with products of hypotheses added, for some nonlinear goals.

**To the machine.** Multiplies pairs of hypotheses and hint terms, adds squares, then runs `linarith`.

```lean
example (x : ℝ) (h : 0 ≤ x) : 0 ≤ x ^ 3 + x := by nlinarith [sq_nonneg x]
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="norm-num" class="entry">norm_num</h3>


**Meaning.** Evaluates and proves numerical facts: arithmetic, inequalities, primality of numerals.

**To the machine.** A `simp`-based procedure with extensions that produce certified computations on numerals in any ordered field, rather than running a decision procedure.

```lean
example : (3 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 := by norm_num
example : Nat.Prime 1000003 := by norm_num
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/)


<h3 id="aesop" class="entry">aesop</h3>


**Meaning.** General proof search with logical rules and `simp`.

**To the machine.** Best-first search over a rule set (introduction, cases, `simp_all`, registered lemmas); returns a proof term or fails.

```lean
example (s t : Set ℕ) : s ∩ t ⊆ s := by aesop
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="exact-2" class="entry">exact?</h3>


**Meaning.** Searches the library for a single lemma that closes the goal and prints it.

**To the machine.** Library search over the environment by discrimination trees; the suggestion is then elaborated like `exact`. Leaves a "Try this" message.

```lean
example (a b : ℕ) : a + b = b + a := by exact?
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h2 id="axioms-and-trust">Axioms and trust</h2>


<h3 id="propext" class="entry">propext</h3>


**Meaning.** Propositions that imply each other are equal.

**To the machine.** An axiom of Lean: `propext : (a ↔ b) → a = b`.

```lean
example (p : Prop) : (p ∧ True) = p := propext ⟨And.left, fun h => ⟨h, trivial⟩⟩
```

*Lectures:* [I](../barbara-in-the-machine/), [V](../what-lean-cannot-do/)


<h3 id="quot-sound" class="entry">Quot.sound</h3>


**Meaning.** Elements related by a relation become equal in the quotient. Function extensionality follows from it.

**To the machine.** An axiom about the built-in quotient type: `r a b → Quot.mk r a = Quot.mk r b`. `funext` is proved from it.

```lean
#check @Quot.sound
example (f g : ℕ → ℕ) (h : ∀ x, f x = g x) : f = g := funext h
```

*Lectures:* [I](../barbara-in-the-machine/), [V](../what-lean-cannot-do/), [VIII](../the-types-under-the-proofs/)


<h3 id="classical-choice" class="entry">Classical.choice</h3>


**Meaning.** From the fact that a type has an element, produce one, without saying which.

**To the machine.** An axiom: `Classical.choice : Nonempty α → α`. Noncomputable. All classical reasoning in Mathlib rests on it.

```lean
#check @Classical.choice
```

*Lectures:* [II](../two-values-and-a-universe/), [V](../what-lean-cannot-do/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="classical-em" class="entry">Classical.em</h3>


**Meaning.** Excluded middle, `p ∨ ¬p`, for any proposition.

**To the machine.** A theorem (Diaconescu), derived from `Classical.choice`, `propext` and `Quot.sound`.

```lean
example (p : Prop) : p ∨ ¬p := Classical.em p
```

*Lectures:* [II](../two-values-and-a-universe/), [V](../what-lean-cannot-do/)


<h3 id="classical-propdecidable" class="entry">Classical.propDecidable</h3>


**Meaning.** Every proposition is decidable, classically.

**To the machine.** A noncomputable instance built from `Classical.choice`; reduction gets stuck on it, which is why `decide` fails for real-number equality.

```lean
noncomputable example (p : Prop) : Decidable p := Classical.propDecidable p
```

*Lectures:* [II](../two-values-and-a-universe/), [VII](../equals-for-equals/)


<h3 id="print-axioms" class="entry">#print axioms</h3>


**Meaning.** Lists the axioms a theorem depends on.

**To the machine.** Walks the proof term and its dependencies and reports every axiom reached: `propext`, `Quot.sound`, `Classical.choice`, `sorryAx` if a `sorry` is anywhere underneath, and the auxiliary axioms `native_decide` creates.

```lean
theorem my_em (p : Prop) : p ∨ ¬p := Classical.em p
#print axioms my_em
```

*Lectures:* [V](../what-lean-cannot-do/)


<h3 id="native-decide" class="entry">native_decide</h3>


**Meaning.** Decides a statement by compiled code instead of kernel reduction: fast, but more trusted.

**To the machine.** In this version it adds an auxiliary axiom asserting that the compiled computation is correct (printed here as `big._native.native_decide.ax_1_1`), so the compiler is trusted; `#print axioms` reveals it.

```lean
theorem big : 2 ^ 20 % 7 = 4 := by native_decide
#print axioms big
```

*Lectures:* [V](../what-lean-cannot-do/)


<h2 id="mathlib-numbers-divisibility-and-primes">Mathlib: numbers, divisibility and primes</h2>


For every library theorem the same thing is true to the machine: citing it applies a constant whose type is the statement, and the kernel checks that the types fit. The entries below say only what each statement means.


<h3 id="nat-add-comm-nat-add-assoc-nat-add-succ-nat-add-" class="entry">Nat.add_comm, Nat.add_assoc, Nat.add_succ, Nat.add_zero, add_zero</h3>


**Meaning.** Commutativity and associativity of addition; `n + succ m = succ (n + m)`; `n + 0 = n` (for ℕ, and for any additive monoid).

```lean
example (a b c : ℕ) : a + b + c = a + (c + b) := by rw [Nat.add_comm c b, Nat.add_assoc]
example (n m : ℕ) : n + Nat.succ m = Nat.succ (n + m) := Nat.add_succ n m
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VII](../equals-for-equals/), [VIII](../the-types-under-the-proofs/)


<h3 id="finset-sum-range-succ" class="entry">Finset.sum_range_succ</h3>


**Meaning.** Peels the last term off a sum over `range (n+1)`.

```lean
example (f : ℕ → ℕ) (n : ℕ) : ∑ i ∈ Finset.range (n + 1), f i = ∑ i ∈ Finset.range n, f i + f n :=
  Finset.sum_range_succ f n
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-factorial-nat-factorial-pos-nat-dvd-factoria" class="entry">Nat.factorial, Nat.factorial_pos, Nat.dvd_factorial</h3>


**Meaning.** `n!`; it is positive; every `m` with `0 < m ≤ n` divides it.

```lean
example (n : ℕ) : 0 < n.factorial := Nat.factorial_pos n
example : 3 ∣ Nat.factorial 5 := Nat.dvd_factorial (by norm_num) (by norm_num)
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-minfac-nat-minfac-prime-nat-minfac-dvd" class="entry">Nat.minFac, Nat.minFac_prime, Nat.minFac_dvd</h3>


**Meaning.** The least prime factor of `n`; it is prime when `n ≠ 1`; it divides `n`.

```lean
example : (Nat.minFac 91).Prime := Nat.minFac_prime (by norm_num)
example (n : ℕ) : n.minFac ∣ n := Nat.minFac_dvd n
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-dvd-add-right-nat-dvd-one" class="entry">Nat.dvd_add_right, Nat.dvd_one</h3>


**Meaning.** If `k ∣ m` then `k ∣ m + n ↔ k ∣ n`; `n ∣ 1 ↔ n = 1`.

```lean
example (k m n : ℕ) (h : k ∣ m) : k ∣ m + n ↔ k ∣ n := Nat.dvd_add_right h
example (n : ℕ) (h : n ∣ 1) : n = 1 := Nat.dvd_one.mp h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="not-lt" class="entry">not_lt</h3>


**Meaning.** `¬ a < b ↔ b ≤ a` in a linear order.

```lean
example (a b : ℕ) (h : ¬ a < b) : b ≤ a := not_lt.mp h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-prime-nat-prime-two-nat-prime-pos-nat-prime-" class="entry">Nat.Prime, Nat.prime_two, Nat.Prime.pos, Nat.Prime.one_lt, Nat.Prime.two_le</h3>


**Meaning.** Primality on ℕ and its first consequences.

```lean
example : Nat.Prime 2 := Nat.prime_two
example (p : ℕ) (hp : p.Prime) : 1 < p := hp.one_lt
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-prime-dvd-of-dvd-pow" class="entry">Nat.Prime.dvd_of_dvd_pow</h3>


**Meaning.** A prime dividing `a ^ n` divides `a` (Euclid's lemma for powers).

```lean
example (p : ℕ) (h : 2 ∣ p ^ 2) : 2 ∣ p := Nat.prime_two.dvd_of_dvd_pow h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-prime-dvd-prime-iff-eq-nat-prime-eq-one-or-s" class="entry">Nat.prime_dvd_prime_iff_eq, Nat.Prime.eq_one_or_self_of_dvd</h3>


**Meaning.** A prime divides a prime only if they are equal; the only divisors of a prime are 1 and itself.

```lean
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : 2 = p := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp h
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : 2 = 1 ∨ 2 = p := hp.eq_one_or_self_of_dvd 2 h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-exists-infinite-primes" class="entry">Nat.exists_infinite_primes</h3>


**Meaning.** For every `n` there is a prime `p ≥ n`.

```lean
example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := Nat.exists_infinite_primes n
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-le-of-dvd" class="entry">Nat.le_of_dvd</h3>


**Meaning.** A divisor of a positive number is at most that number.

```lean
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := Nat.le_of_dvd hb h
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-exists-dvd-of-not-prime2" class="entry">Nat.exists_dvd_of_not_prime2</h3>


**Meaning.** A number `n ≥ 2` that is not prime has a divisor `m` with `2 ≤ m < n`.

```lean
example (n : ℕ) (h : 2 ≤ n) (hp : ¬ n.Prime) : ∃ m, m ∣ n ∧ 2 ≤ m ∧ m < n :=
  Nat.exists_dvd_of_not_prime2 h hp
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="dvd-rfl-dvd-dvd-trans" class="entry">dvd_rfl, Dvd.dvd.trans</h3>


**Meaning.** Every number divides itself; divisibility is transitive.

```lean
example (a b c : ℕ) (h₁ : a ∣ b) (h₂ : b ∣ c) : a ∣ c := h₁.trans h₂
example (n : ℕ) : n ∣ n := dvd_rfl
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="irrational-irrational-sqrt-two-nat-prime-irratio" class="entry">Irrational, irrational_sqrt_two, Nat.Prime.irrational_sqrt, Real.sqrt</h3>


**Meaning.** A real number not equal to any rational; √2 is irrational; so is √p for every prime p.

```lean
example : Irrational (Real.sqrt 2) := irrational_sqrt_two
example : Irrational (Real.sqrt 2) := by simpa using Nat.prime_two.irrational_sqrt
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-eq-zero-or-pos" class="entry">Nat.eq_zero_or_pos</h3>


**Meaning.** Every natural number is zero or positive.

```lean
example (r : ℕ) : r = 0 ∨ 0 < r := Nat.eq_zero_or_pos r
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-mod-lt-nat-dvd-iff-mod-eq-zero-nat-mul-mod-n" class="entry">Nat.mod_lt, Nat.dvd_iff_mod_eq_zero, Nat.mul_mod, Nat.add_mod</h3>


**Meaning.** The remainder is below a positive divisor; divisibility as remainder zero; remainders of products and sums.

```lean
example (n : ℕ) : n % 6 < 6 := Nat.mod_lt _ (by norm_num)
example (a b n : ℕ) : a * b % n = (a % n) * (b % n) % n := Nat.mul_mod a b n
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/), [VIII](../the-types-under-the-proofs/)


<h3 id="nat-even-mul-succ-self-even-two-dvd" class="entry">Nat.even_mul_succ_self, Even.two_dvd</h3>


**Meaning.** `n * (n + 1)` is even; an even number is divisible by 2.

```lean
example (k : ℕ) : 2 ∣ k * (k + 1) := (Nat.even_mul_succ_self k).two_dvd
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="int-dvd-iff-emod-eq-zero-int-sub-emod-int-mul-em" class="entry">Int.dvd_iff_emod_eq_zero, Int.sub_emod, Int.mul_emod</h3>


**Meaning.** The integer versions of the remainder lemmas.

```lean
example (a b n : ℤ) : (a - b) % n = (a % n - b % n) % n := Int.sub_emod a b n
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="pow-succ-sq" class="entry">pow_succ, sq</h3>


**Meaning.** `a ^ (n + 1) = a ^ n * a`; `a ^ 2 = a * a`.

```lean
example (a : ℤ) : a ^ 3 = a ^ 2 * a := pow_succ a 2
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="zmod-zmod-pow-card-zmod-pow-card-sub-one-eq-one" class="entry">ZMod, ZMod.pow_card, ZMod.pow_card_sub_one_eq_one</h3>


**Meaning.** Integers modulo `n`; Fermat's little theorem in the forms `a ^ p = a` and `a ^ (p - 1) = 1` for `a ≠ 0`.

```lean
example (p : ℕ) [Fact p.Prime] (a : ZMod p) : a ^ p = a := ZMod.pow_card a
```

*Lectures:* [VI](../two-ways-to-look-for-a-proof/)


<h3 id="nat-div-nat-div-mul-le-self" class="entry">Nat.div, Nat.div_mul_le_self</h3>


**Meaning.** Floor division on ℕ, and `a / b * b ≤ a`.

```lean
example : 2 / 3 = Nat.div 2 3 := rfl
example (a b : ℕ) : a / b * b ≤ a := Nat.div_mul_le_self a b
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="nat-gcd-nat-gcd-rec" class="entry">Nat.gcd, Nat.gcd_rec</h3>


**Meaning.** Greatest common divisor, and its Euclidean recursion `gcd m n = gcd (n % m) m`.

```lean
example (m n : ℕ) : Nat.gcd m n = Nat.gcd (n % m) m := Nat.gcd_rec m n
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="nat-lt-succ-self-nat-succ-pos" class="entry">Nat.lt_succ_self, Nat.succ_pos</h3>


**Meaning.** `n < n + 1`; `0 < n + 1`.

```lean
example (n : ℕ) : n < n + 1 := Nat.lt_succ_self n
```

*Lectures:* [VIII](../the-types-under-the-proofs/)


<h3 id="sq-nonneg" class="entry">sq_nonneg</h3>


**Meaning.** A square is non-negative in an ordered ring.

```lean
example (a b : ℝ) : 0 ≤ (a - b) ^ 2 := sq_nonneg _
```

*Lectures:* [VII](../equals-for-equals/)


<h2 id="mathlib-geometry-and-inner-products">Mathlib: geometry and inner products</h2>


For every library theorem the same thing is true to the machine: citing it applies a constant whose type is the statement, and the kernel checks that the types fit. The entries below say only what each statement means.


<h3 id="normedaddcommgroup-innerproductspace-e-x-x-y" class="entry">NormedAddCommGroup, InnerProductSpace ℝ E, ‖x‖, ⟪x, y⟫_ℝ</h3>


**Meaning.** A space with a norm, and one with an inner product compatible with it; the norm and inner product notations.

```lean
open scoped InnerProductSpace in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x : E) : ⟪x, x⟫_ℝ = ‖x‖ ^ 2 :=
  real_inner_self_eq_norm_sq x
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="norm-add-sq-real" class="entry">norm_add_sq_real</h3>


**Meaning.** ‖x + y‖² = ‖x‖² + 2⟪x, y⟫ + ‖y‖² in a real inner product space.

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) :
    ‖x + y‖ ^ 2 = ‖x‖ ^ 2 + 2 * inner ℝ x y + ‖y‖ ^ 2 := norm_add_sq_real x y
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="norm-add-sq-eq-norm-sq-add-norm-sq-real" class="entry">norm_add_sq_eq_norm_sq_add_norm_sq_real</h3>


**Meaning.** Pythagoras for orthogonal vectors, in the form ‖x+y‖·‖x+y‖ = ‖x‖·‖x‖ + ‖y‖·‖y‖.

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) (h : inner ℝ x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_real h
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="euclideanspace-fin-2-metricspace-normedaddtorsor" class="entry">EuclideanSpace ℝ (Fin 2), MetricSpace, NormedAddTorsor, dist</h3>


**Meaning.** The Euclidean plane; a space with a distance; vectors acting on points by translation.

```lean
example (A B : EuclideanSpace ℝ (Fin 2)) : dist A B = dist B A := dist_comm A B
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="euclideangeometry-angle-real-pi" class="entry">EuclideanGeometry.angle (∠), Real.pi</h3>


**Meaning.** The unoriented angle at the middle point, with values in [0, π].

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) : ∠ A B C = ∠ C B A := angle_comm A B C
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="euclideangeometry-dist-sq-eq-dist-sq-add-dist-sq" class="entry">EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two</h3>


**Meaning.** Pythagoras and its converse for triangles: AC² = AB² + CB² iff the angle at B is a right angle.

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (h : ∠ A B C = Real.pi / 2) :
    dist A C * dist A C = dist A B * dist A B + dist C B * dist C B :=
  (dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two A B C).mpr h
```

*Lectures:* [VII](../equals-for-equals/)


<h3 id="euclideanspace-norm-eq-euclideanspace-dist-eq-fi" class="entry">EuclideanSpace.norm_eq, EuclideanSpace.dist_eq, Fin.sum_univ_two, Real.sqrt_sq</h3>


**Meaning.** The Euclidean norm and distance as square roots of sums of squares; a sum over `Fin 2` has two terms; √(a²) = a for a ≥ 0.

```lean
example : dist (!₂[3, 0] : EuclideanSpace ℝ (Fin 2)) !₂[0, 4] = 5 := by
  rw [EuclideanSpace.dist_eq]
  simp [Fin.sum_univ_two]
  rw [show (3 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)
```

*Lectures:* [VII](../equals-for-equals/)
