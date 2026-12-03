# The Logic Inside the Logic
### Formalizing first-order logic in Lean

*Bertrand Russell*

I'll begin with an admission. *Principia Mathematica* was not written in first-order logic. Whitehead and I worked in a ramified theory of types, quantifying freely over propositional functions of every order, and we never isolated the first-order fragment as a system worth studying in its own right. That was done by others: Skolem, Hilbert and Ackermann, and finally Gödel. In his dissertation of 1929, Gödel proved that the fragment is complete, a question I had never thought to ask. So I come to this subject as a man inspecting a building whose foundations he walked over without noticing.

The exercise is to build first-order logic as an object inside Lean, a proof assistant whose own logic is a far stronger dependent type theory. We want to define the formulas, define truth in a model, define proof, and then prove theorems *about* the system: that it is sound, and that it is complete. Logicians call this a *deep embedding*. First-order logic becomes a datatype that Lean can reason about, rather than a way of reasoning that Lean uses.

## 1. Syntax: an inductive type, and a swamp

First, the vocabulary. A language supplies function symbols and relation symbols, each with an arity:

```lean
structure Lang where
  Func : Nat → Type   -- function symbols of each arity
  Rel  : Nat → Type   -- relation symbols of each arity
```

A term is either a variable, or a function symbol applied to the right number of terms:

```lean
inductive Term (L : Lang) : Type where
  | var  : Nat → Term L
  | func : {n : Nat} → L.Func n → (Fin n → Term L) → Term L
```

A formula is built from falsity, equations, atomic relations, implication and the universal quantifier. The rest can be defined from these classically:

```lean
inductive Formula (L : Lang) : Type where
  | falsum : Formula L
  | eq     : Term L → Term L → Formula L
  | rel    : {n : Nat} → L.Rel n → (Fin n → Term L) → Formula L
  | imp    : Formula L → Formula L → Formula L
  | all    : Formula L → Formula L
```

Notice that `all` takes no variable name. I have used de Bruijn indices: a variable is a number counting how many quantifiers outward its binder sits. So `var 0` under one `all` is the variable that quantifier binds, and `var 1` is free. The reason is entirely practical. With named variables you must define substitution so that it never *captures*. Substituting `y` for `x` in `∀y. x < y` must not produce `∀y. y < y`. Defining that correctly, and proving that it behaves as it should, is where formalizations go to die. Every logic textbook waves its hand at this point. The machine doesn't let you, and the hand-waving turns out to cover a fortnight's work.

With indices, free and bound variables are told apart by arithmetic. Substitution needs two operations: *shifting*, which renumbers the free variables when you pass under a binder, and *instantiation*, which replaces index 0 by a term and lowers the others. Both are short recursive definitions. Their correctness lemmas are long and dull, and those lemmas are where most of the bugs in the whole project live. Mathlib, Lean's mathematical library, takes a middle path. Its model theory uses formulas indexed by the number of bound variables they may contain, with bound variables as elements of `Fin n` and free variables from a separate type. That way the type checker rules out a dangling bound variable before any theorem is attempted.

## 2. Semantics: a structure and a recursion

A model interprets the language. It has a domain, a function for each function symbol, and a relation for each relation symbol:

```lean
structure Model (L : Lang) where
  D   : Type
  fn  : {n : Nat} → L.Func n → (Fin n → D) → D
  rel : {n : Nat} → L.Rel n → (Fin n → D) → Prop
```

Terms are evaluated under an assignment of values to variables:

```lean
def Term.eval (M : Model L) (v : Nat → M.D) : Term L → M.D
  | .var i     => v i
  | .func f ts => M.fn f (fun i => (ts i).eval M v)
```

Satisfaction is defined by recursion on formulas. That is Tarski's definition, written out as a program:

```lean
def cons (a : D) (v : Nat → D) : Nat → D
  | 0     => a
  | i + 1 => v i

def Formula.sat (M : Model L) : (Nat → M.D) → Formula L → Prop
  | _, .falsum   => False
  | v, .eq s t   => s.eval M v = t.eval M v
  | v, .rel r ts => M.rel r (fun i => (ts i).eval M v)
  | v, .imp φ ψ  => φ.sat M v → ψ.sat M v
  | v, .all φ    => ∀ a : M.D, φ.sat M (cons a v)
```

Two things deserve notice.

- **The quantifier clause pushes a new value onto the front of the assignment.** That is exactly what de Bruijn index 0 expects, and it is the kind of small agreement between syntax and semantics that makes the later proofs go through.
- **Satisfaction lands in `Prop`, not in `Bool`.** It has to. For an infinite domain, "for every element, φ holds" is not something any program can check. Truth in a model is an assertion, not a computation. That is Tarski's point, and it is also Turing's.

A formula φ is a *semantic consequence* of a set Γ when every model and every assignment that satisfy all of Γ also satisfy φ. Note what that quantifies over: all models, meaning all types `D` in some universe, with all their interpretations. First-order validity is defined with a higher-order quantifier. The object logic is first-order, and the metalogic that defines its truth is not. We used to worry about this when people talked of "the logic of the metalanguage". In Lean, the point is simply written down.

## 3. Proof: an inductive family of judgements

A proof system is an inductive *family*, indexed by a list of hypotheses and a conclusion. I'll give a natural deduction system, abbreviated to the rules that carry the weight:

```lean
inductive Proves : List (Formula L) → Formula L → Prop where
  | hyp  : φ ∈ Γ → Proves Γ φ
  | impI : Proves (φ :: Γ) ψ → Proves Γ (.imp φ ψ)
  | impE : Proves Γ (.imp φ ψ) → Proves Γ φ → Proves Γ ψ
  | allI : Proves (Γ.map shift) φ → Proves Γ (.all φ)
  | allE : Proves Γ (.all φ) → Proves Γ (φ.inst t)
  | refl : Proves Γ (.eq t t)
  | eqE  : Proves Γ (.eq s t) → Proves Γ (φ.inst s) → Proves Γ (φ.inst t)
  | dne  : Proves Γ (.imp (.imp φ .falsum) .falsum) → Proves Γ φ
```

Here `shift` and `inst` are the substitution operations from the first section. In the ∀-introduction rule, shifting the hypotheses is the index version of the familiar side condition that the variable must not occur free in any hypothesis. With names, that condition is a footnote everyone forgets. Here it is part of the rule, and you can't forget it. The last rule, double negation elimination, makes the system classical. Delete it and you have intuitionistic first-order logic, with no other change.

A Hilbert-style system would do as well. It would use a handful of axiom schemes plus modus ponens and generalization, which makes metatheorems easier to state and actual derivations unbearable to write. Natural deduction is the better trade when you mean to derive anything.

This is the first real decision the type theory forces on us. I have declared `Proves` to be a `Prop`. Doing so makes provability a bare assertion: two derivations of the same sequent are, to Lean, the same proof. The alternative is to declare a `Derivation` that lives in `Type`. Then a derivation is data, with a size, a shape and a last rule, and you can define functions on it by recursion. You need the `Type` version for anything that computes with proofs, such as cut elimination, normalization or measuring derivations. If all you want is the soundness and completeness theorems, the `Prop` version is enough and lighter to carry. Many developments define the `Type` version and take its `Prop` shadow as "provable". Lean will not let you have both in one object, because proof irrelevance forbids extracting data from a proposition. You must decide whether a proof is a thing you hold or a fact you know.

## 4. Soundness, completeness, and what each costs

**Soundness** says that whatever is provable is true in every model:

```lean
theorem soundness : Proves Γ φ →
    ∀ (M : Model L) (v : Nat → M.D), (∀ ψ ∈ Γ, ψ.sat M v) → φ.sat M v
```

The proof is induction on the derivation, one case per rule. Most cases are immediate. The quantifier cases need lemmas saying that substitution in the syntax matches reassignment in the semantics. These are the dull lemmas from the first section, and they come back to collect their debt. One case is philosophically interesting. To show that double negation elimination is sound, you must show that if "not not φ" is satisfied, then φ is satisfied, and that step uses excluded middle *in Lean*. A classical object logic needs a classical metalogic to vindicate it. Intuitionistic first-order logic, without that rule, has a soundness proof that is constructive throughout.

**Completeness** is the hard direction. It says that whatever is true in every model is provable. The standard proof is Henkin's. Suppose Γ does not prove φ. Then Γ together with "not φ" is consistent, and we build a model of it out of syntax.

1. Add a fresh constant, a *witness*, for every existential formula, so that each "something is P" has a named instance.
2. Extend the theory to a maximal consistent one, which settles every sentence one way or the other. This is Lindenbaum's lemma.
3. Take the closed terms, identify those the theory proves equal, and read the relations off the theory. That gives the *term model*.
4. Prove by induction on formulas that the term model satisfies exactly the sentences the theory contains.

The obstacles sit in step 2, and they are worth being precise about.

- **The classical step.** For a countable language you can list every formula, φ₀, φ₁, and so on. At each stage you add φₙ if the result is consistent and its negation if not. But "the result is consistent" is not decidable. First-order provability is only semi-decidable, as Church and Turing showed. So the case split at each stage is an appeal to excluded middle, not a computation. In Lean the definition must call on classical decidability and be marked noncomputable.
- **The choice step.** For a countable language that is all you need. The enumeration supplies an order, so no choice principle is required beyond the classical case split, and the countable theorem is provable in ZF. For an uncountable language, there is no enumeration to follow. You need Zorn's lemma or the ultrafilter lemma, and over ZF, completeness for arbitrary languages is equivalent to the Boolean prime ideal theorem. Lean has full choice built into its standard library, so none of this costs anything to use. The value of the formalization is that it shows, to the line, where each principle was needed.
- **Constructively, the theorem fails as stated.** Without excluded middle, full completeness for classical first-order logic with respect to arbitrary models is not provable. Constructive versions exist only with weakened notions of model or extra principles. That is not a defect of Lean. Lean simply declines to pretend otherwise.

The `Prop` and `Type` choice comes back here. The term model's domain must be a `Type`: closed terms, quotiented by provable equality. Its relations are defined by provability, so they are `Prop`-valued. The construction therefore moves between the two universes all the time, building data out of syntax and truth out of derivability. A formalization that put formulas themselves in `Prop`, letting a formula *be* a Lean proposition, could never perform this construction, because it could not count formulas, list them or build terms from them. That is the decisive argument for the deep embedding. Only formulas that are data can be enumerated.

There is precedent for all of this. Jesse Han and Floris van Doorn's Flypitch project, in Lean 3, formalized the completeness theorem on the way to proving the independence of the continuum hypothesis. Gödel's incompleteness theorems have been formalized in other proof assistants, by Shankar in 1986, O'Connor in 2005 and Paulson in 2015. Mathlib's model theory has languages, structures and satisfaction, and it proves compactness through ultraproducts, a semantic route that bypasses proofs entirely.

## 5. A small logic inside a large one

What is first-order logic, seen from inside Lean? It is one theory among many: a particular inductive type of formulas with a particular inductive family of proofs, sitting in a type theory with universes, dependent functions, inductive types and an impredicative universe of propositions. Lean's own logic is higher-order and far stronger. In it we can define first-order logic, second-order logic, modal logics, or the ramified hierarchy of *Principia* itself, if anyone wished to punish himself that way.

**The gains.**

- **Metatheorems become theorems.** Soundness, completeness, compactness, Löwenheim–Skolem and incompleteness can all be stated and checked. The textbook's "by an easy induction" becomes an induction someone has actually done.
- **Every principle the metatheory uses is recorded.** You learn exactly where excluded middle enters, where choice enters, and where a countability assumption does real work.
- **Syntax is treated honestly.** Substitution, which philosophers treat as trivial and logicians treat as a footnote, turns out to be most of the labour.

**The losses.**

- **The embedded logic is inert.** Lean's tactics and automation work on Lean's own propositions, not on your datatype of formulas. A derivation in the embedded system must be built by hand, or through tools written specially for it. To prove anything about groups in practice, you would use Lean's own logic, a *shallow* embedding in which a group is a structure and the axioms are fields. You would not use the deep embedding.
- **The view from outside costs first-order logic its pretension to be the logic.** Because the satisfaction relation quantifies over all structures, the meaning of first-order logic is given in a stronger language. Defenders of first-order logic as the canonical logic, Quine among them, could reply that this is a mere convenience of presentation. Perhaps it is. But the machine makes the convenience visible.
- **Expressiveness.** By Löwenheim–Skolem, first-order Peano arithmetic has non-standard models and cannot pin down the natural numbers. Lean's own `Nat`, an inductive type, has an induction principle that quantifies over all predicates, and within Lean any two such types are isomorphic. So the outer logic characterizes the numbers and the inner one cannot. The price of the outer logic's strength is that its completeness fails. That trade, between expressiveness and a complete proof system, is the deepest lesson of the subject. I didn't understand it when I wrote *Principia*, and I'm not sure anyone did before Gödel.

## 6. A worked example: groups

Take the language of groups: a constant `e`, a unary symbol `inv`, a binary symbol `mul`, and no relations besides equality.

```lean
inductive GF : Nat → Type
  | e   : GF 0
  | inv : GF 1
  | mul : GF 2

def Grp : Lang := { Func := GF, Rel := fun _ => Empty }
```

**Syntax.** The left-identity axiom, "for all x, e·x = x", is written with `var 0` for the bound variable:

```lean
def eT : Term Grp := .func GF.e ![]
def mulT (s t : Term Grp) : Term Grp := .func GF.mul ![s, t]

def leftId : Formula Grp := .all (.eq (mulT eT (.var 0)) (.var 0))
```

The other axioms, associativity and left inverse, are written the same way, with two or three nested quantifiers and indices 0, 1 and 2.

**Semantics.** The integers under addition form a model, with `e` as 0, `inv` as negation and `mul` as addition:

```lean
def intModel : Model Grp where
  D   := Int
  fn  := fun
    | GF.e,   _  => 0
    | GF.inv, xs => - xs 0
    | GF.mul, xs => xs 0 + xs 1
  rel := fun r _ => nomatch r
```

Checking that `leftId` holds in this model unfolds the definitions to the statement that 0 + a = a for every integer a, which is Lean's own `Int.zero_add`. The truth of the embedded axiom is reduced to a theorem of the embedding logic. That is Tarski's definition at work: "snow is white" is true if and only if snow is white, with integers in place of snow.

**Derivation.** From the left-identity axiom, derive e·e = e. Instantiate the universal quantifier at the term `e`:

```lean
example : Proves [leftId] (.eq (mulT eT eT) eT) :=
  Proves.allE (t := eT) (Proves.hyp (by simp [leftId]))
```

One rule, applied once. The only subtlety is that `inst` must compute the instance correctly, replacing `var 0` by `e` throughout. Lean checks this by evaluating the substitution and comparing the result with the stated conclusion. That is the dull lemma again, asked to justify itself on a single case.

**Soundness ties the two together.** Because the derivation exists and `intModel` satisfies `leftId`, soundness tells us that `intModel` satisfies e·e = e. In other words, 0 + 0 = 0, which I'm relieved to report. The same derivation, by the same theorem, holds in every group. That is the point of having a proof system: one derivation settles the question for every model at once, while a check in a model settles it for that model only.

## Conclusion

If I had to put the moral in one sentence, it would be this: formalizing logic inside a stronger logic does not make logic more certain, but it makes it much more honest. Every assumption shows. Every substitution must be correct. Every appeal to excluded middle or choice is marked at the place where it is made. The completeness theorem, which I didn't know enough to ask for, can be checked line by line, by a program that has never heard of me. I find that a better monument to the subject than *Principia*, and a more useful one.