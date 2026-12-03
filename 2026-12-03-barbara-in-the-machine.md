# Barbara in the Machine
### Aristotle's syllogistic, and what becomes of it in Lean

*A talk by Bertrand Russell*

I'll start with a confession, since that's the honest way to begin a lecture on logic. I was asked to discuss my 1903 judgement that the syllogism is a "decrepit" framework. I went back to *The Principles of Mathematics* to find the word, and it isn't there. What I wrote in Chapter II, §11, was milder and in some ways more damaging. The syllogism "in all its figures belongs to Symbolic Logic," I said, "and would be the whole subject if all deduction were syllogistic, as the scholastic tradition supposed. It is from the recognition of asyllogistic inferences that modern Symbolic Logic, from Leibniz onward, has derived the motive to progress." In §434 I added that in Kant's day "the syllogism still remained the one type of formally correct reasoning; and the syllogism was certainly inadequate for mathematics."

So the word "decrepit" belongs to the legend, not to the book. I did hold the opinion it summarises, and later in life I expressed it with less restraint than it deserved. Tonight I want to test that opinion rather than recite it. The fairest test I know is to take Aristotle's system and rebuild it, piece by piece, in a modern proof assistant. Lean is a program that checks every step of a proof and accepts nothing on trust. If the syllogism is decrepit, the rebuilding will show where it creaks. If it isn't, the rebuilding will show me where I was unjust.

## I. The four forms

Aristotle's logic, in the *Prior Analytics*, deals with one kind of sentence: a subject term and a predicate term joined by a copula, carrying a quantity and a quality. The quantity is universal or particular, and the quality is affirmative or negative. Two times two gives four forms. The medieval logicians named them with vowels, from *affirmo* and *nego*:

- **A**, the universal affirmative: Every S is P.
- **E**, the universal negative: No S is P.
- **I**, the particular affirmative: Some S is P.
- **O**, the particular negative: Some S is not P.

Notice first what is absent. There are no relations, so "Socrates is taller than Plato" has no proper home. There are no individual names in the system as Aristotle built it, so "Socrates is mortal" sits uneasily inside it. There are no nested quantifiers, so "every number has a successor" cannot be said at all. A logic of four sentence forms, each linking exactly two general terms, is a very small logic. I'll return to what that smallness costs. For now, I only note that it is also what makes the system tractable.

The forms are related to one another, and the traditional diagram for those relations is the square of opposition. Aristotle gives the main relations in *De Interpretatione*. The diagram itself, with its corners and diagonals, comes later, through Apuleius and Boethius. A and O sit at opposite corners and are contradictories: exactly one of them is true. So are E and I. A and E are contraries: they cannot both be true, though both may be false. I and O are subcontraries: they cannot both be false. And A implies I, and E implies O, which is subalternation, running down each side of the square.

Keep subalternation in mind, because it is where the trouble lives. "Every S is P, therefore some S is P" sounds harmless. Now let S be "unicorn". Every unicorn is a horse, therefore some unicorn is a horse. The conclusion asserts that a unicorn exists, and the premise asserted nothing of the kind, or at least we no longer think it did. That gap is the doctrine of existential import, and the whole evening turns on it.

## II. Figures and moods

A syllogism has two premises and a conclusion, using three terms. The conclusion's subject is the minor term, S. Its predicate is the major term, P. The middle term, M, appears in both premises and drops out of the conclusion. Where the middle term stands decides the figure.

In the first figure, M is the subject of the major premise and the predicate of the minor: M–P, S–M, therefore S–P. In the second figure, M is predicate in both premises. In the third, it is subject in both. A fourth figure, with the first figure's positions reversed, is not in Aristotle. Later tradition attributed it to Galen, on evidence I wouldn't put much weight on.

A mood is a choice of A, E, I or O for each of the three sentences. The medieval mnemonic gives the valid ones names whose vowels spell out the forms. Four of them are first-figure moods:

- **Barbara**: Every M is P; every S is M; therefore every S is P.
- **Celarent**: No M is P; every S is M; therefore no S is P.
- **Darii**: Every M is P; some S is M; therefore some S is P.
- **Ferio**: No M is P; some S is M; therefore some S is not P.

Aristotle calls these four *perfect*. By that he means their validity is evident on inspection and needs nothing added to make the necessity plain. If the whole of M lies inside P, and the whole of S lies inside M, you can see that S lies inside P. You don't infer it; you see it. In the second figure he recognises four moods (Cesare, Camestres, Festino, Baroco), and in the third six (Darapti, Felapton, Disamis, Datisi, Bocardo, Ferison). That makes fourteen in all. He calls these *imperfect*. They are valid, but their validity must be shown.

## III. Making the imperfect perfect

How does one show it? Aristotle has three methods, and they are the most interesting part of the system, because here he does what we would now call metatheory. He is proving things *about* syllogisms, not merely using them.

The first method is **conversion**. Some forms can have their terms swapped without loss. "No S is P" converts simply to "No P is S", and "Some S is P" to "Some P is S". "Every S is P" converts only *per accidens*, that is, by limitation, to "Some P is S". Take Cesare: No P is M; every S is M; therefore no S is P. Convert the first premise to "No M is P" and you have Celarent, which is perfect. The medieval names encode the recipe. The first letter says which first-figure mood you'll reach: Cesare goes to Celarent and Festino to Ferio. An *s* after a vowel says to convert that sentence simply, a *p* says to convert it per accidens, and an *m* says to swap the premises. The words are a small program written in Latin syllables. I don't say that to be quaint. It is literally true, and the scholastics would have understood the point at once.

The second method is **proof by the impossible**, which Aristotle uses where conversion fails. Baroco runs: Every P is M; some S is not M; therefore some S is not P. Neither premise converts usefully. So suppose the conclusion false. Then its contradictory, every S is P, holds. Join that to the first premise, every P is M, and Barbara gives every S is M. But that contradicts the second premise, some S is not M. So the supposition fails, and the conclusion stands. Bocardo, in the third figure, gets the same treatment. The *c* in their names marks it.

The third method is **ecthesis**, "setting out", and it is the most philosophically suggestive of the three. To show that "Some S is P" converts, Aristotle in effect says: take one of the S's that is P, call it N; then N is both S and P, so some P is S. He uses the same device as an alternative proof for some third-figure moods. Scholars still argue over what he took himself to be doing. Some read the N as a singular term, some as a term picking out part of S. I'll say only this. Ecthesis is the ancestor of what logicians now call existential instantiation: from "something is F", you name an arbitrary such thing and reason about it. We'll meet it again in Lean, where it turns out to be the most natural step in the world.

Aristotle goes further. In *Prior Analytics* A7 he notes that Darii and Ferio can themselves be reduced, by proof by the impossible through the second figure, so that every valid mood rests ultimately on Barbara and Celarent alone. That is a reduction of a deductive system to a small set of primitive rules, carried out more than two thousand years before Hilbert made such things a profession. Whatever I said in 1903, I did not say that Aristotle was a fool. If I implied it, I withdraw it.

## IV. Existential import, and the quarrel it caused

Now the gap. Consider Darapti, in the third figure: every M is P; every M is S; therefore some S is P. Aristotle accepts it. Modern logic does not, unless something is added. Let M be "round square". Every round square is round; every round square is square; therefore something square is round. The premises are true on the modern reading, because a universal sentence about nothing is vacuously true. The conclusion is false.

Who is right? The question is badly put. Aristotle and the modern logician mean different things by "every". On the modern reading, "Every S is P" says that nothing is S without being P, which is true when nothing is S at all. On Aristotle's reading, as most commentators take it, the terms of a syllogism are assumed to stand for something. He never states this as an axiom. It is a presupposition of the subject matter: he was thinking about animals, men and planets, not about chimeras. Given the presupposition, Darapti is valid, subalternation is valid, and the whole square stands.

The medieval logicians were cleverer about this than they are usually given credit for. On the reading Terence Parsons has drawn out of the texts, the common scholastic view was that an affirmative sentence with an empty subject term is false and a negative one is true. "Every chimera is an animal" is false, because there are no chimeras to be animals. "Some chimera is not an animal" is true, for the same reason. On that reading the O form carries no existential import at all, while A and I do. Check the square. A and O remain contradictories, since when S is empty A is false and O is true. Subalternation holds, because if A is true then S is non-empty and I follows. The square survives intact even with empty terms, at the price of reading "some S is not P" a little strangely. Whether this was the dominant view in every century I won't swear to. It was a serious view, held by serious men, and it shows that "the traditional square is simply wrong" is a lazy verdict.

I must confess an interest here, because empty terms are my own old territory. In 1905 I argued that "the present King of France is bald" is not about a non-entity. It says that there is exactly one King of France, and that he is bald. Since there is no such king, the sentence is false. That treatment of definite descriptions is a cousin of the medieval treatment of empty affirmatives: the affirmative sentence carries an existence claim, and fails when the claim fails. I did not notice the kinship at the time. I was too busy being modern.

## V. Building it in Lean

Now to the machine. Lean is a proof assistant built on a type theory. Its users write definitions and theorems, and a small trusted program called the kernel checks that every proof is correct. I want to do four things in it: describe the syntax of Aristotle's sentences, give them a meaning, state what validity is, and prove that the moods are valid.

**The syntax.** First, terms. For a general theory we can let terms be any type at all, say a type of letters. Then sentences, as an inductive type with exactly four constructors:

```lean
inductive Cat (T : Type) where
  | A : T → T → Cat T   -- every S is P
  | E : T → T → Cat T   -- no S is P
  | I : T → T → Cat T   -- some S is P
  | O : T → T → Cat T   -- some S is not P
```

That is the entire grammar. An inductive type in Lean is a closed list of ways of building things, and nothing else counts as a sentence. Aristotle would have approved. He too thought there were exactly four ways to make a categorical assertion.

**The semantics.** Next, a model. A model consists of a domain, a type of individuals, and for each term a property saying which individuals fall under it. That is the membership relation, written out:

```lean
structure Model (T : Type) where
  D   : Type
  ext : T → D → Prop
```

Then we say what it is for a sentence to hold in a model, one clause per form:

```lean
def holds (M : Model T) : Cat T → Prop
  | .A s p => ∀ x, M.ext s x → M.ext p x
  | .E s p => ∀ x, M.ext s x → ¬ M.ext p x
  | .I s p => ∃ x, M.ext s x ∧ M.ext p x
  | .O s p => ∃ x, M.ext s x ∧ ¬ M.ext p x
```

These are the modern readings. The universals are vacuously true of empty terms, and so far nothing about existential import has been said.

**Validity.** An argument is valid when every model that makes the premises true makes the conclusion true. In Lean that is a definition like any other:

```lean
def Valid (prem : List (Cat T)) (concl : Cat T) : Prop :=
  ∀ M : Model T, (∀ φ ∈ prem, holds M φ) → holds M concl
```

Notice what has happened. Aristotle's "necessity", the sense in which the conclusion follows of necessity, has been replaced by a universal quantifier over models. That is Tarski's idea of consequence, not Aristotle's, and the substitution is the first thing to watch. I'll come back to it.

**The perfect moods.** Barbara now has a three-line proof. Given a model, suppose every M is P and every S is M. Take any individual x that is S. Then it is M, and so it is P. In Lean the proof is essentially a function: it takes the evidence that x is S and passes it through the two premises in turn. I find it rather moving that Aristotle's claim that Barbara is "evident" corresponds so exactly to the fact that its proof is nothing but function composition. The perfect syllogism is the one whose proof is the simplest possible program.

Darii shows ecthesis at work. The premise "some S is M" is, in Lean, a pair: a witness x and evidence that x is S and M. To prove Darii we unpack the pair, name the witness, and show it is S and P. That unpacking is exactly Aristotle's "setting out": take one of them, call it N. Ecthesis, which puzzled commentators for centuries, is in Lean the most ordinary move there is, since to use an existential you name its witness. Celarent and Ferio go the same way, with a negation threaded through.

**The imperfect moods.** Here something instructive happens. Every one of Aristotle's fourteen moods except Darapti and Felapton has a *direct* semantic proof, and those proofs need no classical logic. Take Baroco. We have a witness x that is S and not M. If x were P, it would be M, by the first premise, which is a contradiction. So x is not P, and x is our witness for "some S is not P". That proof is constructive. It nowhere uses the law of excluded middle.

Aristotle's own proof of Baroco is different. He assumes the conclusion false, derives a contradiction, and concludes that the conclusion is true. To go from "it is not the case that no S fails to be P" to "some S is not P" is to eliminate a double negation, and that step requires classical logic. In Lean one would write it with the classical axioms, and the system would record that one has done so. So Aristotle's *metatheory*, his method of reduction, is classical, while the moods themselves, checked against the models, are not. I didn't expect that when I began, and I think it is the most useful thing the exercise has shown me.

**Existential import.** Darapti and Felapton will not prove. Lean is right to refuse them, and we can show why. The empty model, a domain with nothing in it, or a model where M is empty, makes their premises true and their conclusions false. A refutation in Lean is a theorem too: one builds the countermodel and proves the premises hold and the conclusion fails.

To recover Aristotle we have to make his presupposition explicit. The simplest way is to restrict validity to models where every term has something under it:

```lean
def ValidAr (prem : List (Cat T)) (concl : Cat T) : Prop :=
  ∀ M : Model T, (∀ t, ∃ x, M.ext t x) →
    (∀ φ ∈ prem, holds M φ) → holds M concl
```

With that hypothesis, Darapti proves at once. Take a witness for M, which exists by the new hypothesis. It is P by one premise and S by the other, and so some S is P. Subalternation proves too. The alternative is the medieval route: change the clauses for A and I so that they assert existence, and leave O without it. That is a different model of the square, and Lean will check it just as happily. The machine doesn't settle which reading Aristotle intended. It forces you to say which one you mean, and that is already a gain.

**Where Lean exceeds Aristotle.** Lean's standard library and its large mathematical library, Mathlib, are built with three axioms beyond the core type theory. They are propositional extensionality, the soundness of quotients, and a strong axiom of choice, from which excluded middle follows. Aristotle needed none of the three for his moods. He needed excluded middle only for proof by the impossible, and he stated it in *Metaphysics* Gamma as a principle about being, not as an axiom of a calculus. He needed choice not at all: picking one witness from one non-empty term is ordinary existential reasoning, not choice in the set theorist's sense. And Lean's underlying type theory, with its hierarchy of universes and its dependent types, is vastly stronger than anything the syllogistic calls for. Using it to verify Barbara is like hiring a cathedral to keep the rain off a bicycle. It works, and the proportions are absurd.

There is a further point, and in fairness to Aristotle it should be made. Syllogistic validity is decidable: there is a mechanical procedure that settles, for any argument in the system, whether it is valid. That is because the system is a fragment of monadic logic, the logic of one-place predicates. An invalid argument always has a small countermodel. So in principle one can check every mood mechanically, by searching models of a bounded size, without any proof at all. Full first-order logic, the logic I championed, has no such procedure, as Church and Turing showed in 1936. The decrepit system has a virtue the modern one lacks: every question you can ask in it has an answer you can compute.

## VI. What is gained and what is lost

I promised to say what the translation gains and what it loses.

**The gains.** The first is that everything hidden is now explicit. Aristotle's presupposition of non-empty terms, which hid inside his subject matter for two thousand years, becomes a hypothesis you can point to in the statement of a theorem. The machine can't run on an unstated assumption, and so the assumption must be written down. If philosophy has any single duty, it is that one, and the machine does it without being asked.

The second gain is that the distinction between object language and metatheory is forced on us. Aristotle's reductions were proofs about the system, and in Lean they become theorems about the type of sentences. One can prove, for instance, that applying the conversion rules and proof by the impossible to the fourteen moods brings each one to Barbara or Celarent. Then one can see precisely which steps use classical reasoning and which don't. That is a result Aristotle could not have stated, because he had no separate language in which to state it.

The third gain is the one I care about most: it corrects the record, including my own. Łukasiewicz, in his 1951 book on Aristotle's syllogistic, treated the moods as conditional propositions, "if every M is P and every S is M, then every S is P", and axiomatised the system on that basis. Corcoran and Smiley, in the early 1970s, argued that Aristotle meant the moods as rules of inference, not as propositions. On that reading the *Prior Analytics* is a natural deduction system, a system of proof by rules rather than axioms, with a soundness theorem in all but name. The Lean rendering supports Corcoran and Smiley rather than Łukasiewicz. The perfect moods behave exactly like primitive rules, and the reductions behave exactly like derivations. It also supports them against me. I wrote of the syllogism as though it were a stock of truths to be memorised. It was, in fact, the first deductive system anyone built and studied, and Aristotle studied it as a system.

**The losses.** The first is necessity. When Aristotle says the conclusion follows "of necessity", he means something about the terms themselves: their natures, what they are. When we say the conclusion holds in every model, we mean something about all possible interpretations of meaningless letters. These are not the same claim. The model-theoretic notion is clearer, and I prefer it. But it is a substitute, not a translation, and it would be a fog of its own kind to pretend that the substitution is free. One should say: we have replaced his necessity with ours, and here is what ours is.

The second loss is the terms themselves. In Lean a term is a letter, and the model can make it mean anything at all. For Aristotle, terms were not arbitrary. The middle term in a scientific demonstration was supposed to give the *cause*, the reason why. "Every planet is near; everything near does not twinkle; therefore every planet does not twinkle" is, for Aristotle, a better syllogism when the middle term explains rather than merely connects. Formal validity can't see that difference. In 1903 I thought that was the syllogism's weakness. I now think it shows that the syllogism was meant to do more than formal logic does, and that we have kept only the part we know how to check.

The third loss is the one I was right about, and I won't give it up. The system has no relations. "A horse is an animal, therefore the head of a horse is the head of an animal" is a valid inference that the syllogism can't express, as De Morgan pointed out. Mathematics is made almost entirely of relations: order, magnitude, function, correspondence. A logic without relations can't carry mathematics, and in 1903 that was the point that mattered to me. In §434 I put the matter as I still would: the syllogism "was certainly inadequate for mathematics," and modern logic is "enriched by several forms of reasoning not reducible to the syllogism." That claim stands. Lean shows it plainly. To state Barbara takes four lines. To state that every natural number has a successor takes a type theory the syllogistic could not begin to hold.

There is one more point from that book which the machine confirms. I said there that the "syllogism in Barbara has two forms, usually confounded": "Socrates is a man, and therefore mortal," and "Greeks are men, and therefore mortal." The first is about an individual's membership in a class. The second is about one class contained in another. Peano had the merit of separating them, and I called the difference "exceedingly fundamental." In Lean they are visibly different things. One applies a property to an individual, and the other composes two inclusions. Aristotle's system, which has no individual names, really has only the second. The schoolroom example of the syllogism, Socrates and his mortality, is not an Aristotelian syllogism at all. It took Peano to see that, and it takes Lean about a minute to make anyone see it.

## Conclusion

So, was the syllogism decrepit? I didn't use that word in 1903, and I'm glad of it, because it would have been wrong. The syllogism was incomplete, not decayed. It was the right logic for a world of kinds and members, and the wrong logic for a world of relations and functions. Its author knew more about its structure than his disciples did, and on the question of existential import the scholastics understood its weak point better than some of its modern critics.

What I said that was true is narrower. Deduction is not all syllogistic, mathematics needs relations, and the hope of resting knowledge on four sentence forms had to be given up. Kant thought logic had made no progress since Aristotle and needed none. He was wrong, and the progress came from exactly the inferences the syllogism could not express.

A proof assistant is a good test of these claims because it has no reverence and no contempt. It checks Barbara as readily as it checks the prime number theorem. It refuses Darapti until you tell it what you are assuming. It notes, without comment, that Aristotle's reductions use a law his moods do not need. If philosophy could learn one habit from it, I would choose that one: to state what you assume, at the point where you assume it, in a form that someone else can check. Aristotle did more of that than I gave him credit for. I hope I have now done a little of it myself.

Thank you.