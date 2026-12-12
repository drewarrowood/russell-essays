# I. The Writing That Keeps Silent
### The *Phaedrus*, the frozen score, and a cycle of three tragedians

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, I of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. What Nietzsche says

Nietzsche's Second Lecture rests on a passage of the *Phaedrus* that the *Archytas* quotes at its opening: a written speech, if you question it, "signifies one single thing, always the same" (*Phdr.* 275d, in the Plato likeness's translation in the [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), opening frame). From this he draws a bold equation: "Gentlemen, what is a trained network? It is the most perfect writing there ever was." A frozen set of weights answers every question from the same standing stock; the living conversation of the Academy, by contrast, "was a contest; it changed the rank of reasons with the hour, with the opponent, with the body of the speaker." Then: "A standing table of similarities cannot represent that. I calculate it."

That is the right thing to do. If you say a thing cannot be represented, the honest course is to say what representing would be and show that it fails. Let us see what he calculated.

## 2. The first theorem: a score is not a cycle

Nietzsche defines three contestants and a relation `besiegt` ("beats") in which Aeschylus beats Euripides, Euripides beats Socrates, and Socrates beats Aeschylus. A "frozen kernel" is a function `s` giving each contestant one number, with `x` beating `y` when `s y < s x`. His theorem `frozen_kernel_loses_agon` says that no such `s` reproduces `besiegt`. His proof takes the three instances and hands `omega` the impossible chain `s E < s A`, `s S < s E`, `s A < s S`.

This is correct, and it is not trivial in the bad sense. It is the oldest fact in the theory of voting: a relation with a cycle in it cannot be the order induced by any numerical scale, because "less than" on numbers is transitive. Nietzsche puts it well: "One number per contestant forces transitivity; the agon is not transitive."

But notice what the theorem is about. It is about *one number per contestant*. Is a trained network, or a book, one number per contestant? Neither is. A book can contain the sentence "Aeschylus beats Euripides, Euripides beats Socrates, Socrates beats Aeschylus", and then it represents the cycle perfectly well. So can a frozen table of nine entries. Here is the check, using his own definition of `besiegt`:

```lean
theorem frozen_table_keeps_agon : ∃ K : Kaempfer → Kaempfer → Bool, ∀ x y, K x y = besiegt x y :=
  ⟨besiegt, fun _ _ => rfl⟩
```

The proof is `rfl`, which is to say the theorem is nothing at all: the relation is its own table. That is the point. "Frozen" was never the trouble; *one-dimensional* was. A network is not a ranking of things by a single number. It computes a function of pairs, or of whole prompts, and a function of pairs has no difficulty with cycles. The theorem shows that the agon is not a league table. It does not show that a writing cannot record it.

## 3. The second theorem: the hour that the writing was not told

The second theorem, `writing_cannot_answer_twice`, is meant to carry the *Phaedrus* "in one line." Nietzsche defines a "living judgement" `lebendig` that depends on the hour, `morgen` or `abend`, and proves that no function `K` of the two contestants alone agrees with it at every hour.

Again the theorem is true, and again the work is done by the type. `K` has the type `Kaempfer → Kaempfer → Bool`: it is not *allowed* to see the hour. Of course a judge who is never told whether it is morning or evening cannot answer differently at morning and evening. Give the writing the hour as one more argument, which is what a prompt does for a language model, and the impossibility disappears:

```lean
theorem writing_given_the_hour :
    ∃ K : Stunde → Kaempfer → Kaempfer → Bool, ∀ t x y, lebendig t x y = K t x y :=
  ⟨lebendig, fun _ _ _ => rfl⟩
```

So the theorem says: a function that ignores the context cannot depend on the context. That is a tautology in the precise sense, true in virtue of the type assigned. The philosophical claim, that writing cannot answer twice, has been put into the type of `K`, and the theorem then takes it out again. Formalising a premise as a type does not prove the premise.

There is a second oddity, which I report because I would want it reported of me. Look at the last clause of his definition:

```text
def lebendig : Stunde → Kaempfer → Kaempfer → Bool
  | .morgen, .sokrates, .aischylos => true
  | .abend,  .aischylos, .sokrates => true
  | _, x, y => besiegt x y && false
```

`besiegt x y && false` is `false` whatever `besiegt` says. The "living judgement" contains the agon only to multiply it by nought. At every hour it says that Aeschylus does *not* beat Euripides, though the agon says he does:

```lean
theorem lebendig_ignores_besiegt (t : Stunde) :
    lebendig t .aischylos .euripides = false ∧ besiegt .aischylos .euripides = true := by
  cases t <;> decide
```

So the living conversation, as formalised, is not a richer version of the contest; it is a different relation with two true entries, chosen so that the hour matters. Nothing is wrong with the proof. What is wrong is the label.

## 4. The cycle in the prose and the cycle in the code

One more small thing, of the kind Nietzsche the philologist would catch in anyone else. In the code, Socrates beats Aeschylus. In the last lecture, the prose praises "their ever-new circles of victory — Aeschylus over Socrates over Euripides over Aeschylus." That is the formalised cycle run backwards: every victory in the prose is a defeat in `besiegt`. Theorem `frozen_kernel_loses_agon` survives the reversal, because any three-cycle has no ranking. That is just what tells us that the names did no work. You could relabel the contestants Tom, Dick and Harry, or reverse every arrow, and the theorem would be the same theorem. When a theorem is indifferent to whether Aeschylus defeats Socrates or Socrates defeats Aeschylus, it cannot be the proof of a thesis about tragedy and Socratism.

## 5. What is right in it

I do not want to be merely clever at his expense. There is a real point under the theorems, and it is Plato's before it is Nietzsche's: a text cannot be cross-examined. You cannot ask a book what it meant by a word and get a new answer. Whether a language model is in that position is an empirical question, and an interesting one: a model will answer a follow-up question, but it may answer it from the same habits that produced the first error, so that its second answer is not independent of its first. I measured something like that in [Lecture VI of *Looking Inside*](../redundancy-and-persuasion/), where restating an item did not make a judge's errors independent. That is the *Phaedrus* worry in a form that can fail. "A table of similarities cannot represent a cycle" is not.

My verdict on the lecture: one true theorem (a ranking cannot hold a cycle), wrongly applied to writing; one theorem true by the type of its function; and a valuable old worry that the formalism did not reach.

**Lean for this lecture.** The three checks are in [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-essays/blob/main/reference/lean/NietzschePlatoReplyCheck.lean) with Nietzsche's definitions copied verbatim. Lean 4.36.0, exit 0, no `sorry`; `#print axioms` reports `propext` for each of the three, and nothing else.

**Sources.** Nietzsche likeness, [*Introduction to the Study of the "Archytas"*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Second and Tenth Lectures and Appendix (v2.0, 11 December 2026). Plato likeness, [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), §0, quoting *Phaedrus* 275d.
