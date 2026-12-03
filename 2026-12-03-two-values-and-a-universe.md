# Two Values and a Universe
### Boolean logic in Lean, and what the machine keeps apart

*Bertrand Russell*

Boole published *The Laws of Thought* in 1854. In it he noticed that a class symbol x obeys a law that no ordinary number obeys except 0 and 1: x times x equals x. From that one observation came the idea that logic is a kind of algebra with two values. A proof assistant like Lean takes this idea seriously and then complicates it in an instructive way, because it has *two* things that might be called "the truth values". One is a small type of data called `Bool`. The other is a whole universe of propositions called `Prop`. Most of what is interesting about Boolean logic in Lean lies in the relation between them.

## 1. Bool is just an inductive type

In Lean, `Bool` is not built into the logic. It is declared in the core library like any other inductive type:

```lean
inductive Bool : Type where
  | false : Bool
  | true  : Bool
```

That is the whole definition. An inductive type is a closed list of constructors, and this one has two, each taking no arguments. Two things follow from that, and the kernel, the small trusted checker at Lean's centre, enforces both.

- **Every Boolean is one of the two.** To prove something about an arbitrary `b : Bool`, it is enough to prove it for `true` and for `false`. That is the induction principle the declaration generates, and it is all that "case analysis" means.
- **The two are distinct.** `true = false` is refutable. No axiom is needed, because constructors of an inductive type are provably distinct.

Nothing about `Bool` is metaphysical. It is a type with two inhabitants, on exactly the same footing as a type of days of the week with seven.

## 2. The operations are programs

The Boolean operations are ordinary functions defined by pattern matching. In essence, the core library says:

```lean
def not : Bool → Bool
  | true  => false
  | false => true

def and (x y : Bool) : Bool :=
  match x with
  | false => false
  | true  => y

def or (x y : Bool) : Bool :=
  match x with
  | true  => true
  | false => y
```

These are written `!b`, `a && b` and `a || b`. Notice that `and` and `or` look only at their first argument and, when that settles the matter, never inspect the second. That is "short-circuit" evaluation, and it is a fact about computation, not about truth. The algebra is indifferent to the order of evaluation, and the program is not. Lean keeps both facts in view.

The laws of Boolean algebra are then *theorems* about these programs: commutativity, associativity, distribution, De Morgan's laws, idempotence (Boole's x times x equals x, which here says `a && a = a`), and complementation (`a && !a = false`, `a || !a = true`). Each is proved by splitting into cases, since there are only finitely many cases to check.

## 3. Decidable equality and `decide`

Now the bridge between data and propositions. A proposition in Lean is a type in `Prop`, and proving it means constructing an inhabitant of that type. A proposition is *decidable* when there is a program that settles it. Lean says this with a class:

```lean
class inductive Decidable (p : Prop) where
  | isFalse (h : ¬p) : Decidable p
  | isTrue  (h : p)  : Decidable p
```

A value of `Decidable p` is either a proof of `p` or a proof of its negation, packaged with a tag saying which. A type has *decidable equality* when every equation `a = b` between its elements is decidable. `Bool` has it, as do the natural numbers and finite lists of either.

From this comes a function `decide`, which turns a decidable proposition into a Boolean by reading off the tag. There is also a tactic of the same name. Given a closed decidable goal, the `decide` tactic asks the kernel to *evaluate* the decision procedure. If the result is `isTrue h`, the goal is closed by `h`. So for

```lean
example : (!(true && false)) = (!true || !false) := by decide
```

the proof is a computation the kernel runs and checks. Philosophically, that is the most important line in this article. For decidable propositions, proof can be replaced by calculation, and the machine's acceptance of the calculation counts as proof.

## 4. Excluded middle: free in Bool, an axiom in Prop

For Booleans, excluded middle is a theorem that needs no axiom at all:

```lean
theorem bool_em (b : Bool) : b = true ∨ b = false := by
  cases b <;> simp
```

Case analysis does the work, because the type was built with exactly two constructors.

For propositions it is different. Lean's core logic is constructive, and `p ∨ ¬p` is not provable for an arbitrary `p : Prop` from the type theory alone. Lean supplies it as `Classical.em`, derived from the axiom of choice (`Classical.choice`) by Diaconescu's argument, together with propositional extensionality. Using choice, Lean also defines `Classical.propDecidable`, which makes *every* proposition decidable. But that definition is marked noncomputable. It asserts a decision exists, and it gives no procedure.

Here is the precise sense in which Bool and Prop agree and differ. With the classical axioms you can prove that every proposition is equal to `True` or to `False`, so up to equality `Prop` has just two elements, exactly like `Bool`. What you cannot do is *compute* which one. The classical mathematician gets a two-valued world of propositions, and pays for it with the loss of the procedure that `Bool` gives for nothing.

## 5. Lindenbaum and Tarski: where the algebra comes from

Why should logic be an algebra at all? Take the formulas of classical propositional logic in some set of variables. Call two formulas equivalent when each is provable from the other. The equivalence classes form a Boolean algebra, the Lindenbaum–Tarski algebra. Its operations are the connectives, its top element is the class of theorems, and its bottom element is the class of refutable formulas.

Three facts make the connection with `Bool` exact.

- **With n variables, the algebra is the free Boolean algebra on n generators.** It has 2 to the power 2 to the power n elements, one for each truth function of n arguments.
- **A valuation is a map into Bool.** Every homomorphism from that algebra to the two-element algebra corresponds to an assignment of truth values to the variables, and every assignment arises this way.
- **Completeness becomes an algebraic statement.** A formula is a theorem exactly when its class is the top element, and that holds exactly when every homomorphism into the two-element algebra sends it to `true`. Stone's representation theorem generalises the point: every Boolean algebra embeds in an algebra of sets, so the two-element algebra is enough to detect every distinction.

For intuitionistic logic the same construction yields a Heyting algebra instead, in which `a || !a` need not be the top element. In Lean the two cases sit side by side. Mathlib, Lean's large mathematical library, has a general class of Boolean algebras of which `Bool` is an instance, and it makes `Prop` an instance too, using the classical axioms. So the abstract structure is one, and its two most familiar carriers are different kinds of thing.

## 6. Two universes, two kinds of content

The kernel draws the line clearly.

- **`Bool` lives in `Type`.** It is a type of data, like any other. Its elements can be stored, compared, passed to functions, and returned. A function may examine a Boolean and do different things in its two cases.
- **`Prop` is a separate universe, the bottom one, and it is impredicative.** A proposition may quantify over all propositions, including itself, without climbing to a higher universe. I note in passing that the ramified hierarchy of *Principia* was built to forbid exactly that, and that I would once have objected. It turned out to be harmless here.
- **`Prop` has proof irrelevance.** Any two proofs of the same proposition are, for the kernel, definitionally equal. A proof of `p` carries the information *that* `p`, and nothing about *how*.

Proof irrelevance has a consequence that philosophers should savour. You cannot, in general, pattern-match on a proof to produce data. Given a proof of `p ∨ q`, Lean will not let you compute a Boolean telling you which side holds. The restriction on eliminating from `Prop` into `Type` exists for exactly this reason. If it didn't, two "equal" proofs could yield different Booleans, and proof irrelevance would be inconsistent. So a proposition is a mere assertion, while a Boolean is an answer. `Decidable` is the device that pairs the two: an answer together with a proof that the answer is right.

## 7. A worked example

Here is De Morgan's law for Booleans, proved two ways.

```lean
theorem not_and_eq (a b : Bool) : (!(a && b)) = (!a || !b) := by
  cases a <;> cases b <;> rfl
```

`cases a` splits the goal into the case `a = false` and the case `a = true`. `cases b` splits each again, giving four goals. In each goal the functions compute away completely. For example, with `a = true` and `b = false`, the left side reduces to `!false`, which is `true`, and the right side reduces to `false || true`, which is also `true`. So each goal is closed by `rfl`, which asserts that both sides compute to the same value. The whole proof is a truth table, checked by the kernel row by row.

The propositional version is not proved the same way:

```lean
theorem not_and_iff (p q : Prop) : ¬(p ∧ q) ↔ (¬p ∨ ¬q) := by
  constructor
  · intro h
    by_cases hp : p
    · right; intro hq; exact h ⟨hp, hq⟩
    · left; exact hp
  · rintro (hnp | hnq) ⟨hp, hq⟩
    · exact hnp hp
    · exact hnq hq
```

The right-to-left direction is constructive. The left-to-right direction uses `by_cases`, which for an arbitrary proposition calls on excluded middle. So this is a classical theorem, and Lean records that dependence among its axioms. The Boolean version needed nothing. The two proofs differ by exactly the difference between this section and the last: in `Bool` you split on data, and in `Prop` you split on an axiom.

## 8. Frege's stroke and the two-element algebra

Last, a philosophical note.

**Frege distinguished asserting from naming.** In the *Begriffsschrift* of 1879 he prefixed a vertical judgement stroke to a horizontal content stroke. The horizontal stroke presents a content, and the vertical stroke asserts it. By the 1890s, in "On Sense and Reference" and the *Grundgesetze*, he had decided that a sentence *refers* to one of two objects, the True or the False, and that the judgement stroke advances from the thought to its truth value. Assertion was an act, not a function. No amount of computing with the True and the False could replace it.

**We kept the sign and lost the doctrine.** Whitehead and I took Frege's assertion sign into *Principia*, where it is the familiar ⊢. Modern logic mostly discarded his two objects and replaced them with a two-element algebra, in which truth values are not things but the elements of a structure, defined up to isomorphism. I once doubted Frege's True and False as entities, and I don't regret that doubt.

**Lean has both halves.** It has the algebra, in `Bool`, as data you compute with. It also has something very like Frege's stroke. To write `theorem t : p := proof` and have the kernel accept it is to make a judgement that `p` is proved, and that judgement is not itself an element of any type. Calculation lives in `Bool`, and assertion lives in the kernel's acceptance of a proof. `decide` is the narrow bridge, built only for decidable propositions, by which a calculation is allowed to count as an assertion.

So the Boolean reduction of logic to two values is correct as algebra. As an account of logic it is incomplete, for the reason Frege gave: a value is not yet a judgement. What Lean adds, and what neither Boole nor Frege could have foreseen, is that the gap between the two can be made exact. You can say which propositions are allowed to cross it and by what procedure, and you can check that procedure line by line.