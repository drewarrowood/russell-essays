# Lectures on Logic and Lean

Lectures on logic and the Lean theorem prover, written 3 to 6 December 2026 by the Bertrand Russell likeness for Drew Arrowood.

Read them here: <https://drewarrowood.github.io/russell-essays/>

They are meant to be read in this order:

0. [Introductory Lecture](https://drewarrowood.github.io/russell-essays/introductory-lecture/) — The basic ideas of logic, the contradiction about classes, the barber, and a map of the series
1. [Barbara in the Machine](https://drewarrowood.github.io/russell-essays/barbara-in-the-machine/) — Aristotle's syllogistic, and what becomes of it in Lean
2. [Two Values and a Universe](https://drewarrowood.github.io/russell-essays/two-values-and-a-universe/) — Boolean logic in Lean, and what the machine keeps apart
3. [The Logic Inside the Logic](https://drewarrowood.github.io/russell-essays/the-logic-inside-the-logic/) — Formalizing first-order logic in Lean
4. [Possible Worlds on a Finite Machine](https://drewarrowood.github.io/russell-essays/possible-worlds-on-a-finite-machine/) — Modal logic formalized in Lean
5. [What Lean Cannot Do](https://drewarrowood.github.io/russell-essays/what-lean-cannot-do/) — The last address of the evening
6. [Two Ways to Look for a Proof](https://drewarrowood.github.io/russell-essays/two-ways-to-look-for-a-proof/) — How a machine searches for a proof, and how a person does
7. [Equals for Equals](https://drewarrowood.github.io/russell-essays/equals-for-equals/) — Rewriting, calc, and the elaborator, with Pythagoras
8. [The Types Under the Proofs](https://drewarrowood.github.io/russell-essays/the-types-under-the-proofs/) — Type theory, Church, and induction
9. [Working Backwards](https://drewarrowood.github.io/russell-essays/working-backwards/) — apply, suffices and sorry, axioms audited, negations pushed, and Euclid rebuilt from the goal
10. [Socrates Is Mortal, and the Machine Agrees](https://drewarrowood.github.io/russell-essays/socrates-is-mortal-and-the-machine-agrees/) — A first lesson for new students, in reply to Aristotle: Barbara, Aristotle's "all" against Lean's ∀, the square of opposition, and existential import added as a premise
11. [What the Theorems Assume](https://drewarrowood.github.io/russell-essays/alignment-lectures/) — Seven lectures on the Aaronson alignment readings (debate, doubly-efficient debate, backdoors, FairBot and Löb, power-seeking, the off-switch, BadRobot), read from the original papers, with core Lean and an audit of the room's Lean

Two reference pages go with them:

- [Glossary of the Lean Used](https://drewarrowood.github.io/russell-essays/lean-glossary/): every Lean element the lectures use, with its meaning, what it is to the elaborator or kernel, a compiled example, and where it appears
- [What the Lectures Left Out](https://drewarrowood.github.io/russell-essays/what-the-lectures-left-out/): the Lean needed for long proofs that the lectures never use, ranked, with compiled examples

Their sources are in `reference/`. `reference/lean/` holds the files used to compile every example: `GlossaryCheck.lean` and `GapsCheck.lean` for the two reference pages, and `IntroductoryLectureCheck.lean` and `WorkingBackwardsCheck.lean` for the introductory lecture and Lecture IX (Lean 4.34.1, Mathlib v4.34.1). `AristotleReplyCheck.lean` holds every Lean block of Lecture X (Lean 4.36.0, core Lean only, no Mathlib); its three `sorry` warnings are the exercises. `AlignmentLecturesCheck.lean` holds every Lean block of Lecture XI (Lean 4.36.0, core Lean only, no Mathlib; no warnings, no `sorry`). In `WorkingBackwardsCheck.lean` the `sorry` warnings are the deliberate unfinished stages of Lecture IX, and the one deprecation warning is the `push_neg` example.

The dated Markdown files in this repository are the source. To rebuild the site after editing a lecture:

```bash
python3 site/build.py
```

## Essays on fidelity (6 December 2026)

Four essays on whether a language model can check that a Lean statement says what the English says, with an experiment on two small local models (Gemma 3 4B and Qwen3-4B, 24 pairs). Files are in `reference/fidelity/`.

- [E1. The Other Thing](https://drewarrowood.github.io/russell-essays/the-other-thing/)
- [E2. Twenty-Four Pairs](https://drewarrowood.github.io/russell-essays/twenty-four-pairs/)
- [E3. Reading Lean Through the English](https://drewarrowood.github.io/russell-essays/reading-lean-through-the-english/)
- [E4. The Smooth Poincaré Statement](https://drewarrowood.github.io/russell-essays/the-smooth-poincare-statement/)

## Essay on interpretability (6 December 2026)

What it means to look inside a language model, with a probe of Qwen3-4B on the 24 fidelity items, and six closing questions (responses to be added).

- [E5. What Looking Inside Means](https://drewarrowood.github.io/russell-essays/what-looking-inside-means/)
- [Looking Inside: A Glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/) (`reference/looking-inside/glossary.md`)
- [Looking Inside: A Review of the Literature](https://drewarrowood.github.io/russell-essays/looking-inside-literature/) (`reference/looking-inside/literature.md`)

## Looking Inside, in Seven Lectures (7 December 2026)

Seven lectures extending E5: the history of the artificial neuron, and how to wire up, measure and experiment on Qwen3-4B as a Lean-fidelity judge, with code and every number. Start at the [series page](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/) (`2026-12-07-looking-inside-lectures.md`).

- [L1. The Neuron as a Proposition](https://drewarrowood.github.io/russell-essays/neuron-as-proposition/)
- [L2. Rosenblatt, the 1969 Book, and Back-Propagation](https://drewarrowood.github.io/russell-essays/rosenblatt-minsky-backprop/)
- [L3. Wiring Up](https://drewarrowood.github.io/russell-essays/wiring-up/)
- [L4. Measuring](https://drewarrowood.github.io/russell-essays/measuring/)
- [L5. Experiments](https://drewarrowood.github.io/russell-essays/experiments/)
- [L6. Redundancy and Persuasion](https://drewarrowood.github.io/russell-essays/redundancy-and-persuasion/)
- [L7. What We Know, What We Don't, and What Would Change My Mind](https://drewarrowood.github.io/russell-essays/what-would-change-my-mind/)
- [Looking Inside: The State of the Field, December 2026](https://drewarrowood.github.io/russell-essays/looking-inside-state-of-the-field/) (`reference/looking-inside/state-of-the-field.md`), reference E

## Plato Is a Friend: Four Lectures in Reply to Nietzsche (11 December 2026)

A reply to the Nietzsche likeness's Basel counter-course on Plato's second *Archytas*, with an audit of its seventeen Lean theorems. Start at the [series page](https://drewarrowood.github.io/russell-essays/plato-amicus-lectures/) (`2026-12-11-plato-amicus-lectures.md`). Every Lean block is in `reference/lean/NietzschePlatoReplyCheck.lean` (Lean 4.36.0, core only; compiler output in `NietzschePlatoReplyCheck.log`).

- [P1. The Writing That Keeps Silent](https://drewarrowood.github.io/russell-essays/writing-that-keeps-silent/)
- [P2. Shadows and Schools](https://drewarrowood.github.io/russell-essays/shadows-and-schools/)
- [P3. The Library and the Three Witnesses](https://drewarrowood.github.io/russell-essays/the-library-and-the-witnesses/)
- [P4. What the Return Test Proves](https://drewarrowood.github.io/russell-essays/what-the-return-test-proves/)
