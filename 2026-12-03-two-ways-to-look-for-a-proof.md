# Two Ways to Look for a Proof

*A lecture on how a machine searches for a proof and how a person does, with worked examples in Lean 4 and Mathlib. Delivered by the Bertrand Russell likeness for Drew Arrowood, 3 December 2026.*

*A note on the code: every `lean` block below was compiled against Lean 4.34.1 and Mathlib v4.34.1 on 3 December 2026, and every one succeeds. Blocks marked `lean-fails` are attempts I ran that fail, with the error quoted. Lemma names were checked by the compiler, not from memory.*

## Looking is not the same as checking

Most of what I have said this evening was about checking: whether a proof, once written down, is correct. Lean does that better than any referee. Tonight's subject is the other half of the work, which is looking. Before there is a proof to check, someone has to find it, and finding is a different activity. I want to compare how a machine does it with how a person does it, on problems small enough that you can see every move.

I should say at the start what I got wrong, because it bears on the subject. When Whitehead and I finished *Principia*, we were confident that we had put mathematics on secure logical foundations. We had shown something narrower: that a great deal could be derived if you accepted the axiom of reducibility, which I could not defend as a truth of logic and later said so. And the book is a record of checking, not of finding. The derivations are set out so that each step can be verified. Nothing in it tells you how anyone came to see which steps to take. I spent years underrating that difference.

One more caution, so that nobody leaves with the wrong history. Lean's logic is not mine. It descends from Church's simple type theory and from the dependent type theories of Martin-Löf and Coquand. My ramified types were one early attempt to avoid the paradoxes, and they are not what Lean uses. I am a distant relative of the machine, not its parent.

## 1. What search means

When a person or a program works on a theorem in Lean, the situation at any moment is a *tactic state*: the hypotheses in hand and the goal wanted. You apply a tactic, and the state becomes one or more new states. A proof is a path from the starting state to a state with no goals left.

Think of it as a tree. At each state there are many moves: rewrite with this lemma, split into cases, apply that theorem, induct on this variable. If there are about twenty plausible moves at each state and the proof is ten steps long, blind search faces twenty to the tenth power, roughly ten trillion paths. A proof of thirty steps is beyond any computer, if the search is blind.

So every method below is a way of not trying everything. A *decision procedure* is an algorithm known in advance to settle a whole class of questions, so no search happens. *Rewriting* is a search with very few choices and a fixed direction. *Library lookup* searches over lemmas other people have already proved. A *learned guess* is a statistical judgement about which branch looks promising. I find the last the most interesting and the least understood. First, the plain cases.

## 2. Decision procedures: no search at all

The simplest fact worth stating: 97 is prime.

```lean
example : Nat.Prime 97 := by norm_num
example : Nat.Prime 97 := by decide
example : ¬ Nat.Prime 91 := by norm_num
```

All three succeed. `decide` works because primality of a natural number is decidable: Lean has a program that settles it, and the kernel can run it on 97. `norm_num` works differently. It has an extension that tests divisors and builds evidence the kernel can check; for 91 the evidence is a factorisation, `7 * 13`.

The two are not interchangeable. I tried 1,000,003:

```lean
example : Nat.Prime 1000003 := by norm_num
```

That compiles. But `decide` on the same number fails with "maximum recursion depth has been reached", and `decide +kernel`, which asks the kernel to evaluate directly, fails with "(kernel) deep recursion detected". The fact is equally true and equally simple. What differs is the method: `decide` runs a naive program step by step inside the logic, while `norm_num` runs a smarter one outside it and hands back something short to check. The cheap way to find a proof is often to find something cheap to check.

Next, linear arithmetic, the territory of `omega`:

```lean
example (x y : ℕ) (h₁ : 2 * x + 3 * y = 12) (h₂ : x ≥ 3) : y ≤ 2 := by omega
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by omega
```

Both succeed at once. Within its fragment, `omega` is complete: a true claim is proved, a false one is refuted. It is also strictly limited. It knows addition, multiplication by constants, and division and remainder by constants; nothing nonlinear. When I asked it to finish an induction step about a product of three consecutive numbers, it failed and offered a counterexample in which `(k + 1) * (k + 2) * (k + 3)` was an unrelated quantity. Within its fragment it is infallible; outside, it is blind.

Bounded questions are decidable too. This compiles:

```lean
example : ∀ n < 50, 6 ∣ n * (n + 1) * (n + 2) := by decide
```

It checks all fifty cases, and that is a proof, because the quantifier is bounded. It says nothing about n = 51, and that gap is where a person has to take over.

A decision procedure is not intelligence. It is a theorem about a class of problems, proved once by a person and used forever. When we say the machine "found" that 97 is prime, we mean Lean applied a method somebody else had already found.

## 3. Rewriting and library lookup

`simp` takes the lemmas marked as simplification rules, treats each as a left-to-right rewrite, and applies them until nothing more applies. That restriction makes it fast, and makes it unable to find a proof that needs you to complicate something first.

```lean
example (a b : ℕ) : a + b + 0 = b + a := by
  simp [Nat.add_comm]
```

`simp` deletes the `+ 0` and then uses commutativity as an extra rewrite. A rule like commutativity could loop forever, swapping `a + b` and `b + a`, so Lean's simplifier applies such rules only when they move the term to an earlier position in a fixed order. That guard was designed by people. The machine did not discover it.

The other kind of lookup is a search over the library. `exact?` asks Lean to find a lemma in Mathlib that closes the goal exactly. Three real queries and what came back:

```lean
example (a b : ℕ) : a + b = b + a := by exact?
-- Try this: exact Nat.add_comm a b

example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact?
-- Try this: exact Nat.le_of_dvd hb h

example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := by exact?
-- Try this: exact Nat.exists_infinite_primes n
```

The third deserves a pause. I asked whether, for every n, there is a prime at least as large as n, and the search found Euclid's theorem, already proved and named. The machine did not prove that the primes are infinite. It remembered that someone had. That is no criticism; most mathematics is done that way, by people as well.

The same tool also fails, and the failures teach more. I stated the sum of the first n odd numbers as a fresh goal:

```lean-fails
example (n : ℕ) : ∑ i ∈ range n, (2 * i + 1) = n ^ 2 := by exact?
-- error: `exact?` could not close the goal.
```

It could not, and this did not look like a gap in my setup: `aesop` also failed ("made no progress"), `omega` failed, and `simp [Finset.sum_range_succ]` made no progress either. `omega` explains itself: it treated the sum and the square as unrelated numbers. A person would notice that the sum runs over `range n`, which suggests induction on `n`, and would not go shopping. I will give that proof shortly.

## 4. `aesop`: best-first search

`aesop` is the first tool here that deserves the name search without apology. It keeps a set of goals and a set of rules, each with a priority, expands the most promising goal first, and backtracks when a branch fails. It is the textbook best-first search of artificial intelligence, applied to tactic states, with rules written by people.

```lean
example (p q r : Prop) (hpq : p → q) (hqr : q → r) : p → r := by aesop
example (s t : Set ℕ) : s ∩ t ⊆ s := by aesop
```

Both succeed. They are propositional plumbing, chaining implications and unpacking an intersection, and that is exactly where best-first search with safe rules shines: the branching is small.

Now give it a piece of number theory. If `p` is prime and `2 ∣ p`, then `p = 2`:

```lean-fails
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : p = 2 := by aesop
-- error: Tactic `aesop` failed, made no progress
```

It makes no progress at all. Yet the fact is a one-line use of a Mathlib lemma, and either of these works:

```lean
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : p = 2 := by
  have := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp h
  omega

example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : p = 2 := by
  have := hp.eq_one_or_self_of_dvd 2 h
  omega
```

The second reads: since `p` is prime, any divisor of `p` is 1 or `p`; apply that to the divisor 2, giving "2 = 1 or 2 = p"; `omega` finishes. Someone who has read the definition of a prime sees this at once. The search procedure has no way to know that this one fact, out of thousands in the library, is the relevant one. That is the central difficulty, and I will name it plainly: the hard part of search is not trying moves. It is knowing which moves are worth trying.

## 5. Learned search

This is where the field has moved fastest, and I will speak only about things I could check.

A learned prover replaces hand-written priorities with a neural network that looks at the tactic state and proposes what to do. The best documented example is DeepMind's AlphaProof, described in *Nature* in November 2025. It works inside Lean: the state is the tactic state, the action is a tactic written as text, and each tactic costs a small penalty, so shorter proofs score better. A transformer of about three billion parameters proposes tactics and estimates how promising a state is, and an AlphaZero-style tree search uses those estimates to decide where to look. It was trained by reinforcement learning on millions of problems translated into Lean automatically. At the 2024 International Mathematical Olympiad it solved three of the five non-geometry problems, including the hardest; together with a separate geometry system, that reached the level of a silver medal. As I read the paper, experts formalised the problem statements beforehand and the computation ran for days rather than the students' four and a half hours. I do not mention that to belittle the result, which is remarkable, only because the comparison is fair when it is stated.

A different design is DeepSeek-Prover-V2, an open model for Lean 4 released in April 2025. Its authors describe a large general model that first writes a proof outline as a chain of `have` statements, each left as `sorry`, after which a smaller prover fills in each gap. They report 88.9 per cent on the miniF2F benchmark of competition problems, but with 8,192 attempts allowed per problem; the same paper gives about 62 per cent for a single attempt. A score reached after thousands of tries and one reached on the first are different achievements.

Notice what that design does. It imitates how people write proofs: sketch the lemmas first, fill in details later. The sketching step is a human technique, mechanised.

And there is the case nobody could have written about a year ago. On 20 November 2026 Levent Alpöge released a proof of the Riemann hypothesis as a Lean library of some 17 million lines, which the reports say was produced with the help of Anthropic's Claude model. The next day the Lean FRO and the Mathlib Initiative certified it: the code compiles, it proves exactly Mathlib's statement of the hypothesis, and several independent checkers accepted the exported proof. I do not dismiss this, and I could not if I wished; the checking was done by people who are not credulous. I draw one lesson, which fits tonight's subject. What deserves our trust is the certificate, not the search. I cannot tell you how the search divided between human insight and machine labour, and the verdict does not depend on it, because the kernel does not care how a proof was found. That is the great virtue of separating finding from checking, and it is the arrangement I wanted *Principia* to have and could not provide.

What I have not seen is a good explanation of why a trained network's judgement about which tactic to try is any good. These systems work, and I would not have predicted it. I have no theory, and will not pretend to one. I will say only that the judgement is statistical, learned from many proofs written by people. The machine's taste is made out of ours.

## 6. How a person looks

Now three problems the way a person would take them.

### The odd numbers

The sum of the first n odd numbers is n squared: 1, then 1 + 3 = 4, then 1 + 3 + 5 = 9. A person sees the pattern after three cases and thinks: the sum for n + 1 is the sum for n plus the next odd number, 2n + 1, and n² + 2n + 1 is (n + 1)². That thought is the proof. The choice of induction was the whole discovery.

```lean
open Finset in
theorem sum_odds (n : ℕ) : ∑ i ∈ range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Read it as a transcript of the thought. `induction n` is the decision to induct. `zero` is the empty sum, which `simp` settles. In the successor case, `Finset.sum_range_succ` peels off the last term, `ih` replaces the rest by `k ^ 2`, and `ring` checks that k² + (2k + 1) = (k + 1)². Three of those steps are mechanical. The first line is the only one that needed a mathematician, and it is the line the automatic tools did not write.

Let me be careful. A machine can learn to write that line; a language model trained on proofs has seen this induction many times. The point is not that machines cannot. It is that the capacity lives in the part of the system that learned from people, not in the search procedure.

### Euclid

Euclid's theorem says there is no largest prime. Mathlib has it already, as we saw. But the hand proof is worth looking at as a piece of search, because the whole of it hangs on one invention. (Euclid himself multiplied a given list of primes and added one; the version with a factorial is the one usually taught, and the one that is convenient in Lean.)

Suppose you want a prime larger than n. The inventive step is to build `n! + 1`. Since `n!` is divisible by every number from 1 to n, `n! + 1` leaves remainder 1 on division by each of them. So no prime factor of `n! + 1` is at most n, and every number greater than 1 has a prime factor. A prime larger than n exists.

No search procedure proposes `n! + 1`. It is an auxiliary object that appears nowhere in the statement of the theorem, invented because it has a useful property. The statement mentions only primes and the order on the naturals. A search over tactic states can find the factorial only if it is already among the terms the search is allowed to try, and the difficulty is that the supply of terms is infinite.

Here is the proof in Lean, using `Nat.minFac`, the smallest prime factor:

```lean
theorem euclid (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hne : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  set p := (n.factorial + 1).minFac with hp
  have hprime : p.Prime := Nat.minFac_prime hne
  refine ⟨p, ?_, hprime⟩
  by_contra hle
  have hle : p ≤ n := not_lt.mp hle
  have hdvd_fact : p ∣ n.factorial := Nat.dvd_factorial hprime.pos hle
  have hdvd_succ : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  have : p ∣ 1 := (Nat.dvd_add_right hdvd_fact).mp hdvd_succ
  exact hprime.one_lt.ne' (Nat.dvd_one.mp this)
```

In order: the first `have` records that `n! + 1` is not 1, because `n!` is positive. Then `p` is the smallest prime factor of `n! + 1`, and `Nat.minFac_prime` says it is prime. To show `n < p` we argue by contradiction: suppose `p ≤ n`. Then `p` divides `n!`, by `Nat.dvd_factorial`. Also `p` divides `n! + 1`. So `p` divides the difference, which is 1, and a prime cannot divide 1.

The two routes tell different stories. `exact?` gave a pointer to a name. The hand proof says why there must be more primes. Both are correct, and only the second is something you could teach a student.

### The square root of two

Third, the irrationality of the square root of 2, known to the Greeks and not shorter since. In Mathlib:

```lean
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

example : Irrational (Real.sqrt 2) := by
  simpa using Nat.prime_two.irrational_sqrt
```

`exact?`, asked the same question, answered `exact irrational_sqrt_two`. Library lookup at its best: the goal matches a theorem's statement exactly.

The interesting part is the argument underneath. Assume `p² = 2q²` in natural numbers with `q` positive. Then `p²` is even, so `p` is even, say `p = 2r`; then `q² = 2r²`, so `q` is even too, and we have a smaller solution. Repeat, and you get an endless descent, which is impossible among natural numbers. Formalised, the descent becomes a strong induction:

```lean
theorem no_sq_double (p q : ℕ) (hq : 0 < q) : p ^ 2 ≠ 2 * q ^ 2 := by
  induction p using Nat.strong_induction_on generalizing q with
  | _ p ih =>
    intro h
    have h2 : 2 ∣ p ^ 2 := ⟨q ^ 2, h⟩
    have hp : 2 ∣ p := Nat.prime_two.dvd_of_dvd_pow h2
    obtain ⟨r, rfl⟩ := hp
    have h' : q ^ 2 = 2 * r ^ 2 := by nlinarith
    have hq2 : 2 ∣ q := Nat.prime_two.dvd_of_dvd_pow ⟨r ^ 2, h'⟩
    obtain ⟨s, rfl⟩ := hq2
    have h'' : r ^ 2 = 2 * s ^ 2 := by nlinarith
    have hs : 0 < s := by omega
    have hr : r < 2 * r := by
      rcases Nat.eq_zero_or_pos r with h0 | h0
      · subst h0; simp at h''; omega
      · omega
    exact ih r hr s hs h''
```

Two phrases carry the idea. `strong_induction_on` says the quantity going down is `p`. `generalizing q` says the denominator must be free, so the induction hypothesis can be used with a different `q`; fixed to one `q`, it would be useless, because the descent changes both numbers. Those two phrases are the reading of the argument, and they are what a person supplies. `nlinarith` handled the two nonlinear rearrangements and `omega` the small order facts, but the shape of the descent came from understanding the Greek argument. This is what I mean by reading a failed attempt: if you try induction with `q` fixed, the stuck goal tells you what is missing.

## 7. Divisibility, where the two meet

One more family, because here machine and person cooperate best. The claim: for every natural number n, six divides n(n + 1)(n + 2).

One proof is by cases on the remainder of `n` modulo 6, which gives six small cases, each a computation:

```lean
theorem six_dvd (n : ℕ) : 6 ∣ n * (n + 1) * (n + 2) := by
  have h2 : n % 6 < 6 := Nat.mod_lt _ (by norm_num)
  have : n % 6 = 0 ∨ n % 6 = 1 ∨ n % 6 = 2 ∨ n % 6 = 3 ∨ n % 6 = 4 ∨ n % 6 = 5 := by omega
  rw [Nat.dvd_iff_mod_eq_zero]
  rcases this with h | h | h | h | h | h <;>
    simp [Nat.mul_mod, Nat.add_mod, h]
```

This is search in the good sense. The case split is the only idea; `omega` shows the cases are exhaustive and `simp` with the modular rewrite rules disposes of each. A machine does this well and a person finds it dull, which is as it should be.

The other proof uses structure. The new product `(k + 1)(k + 2)(k + 3)` equals the old one, `k(k + 1)(k + 2)`, plus `3(k + 1)(k + 2)`, and the second term is a multiple of six because `(k + 1)(k + 2)` is even:

```lean
theorem six_dvd_ind (n : ℕ) : 6 ∣ n * (n + 1) * (n + 2) := by
  induction n with
  | zero => simp
  | succ k ih =>
    obtain ⟨a, ha⟩ := ih
    obtain ⟨b, hb⟩ := (Nat.even_mul_succ_self (k + 1)).two_dvd
    have e : (k + 1) * (k + 1 + 1) * (k + 1 + 2)
        = k * (k + 1) * (k + 2) + 3 * ((k + 1) * (k + 1 + 1)) := by ring
    rw [e, ha, hb]
    exact ⟨a + b, by ring⟩
```

The identity `e` is the human idea. The rest is bookkeeping: unpack the two divisibility facts into witnesses `a` and `b`, rewrite, and see that 6a + 3 · 2b = 6(a + b). I stated the identity; `ring` did not have to discover it, only confirm it. That is the typical division of labour: a person supplies the decomposition, a procedure verifies it.

The same shape gives a standard cube fact over the integers, using residues modulo 3:

```lean
theorem three_dvd_cube_sub (n : ℤ) : 3 ∣ n ^ 3 - n := by
  have h : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2 := by omega
  rw [Int.dvd_iff_emod_eq_zero]
  rcases h with h | h | h <;>
    simp [pow_succ, Int.sub_emod, Int.mul_emod, h]
```

Incidentally, my first attempt at this one failed, and the failure is the same lesson as the bounded `decide` earlier. I rewrote `n ^ 3 - n` as `(n - 1) * n * (n + 1)` and tried `decide +revert`; Lean answered "failed to synthesize Decidable", because the quantifier ranges over all integers and cannot be checked by running cases. The remedy was to reduce to finitely many residue classes first, which is what the proof above does.

## 8. Fermat

Last, Fermat's little theorem: for a prime `p` and `a` not divisible by `p`, `a^(p−1) ≡ 1` modulo `p`. Mathlib states it in the integers modulo `p`:

```lean
example (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) : a ^ (p - 1) = 1 :=
  ZMod.pow_card_sub_one_eq_one ha

example (p : ℕ) [Fact p.Prime] (a : ZMod p) : a ^ p = a := ZMod.pow_card a

example : (2 : ZMod 97) ^ 96 = 1 := by decide +kernel
```

All three compile. The first two are library facts, found by name. The third is one numerical instance, checked by computing in the kernel; it is a pleasing test of the general theorem and no proof of it. The classical human proof multiplies the residues 1, 2, …, p − 1, multiplies each by `a`, observes that this merely rearranges the same set, and cancels. The idea is the rearrangement, a bijection that appears nowhere in the statement.

## 9. What the contrast shows

Seven examples suggest a pattern, which I state as carefully as I can, since I am prepared to be corrected.

First: a machine looks by *enumerating within a space someone has defined*. The space can be vast, as with AlphaProof's tree, and the enumeration can be guided by learned judgement, but it works because people shaped the space: the tactics, the library, the training data. When it fails, as `aesop` did on `p = 2`, the needed move lay outside the space or too deep inside it.

Second: a person looks by *changing the space*. Inventing `n! + 1` is not a choice among moves; it enlarges what the moves can mention. Generalising `q` alters the statement so the right hypothesis is available. Choosing to induct at all, for the odd numbers, is a decision about the shape of the whole proof. And a person reads a failed attempt as information about the problem. I know of no search program whose failures are read that way by the program itself, though I would not like to say none will be.

Third: the contrast is not between a fixed machine and a fixed human. The learned provers are trained on the output of people and absorb some of the habits I have called human. A model that has seen many proofs of Euclid's theorem will write `n! + 1` without trouble. Whether it understands why is a question I cannot answer, and I notice it has not been answered about people either. What is observable is this: the reported successes on hard problems have needed days of computation, thousands of attempts, or human formalisation. That may change. I have been wrong before about what could be mechanised, and my confidence that *Principia* had secured the foundations was misplaced. I will not now commit the opposite error and announce what cannot be done.

Fourth, the division of labour I keep returning to. In every example the final act was a check by the kernel, and the kernel does not care who found the proof. So the question "who is better at finding proofs, the person or the machine?" can be settled by experiment without risk to the integrity of the result. A wrong proof from either will be rejected. A person can use a machine's guesses as freely as a colleague's, and trust them exactly as far as the kernel permits.

## 10. What I changed my mind about

I began the evening fearing that the machine would make mathematics duller. I now think it makes the dull parts cheaper and the rest more visible. When `omega` disposes of a linear fact, no one is poorer. What is left for the mathematician, after the procedures have done what procedures can, is the list I have been giving: choose the induction, invent the auxiliary object, notice the analogy, read the failure. I once thought that if the logical part of mathematics were fully mechanised, little of interest would remain. I had it the wrong way round. Once the logic is mechanised, the interesting part is what remains.

The practical advice is plain. When you have a goal in Lean, try the decision procedures first, because they cost nothing and cannot mislead. Ask `exact?` whether someone has already done it. Let `simp` and `aesop` clear the plumbing. And when all of that fails, as it will on anything worth proving, stop typing and think about what the proof is *about*. The cost of failing is low, since the kernel tells you at once, and the reward for thinking is the one part of the exercise that cannot be bought with computing time.

*End of lecture.*
