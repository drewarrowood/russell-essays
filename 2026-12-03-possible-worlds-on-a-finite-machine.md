# Possible Worlds on a Finite Machine
### A lecture on modal logic formalized in Lean

*Bertrand Russell*

I should start by declaring an interest, and it isn't a creditable one. For most of my life I thought modal logic was a confusion. In the lectures on logical atomism of 1918 I said, roughly, that "necessary", "possible" and "impossible" are not properties of propositions at all. They are properties of propositional functions. A function is necessary when it is true for every value, possible when it is true for some, and impossible when it is true for none. On that view, modality is quantification in disguise, and the disguise should be removed.

C. I. Lewis had already objected, from 1912 on, that the material implication of *Principia* was too weak to be what anyone means by "implies". He built a "strict implication" to put the necessity back in, and with Langford in 1932 he set out the systems S1 to S5. I thought this was fussing. Quine, later, thought it was worse than fussing.

Then, from the late 1950s, Kripke, together with Kanger and Hintikka, supplied a semantics. It turned modal logic from a collection of rival axiom lists into a branch of mathematics with theorems. I notice, with a mixture of embarrassment and satisfaction, that the semantics they found is very close to my old analysis. Necessity is quantification after all: quantification over *worlds*, restricted by a relation. I was half right, and the wrong half was the half I was proudest of, the claim that once you had seen through modality there was nothing left to study. There was a great deal left.

Tonight I want to build that subject inside Lean, the proof assistant, in the same manner as in my essay on first-order logic: syntax as an inductive type, semantics as a structure, proof as an inductive family, and the metatheorems as theorems.

## 1. The language, the worlds, and the standard translation

The modal language adds one operator to propositional logic: □, read "necessarily". Its dual, ◇, "possibly", is defined as "not necessarily not". The formulas are atoms p, q, r, falsity, implication, and □ applied to a formula. Everything else is an abbreviation.

A *Kripke frame* is a set of worlds W with a binary relation R on it, called accessibility. A *model* adds a valuation saying which atoms are true at which worlds. Truth is then defined at a world, and the only new clause is the one for the box. □φ is true at w when φ is true at every world v such that w R v. Possibility is the dual: ◇φ is true at w when φ is true at some world accessible from w.

The relation is the clever part. Leibniz's "true in all possible worlds" is the special case in which every world sees every other. Restricting R lets one formalism cover many subjects:

- **Knowledge.** Accessible worlds are those the agent cannot rule out.
- **Time.** Accessible worlds are the later moments.
- **Provability.** Accessible worlds are the extensions of a theory.
- **Programs.** Accessible worlds are the states a program can reach.

The *standard translation* makes the debt to my 1918 analysis exact. Each modal formula becomes a first-order formula with one free variable, standing for the current world. An atom p becomes P(x), with one unary predicate for each atom. Implication translates to implication. And □φ becomes "for all y, if R(x, y) then the translation of φ at y". The modal box is a bounded universal quantifier over worlds. My mistake was not the reduction. It was thinking the reduction made the subject trivial. The modal language is a well-behaved *fragment* of first-order logic. It is decidable where the whole is not, and it has a theory of its own that the whole does not share. A fragment can be more interesting than the whole precisely because it is smaller.

## 2. Syntax: an inductive type with no binders

In the first-order essay, most of the work went into variable binding: capture-avoiding substitution, de Bruijn indices, and shifting lemmas. Modal logic has a pleasant surprise. It has no variable binders at all. The box binds an implicit world, but that world never appears in the syntax. So the type is simple:

```lean
inductive MForm : Type where
  | atom : Nat → MForm
  | bot  : MForm
  | imp  : MForm → MForm → MForm
  | box  : MForm → MForm

namespace MForm
def neg (φ : MForm) : MForm := imp φ bot
def dia (φ : MForm) : MForm := neg (box (neg φ))
end MForm
```

Substitution is now harmless. Replacing an atom by a formula never captures anything, because there is nothing to capture. The swamp drains.

It comes back the moment we write the standard translation into the first-order syntax of the earlier essay. The language there gets one binary relation symbol R and one unary symbol for each atom. The pleasant fact is that de Bruijn indices fit the translation exactly. Let the translation of φ have one free variable, index 0, standing for the current world. Then the translation of □φ is

  all (imp (R (var 1) (var 0)) (ST φ))

Under the new quantifier, the new world is index 0 and the old world has become index 1. The translation of φ already refers to index 0, which is now the new world, exactly as it should. No shifting is needed. If you choose your conventions well, the machine rewards you. If you choose them badly, it will make you prove forty lemmas about it.

## 3. Frames, models, and forcing

The semantics is three short definitions:

```lean
structure Frame where
  W : Type
  R : W → W → Prop

structure KModel extends Frame where
  V : Nat → W → Prop

def forces (M : KModel) : M.W → MForm → Prop
  | _, .bot     => False
  | w, .atom n  => M.V n w
  | w, .imp φ ψ => forces M w φ → forces M w ψ
  | w, .box φ   => ∀ v, M.R w v → forces M v φ
```

The relation is called *forcing* by tradition, borrowed from Cohen's set theory, where it plays a similar role. A formula is *valid on a frame* when it is forced at every world under every valuation. It is *valid in a class of frames* when it is valid on each frame in the class.

As in the first-order case, forcing lands in `Prop`, not in `Bool`. A frame may have infinitely many worlds, and "at every accessible world" can't be computed in general. Section 7 will show that for modal logic this restriction can be got round in a way that fails for first-order logic, and that is the main technical fact of the subject.

There is one subtlety I should flag. *Validity on a frame* quantifies over all valuations, which means all assignments of sets of worlds to the atoms. That is a second-order quantifier over subsets of W. Validity *in a model* fixes the valuation and is first-order. The difference between the two is the whole of correspondence theory, which I come to in section 5.

## 4. The logic K, as an inductive family

The minimal normal modal logic is called K, after Kripke. It has:

- all propositional tautologies;
- the distribution axiom, □(φ → ψ) → (□φ → □ψ), also called K;
- modus ponens;
- necessitation: if φ is a theorem, then so is □φ.

Necessitation applies only to theorems, not to hypotheses. From the hypothesis p you may not infer □p. Forgetting this is the classic beginner's error, and Lean will refuse to let you make it, because the rule is stated on the family of *theorems*, not on derivations from assumptions.

I'll take a logic to be K plus a set of extra axioms, so that one definition covers T, S4, S5 and the rest:

```lean
inductive Proves (Ax : MForm → Prop) : MForm → Prop where
  | ax1  : Proves Ax (.imp φ (.imp ψ φ))
  | ax2  : Proves Ax (.imp (.imp φ (.imp ψ χ)) (.imp (.imp φ ψ) (.imp φ χ)))
  | ax3  : Proves Ax (.imp (.neg (.neg φ)) φ)
  | k    : Proves Ax (.imp (.box (.imp φ ψ)) (.imp (.box φ) (.box ψ)))
  | extra : Ax φ → Proves Ax φ
  | mp   : Proves Ax (.imp φ ψ) → Proves Ax φ → Proves Ax ψ
  | nec  : Proves Ax φ → Proves Ax (.box φ)
```

The first three are the usual Hilbert axioms for classical propositional logic, with falsity and implication as primitives. The axioms are schemes: φ, ψ and χ range over all formulas. So I don't need a separate rule of uniform substitution, though one could state and prove it as a theorem about this system.

I have again put provability in `Prop`. For soundness and completeness that is enough. If you wanted to count derivations, or translate them into sequent calculus, you would need a version in `Type`, for the reasons I gave in the first-order essay.

**Soundness of K** is an induction on derivations. The case for axiom K is the observation that if every accessible world satisfies φ → ψ and every accessible world satisfies φ, then every accessible world satisfies ψ. Necessitation is sound because a theorem is forced at every world of every model, and so in particular at every accessible one. The propositional axioms are sound because forcing treats implication classically. Axiom 3, double negation, needs excluded middle in Lean at that step. Once again, a classical object logic costs a classical metatheory.

## 5. Correspondence: axioms and the shapes of frames

Now the part of modal logic that I think a philosopher should most envy. Particular axioms correspond to particular properties of the accessibility relation:

- **T**, □φ → φ: what is necessary is true. It is valid on every *reflexive* frame.
- **4**, □φ → □□φ: what is necessary is necessarily necessary. It is valid on every *transitive* frame.
- **B**, φ → □◇φ: what is true is necessarily possible. It is valid on every *symmetric* frame.
- **5**, ◇φ → □◇φ: what is possible is necessarily possible. It is valid on every *euclidean* frame, where if w sees u and w sees v, then u sees v.

In Lean, each of these soundness directions is a short theorem. For T:

```lean
theorem T_sound (M : KModel) (hR : ∀ w, M.R w w) (w : M.W) (φ : MForm) :
    forces M w (.imp (.box φ) φ) := by
  intro h
  exact h w (hR w)
```

If φ holds at every world w sees, and w sees itself, then φ holds at w. That is the entire proof. The proofs for 4 and B are only a little longer. For 4, compose two steps of the relation. For B, given φ at w and a world v that w sees, symmetry gives a world, w itself, that v sees and where φ holds.

The converse directions are more interesting. Suppose T is valid on a frame, under *every* valuation. Then the frame is reflexive. The proof chooses a valuation that makes the atom p true exactly at the worlds w can see. Then □p holds at w, so by T p holds at w, and so w sees itself. This is a *frame* validity argument, so it needs the second-order quantifier over valuations I mentioned. In Lean that quantifier is no trouble: a valuation is just a function to `Prop`, and we write down the one we want. No choice principle is needed, because the valuation is defined outright.

The general theory is less tidy, and I should be honest about it. Some modal axioms correspond to no first-order frame condition at all. The McKinsey axiom, □◇p → ◇□p, is the standard example. The Löb axiom of provability logic, □(□p → p) → □p, corresponds to transitivity together with the absence of infinite ascending chains, and that is not expressible in first-order logic. The Sahlqvist theorem picks out a large, syntactically recognisable class of formulas that do have first-order correspondents, computed by a known algorithm. In general, frame validity is second-order, and modal axioms are a way of saying second-order things about relations in a first-order-looking language. That was precisely the kind of distinction my 1918 analysis was too coarse to see.

## 6. Completeness by canonical models

Soundness says that what K proves is valid on all frames. Completeness says the converse: whatever is valid on all frames, K proves. The standard proof constructs a *canonical model*, and its structure will be familiar from the Henkin proof in the first-order essay.

- **Worlds.** The worlds are the *maximal consistent sets* of formulas: sets that prove no contradiction and contain, for every formula, either it or its negation.
- **Accessibility.** Γ R Δ holds when every formula φ with □φ in Γ is itself in Δ. What Γ says is necessary, Δ makes true.
- **Valuation.** An atom is true at Γ when it belongs to Γ.

The *truth lemma* says that φ is forced at Γ exactly when φ is a member of Γ. It is proved by induction on φ. The only hard case is the box. If □φ is not in Γ, we need some accessible Δ that omits φ. To get one, take the set of all ψ with □ψ in Γ, add ¬φ, check that the result is consistent, and extend it to a maximal consistent set.

That last step is Lindenbaum's lemma again, and it is where the foundational cost lies.

- **For a countable stock of atoms,** which is what we have, since atoms are indexed by natural numbers, the formulas can be enumerated. The extension goes one formula at a time, adding each formula or its negation, whichever keeps the set consistent. Consistency here is in fact decidable for K, as section 7 will show. Without that result in hand, though, the case split is an appeal to excluded middle, and no choice principle is needed.
- **For an uncountable stock of atoms,** there is no enumeration to follow, and you need Zorn's lemma or the ultrafilter lemma.

So canonical-model completeness for a countable language is provable without choice. Lean's library has choice anyway, but the formalization lets you see that it was not needed.

In Lean the canonical model's world type is a subtype: `{Γ : Set MForm // MaxCons Γ}`. That type lives in `Type`, as worlds must, and its points are sets of formulas, which are predicates on formulas. So the construction moves between universes as the first-order one did, building worlds out of propositions about syntax.

The canonical model also serves the extensions. A logic is *canonical* when its own canonical frame satisfies the corresponding frame condition. T, 4, B and 5 are all canonical. For example, if a logic contains T, its canonical relation is reflexive, because every maximal consistent set containing □φ also contains φ. So completeness for T, S4 and S5 follows by the same construction, plus one short lemma per axiom. Sahlqvist's theorem says, in effect, that this always works for his class of formulas.

## 7. The decision problem: filtration and the finite model property

First-order validity is undecidable. Modal validity in K is decidable, and the reason is a construction called *filtration*.

Fix a formula φ and let Σ be the set of its subformulas, a finite set of size n. Given any model, call two worlds *equivalent* when they agree on every formula in Σ. There are at most 2ⁿ equivalence classes. Build a new model whose worlds are these classes. Give it an accessibility relation that is the smallest relation that still respects the boxes in Σ, and a valuation that copies the old one on atoms in Σ. Then prove the *filtration lemma*: every formula in Σ is true at a world of the old model exactly when it is true at that world's class in the new one.

Two consequences follow.

- **The finite model property.** If φ fails somewhere, it fails in a model with at most 2ⁿ worlds.
- **Decidability.** To decide whether φ is a theorem, enumerate all models up to that size and check φ in each. On a finite model, forcing is computable. The `Prop` from section 3 becomes decidable, and a `Bool` can be computed in its place.

This is the shift I promised. In first-order logic, truth in a model stays an assertion. In modal logic, for any one formula, it can be brought down to a calculation, because the formula can see only finitely much of any model.

The brute-force procedure is wasteful, of course. Ladner showed in 1977 that satisfiability for K is PSPACE-complete, while for S5 it is only NP-complete, no harder than propositional logic. Tableau methods do much better in practice than enumerating models. For the logician, though, the point is the bound, not the speed.

Formalizing filtration in Lean is satisfying and fiddly. The subformula set is a `Finset`. The quotient is a quotient type, or a subtype of functions from Σ to `Bool`. The finiteness of the quotient comes from Mathlib's `Fintype` machinery, and the final decision procedure is an instance of `Decidable`. Here, more than anywhere in modal logic, Lean's distinction between `Prop` and `Bool` does real philosophical work. The whole content of the decidability theorem is that one particular `Prop` admits a `Bool` in its place.

## 8. A worked example: knowledge as S5

Take a single agent and read □φ as "the agent knows φ", which I'll write Kφ. S5 adds three axioms to K:

- **T**, Kφ → φ: what is known is true. This is the least controversial principle in epistemology. I'll observe that it is about *knowledge*, not belief. My own example of the stopped clock, which shows the right time by luck, is a case of true belief that is not knowledge, and nothing in T touches it. T says that knowledge implies truth, not that truth plus belief gives knowledge.
- **4**, Kφ → KKφ: positive introspection. If you know, you know that you know. This is doubtful for people and plausible for databases.
- **5**, ¬Kφ → K¬Kφ: negative introspection. If you don't know, you know that you don't. For human beings this is surely false. Most of what I don't know, I don't know that I don't know. Hintikka's *Knowledge and Belief* of 1962 accepted 4 but not 5. S5 is the logic of an idealized agent who has perfect access to the limits of his own information.

**Frames.** S5 is sound and complete for frames whose relation is an *equivalence relation*. Reflexive, transitive and symmetric together give euclidean, and the three facts are short lemmas. Each world's equivalence class is the set of situations the agent cannot tell apart from it, which is exactly the right picture of information. In Lean, the frame condition can be stated with Mathlib's `Equivalence`, and the four soundness lemmas from section 5 assemble into soundness for S5.

**A derivation.** S5 is often axiomatized with T and 5 alone, and B is then a theorem. Here is the derivation, written as a philosopher would read it and a machine would check it.

1. From T, at the formula ¬p: K¬p → ¬p.
2. Contraposing, with the propositional axioms and modus ponens: p → ¬K¬p, which is to say p → ◇p. What is true is possible, in the epistemic sense, since the agent cannot have ruled it out.
3. From 5, at the formula p: ◇p → K◇p.
4. Chaining 2 and 3: p → K◇p.

That last formula is B. In the `Proves` family, it is a term built from `extra` (twice, for the instances of T and 5), the propositional axioms (for the contraposition and the chaining), and `mp`. About a dozen lines once the propositional lemmas are proved. The derivation has an epistemic moral too. If knowledge is factive and the agent has negative introspection, then whatever is true, the agent knows it to be possible. An agent who knows the edges of his own ignorance can never be blindsided, in the sense of having ruled out what actually happens. I'm doubtful that such agents exist, and the derivation shows exactly which axiom to blame.

**Semantically,** the same fact is a three-line proof on equivalence frames. If p holds at w, and w sees v, then by symmetry v sees w, which is a world where p holds, so ◇p holds at v. Since that holds for every v that w sees, K◇p holds at w. The syntactic derivation and the semantic proof meet through soundness and completeness, and Lean checks that they meet.

**Several agents.** For a group of agents one indexes the box, with one relation for each agent, and adds *common knowledge* as the reflexive and transitive closure of the union of their relations. Mathlib has the transitive closure of a relation ready-made. The muddy children puzzle, the standard showcase, becomes a finite model in which an announcement deletes worlds. That move is *public announcement logic*, which I'll mention without building.

## What is in Mathlib, and what must be built

I'll be specific, because claims about libraries go out of date faster than claims about logic.

**Mathlib provides the ingredients, as far as I know.** It has relations and their properties (reflexive, symmetric, transitive, equivalence), transitive and reflexive-transitive closures, `Set`, `Finset` and `Fintype` for finite structures, quotient types, encodings for countable types, and Zorn's lemma. Its model theory covers first-order languages, structures and satisfaction, so the target of the standard translation is there.

**Mathlib does not, to my knowledge, contain a modal logic library.** There is no type of modal formulas, no Kripke semantics, no canonical models and no filtration. These live in separate community projects. The Lean 4 project called Foundation formalizes a range of modal and provability logics with Kripke completeness results. Bruno Bentzen published a Henkin-style completeness proof for S5 in Lean 3. I haven't checked either project's current coverage line by line, so treat this as a pointer, not a citation.

**What must be built from scratch, for the lecture as given:**

- the formula type;
- frames, models and forcing;
- the proof family;
- the soundness lemmas;
- maximal consistent sets and the canonical model;
- the truth lemma;
- the subformula closure and filtration;
- the decision procedure.

I would estimate a few thousand lines in all, most of them in the canonical model and the filtration, and almost none in the semantics, which is the part philosophers argue about.

## Conclusion

I spent many years saying that modality was either quantification or nonsense. The formalization shows it is quantification, and that this was the beginning of the subject, not the end. The box is a bounded quantifier, but the bound, the accessibility relation, carries a whole theory. Axioms fix the shapes of relations. Canonical models show those shapes are forced. Filtration shows that each formula sees only a finite part of any world-structure, so the logic is decidable where first-order logic is not.

C. I. Lewis was right that something was missing from material implication, and Kripke was right about what it was. I was right only about the form of the answer, which is the less important half. It is a pleasure, even at this distance, to watch a machine check the half I got wrong.