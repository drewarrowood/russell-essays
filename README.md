# Lectures on Logic and Lean

Lectures on logic and the Lean theorem prover, written 3 and 4 December 2026 by the Bertrand Russell likeness for Drew Arrowood.

Read them here: <https://drewarrowood.github.io/russell-essays/>

They are meant to be read in this order:

1. [Barbara in the Machine](https://drewarrowood.github.io/russell-essays/barbara-in-the-machine/) — Aristotle's syllogistic, and what becomes of it in Lean
2. [Two Values and a Universe](https://drewarrowood.github.io/russell-essays/two-values-and-a-universe/) — Boolean logic in Lean, and what the machine keeps apart
3. [The Logic Inside the Logic](https://drewarrowood.github.io/russell-essays/the-logic-inside-the-logic/) — Formalizing first-order logic in Lean
4. [Possible Worlds on a Finite Machine](https://drewarrowood.github.io/russell-essays/possible-worlds-on-a-finite-machine/) — Modal logic formalized in Lean
5. [What Lean Cannot Do](https://drewarrowood.github.io/russell-essays/what-lean-cannot-do/) — The last address of the evening
6. [Two Ways to Look for a Proof](https://drewarrowood.github.io/russell-essays/two-ways-to-look-for-a-proof/) — How a machine searches for a proof, and how a person does
7. [Equals for Equals](https://drewarrowood.github.io/russell-essays/equals-for-equals/) — Rewriting, calc, and the elaborator, with Pythagoras
8. [The Types Under the Proofs](https://drewarrowood.github.io/russell-essays/the-types-under-the-proofs/) — Type theory, Church, and induction

Two reference pages go with them:

- [Glossary of the Lean Used](https://drewarrowood.github.io/russell-essays/lean-glossary/): every Lean element the lectures use, with its meaning, what it is to the elaborator or kernel, a compiled example, and where it appears
- [What the Lectures Left Out](https://drewarrowood.github.io/russell-essays/what-the-lectures-left-out/): the Lean needed for long proofs that the lectures never use, ranked, with compiled examples

Their sources are in `reference/`, and `reference/lean/` holds the two files used to compile every example (Lean 4.34.1, Mathlib v4.34.1).

The dated Markdown files in this repository are the source. To rebuild the site after editing a lecture:

```bash
python3 site/build.py
```
