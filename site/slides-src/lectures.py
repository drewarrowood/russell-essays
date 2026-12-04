import json
from core import Deck
import svgs1 as A, svgs2 as B, svgs3 as C

BY='Bertrand Russell'
ARIST_CREDIT=('Aristotle. Roman copy after a bronze by Lysippos (after 330 BC), Palazzo Altemps, Rome. '
  'Photo: Jastrow (2006), public domain. <a href="https://commons.wikimedia.org/wiki/File:Aristotle_Altemps_Inv8575.jpg">Wikimedia Commons</a>')
RUSSELL_CREDIT=('Bertrand Russell, frontispiece of <i>Justice in War-Time</i> (Chicago: Open Court, 1916). Photographer not identified; '
  'public domain. <a href="https://commons.wikimedia.org/wiki/File:Honourable_Bertrand_Russell.jpg">Wikimedia Commons</a>')
results=[]

# ======================= 1 =======================
d=Deck(1,'barbara-in-the-machine','Barbara in the Machine',"Aristotle's syllogistic, and what becomes of it in Lean",'A talk by '+BY,
       '2026-12-03-barbara-in-the-machine.md',A.title_l1())
d.claims('A confession, and a test',[
  'So the word “decrepit” belongs to the legend, not to the book.',
  'The syllogism “in all its figures belongs to Symbolic Logic … and would be the whole subject if all deduction were syllogistic.” (*Principles*, §11)',
  'The fairest test I know is to take Aristotle’s system and rebuild it, piece by piece, in a modern proof assistant.',
  'If the syllogism is decrepit, the rebuilding will show where it creaks. If it isn’t, the rebuilding will show me where I was unjust.'],kicker='Introduction')
d.claims('I. The four forms',[
  '**A**, the universal affirmative: Every S is P.','**E**, the universal negative: No S is P.',
  '**I**, the particular affirmative: Some S is P.','**O**, the particular negative: Some S is not P.',
  'A logic of four sentence forms, each linking exactly two general terms, is a very small logic.'],kicker='Prior Analytics')
d.diagram('The square of opposition',A.square_of_opposition(),
  'A and O are contradictories, as are E and I. A and E are contraries; I and O are subcontraries. A implies I, and E implies O.','Square of opposition')
d.diagram('Barbara, as classes',A.barbara_sets(),
  'If the whole of M lies inside P, and the whole of S lies inside M, you can see that S lies inside P. You don’t infer it; you see it.','Barbara as nested sets')
d.photo('aristotle-altemps.jpg','Marble bust of Aristotle','Making the imperfect perfect',[
  'Conversion, proof by the impossible, and ecthesis: here he does what we would now call metatheory.',
  'Every valid mood rests ultimately on Barbara and Celarent alone, a reduction carried out more than two thousand years before Hilbert made such things a profession.'],
  ARIST_CREDIT,kicker='II–III. Figures, moods, reductions')
d.claims('IV. Existential import',[
  'Darapti: every M is P; every M is S; therefore some S is P. Aristotle accepts it. Modern logic does not, unless something is added.',
  'Let M be “round square”. The premises are true on the modern reading, because a universal sentence about nothing is vacuously true. The conclusion is false.',
  'Aristotle and the modern logician mean different things by “every”.',
  '“The traditional square is simply wrong” is a lazy verdict.'])
d.code(0,'The syntax: four sentence forms','Sentences, as an inductive type with exactly four constructors. That is the entire grammar.')
d.code(1,'The semantics: a model','A domain, a type of individuals, and for each term a property saying which individuals fall under it.')
d.code(2,'What it is for a sentence to hold','One clause per form. These are the modern readings: the universals are vacuously true of empty terms.')
d.code(3,'Validity','An argument is valid when every model that makes the premises true makes the conclusion true.')
d.claims('What the proofs show',[
  'The perfect syllogism is the one whose proof is the simplest possible program: Barbara is function composition.',
  'Ecthesis, which puzzled commentators for centuries, is in Lean the most ordinary move there is, since to use an existential you name its witness.',
  'Aristotle’s *metatheory*, his method of reduction, is classical, while the moods themselves, checked against the models, are not.'],kicker='V. Building it in Lean')
d.diagram('Why Darapti will not prove',A.darapti_countermodel(),
  'Darapti and Felapton will not prove. A model where M is empty makes their premises true and their conclusions false.','Darapti countermodel')
d.code(4,'Making the presupposition explicit','Restrict validity to models where every term has something under it. With that hypothesis, Darapti proves at once.')
d.claims('Proportions',[
  'Using Lean’s type theory to verify Barbara is like hiring a cathedral to keep the rain off a bicycle. It works, and the proportions are absurd.',
  'Syllogistic validity is decidable. Full first-order logic has no such procedure, as Church and Turing showed in 1936.',
  'The decrepit system has a virtue the modern one lacks: every question you can ask in it has an answer you can compute.'])
d.diagram('Barbara has two forms, usually confounded',A.two_barbaras(),
  'One applies a property to an individual, and the other composes two inclusions. Aristotle’s system, which has no individual names, really has only the second.','Two forms of Barbara (membership vs inclusion)')
d.claims('VI. What is gained and what is lost',[
  '**Gained:** everything hidden is now explicit. The machine can’t run on an unstated assumption.',
  '**Gained:** the distinction between object language and metatheory is forced on us.',
  '**Gained:** the record is corrected: the Lean rendering supports Corcoran and Smiley rather than Łukasiewicz.',
  '**Lost:** Aristotle’s necessity, replaced with ours; the terms themselves, which were meant to give the cause.',
  '**Kept:** a logic without relations can’t carry mathematics.'],tight=True)
d.closing('Conclusion',[
  'The syllogism was incomplete, not decayed. It was the right logic for a world of kinds and members, and the wrong logic for a world of relations and functions.',
  'If philosophy could learn one habit from a proof assistant, I would choose that one: to state what you assume, at the point where you assume it, in a form that someone else can check.'])
results.append(d.write())

# ======================= 2 =======================
d=Deck(2,'two-values-and-a-universe','Two Values and a Universe','Boolean logic in Lean, and what the machine keeps apart',BY,
       '2026-12-03-two-values-and-a-universe.md',A.title_l2())
d.claims('Two things called “the truth values”',[
  'Boole published *The Laws of Thought* in 1854. A class symbol x obeys a law that no ordinary number obeys except 0 and 1: x times x equals x.',
  'Lean has two things that might be called “the truth values”: a small type of data called `Bool`, and a whole universe of propositions called `Prop`.',
  'Most of what is interesting about Boolean logic in Lean lies in the relation between them.'])
d.code(0,'Bool is just an inductive type','In Lean, `Bool` is not built into the logic. It is declared in the core library like any other inductive type.')
d.claims('1. What the declaration gives',[
  '**Every Boolean is one of the two.** To prove something about an arbitrary `b : Bool`, it is enough to prove it for `true` and for `false`.',
  '**The two are distinct.** `true = false` is refutable. No axiom is needed.',
  'Nothing about `Bool` is metaphysical. It is a type with two inhabitants, on the same footing as a type of days of the week with seven.'])
d.code(1,'The operations are programs','Ordinary functions defined by pattern matching. `and` and `or` look only at their first argument and, when that settles the matter, never inspect the second.')
d.claims('2. Laws as theorems',[
  'Short-circuit evaluation is a fact about computation, not about truth. The algebra is indifferent to the order of evaluation, and the program is not.',
  'The laws of Boolean algebra are *theorems* about these programs: commutativity, associativity, distribution, De Morgan, idempotence (`a && a = a`), complementation.',
  'Each is proved by splitting into cases, since there are only finitely many cases to check.'])
d.code(2,'Decidable','A value of `Decidable p` is either a proof of `p` or a proof of its negation, packaged with a tag saying which.')
d.code(3,'Proof by calculation','For decidable propositions, proof can be replaced by calculation, and the machine’s acceptance of the calculation counts as proof.')
d.code(4,'Excluded middle, free in Bool','Case analysis does the work, because the type was built with exactly two constructors.')
d.claims('4. …and an axiom in Prop',[
  'Lean’s core logic is constructive: `p ∨ ¬p` is not provable for an arbitrary `p : Prop` from the type theory alone.',
  'Lean supplies it as `Classical.em`, derived from the axiom of choice by Diaconescu’s argument, together with propositional extensionality.',
  '`Classical.propDecidable` makes *every* proposition decidable, but it is marked noncomputable. It asserts a decision exists, and it gives no procedure.',
  'The classical mathematician gets a two-valued world of propositions, and pays for it with the loss of the procedure that `Bool` gives for nothing.'],tight=True)
d.diagram('Bool and Prop',A.bool_vs_prop(),
  'A proposition is a mere assertion, while a Boolean is an answer. `Decidable` pairs the two: an answer together with a proof that the answer is right.','Bool vs Prop, with the decide bridge')
d.claims('5–6. Where the algebra comes from, and two universes',[
  'The Lindenbaum–Tarski algebra: with n variables it has 2 to the power 2 to the power n elements, one for each truth function. A valuation is a map into Bool.',
  '**`Bool` lives in `Type`.** **`Prop` is a separate universe, the bottom one, and it is impredicative.**',
  '**`Prop` has proof irrelevance.** A proof of `p` carries the information *that* `p`, and nothing about *how*.'],tight=True)
d.code(5,'De Morgan for Booleans','`cases a` and `cases b` give four goals; in each the functions compute away and `rfl` closes it.')
d.diagram('The proof is a truth table',A.case_tree(),'The whole proof is a truth table, checked by the kernel row by row.','Case-split tree for not_and_eq')
d.code(6,'De Morgan for propositions','The left-to-right direction uses `by_cases`, which for an arbitrary proposition calls on excluded middle. So this is a classical theorem.')
d.claims('In Bool you split on data; in Prop, on an axiom',[
  'The right-to-left direction is constructive. Lean records the classical dependence among the theorem’s axioms.',
  'The Boolean version needed nothing.'])
d.diagram('Frege’s stroke and the two-element algebra',A.frege_lean(),
  'Lean has both halves: the algebra, in `Bool`, as data you compute with, and something very like Frege’s stroke.','Frege’s judgement stroke → ⊢ → kernel acceptance')
d.closing('A value is not yet a judgement',[
  'The Boolean reduction of logic to two values is correct as algebra. As an account of logic it is incomplete, for the reason Frege gave: a value is not yet a judgement.',
  'What Lean adds is that the gap between the two can be made exact. You can say which propositions are allowed to cross it and by what procedure, and you can check that procedure line by line.'])
results.append(d.write())

# ======================= 3 =======================
d=Deck(3,'the-logic-inside-the-logic','The Logic Inside the Logic','Formalizing first-order logic in Lean',BY,
       '2026-12-03-the-logic-inside-the-logic.md',A.title_l3())
d.claims('An admission',[
  '*Principia Mathematica* was not written in first-order logic.',
  'The fragment was isolated by others: Skolem, Hilbert and Ackermann, and finally Gödel, whose dissertation of 1929 proved it complete.',
  'The exercise: build first-order logic as an object inside Lean, and prove theorems *about* it, that it is sound and that it is complete. Logicians call this a *deep embedding*.'])
d.diagram('A small logic inside a large one',A.deep_embedding(),
  'First-order logic becomes a datatype that Lean can reason about, rather than a way of reasoning that Lean uses.','Deep embedding: FOL as data inside Lean')
d.code(0,'The vocabulary','A language supplies function symbols and relation symbols, each with an arity.')
d.code(1,'Terms','A term is either a variable, or a function symbol applied to the right number of terms.')
d.code(2,'Formulas','Built from falsity, equations, atomic relations, implication and the universal quantifier. Notice that `all` takes no variable name.')
d.diagram('Variables without names',A.debruijn(),
  'With named variables, substitution must never capture. Defining that correctly is where formalizations go to die.','De Bruijn indices and variable capture')
d.code(3,'A model','A model interprets the language: a domain, a function for each function symbol, and a relation for each relation symbol.')
d.code(4,'Evaluating terms','Terms are evaluated under an assignment of values to variables.')
d.code(5,'Satisfaction','Satisfaction is defined by recursion on formulas. That is Tarski’s definition, written out as a program.')
d.claims('Two things deserve notice',[
  '**The quantifier clause pushes a new value onto the front of the assignment.** That is exactly what de Bruijn index 0 expects.',
  '**Satisfaction lands in `Prop`, not in `Bool`.** For an infinite domain, “for every element, φ holds” is not something any program can check.',
  'First-order validity is defined with a higher-order quantifier. In Lean, the point is simply written down.'])
d.code(6,'Proof: an inductive family of judgements','A natural deduction system, abbreviated to the rules that carry the weight. The last rule, double negation elimination, makes the system classical.')
d.claims('A proof you hold, or a fact you know',[
  'Declared as a `Prop`, provability is a bare assertion: two derivations of the same sequent are, to Lean, the same proof.',
  'A `Derivation` in `Type` is data, with a size, a shape and a last rule. You need it for cut elimination, normalization or measuring derivations.',
  'You must decide whether a proof is a thing you hold or a fact you know.'])
d.code(7,'Soundness','Whatever is provable is true in every model. The proof is induction on the derivation, one case per rule.')
d.diagram('Completeness, Henkin’s way',A.henkin(),
  'Completeness is the hard direction: whatever is true in every model is provable.','Henkin completeness pipeline')
d.claims('Gains and losses',[
  '**Metatheorems become theorems.** The textbook’s “by an easy induction” becomes an induction someone has actually done.',
  '**Every principle the metatheory uses is recorded.**',
  '**The embedded logic is inert.** Lean’s tactics work on Lean’s own propositions, not on your datatype of formulas.',
  '**Expressiveness.** The outer logic characterizes the numbers and the inner one cannot. The price of its strength is that its completeness fails.'],tight=True)
d.code(8,'A worked example: the language of groups','A constant `e`, a unary symbol `inv`, a binary symbol `mul`, and no relations besides equality.')
d.code(9,'Left identity, with indices','The left-identity axiom, “for all x, e·x = x”, is written with `var 0` for the bound variable.')
d.code(10,'The integers as a model','The integers under addition form a model, with `e` as 0, `inv` as negation and `mul` as addition.')
d.code(11,'One rule, applied once','From the left-identity axiom, derive e·e = e by instantiating the universal quantifier at the term `e`.')
d.claims('Soundness ties the two together',[
  '`intModel` satisfies e·e = e. In other words, 0 + 0 = 0, which I’m relieved to report.',
  'One derivation settles the question for every model at once, while a check in a model settles it for that model only.'])
d.closing('Conclusion',[
  'Formalizing logic inside a stronger logic does not make logic more certain, but it makes it much more honest. Every assumption shows. Every substitution must be correct.',
  'The completeness theorem can be checked line by line, by a program that has never heard of me. I find that a better monument to the subject than *Principia*, and a more useful one.'])
results.append(d.write())

# ======================= 4 =======================
d=Deck(4,'possible-worlds-on-a-finite-machine','Possible Worlds on a Finite Machine','A lecture on modal logic formalized in Lean',BY,
       '2026-12-03-possible-worlds-on-a-finite-machine.md',A.title_l4())
d.claims('Declaring an interest',[
  'In 1918 I said that “necessary”, “possible” and “impossible” are properties of propositional functions: true for every value, for some, for none.',
  'C. I. Lewis objected from 1912 on; with Langford in 1932 he set out the systems S1 to S5. I thought this was fussing.',
  'From the late 1950s Kripke, with Kanger and Hintikka, supplied a semantics. Necessity is quantification after all: over *worlds*, restricted by a relation.',
  'I was half right, and the wrong half was the half I was proudest of.'],tight=True)
d.diagram('A Kripke frame',A.kripke_frame(),
  '□φ is true at w when φ is true at every world v such that w R v. ◇φ is true at w when φ is true at some world accessible from w.','Kripke possible-worlds frame')
d.claims('One formalism, many subjects',[
  '**Knowledge.** Accessible worlds are those the agent cannot rule out.','**Time.** Accessible worlds are the later moments.',
  '**Provability.** Accessible worlds are the extensions of a theory.','**Programs.** Accessible worlds are the states a program can reach.',
  'The standard translation: □φ becomes “for all y, if R(x, y) then φ at y”. The box is a bounded universal quantifier over worlds.'],tight=True)
d.code(0,'Syntax with no binders','Modal logic has no variable binders at all. Substitution is now harmless. The swamp drains.')
d.code(1,'Frames, models, and forcing','The semantics is three short definitions. As in the first-order case, forcing lands in `Prop`, not in `Bool`.')
d.claims('The logic K',[
  'All propositional tautologies; the distribution axiom □(φ → ψ) → (□φ → □ψ); modus ponens; necessitation.',
  'Necessitation applies only to theorems, not to hypotheses. From the hypothesis p you may not infer □p.',
  'Lean will refuse to let you make that error, because the rule is stated on the family of *theorems*.'])
d.code(2,'K, as an inductive family','A logic is K plus a set of extra axioms, so that one definition covers T, S4, S5 and the rest.')
d.diagram('Axioms and the shapes of frames',A.correspondence(),
  'Particular axioms correspond to particular properties of the accessibility relation.','Correspondence: T, 4, B, 5 and frame conditions')
d.code(3,'Soundness of T','If φ holds at every world w sees, and w sees itself, then φ holds at w. That is the entire proof.')
d.claims('Canonical models',[
  '**Worlds** are maximal consistent sets. Γ R Δ when every φ with □φ in Γ is in Δ. An atom is true at Γ when it belongs to Γ.',
  'The *truth lemma*: φ is forced at Γ exactly when φ is a member of Γ.',
  'For a countable stock of atoms, canonical-model completeness is provable without choice. Lean’s library has choice anyway, but the formalization lets you see that it was not needed.'],tight=True)
d.diagram('Filtration',A.filtration(),
  'First-order validity is undecidable. Modal validity in K is decidable, and the reason is filtration.','Filtration and the finite model property')
d.claims('Decidable, and how hard',[
  'In modal logic, for any one formula, truth in a model can be brought down to a calculation, because the formula can see only finitely much of any model.',
  'Ladner showed in 1977 that satisfiability for K is PSPACE-complete, while for S5 it is only NP-complete.',
  'The whole content of the decidability theorem is that one particular `Prop` admits a `Bool` in its place.'])
d.claims('8. Knowledge as S5',[
  '**T**, Kφ → φ: what is known is true. **4**, positive introspection. **5**, negative introspection: for human beings surely false.',
  'S5 is sound and complete for frames whose relation is an *equivalence relation*.',
  'B is a theorem from T and 5: if knowledge is factive and the agent has negative introspection, whatever is true, the agent knows it to be possible.'],tight=True)
d.claims('What must be built',[
  'Mathlib does not, to my knowledge, contain a modal logic library. These live in separate community projects (the Lean 4 project Foundation; Bentzen’s S5 completeness in Lean 3).',
  'From scratch: the formula type; frames, models and forcing; the proof family; soundness; canonical model and truth lemma; filtration; the decision procedure.',
  'A few thousand lines in all, almost none in the semantics, which is the part philosophers argue about.'],tight=True)
d.closing('Conclusion',[
  'The box is a bounded quantifier, but the bound, the accessibility relation, carries a whole theory.',
  'C. I. Lewis was right that something was missing from material implication, and Kripke was right about what it was. I was right only about the form of the answer. It is a pleasure, even at this distance, to watch a machine check the half I got wrong.'])
results.append(d.write())

# ======================= 5 =======================
d=Deck(5,'what-lean-cannot-do','What Lean Cannot Do','The last address of the evening',BY,'2026-12-03-what-lean-cannot-do.md',B.title_l5())
d.quote('Where its powers stop',[
  'A man who praises a machine all evening owes his audience an account of where its powers stop.',
  'I mean the limits that come with the kind of thing Lean is: a program that checks whether a string of symbols is a correct derivation in a particular formal system.'],kicker='Introduction')
d.claims('1. The kernel believes what it is told',[
  'Three axioms on trust: propositional extensionality, `Quot.sound`, and `Classical.choice`.',
  'Excluded middle is not among them. It falls out of choice; the law of excluded middle is its shadow.',
  'Writing an assumption down makes it visible. It does not make it true.'])
d.diagram('What “checked by Lean” rests on',B.trust_stack(),
  '“Checked by Lean” means checked by a particular program on a particular day. Independent checkers are not pedantry.','Trust stack: rules, axioms, kernel, compiler, checkers')
d.claims('2. Proofs that cannot be looked at',[
  'Any two proofs of the same proposition are equal. Every proof of Fermat’s last theorem is the same proof as far as the kernel is concerned.',
  'Lean has, in effect, a judgement stroke and nothing else: it records that something is proved and throws away how.',
  'If you want to reason about proofs as objects, you have to build a second system to do it.'])
d.claims('3. Checked is not understood',[
  'Lean can confirm that every step is legal. It cannot tell you which steps matter.',
  'A seventeen-million-line proof that passes every checker is a certificate. It is not yet an explanation, and it may never become one.',
  'The machine checks that your proof proves your statement. It cannot check that your statement is the theorem you meant.'])
d.diagram('Where judgement is still needed',B.where_judgement_lives(),
  'The question is whether a formula says what a human being intended, and the intention is not in the formula.','Intention → statement → proof → kernel')
d.diagram('4. Incompleteness in the large',B.godel_ladder(),
  'A machine that checks proofs in a fixed system inherits the system’s blind spots exactly. Lean cannot vouch for itself.','Gödel ladder of consistency statements')
d.claims('5. The library is an editor’s book',[
  'In Mathlib, dividing by zero gives zero. The decision was argued out by people, on the basis of convenience and taste, and the kernel never examined it.',
  'A library is a theory of what matters, written by its editors.',
  'A formal library is not the same as mathematics. It is one community’s edition of mathematics.'])
d.photo('russell-1916.jpg','Photograph of Bertrand Russell, 1916','6. What happens outside the kernel',[
  'Guessing a conjecture from three examples, noticing an analogy, abandoning a line of attack because it feels wrong: none of that is derivation.',
  'The kernel’s virtue is that it does not guess. The moment you want guessing, you have left the kernel behind.'],RUSSELL_CREDIT)
d.claims('What Lean can, and cannot, tell you',[
  '**Can:** that a given statement follows from given axioms by given rules, with a reliability no human referee can match.',
  '**Cannot:** that the axioms are true, that the statement is the one you meant, that the proof explains anything, that the system is consistent, that the library’s definitions are wise, or which theorem is worth proving next.'])
d.closing('What remains',[
  'It is precisely the achievement Whitehead and I wanted and could not complete by hand: to separate the question “does this follow?” from every other question. What I did not see then is that the other questions are most of mathematics.',
  'Success taught me more than failure did, because it shows exactly what the reduction leaves out.'])
results.append(d.write())

# ======================= 6 =======================
d=Deck(6,'two-ways-to-look-for-a-proof','Two Ways to Look for a Proof','How a machine searches for a proof and how a person does, with worked examples in Lean 4 and Mathlib',BY,
       '2026-12-03-two-ways-to-look-for-a-proof.md',B.title_l6())
d.claims('Looking is not the same as checking',[
  'Before there is a proof to check, someone has to find it, and finding is a different activity.',
  '*Principia* is a record of checking, not of finding. Nothing in it tells you how anyone came to see which steps to take.',
  'Every `lean` block was compiled against Lean 4.34.1 and Mathlib v4.34.1; blocks marked `lean-fails` are attempts that fail, with the error quoted.'])
d.diagram('What search means',B.search_tree(),
  'A proof is a path from the starting state to a state with no goals left. Every method is a way of not trying everything.','Proof-search tree: machine vs person')
d.code(0,'Decision procedures: 97 is prime','All three succeed. `decide` works because primality of a natural number is decidable; `norm_num` builds evidence the kernel can check.')
d.code(1,'The same fact, a larger number','That compiles with `norm_num`. But `decide` on the same number fails, and so does `decide +kernel`.',
  err='decide:          maximum recursion depth has been reached\ndecide +kernel:  (kernel) deep recursion detected',err_label='With decide instead (quoted in the lecture)',
  err_note='The cheap way to find a proof is often to find something cheap to check.')
d.code(2,'Linear arithmetic: omega','Within its fragment, `omega` is complete: a true claim is proved, a false one is refuted.')
d.code(3,'Bounded questions','It checks all fifty cases, and that is a proof, because the quantifier is bounded. It says nothing about n = 51.')
d.claims('A decision procedure is not intelligence',[
  'It is a theorem about a class of problems, proved once by a person and used forever.',
  'When we say the machine “found” that 97 is prime, we mean Lean applied a method somebody else had already found.'])
d.code(4,'Rewriting: simp','`simp` deletes the `+ 0` and then uses commutativity as an extra rewrite, guarded against looping by an order people designed.')
d.code(5,'Library lookup: exact?','Three real queries and what came back. The third found Euclid’s theorem, already proved and named.')
d.code(6,'Where lookup fails','The sum of the first n odd numbers, stated as a fresh goal. `aesop`, `omega` and `simp [Finset.sum_range_succ]` also failed.')
d.diagram('The tools, from no search to a person',B.toolbox(),
  'A decision procedure, rewriting, library lookup, best-first search, a learned guess, and the person who changes the space.','Spectrum of search methods')
d.code(7,'aesop: best-first search','Both succeed. They are propositional plumbing, and that is exactly where best-first search with safe rules shines.')
d.code(8,'aesop meets number theory','If `p` is prime and `2 ∣ p`, then `p = 2`. It makes no progress at all.')
d.code(9,'The one relevant fact','Yet the fact is a one-line use of a Mathlib lemma, and either of these works.')
d.claims('The central difficulty',[
  'The hard part of search is not trying moves. It is knowing which moves are worth trying.',
  'AlphaProof (*Nature*, November 2025): a transformer of about three billion parameters and an AlphaZero-style tree search, inside Lean.',
  'DeepSeek-Prover-V2 (April 2025): 88.9 per cent on miniF2F with 8,192 attempts per problem; about 62 per cent for a single attempt.',
  'What deserves our trust is the certificate, not the search. The machine’s taste is made out of ours.'],kicker='5. Learned search',tight=True)
d.diagram('The odd numbers',B.odd_squares(),
  'A person sees the pattern after three cases: the sum for n + 1 is the sum for n plus the next odd number, 2n + 1.','Odd numbers as square gnomons')
d.code(10,'The induction a person chooses','Read it as a transcript of the thought. `induction n` is the decision to induct; it is the line the automatic tools did not write.')
d.code(11,'Euclid: the invented object','The inventive step is to build `n! + 1`. No search procedure proposes it; it appears nowhere in the statement.')
d.code(12,'The square root of two, by lookup','Library lookup at its best: the goal matches a theorem’s statement exactly.')
d.code(13,'The descent, as a strong induction','`strong_induction_on` says the quantity going down is `p`; `generalizing q` says the denominator must be free.',maxl=18)
d.code(14,'Divisibility by cases','The case split is the only idea; `omega` shows the cases are exhaustive and `simp` disposes of each.')
d.code(15,'Divisibility by structure','The identity `e` is the human idea. The rest is bookkeeping: a person supplies the decomposition, a procedure verifies it.')
d.code(16,'The cube fact, by residues','The same shape gives a standard cube fact over the integers, using residues modulo 3.',
  err='failed to synthesize Decidable',err_label='The first attempt (decide +revert on (n - 1) * n * (n + 1)) failed',
  err_note='The quantifier ranges over all integers and cannot be checked by running cases.')
d.code(17,'Fermat’s little theorem','All three compile. The first two are library facts, found by name. The third is one numerical instance, and no proof of the theorem.')
d.claims('9. What the contrast shows',[
  'A machine looks by *enumerating within a space someone has defined*.',
  'A person looks by *changing the space*: inventing `n! + 1`, generalising `q`, choosing to induct at all, reading a failed attempt.',
  'The contrast is not between a fixed machine and a fixed human. The learned provers are trained on the output of people.',
  'The kernel does not care who found the proof. A wrong proof from either will be rejected.'],tight=True)
d.closing('What I changed my mind about',[
  'I now think the machine makes the dull parts cheaper and the rest more visible. Once the logic is mechanised, the interesting part is what remains.',
  'Try the decision procedures first. Ask `exact?`. Let `simp` and `aesop` clear the plumbing. And when all of that fails, stop typing and think about what the proof is *about*.'])
results.append(d.write())

# ======================= 7 (Equals for Equals) =======================
d=Deck(7,'equals-for-equals','Equals for Equals','Rewriting, `calc`, and the elaborator in Lean, with the theorem of Pythagoras',BY,
       '2026-12-04-equals-for-equals.md',C.title_l7())
d.claims('A sum that comes out wrong',[
  'In Lean, `2 / 3 = 0`, the proof is `rfl`, and the machine is correct.',
  'A line of Lean is not what you typed. What you typed is a sketch; the *elaborator* turns it into a fully explicit term, and only that term reaches the kernel.',
  'Rewriting replaces equals by equals in that term. A rewrite is only as good as your knowledge of what the term actually says.',
  'The running example, at Drew’s request: the theorem of Pythagoras, three ways.'],kicker='Introduction')
d.code(0,'Two thirds is zero','Nobody typed ℕ, and nobody asked for rounding down. The kernel computed both sides and found them identical.')
d.diagram('What the elaborator does to a line',C.elab_pipeline(),
  'Numerals, instances, implicit arguments, coercions and defaults are all settled before the kernel sees anything.','Elaborator pipeline',kicker='Part one: the elaborator')
d.code(1,'Nothing hidden: pp.all','Three characters became a term with eleven constants: `HDiv.hDiv`, its instance, and two numerals read through `instOfNatNat`.',split_out=True)
d.code(2,'Which division is this?','`#synth` asks the instance search what it would find. The `/` is `Nat.div`, floor division.')
d.code(3,'Floor division is a good function','It satisfies the law relating a quotient to its remainder. The fault, if any, is in the reader who assumed a field.')
d.code(4,'Saying which numbers you mean','One annotation fixes the type as ℚ; the search finds `Rat.instDiv`, and two thirds is no longer zero.')
d.code(5,'Where the annotation goes','In the first line the division happens in ℕ and the zero is then cast to ℚ. The expressions look alike and differ by two thirds.')
d.code(6,'Pythagoras as a fact about numerals','Nine and sixteen make twenty-five. In ℕ the kernel simply computes; in ℝ, `norm_num` proves it by algebra on numerals.')
d.code(7,'The same sum, in ℝ, by decide','Equality of reals is decidable only classically, by `Classical.choice`: a decision exists, and no procedure is given.',strip_err=True,
  err_note='The message runs on with a hint, omitted here.')
d.code(8,'The squares, with nothing hidden','The exponent is a natural number even when the base is real: `HPow Real Nat Real`, via `Monoid.npow`. The real numeral 3 is a cast of the natural number 3.',split_out=True)
d.code(9,'Implicit arguments','`@` shows the full signature. `pp.explicit` shows what unification filled in.',split_out=True)
d.code(10,'The coercion arrow','`↑n` is `Nat.cast n`. The elaborator finds the largest type among the leaves and casts upward.',split_out=True)
d.code(11,'Casts go only upward','There is no canonical way to turn a real into a natural, so Lean does not try.',strip_err=True)
d.code(12,'Two subtractions','In ℤ, 3 − 5 is −2; in ℕ it is 0. `push_cast` moves casts to the leaves, where they commute with addition.')
d.code(13,'No division on Bool','When the search finds nothing, Lean says what it was looking for.',strip_err=True)
d.code(14,'Numerals are polymorphic','The numeral 2 is a symbol that any type may give a meaning to, by supplying an instance. `Prop` supplies none.',strip_err=True)
d.quote('Typical ambiguity, made explicit',[
  'The machinery of instances is a system of typical ambiguity: one symbol, `+` or `2`, at every type, with the type fixed by context.',
  '*Principia* used the same device, and left the fixing to the reader. Lean leaves it to a program that will print, on request, exactly what it decided.'])
d.code(15,'Substitution of equals','Each rewrite builds a motive, `fun _a => _a = c`, and uses `Eq.mpr` to return from the new goal to the old.',split_out=True)
d.code(16,'The two pieces','`congrArg` turns `a = b` into an equation between propositions; `Eq.mpr` crosses it.')
d.diagram('The motive of a rewrite',C.rewrite_motive(),
  'The motive is found by replacing every occurrence with a variable. Usually that is well typed; sometimes a hidden argument makes it nonsense.','Rewrite motive, good and bad',kicker='Part two: rewriting')
d.code(17,'One principle, three ways','A primitive (`▸`), an explicit term, and a tactic. `←` reverses the equation.')
d.code(18,'Motive is not type correct','`rw` abstracted every `n`, including the one hidden in `@Fin.val n v`.',strip_err=True,
  err_note='The message runs on with an explanation and a list of remedies.')
d.code(19,'Honest remedies','Rewrite the other way, where the hidden argument is untouched, or eliminate the equation with `subst`.')
d.code(20,'Rewriting the wrong occurrence','`Nat.add_comm` swapped the outermost sum. The goal is still true, but further away.',strip_err=True)
d.code(21,'Saying which instance','Give the lemma its arguments, and it can only match one place.')
d.code(22,'All occurrences, or one','`rw` rewrites every `a`; `nth_rewrite 1` rewrites only the first.')
d.code(23,'Rewriting a hypothesis','`rw [h] at h₂` works on a hypothesis instead of the goal.')
d.code(24,'Pattern not found','Usually the equation points the wrong way, or the term is not, after elaboration, what it prints as.',strip_err=True)
d.code(25,'rw cannot go under a binder','Inside `fun x => x + 0` the `x` is bound, and the motive would have to mention it.',strip_err=True)
d.code(26,'simp can','`simp` applies oriented lemmas repeatedly, anywhere, including under binders, using congruence lemmas rather than one motive.')
d.code(27,'simp? says what it used','`simp only [add_zero]` is a proof that will not change when the library does.')
d.claims('A substitution and a policy',[
  '`rw` performs exactly the rewrites you list, once each, left to right, by abstraction.',
  '`simp` has a database of many thousands of `@[simp]` lemmas and applies them until nothing more applies.',
  'That is why `simp` handles dependent cases where `rw` fails, and why a `simp` proof can break when someone adds a lemma: the policy changed.'],kicker='Part three: simp, and calc')
d.code(28,'A chain of reasoning','An equation, then “at most”, then “less than”. The underscore is the previous right-hand side.')
d.diagram('How a calc chain composes',C.calc_chain(),
  'One `Trans` instance at each junction. Where there is no instance, as with `≠`, the chain is refused.','calc chain with Trans instances')
d.code(29,'Trans, and two of its instances','`instTransEq`: an equation followed by anything gives that thing. `Nat.instTransLeLt`: ≤ then < gives <.',split_out=True)
d.code(30,'≠ is not transitive','1 ≠ 2 and 2 ≠ 1, but not 1 ≠ 1. Lean has no instance, and the absence is correct.',strip_err=True)
d.code(31,'Every step by any means','The inequality behind the arithmetic and geometric means: `ring` for the identity, `linarith` for the bound.')
d.diagram('One triangle, three theorems',C.right_triangle(),
  'The same 3-4-5 right triangle as a fact about numerals, about perpendicular vectors, and about a right angle in the plane.','Right triangle 3-4-5 with three readings',kicker='Part four: Pythagoras, three ways')
d.code(32,'Pythagoras for vectors, by calc','Expand with `norm_add_sq_real`; substitute the hypothesis with `rw [h]`; tidy up with `ring`.')
d.code(33,'The same proof, unreadable','Two rewrites and a `simp`. Correct, and no longer a calculation anyone can follow.')
d.code(34,'What Mathlib already has','Checked against the installed library. Note the inner product `inner ℝ x y`, with ℝ explicit.',split_out=True)
d.code(35,'Mathlib’s form, in one application','The library states it with `‖x + y‖ * ‖x + y‖`. `npow` and `HMul.hMul` are equal by a lemma, but not the same term.')
d.code(36,'Euclid’s form','Vectors `V` act on points `P` by translation (`NormedAddTorsor`): a plane with no preferred origin.',split_out=True)
d.code(37,'What the elaborator found for the plane','The inner product for functions `Fin 2 → ℝ`, and the plane acting on itself as a torsor.',split_out=True)
d.code(38,'The theorem, applied in the plane','Five instance arguments, none of them named in the statement.')
d.code(39,'The vector (3, 4) has length 5','`EuclideanSpace.norm_eq`, a sum over `Fin 2`, and `norm_num`.')
d.code(40,'The hypotenuse','After `simp` the goal was `√(3 ^ 2 + 4 ^ 2) = 5`. A rewrite with `9 + 16 = 5 ^ 2` was refused; the squares were still there.')
d.code(41,'The angle is right','Rewriting with an `↔`, backwards: the statement about the angle becomes arithmetic about distances.')
d.code(42,'Leibniz, both ways','Indiscernibility of identicals is rewriting. The converse is a trick: take `P` to be “is identical with `a`”.')
d.claims('Principia, and where I was wrong',[
  'Definition ∗13·01 defines identity in the Leibnizian way, over *predicative* functions. To get every function, we used the axiom of reducibility.',
  'In 1925 I said it has a purely pragmatic justification and is clearly not the sort of axiom with which we can rest content. Right, and late; the confidence that the foundations were secured was not earned.',
  'Lean’s `Eq` is an inductive type. Leibniz’s form is a theorem, because `Prop` is impredicative: a design from Coquand and Huet, not from me.',
  'Gödel (1944): *Principia* was “a considerable step backwards as compared with Frege” in formal precision. Substitution was never stated. `rw` is that rule, written down.'],kicker='Part five',tight=True)
d.claims('Where substitution fails',[
  'George IV wished to know whether Scott was the author of *Waverley*. It does not follow that he wished to know whether Scott was Scott.',
  'Lean has no intensional contexts: every function respects equality (`congrArg`).',
  'That is a decision about a language for mathematics, not a refutation of the philosophy of belief.'])
d.closing('What comes next',[
  'Two thirds is zero, and the machine is correct, because it told us exactly what it meant: floor division on ℕ, chosen by a default.',
  'A rewrite finds its motive mechanically. An induction needs a motive someone must invent. Next: *The Types Under the Proofs*, on induction and inductive types.'])
results.append(d.write())

# ======================= 8 =======================
d=Deck(8,'the-types-under-the-proofs','The Types Under the Proofs','The type theory Lean actually uses, Church’s simple theory of types, induction in Lean, and how the subject got here',BY,
       '2026-12-03-the-types-under-the-proofs.md',B.title_l7())
d.claims('Why the types matter',[
  'The type theory is the thing that makes “checking” mean anything.',
  'Lean’s type theory is not mine. I am an early contributor to the idea that expressions have types, not the author of this system.',
  'Everything in Lean is a *term*, and every term has a *type*. There is one language, not two. The universal quantifier is a Pi type. So is implication.'],kicker='Part one: the theory Lean uses')
d.code(0,'Universes and Sort','Quantifying over all types gives something one level up, in `Type 1`. Quantifying over all propositions gives something that is still a proposition.')
d.diagram('The ladder of universes',B.universes(),'`Prop` is `Sort 0`, and `Type u` is `Sort (u + 1)`. `Prop` is impredicative and the `Type` levels are not.','Universe hierarchy Prop : Type : Type 1 …')
d.code(1,'Universes are not cumulative','A `Type` is not automatically a `Type 1`.')
d.code(2,'The remedy: an explicit lift','The remedy is an explicit lift, `ULift`, which compiles.')
d.code(3,'Proof irrelevance','Any two proofs of the same proposition are definitionally equal. That compiles, and it is built into the kernel.')
d.code(4,'Definitional equality','Both compile, because addition on the naturals is defined by recursion on the second argument, so `n + 0` computes to `n`.')
d.code(5,'…and where computation stops','The same fact with the arguments swapped does not. It is true, but not by computation, and the proof needs induction.')
d.text_block(0,'The natural numbers','New data types are introduced by declaring their constructors. The natural numbers, in Lean’s core library, are these.')
d.code(6,'The recursor','When you declare an inductive type, Lean generates a *recursor*, the only way to take a value of the type apart. The `motive` is yours to choose.')
d.diagram('Nat.rec and its motive',B.nat_rec(),
  'Induction is not a special rule of logic added to arithmetic. It is what it means for the naturals to be generated by `zero` and `succ`.','Nat.rec recursor with its motive')
d.code(7,'The recursor computes','The function defined here doubles its argument by adding two at each step, and the kernel evaluated it at 3 to get 6.')
d.code(8,'Two recursors, two motives','The motive for `Or.rec` must land in `Prop`. The motive for `Eq.rec` may land in any sort.')
d.code(9,'Lean refuses','If you could eliminate `Or` into `Bool`, two equal proofs could give `true` and `false`. Then `true` would equal `false`.')
d.diagram('The restriction on large elimination',B.large_elim(),
  'A proof that something exists cannot be used to compute which thing. If you want the thing, put it in a `Type`, not in `Prop` with `∃`.','Large elimination: Or cannot map to Bool')
d.claims('Part two: Church',[
  'In 1940 Church published “A formulation of the simple theory of types”: two basic types, ι and o, and one operation, functions. λ is the only binding device.',
  'Church dropped the orders, took functions as primitive, and kept only the simple hierarchy of types.',
  'In 1950 Henkin allowed *general models*, and with that wider class Church’s system is sound and complete.',
  'Lean differs: dependent types, proofs as terms, `Prop` as a sort, inductive types as primitive, a constructive core.'],tight=True)
d.diagram('Curry–Howard',B.curry_howard(),
  'Howard’s manuscript of 1969, published in 1980: propositions correspond to types, proofs to terms, implication to function type.','Curry–Howard correspondence table')
d.code(10,'Structural induction','`sumTo n` adds the numbers from 1 to `n`; the claim is Gauss’s: twice the sum is `n(n + 1)`.',)
d.code(11,'The fact that defeated rfl','Look at the term: a function of `n` that applies a recursor. The tactic script was a way of writing this.')
d.code(12,'The same proof, with the motive written out','The `motive := fun n => 0 + n = n` is the whole of the mathematical content. Everything else is mechanical.')
d.code(13,'A user-defined type: binary trees','The second argument has *two* inductive hypotheses, one for each subtree.')
d.code(14,'Trees: our own induction principle','I state that principle myself, as a theorem, derive it from the recursor, and then use it.')
d.code(15,'Strong induction','Every number at least 2 has a prime divisor: the hypothesis applies to any smaller divisor `m`.')
d.code(16,'Strong induction from ordinary induction','The line `have key : ∀ n, ∀ m, m < n → P m` is the motive. Choosing it is the whole idea.')
d.code(17,'Rule induction','The motive now takes two arguments, the number *and the proof* that it is even.')
d.code(18,'Four uses of Ev','Ordinary induction on a number; induction on the *proof* `h : Ev n`, twice; and inversion, which is not induction at all.')
d.code(19,'Well-founded recursion','Lean accepts such definitions if you say what decreases and prove that it does.')
d.code(20,'The price: it does not compute','A function defined this way does not compute by `rfl`. `decide` also fails; `simp [gcd\']` succeeds.')
d.code(21,'A functional induction principle','One case for each branch of the definition, with the induction hypothesis exactly where the recursive call was.')
d.code(22,'Agreeing with Mathlib','Using it, we can show our function agrees with Mathlib’s.')
d.code(23,'Mutual recursion','Two functions each defined in terms of the other.')
d.code(24,'Reversing with an accumulator','The claim is that `revAux l acc` is `l.reverse ++ acc`.')
d.code(25,'The obvious attempt','The induction hypothesis is too weak, because `acc` was fixed before the induction began.')
d.code(26,'The lesson of generalizing','With `generalizing acc` the motive becomes “for every `acc`”, and `ih` applies to `x :: acc`.')
d.quote('The error message is a diagnosis',[
  'The error message is not an obstacle but a diagnosis: the goal that remains is the statement you needed to have proved all along.',
  'The hard part of a proof by induction is not running the machinery but deciding what to prove by induction.'],kicker='Part three: induction in Lean')
d.diagram('A short history',B.timeline(),
  'Types were invented to avoid a contradiction, made too elaborate, simplified, extended until inconsistent, repaired, and extended again.','Timeline of type theory, 1903 → Lean 4',kicker='Part four')
d.photo('russell-1916.jpg','Photograph of Bertrand Russell, 1916','A history of corrections',[
  'The idea of types comes from me; the simplification and the use of λ from Ramsey, Chwistek and Church; dependent types, proofs as terms and inductive types from Curry and Howard, Martin-Löf, and Coquand and his colleagues.',
  'Nobody got it right at the first attempt, and that includes me.'],RUSSELL_CREDIT)
d.closing('What I would keep',[
  'Most of the working mathematician’s induction is a choice of motive. The kernel checks the choice and does not make it. I think that is the right division.',
  'The foundations of Lean have been secured by a different method: by many people finding the faults, and by a small kernel that anyone may re-implement and check.'])
results.append(d.write())

json.dump(results,open('/workspace/russell-essays-slides/build-src/results.json','w'),indent=1)
for r in results: print(r['path'],r['slides'],r['code'],len(r['diagrams']))
