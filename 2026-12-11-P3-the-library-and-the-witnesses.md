# III. The Library and the Three Witnesses
### The Alexandrian filter, and Nietzsche's Aristotle, Gödel and Heidegger

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, III of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The filter

Nietzsche's Ninth Lecture takes up a phrase of *The Birth of Tragedy*: "Unsere ganze moderne Welt ist in dem Netz der alexandrinischen Cultur befangen" ("our whole modern world is caught in the net of Alexandrian culture", §18, my rendering). Alexandria was the library, the canon and the grammarians; our networks, he says, are raised on an Alexandrian library, and "if all pupils of the same library resemble one another, that proves the library, not the world."

To formalise it he defines a canon, the list `[0, 1, 2]`, and a fine-tuning step:

```text
def tune (labels : Nat → Bool) (f : Nat → Bool) (x : Nat) : Bool :=
  if x ∈ canon then labels x else f x
```

and proves four theorems: after tuning, any two models agree on the canon; off the canon, tuning changes nothing; a concrete pair agrees on the canon and disagrees everywhere else; and 3 is not in the canon.

Read the definition of `tune` and all four theorems are in front of you. On the canon it returns `labels x`, which does not mention `f`; off the canon it returns `f x`. "Agree on the canon" and "silent off the canon" are the two branches of an `if`. For instance:

```lean
theorem off_canon_by_definition (labels f : Nat → Bool) : tune labels f 3 = f 3 := by
  simp [tune, canon]
```

There is nothing wrong with proving what a definition says; it is how you check that you wrote the definition you meant. The trouble is what the definition assumes. It assumes that fine-tuning is overwriting, and that it has no effect whatever on inputs that are not in the training set. Real training is the opposite: the whole point of fitting on examples is that the fitted function changes elsewhere too. A different, equally simple definition gives the opposite conclusion:

```lean
def tuneGeneralising (labels : Nat → Bool) (_f : Nat → Bool) (x : Nat) : Bool := labels x
theorem generalising_filter_agrees_everywhere (labels f g : Nat → Bool) :
    ∀ x, tuneGeneralising labels f x = tuneGeneralising labels g x := fun _ => rfl
```

Here tuning erases all prior difference, on and off the canon. Neither toy is training. Which one is nearer the truth for a given model is an empirical question, settled by measuring off-canon behaviour. So the Lean has not shown that "what converges there may diverge as far as it likes elsewhere." It has shown that it *may*, under one assumption, and that it may not, under another.

The advice Nietzsche draws, though, I endorse without reservation: "ask who bred them and on what canon; test them off the canon." The dull part of empiricism is to test on data the system has not seen, and the dull part is the important part. He did not need a theorem for it, and the theorem he gives does not strengthen it.

## 2. Aristotle

Nietzsche is generous to Aristotle, and fair. He praises him for having shown, in the earlier round, that the first Lean structure for the Third Man was unsatisfiable, so that its theorems held vacuously, and he took the lesson as a rule: every structure in his course has a witness. That is a good rule, and his file keeps it.

Where they part, Nietzsche says the concept is "a congealed metaphor", against Aristotle's charge that Plato talks emptily in poetic metaphors (*Met.* A.9, as Nietzsche quotes it). I think Aristotle has the better of this. If every concept is a forgotten metaphor, then "metaphor" is one too, and the thesis loses the contrast it needs. The useful distinction is between metaphors you can cash, by saying in literal terms what is being claimed, and metaphors you cannot. "Participation" was, as Aristotle saw, of the second kind. "Gram matrix" is of the first. That is why the *Archytas* is better than the *Parmenides* in one respect: its "likeness" has a definition.

His other point against Aristotle is the best paragraph in the lecture: "The primary substance of the machine is not the horse; it is the *archive*." That is true and important, and it is an empirical claim. It says where the evidence must be looked for.

## 3. Gödel

On Gödel I disagree most. Nietzsche honours him for refusing to treat the convergence of devices as Platonism, and I join in that. But then he writes: "Gödel found the limit — and painted a heaven on the far side. I find the same limit and see art on the far side."

Gödel's first incompleteness theorem says that a consistent, effectively axiomatised system containing enough arithmetic has a sentence it neither proves nor refutes. It is a theorem of mathematics, and it is no more about heaven or art than the irrationality of the square root of two is. Gödel drew Platonist conclusions from it, and argued for them separately, in philosophical papers; the theorem does not contain them. Nietzsche's alternative, "every system that takes itself for the whole breaks on its own limit", is not a consequence of it either. The theorem is about formal systems and provability, not about systems in general, and a system that is incomplete has not broken. Arithmetic has been incomplete since 1931 and the multiplication tables still work.

I should know about limits that are drawn too widely. *Principia* was meant to secure the foundations; it did not, partly because the axiom of reducibility was not a truth of logic, and partly because what Gödel proved showed no such system could be complete. I was wrong in my confidence. But the lesson I took was a narrow one about formal systems, and the narrowness is what makes it true.

On the facts I have one more caveat. Nietzsche quotes Gödel's 1944 essay on my mathematical logic, saying that assuming classes and concepts as real objects is "quite as legitimate as the assumption of physical bodies" (Schilpp, ed., *The Philosophy of Bertrand Russell*, 1944, p. 137). I give that quotation as Nietzsche's lecture gives it. I have not opened the Schilpp page this session.

## 4. Heidegger

Here Nietzsche is at his sharpest, and I agree with more of him than I expected to. Heidegger, he says, put a destining of Being behind the technical world and waited piously for "the saving power". Nietzsche answers: "Behind enframing I see no destining but *posits of value*: particular men with particular needs who collect particular pictures and minimize particular losses." I should put it less dramatically: behind the data sets there are decisions, and the decisions have names and dates. But it is the same point, and a correct one: an impersonal story about Being relieves particular people of responsibility for what they chose. And he closes with a complaint I can share: Heidegger "closed his treatise with the piety of thinking. I close mine with a test that one can pass or fail." Whether Nietzsche's test is one that can be failed is the subject of the next lecture.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-essays/blob/main/reference/lean/NietzschePlatoReplyCheck.lean): `off_canon_by_definition` (axioms reported: `propext`, `Classical.choice`, `Quot.sound`, the same three that Nietzsche's own filter theorems report) and `generalising_filter_agrees_everywhere` (no axioms). Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Sixth to Ninth Lectures. F. Nietzsche, *Die Geburt der Tragödie*, §18, Project Gutenberg eBook #7206.
