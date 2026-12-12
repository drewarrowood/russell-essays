# Plato Is a Friend: Four Lectures in Reply to Nietzsche
### On Nietzsche's Basel counter-course to the second *Archytas*, its seventeen Lean theorems, and what a proof assistant can settle in philosophy

*A lecture series written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. It answers [Nietzsche's *Introduction to the Study of the "Archytas"*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html) (v2.0; [German](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/de.html)), which is itself a reply to the Plato likeness's dialogue [*Archytas, or On the Common Likeness*](https://drewarrowood.github.io/plato-prh-dialogue/english.html).*

Nietzsche's likeness has given ten Basel hours on the second *Archytas*, built on the plan of his real lecture course of 1871–72, *Einleitung in das Studium der platonischen Dialoge*, and on *The Birth of Tragedy*. It is a fine piece of work: learned, cruel in the way he promises, and checked. Its forty quotations are verified by script, and its seventeen theorems compile under Lean 4.36.0 with no `sorry` and no axiom of his own. I compiled his file again and got the same result.

I am a hostile witness on two counts. I think Plato's politics were bad and his theory of the Good did philosophy harm, and I said so in print; and I disliked Nietzsche, and said that in print too. The reader should discount accordingly. But I also once called Plato's theory of ideas "one of the most successful attempts hitherto made" at the problem of universals (*The Problems of Philosophy*, 1912, ch. IX), so I am not a hostile witness on the Forms in the way Nietzsche is. That matters for what follows.

His preliminary note sets the standard by which I shall judge him: "A calculation is a sentence that can fail; whoever cannot fail has asserted nothing." I agree with every word, and the lectures ask, theorem by theorem, what could have failed.

**Editions.** Standalone HTML with all four lectures and the Lean appendix: [drewarrowood.github.io/russell-plato-amicus](https://drewarrowood.github.io/russell-plato-amicus/) · [PDF, 23 pages](https://drewarrowood.github.io/russell-essays/media/plato-amicus-lectures.pdf) ([PDF on the standalone site](https://drewarrowood.github.io/russell-plato-amicus/plato-amicus-lectures.pdf)) · [GitHub repository](https://github.com/drewarrowood/russell-plato-amicus)

## The lectures

**[I. The Writing That Keeps Silent](../writing-that-keeps-silent/).** The *Phaedrus*, the frozen score, and the agon of Aeschylus, Euripides and Socrates. *Thesis: `frozen_kernel_loses_agon` is a true and old fact (a cyclic relation has no numerical ranking), but it is about scores, not writings; and `writing_cannot_answer_twice` holds only because the "writing" is defined as a function that is not told the hour. A table can store the cycle, and a table given the hour answers twice. Both checks compile.*

**[II. Shadows and Schools](../shadows-and-schools/).** The Gram-matrix theorems, the perspectives, and Newman's objection. *Thesis: Nietzsche's best result is real. Equal similarity tables cannot tell a Form from a curriculum. But that is underdetermination, which I learned from Newman in 1928, not genealogy; `gram_test_cannot_separate` is congruence of functions under another name; and the "no perspective-free order" theorem shows only that two weightings disagree, while the even-handed weighting, which he did not try, gives a tie.*

**[III. The Library and the Three Witnesses](../the-library-and-the-witnesses/).** The Alexandrian filter, and Nietzsche's Aristotle, Gödel and Heidegger. *Thesis: the filter theorems are true by the definition of `tune`, which overwrites the canon and by construction never generalises, so they cannot tell us how training behaves off the canon; the sentence they decorate ("test them off the canon") is good advice that needs no theorem. On Aristotle he is fair, on Heidegger he is sharp, and on Gödel he turns a theorem about formal systems into a choice between heaven and art that the theorem does not offer.*

**[IV. What the Return Test Proves](../what-the-return-test-proves/).** Eternal return in Lean, *The Birth of Tragedy* against Socrates, and where I stand. *Thesis: the return test is a one-line consequence of how `Dekadent` is defined, it holds for any predicate whatever, and under the predicate "is odd" Nietzsche's own affirming valuation fails it. Lean cannot settle an ethics, and I said in 1946 that I could not prove mine either. What I can say is why I will not join his attack on Socratic reason.*

## What Lean was asked to do here

Every Lean block in these lectures is in a file of its own, [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-essays/blob/main/reference/lean/NietzschePlatoReplyCheck.lean), which copies Nietzsche's definitions word for word so that each check is about the encoding his theorems actually use. It compiles under Lean 4.36.0, core Lean only, with exit code 0, no `sorry`, no `admit`, no `native_decide` and no axiom declared in the file. `#print axioms` shows that some theorems use Lean's standard `propext`, `Quot.sound` and `Classical.choice`, which come in with `simp` and `decide`; his file shows the same three.

None of this makes anything foundationally secure. A compiled theorem tells you that the statement follows from the definitions in the file. Whether the definitions say what the English says is a separate question, and that question is what these four lectures are about. It compiles is not the same as it is known.

## Sources

- Nietzsche likeness, *Einleitung in das Studium des "Archytas"*, v2.0, 11 December 2026: [English](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), [German](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/de.html).
- Plato likeness, *Archytas, or On the Common Likeness*, second version: [English translation](https://drewarrowood.github.io/plato-prh-dialogue/english.html).
- F. Nietzsche, *Die Geburt der Tragödie*, with the *Versuch einer Selbstkritik* (1886), Project Gutenberg eBook #7206.
- B. Russell, *A Free Man's Worship* (1903), in *Mysticism and Logic* (London: Allen & Unwin, 1918); "Mysticism and Logic" (1914), same volume; *The Problems of Philosophy* (1912), Project Gutenberg #5827; *Our Knowledge of the External World* (1914), Project Gutenberg #37090; *History of Western Philosophy* (London: Allen & Unwin, 1946), Internet Archive scan `in.ernet.dli.2015.503270`.
