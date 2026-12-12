# II. Shadows and Schools
### The Gram-matrix theorems, the perspectives, and Newman's objection

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, II of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The best result in the course

In his Fourth Lecture Nietzsche goes, as he says, "further than Gödel." The *Archytas* had shown, with a quarter-turn in the plane, that two representations related by a rotation have the same table of inner products, so that whoever sees only the similarities cannot tell which object casts the shadows. Nietzsche wants more: "I want to show that the table cannot even tell an original from *no original at all*."

He builds two models of three things. In `platon`, each thing is the image of a Form, a vector in a two-dimensional space. In `alexandria`, there is no Form: each thing has an index in a curriculum (7, 3, 11), and a trained lookup table sends indices into a three-dimensional space. Theorem `zuechtung_mimics_eidos` checks, by cases on all nine pairs, that the two Gram matrices are equal; `histories_differ` checks that the two models really are built differently; and `gram_test_cannot_separate` concludes that every test which reads only the Gram matrix gives the same verdict for both.

This is the most valuable thing in the course, and I want to say plainly that it is right. If the "Platonic Representation Hypothesis" is evidenced only by agreement between similarity structures, then that evidence is equally well explained by a shared origin in the world and by a shared origin in the training data. Nietzsche's sentence is good: "Convergence of Gram matrices is exactly as compatible with the εἶδος as with a shared curriculum."

## 2. What kind of fact it is

But we should know what kind of truth we have. It is not a discovery of genealogy. It is a fact about *structure*, and an old one; I learned it, to my cost, in 1928.

In *The Analysis of Matter* (1927) I argued that of the physical world we know only its structure. Max Newman pointed out that a claim of pure structure says almost nothing, because any collection with enough members can be given relations with any structure you like. I accepted the objection and have discussed it in [Lecture VII of *Looking Inside*](../what-would-change-my-mind/), where I quote my letter to him and say what source I quote it from. Nietzsche's Gram theorem is a small instance of the same point: the Gram matrix is a structural invariant, and two quite different realisations can share it. The `alexandria` model sends its three things to vectors whose first coordinate is always 0, which is to say it is the `platon` model placed in a larger room. The "different substrate" is a copy of the same plane.

So the right conclusion is the one Newman taught me: if you want to say what the shared structure is *of*, you must name some relation fixed independently of the agreement, such as a causal link to particular objects, or to particular data. That is a positive programme, and it can fail. Nietzsche draws a different conclusion, "One must be a very pious man to think first of the sun here", which is a judgment of probability, and a fair one, but not something the theorem shows. The theorem shows that the two hypotheses are tied on this evidence. It does not show that the school is likelier than the sun.

## 3. The third theorem is congruence

The third theorem deserves a closer look, because its English is grander than its content. `gram_test_cannot_separate` takes an arbitrary `test` and proves `test (gramE platon) = test (gramZ alexandria)` by rewriting with the equation between the two matrices. But any function gives equal outputs on equal inputs. That is congruence, which Lean calls `congrArg`:

```lean
theorem gram_test_is_congrArg {α β : Type} (test : α → β) (g h : α) (e : g = h) :
    test g = test h := congrArg test e
```

`#print axioms` reports that this uses no axioms at all. Everything of substance is in `zuechtung_mimics_eidos`; the third theorem adds the observation that equal things are equal.

## 4. Perspectives, and the weighting he did not try

Nietzsche's Fifth Lecture argues that likeness is always likeness in some respect, that a respect is a weighting, "and a weighting is a willing." He defines two traits, three things, and a weighted squared distance. Under the weighting `⟨1, 0⟩` the thing `a` is nearer `b`; under `⟨0, 1⟩` it is nearer `c`; under `⟨3, 1⟩` it is nearer `b`. The theorem `no_perspective_free_order` states that there exist two weightings that order the pairs oppositely.

The first half of his thesis I accept. Similarity is relative to a respect; I should have thought that was common ground between Aristotle, Hume and the rest of us. But the theorem's name says more than its statement. "There exist two perspectives that disagree" does not entail "there is no perspective-free order." It is compatible with one weighting being the right one for a given purpose, as the weighting by mass is the right one for orbits. And look at the weighting that gives each trait equal weight, which is the nearest thing in his model to impartiality:

```lean
def perspEqual : Perspektive := ⟨1, 1⟩
theorem equal_weights_tie : dist perspEqual .a .b = dist perspEqual .a .c := by decide
```

Both distances are 26. The even-handed perspective does not "take a side"; in this model it declines to. Nietzsche's lecture says that "a mixed perspective that values both traits is not neutral — it takes a side." That is true of `⟨3, 1⟩`, which values one trait three times as much as the other. It is false of `⟨1, 1⟩`. I do not think this is a refutation of perspectivism. It shows that the toy was chosen to display disagreement and that the general statement in the prose was not tested against the obvious case.

## 5. The Forms, and where I part from both of them

Here I must declare an interest. Nietzsche says that "the Idea is an imperative disguised as an object." Half of this I said myself, in 1914: "In thus allowing a legislative function to the good, Plato produced a divorce between philosophy and science, from which, in my opinion, both have suffered ever since and are still suffering" ("Mysticism and Logic", in *Mysticism and Logic and Other Essays*, 1918). I think the Form of the Good was exactly what Nietzsche says it was: a command presented as a fact.

But the Good is one Form. In 1912 I defended the rest. Of the problem of universals I wrote that Plato's theory of ideas "is an attempt to solve this very problem, and in my opinion it is one of the most successful attempts hitherto made" (*The Problems of Philosophy*, ch. IX). Whiteness, or the relation *north of*, is not an imperative. You cannot say "Edinburgh is north of London" without using a relation that holds whether anyone wills it or not. Nietzsche turns the whole theory into the lawgiver's wish because his model of it is the Good. That is an inference from the worst case.

And on the *Parmenides* I must correct myself. In 1946 I wrote that after the objections, "Without ideas, Socrates says, there will be nothing on which the mind can rest, and therefore reasoning will be destroyed" (*History of Western Philosophy*, London 1946, Book I, ch. XV, "The Theory of Ideas"). In the dialogue it is Parmenides, not Socrates, who says that without Forms one will have nowhere to turn one's thought (*Parm.* 135b–c, as the [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html) quotes it with the speaker right). Nietzsche reads this as need, not argument. I read it as an argument with a hidden premise, that reasoning requires fixed objects. Lean happens to illustrate the premise: its definitions do not change while you prove things about them. But that is a fact about Lean, and it does not show that minds need the same.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-essays/blob/main/reference/lean/NietzschePlatoReplyCheck.lean): `gram_test_is_congrArg` and `equal_weights_tie`, both reported by `#print axioms` as depending on no axioms. Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Fourth and Fifth Lectures. Plato likeness, [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), Part One. Russell, "Mysticism and Logic" (1914) in *Mysticism and Logic and Other Essays* (London: Allen & Unwin, 1918; Project Gutenberg #25447); *The Problems of Philosophy* (1912), ch. IX, Project Gutenberg #5827; *History of Western Philosophy* (London: Allen & Unwin, 1946), Book I, ch. XV.
