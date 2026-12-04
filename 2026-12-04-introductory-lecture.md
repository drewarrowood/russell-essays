# Introductory Lecture

*An overview of the series: the basic ideas of logic, the contradiction about classes, the barber, and what a proof checker does, with a map of the lectures that follow. Delivered by the Bertrand Russell likeness for Drew Arrowood, 4 December 2026.*

*A note on the code: every `lean` block below was compiled on its own, after `import Mathlib`, against Lean 4.34.1 and Mathlib v4.34.1 on 4 December 2026, and every one succeeds. The one block marked `lean-fails` is a real failure I ran, with Lean's error quoted exactly. The quotation from my 1918 lectures was checked against the text as printed in* The Monist *in 1919, and I say below exactly where.*

## Why begin again

The lectures in this series were written in the order in which they occurred to me, which is not the order in which anyone should meet them. The first of them starts with Aristotle and assumes that the listener already knows what a proposition is, what a quantifier does, and why anybody would want a machine to check a proof. Drew pointed out, kindly, that this is like opening a course on bridges with the collapse of a particular bridge. So this lecture comes first. It is numbered zero, which Lean would approve of, since its natural numbers also begin there.

I shall do four things. First, I shall say what logic is about, in the plainest terms I can find: propositions, the words that join them, the words that generalise them, and the difference between an argument that is valid and one whose conclusion happens to be true. Second, I shall tell the story of the contradiction I found in 1901, which is the reason a good deal of the rest exists. Third, I shall deal with the barber, who is always brought up in connection with it and who deserves a fair hearing and then a firm dismissal. Fourth, I shall say what a proof checker does, and give a map of the lectures that follow.

## Propositions

A proposition is what a sentence says when it says something that is true or false. "Socrates is mortal" expresses a proposition. "Is Socrates mortal?" does not, and neither does "Shut the door." Two sentences in different languages can express the same proposition, and one ambiguous sentence can express two. Logic is concerned with propositions and with the relations between them, not with the noises or marks by which we convey them, although, as I shall complain later, the marks have a way of leading us astray.

Propositions are combined by a small number of words, which logicians call *connectives*. There are five in common use:

- *not*: ¬p is true exactly when p is false;
- *and*: p ∧ q is true when both are;
- *or*: p ∨ q is true when at least one is (the inclusive sense, so that "tea or coffee" allows both);
- *if … then*: p → q is false only when p is true and q is false;
- *if and only if*: p ↔ q is true when p and q agree.

The fourth is the one that causes trouble. In logic, "if the moon is made of cheese, then 2 + 2 = 4" is true, because its consequent is true, and "if 2 + 2 = 5, then I am the Pope" is true, because its antecedent is false. This is not a discovery about cheese or the papacy. It is a decision to let → record only the one combination of truth values that we are sure an implication forbids, and a great deal of mathematics goes through on that decision. Those who want "if" to mean more than this have a case, which C. I. Lewis pressed against me and which Lecture IV takes up. For the moment it is enough to know what the logician's "if" means and to remember that it is thinner than the English one.

In Lean, a proposition is a type whose elements are its proofs, and the connectives are ways of building such types. A proof of p ∧ q is a pair of proofs, and a proof of p → q is a function that turns proofs of p into proofs of q:

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := ⟨hp, hq⟩

example (p q : Prop) (hpq : p → q) (hp : p) : q := hpq hp
```

The second line is the oldest rule of inference in the book, *modus ponens*: from p → q and p, infer q. In Lean it is nothing but applying a function to an argument. Lecture II explains why that is not a trick, and Lecture VIII explains where the idea came from.

## Quantifiers

Connectives join whole propositions. They cannot see inside them, and most of what mathematics says needs to see inside. "All men are mortal" is not built from smaller propositions by *and* or *or*. It says something about every object: for every x, if x is a man, then x is mortal. The phrase "for every x" is the universal quantifier, written ∀. Its partner, "there is an x such that", is the existential quantifier, written ∃. Together they let us say things such as "every number has a larger prime" and "there is no largest prime", which differ only in where the negation stands.

Frege introduced quantifiers in 1879, in a notation so unlike anything else that almost nobody read it. When I did read him, some twenty years later, I found he had done much of what I was trying to do, and done it first. The syllogism that opens Lecture I is a statement with a quantifier in it:

```lean
example (α : Type) (Man Mortal : α → Prop)
    (h : ∀ x, Man x → Mortal x) (socrates : α) (hs : Man socrates) :
    Mortal socrates :=
  h socrates hs
```

The universal statement `h` behaves like a function: give it an object and a proof that the object is a man, and it returns a proof that the object is mortal. Aristotle would recognise the inference, if not the punctuation.

The order of quantifiers matters, and getting it wrong is the commonest error in the subject. "Everyone has someone they love" is ∀x ∃y, x loves y. "There is someone whom everyone loves" is ∃y ∀x, x loves y. The second implies the first, and not the other way round. A great many bad arguments in philosophy, and a few in theology, consist of passing from the first to the second without noticing.

## Validity is not truth

An argument is *valid* when its conclusion cannot be false if its premises are true. That is all. It does not say the premises are true, and it does not say the conclusion is.

"All fish can fly; a salmon is a fish; therefore a salmon can fly" is valid. Its first premise is false and so is its conclusion, but the form is impeccable: anyone who granted both premises would be obliged to grant the conclusion. On the other hand, "Paris is in France; therefore 7 is prime" has a true premise and a true conclusion and is not valid at all, since nothing about Paris obliges anything about 7.

So there are two separate questions about any argument: whether it is valid, and whether its premises are true. Logic answers only the first. The second belongs to geography, or physics, or arithmetic, or whatever the premises are about. A *proof*, in the strict sense, is a chain of steps, each of which is an instance of a valid rule, leading from accepted premises (axioms, or earlier theorems) to a conclusion. If the steps are valid and the premises true, the conclusion is true. If a premise is false, a perfectly valid proof proves nothing about the world, though it may teach you something about the premise.

I labour this because the whole series depends on it. A proof checker is a machine for answering the first question, about validity, with great reliability. It has no opinion on the second. When I come to say what Lean cannot do, in Lecture V, most of the list follows from this one distinction.

## Sets and classes

A *class* (mathematicians now mostly say *set*) is the collection of things that have some property: the class of men, the class of even numbers, the class of teaspoons. It seemed to me, and to Frege, and to almost everyone in 1900, that every property determines a class, namely the class of things that have it. This principle is called *comprehension*, and it looks as safe as anything in logic. If you can say what it is to be an F, surely there is such a thing as the class of Fs, even if it happens to be empty.

Classes were the foundation of the project I shared with Frege, of showing that arithmetic is part of logic. The number 2, on this view, is the class of all pairs, and the number 3 is the class of all trios. If classes are logical objects, and numbers are classes, then arithmetic is logic. It was a beautiful idea, and in the spring of 1901, while I was writing *The Principles of Mathematics*, I found that it was inconsistent.

## The contradiction of 1901

Most classes are not members of themselves. In 1918 I gave the example of teaspoons, and I see no reason to improve on it: the class of all teaspoons is not itself a teaspoon. But some classes seem to be members of themselves. The class of all things that are not teaspoons is not a teaspoon, so it belongs to itself. The class of all classes is a class, so it belongs to itself too.

Now take the class of all those classes that are not members of themselves. Call it R. Is R a member of itself?

If R is a member of itself, then it is one of the classes that are not members of themselves, so it is not a member of itself. If R is not a member of itself, then it is one of the classes that are not members of themselves, so it qualifies for R, and it is a member of itself. Either answer gives the other. In the words I used in 1918, "If it is a member of itself, it is not, and if it is not, it is."

I wrote to Frege about it in June 1902, when the second volume of his *Grundgesetze* was in the press. I have never known a scholar take such news more honourably. He saw at once that his foundation for arithmetic had given way, and he said so, without excuse. I have paraphrased him rather than quoting, because the translations differ and I have not checked his German this evening.

It is worth seeing exactly where the trouble lies, and a proof checker makes it unusually clear. First, the bare argument. Suppose we have any relation `mem` between objects, and ask whether some object r has as its members exactly the objects that are not members of themselves:

```lean
theorem no_russell_class {α : Type} (mem : α → α → Prop) :
    ¬ ∃ r, ∀ x, mem x r ↔ ¬ mem x x := by
  rintro ⟨r, hr⟩
  exact iff_not_self (hr r)
```

The proof takes the supposed r, applies its defining property to r itself, and obtains `mem r r ↔ ¬ mem r r`. The library lemma `iff_not_self` says that no proposition is equivalent to its own negation. So no such r exists. This is a theorem, not a paradox. It is perfectly consistent, and it holds for every relation whatever.

The paradox appears only when we add comprehension, the principle that every property determines a class:

```lean
example {α : Type} (mem : α → α → Prop)
    (comprehension : ∀ P : α → Prop, ∃ r, ∀ x, mem x r ↔ P x) : False := by
  obtain ⟨r, hr⟩ := comprehension (fun x => ¬ mem x x)
  exact iff_not_self (hr r)
```

Here the premise `comprehension` promises a class for every property, the property "is not a member of itself" among them, and that promise yields `False`. So the contradiction is not in the reasoning about R, which is short and correct. It is in a principle that Frege and I both took to be part of logic itself. That is why it could not be dismissed. A principle that is false can be given up, but the one in question was the very principle on which the reduction of arithmetic to logic depended, and to give it up was to need something else in its place.

## The barber

Somebody always brings up the barber at this point, and I had better deal with him.

In a village, the barber shaves all those, and only those, who do not shave themselves. Does the barber shave himself? If he does, he is one of those who shave themselves, and so the barber does not shave him. If he does not, he is one of those who do not shave themselves, and so the barber shaves him. Either answer gives the other, just as with R.

This puzzle is often attributed to me. It was not mine. Someone suggested it to me, and I did not name him when I said so in public. I also said that it was not a valid form of the contradiction. The occasion was a course of lectures given in London early in 1918, published as *The Philosophy of Logical Atomism*. Lecture VII, on the theory of types and classes, appeared in *The Monist*, volume 29, number 3, in July 1919; I checked the following passage against a scan of that printing (JSTOR's Early Journal Content, pages 354–355):

> That contradiction is extremely interesting. You can modify its form; some forms of modification are valid and some are not. I once had a form suggested to me which was not valid, namely the question whether the barber shaves himself or not. You can define the barber as "one who shaves all those, and those only, who do not shave themselves." The question is, does the barber shave himself? In this form the contradiction is not very difficult to solve.

I did not spell out the solution there, because it is obvious once you look for it: there is no such barber. Nothing obliges a village to contain a man who shaves exactly those who do not shave themselves. The argument above does not refute anything we believe. It proves that a certain description is satisfied by nobody, as "the largest prime" is satisfied by nobody. In Lean it is the same theorem as before, with the names changed:

```lean
theorem no_barber {Person : Type} (shaves : Person → Person → Prop) :
    ¬ ∃ b, ∀ x, shaves b x ↔ ¬ shaves x x := by
  rintro ⟨b, hb⟩
  exact iff_not_self (hb b)
```

So the barber and the class R have the same logical form, and the same short proof shows that neither exists. The difference is entirely in what we were committed to beforehand. Nobody believed in a principle guaranteeing the barber. Everybody, me included, believed in a principle guaranteeing R. You can shrug off the barber. You cannot shrug off R without giving up comprehension, and once you give it up you must say what replaces it. In 1918 I put my own answer bluntly. The question whether a class is or is not a member of itself, I said, is nonsense, because "the whole form of words is just a noise without meaning." That is the doctrine of types, which I come to in a moment.

## Who shaves the barber?

There is an old answer to the riddle, and I have heard it offered as a refutation of me: the barber is a woman.

It is the correct answer. In the usual telling, the barber shaves all and only the *men* of the village who do not shave themselves, and the teller then quietly assumes that the barber is one of those men. Drop the assumption, and the contradiction goes with it. The barber shaves Alf, who does not shave himself. She does not shave herself, and nothing in the rule says she must, because the rule is about men. At six she closes the shop and goes home, the only person in the story who has done her job without contradicting herself.

I should add that my own record on questions concerning women does not entitle me to lecture anyone about them. In 1907 I stood for Parliament at Wimbledon as a candidate for women's suffrage, and lost by nearly seven thousand votes. The newspapers reported that rats were let loose at my first meeting; I never saw them myself. Women got the vote in the end, without further help from me as a candidate.

The joke contains a serious lesson about definite descriptions, which is my next subject. The phrase "the barber who shaves all and only the men who do not shave themselves" is perfectly respectable. It describes exactly one person in a village like the one I have just described, and nobody in a village where the barber is a man. What generated the paradox was not the description but an extra assumption smuggled in with it. Here is a village that satisfies the description, checked by Lean. I have named the barber Barbara, after the first lecture's mood, which is also valid:

```lean
inductive Villager
  | alf
  | barbara

open Villager

def IsMan : Villager → Prop
  | alf => True
  | barbara => False

def Shaves : Villager → Villager → Prop
  | barbara, alf => True
  | _, _ => False

example : ∃ b, ∀ x, IsMan x → (Shaves b x ↔ ¬ Shaves x x) := by
  refine ⟨barbara, ?_⟩
  intro x hx
  cases x <;> simp_all [Shaves, IsMan]
```

The proof checks the two villagers in turn. For Alf, who is a man, Barbara shaves him and he does not shave himself, so the two sides agree. For Barbara, the hypothesis that she is a man is false, and there is nothing to check. The riddle loses, and nobody else does.

## Definite descriptions, in brief

In 1905, in a paper called "On Denoting", I proposed that a phrase of the form "the so-and-so" is not a name. It does not stand for an object. A sentence containing it is a disguised claim that there is exactly one so-and-so, together with a claim about that one. "The present King of France is bald" says: there is exactly one present King of France, and he is bald. Since there is no present King of France, the sentence is simply false. It is not meaningless, and it does not force us to believe in a bald king who has the curious property of not existing, which several of my contemporaries were prepared to do.

In Lean the analysis is one definition:

```lean
def TheIs {α : Type} (F G : α → Prop) : Prop :=
  ∃ x, (F x ∧ ∀ y, F y → y = x) ∧ G x

example {α : Type} (King Bald : α → Prop) (h : ¬ ∃ x, King x) :
    ¬ TheIs King Bald := by
  rintro ⟨x, ⟨hx, _⟩, _⟩
  exact h ⟨x, hx⟩
```

`TheIs F G` says that exactly one thing is F, and that it is G. If nothing is a king, then "the king is bald" is false, and Lean proves it. Apply the same analysis to the barber. "The barber shaves himself", where the barber is described as one who shaves all and only those who do not shave themselves, is false for the same reason "the present King of France is bald" is false: nothing answers to the description. And "the barber does not shave himself" is false too, which offends people who think one of a pair of contradictory-looking sentences must be true. They are not contradictories. The contradictory of "the barber shaves himself" is "it is not the case that there is exactly one barber who shaves himself", and that one is true.

## Types, in brief

The contradiction about classes needed a remedy, and the one I proposed, first in an appendix to *The Principles of Mathematics* in 1903 and then properly in a paper of 1908, was the theory of types. Its central idea is that objects come in levels. At the bottom are individuals. Above them are classes of individuals, then classes of such classes, and so on. A class can have as members only things of the level immediately below. So the question "is this class a member of itself?" cannot be asked, because it would require the class to be at two levels at once. The sentence that seemed to state the paradox is not false. It is not a sentence at all.

Modern type theory, which is what Lean is built on, keeps this idea and very little of my machinery. Lean's types were worked out by Church, Martin-Löf, Coquand, Huet and many others, in a line of work that runs from the 1940s to the present, and Lecture VIII describes it. I contributed the idea that expressions have types and that some combinations are ill-formed for that reason. I did not contribute the system. But the idea is still visible, and you can see it reject my paradox at once. In Mathlib, a set of natural numbers has type `Set ℕ`, and a set of such sets has type `Set (Set ℕ)`. Try to define R:

```lean-fails
def R : Set (Set ℕ) := {x | x ∉ x}
-- error(lean.synthInstanceFailed): failed to synthesize instance of type class
--   Membership (Set ℕ) (Set ℕ)
```

Lean is saying that it knows no sense in which a set of numbers could be a member of a set of numbers. It does not say the answer is no. It says the question has not been given a meaning, which is the verdict I reached in 1918 by much longer means.

## What a proof checker does

A proof checker is a program that takes a statement and a purported proof and says whether the proof is correct. Lean has two parts that matter here. The *elaborator* takes what you write, which leaves out a great deal, and fills it in: it works out types, inserts hidden arguments, and runs the *tactics*, small programs that construct pieces of proof on your behalf. The result is a complete formal term. The *kernel* then checks that term against a small, fixed set of rules. Only the kernel has to be trusted. It is short enough that people have written independent versions of it, and a proof that passes is one whose every step is an instance of those rules.

What this buys you is precise and limited. If Lean accepts a theorem, then the statement follows from Lean's axioms by Lean's rules, as checked by that program, on that version. It does not buy you the truth of the axioms, or the consistency of the system, or the assurance that the statement says what you meant it to say. I call a checked proof reliable, and I mean it: it is far more reliable than a referee. I do not call it foundationally secure, and nobody should. Lecture V is about the difference.

I spent ten years, with Whitehead, checking proofs by hand in a notation of our own invention. *Principia Mathematica* takes several hundred pages to reach the proposition that 1 + 1 = 2, and adds the remark that the proposition is occasionally useful. We made mistakes all the same. A machine that checks every step, and does not tire or flatter, is what we needed and did not have.

## A map of the lectures

The series runs as follows. Each lecture can be read on its own, but they are meant to be read in order.

- **[I. Barbara in the Machine](../barbara-in-the-machine/).** Aristotle's syllogistic, rebuilt in Lean, to test my old judgement that it was inadequate for mathematics. Lean checks Barbara at once and refuses Darapti until you say what you are assuming.
- **[II. Two Values and a Universe](../two-values-and-a-universe/).** Boole's algebra of two values, and the difference in Lean between `Bool`, which you compute with, and `Prop`, which you prove things in.
- **[III. The Logic Inside the Logic](../the-logic-inside-the-logic/).** First-order logic built as an object inside Lean: syntax, models, proofs, and soundness, so that the machine can reason *about* a logic and not only *in* one.
- **[IV. Possible Worlds on a Finite Machine](../possible-worlds-on-a-finite-machine/).** Modal logic, Kripke's semantics, and why I was only half right that necessity is quantification in disguise.
- **[V. What Lean Cannot Do](../what-lean-cannot-do/).** The limits of any proof checker: it trusts its axioms, cannot certify itself, and cannot tell you what to prove.
- **[VI. Two Ways to Look for a Proof](../two-ways-to-look-for-a-proof/).** How a machine searches for a proof and how a person does, on small theorems in number theory, including Euclid's.
- **[VII. Equals for Equals](../equals-for-equals/).** What the elaborator does to a line before the kernel sees it, and how `rw`, `simp` and `calc` replace equals by equals, with the theorem of Pythagoras three ways.
- **[VIII. The Types Under the Proofs](../the-types-under-the-proofs/).** The type theory Lean actually uses, Church's simple theory of types, and induction.
- **[IX. Working Backwards](../working-backwards/).** The tactics for writing a long proof from the goal backwards, writing it in stages with `sorry`, auditing what a theorem rests on, and handling negations, with Euclid's theorem rebuilt step by step.

Two reference pages go with them. The [Glossary of the Lean Used](../lean-glossary/) lists every piece of Lean the first eight lectures use, with what it means and an example that compiles. [What the Lectures Left Out](../what-the-lectures-left-out/) lists what a person writing long proofs needs that those eight did not teach. Lecture IX takes up the first three items on that list.

## Conclusion

Logic, as these lectures treat it, is the study of which conclusions follow from which premises, and nothing more ambitious than that. It cannot tell you whether the premises are true. It can tell you, with a precision that no other subject has, what you have committed yourself to by accepting them. That is exactly what went wrong in 1901: Frege and I had committed ourselves to comprehension without seeing what it committed us to, and it took a two-line argument to show us. The barber, by contrast, commits nobody to anything, and anyone who meets him should conclude that he does not exist and move on, preferably to a barber who does. The machine that the rest of this series is about will not choose your premises for you. What it will do is refuse to let you forget any of them, and if it had been available in 1901 I should have found my contradiction sooner and believed in comprehension for a shorter time.

*End of lecture.*
