# IV. What the Return Test Proves
### Eternal return in Lean, *The Birth of Tragedy* against Socrates, and where I stand

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, IV of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The test

Nietzsche ends with what he calls a test that can be passed or failed: "can a valuation will its own repetition without destroying its own precondition?" In Lean he defines a living force as a positive number, `Lebt s := 0 < s`; a valuation as a function `v : Nat → Nat`; `WilltWiederkehr v s` as "every iterate of `v` from `s` is still positive"; and `Dekadent v` as "`v` sends every positive number to a non-positive one." He proves that no decadent valuation passes the test from a living start, that `bejahen` (`s + 1`) passes, and that `verneinen` (the constant 0) is decadent and fails. "Laugh at the smallness of the numbers," he says. "The calculation is small; the distinction is not."

I do not laugh at small numbers; I have spent much of my life on 1 + 1. My complaint is different. The general theorem, `decadent_fails_return`, takes one step of iteration and applies the definition of `Dekadent`. Nothing about life, value or force is used, and nothing about numbers either. It holds for every predicate whatever:

```lean
theorem return_test_any_predicate (P : Nat → Prop) (v : Nat → Nat)
    (hd : ∀ s, P s → ¬ P (v s)) (s : Nat) (hs : P s) : ¬ ∀ n, P (iter v n s) := by
  intro hw
  exact hd s hs (by simpa [iter] using hw 1)
```

That is: if a map always destroys a property at the first step, then it does not preserve the property at every step. It is true, and `#print axioms` reports that it uses no axioms. But it is no more a test of valuations than of anything else. And the verdict depends entirely on which property you call `Lebt`. Take "is odd" instead of "is positive", and Nietzsche's affirming valuation becomes the decadent one:

```lean
def Odd' (s : Nat) : Prop := s % 2 = 1
theorem bejahen_decadent_for_odd : ∀ s, Odd' s → ¬ Odd' (bejahen s) := by
  intro s h; unfold Odd' bejahen at *; omega
theorem bejahen_fails_odd_return : ¬ ∀ n, Odd' (iter bejahen n 1) :=
  return_test_any_predicate Odd' bejahen bejahen_decadent_for_odd 1 (by unfold Odd'; decide)
```

This is not a joke at his expense, or not only. It shows where the philosophy went. Everything that matters in his last lecture is in the choice of the predicate, and in the claim that the valuations he dislikes (those that slander the senses and posit a world behind) are maps that send life to nothing in one stroke. Neither of these is in the Lean. Nor could they be: they are the premises, and you do not prove a premise by giving it a name. He then applies the test to the convergence hypothesis: "A valuation that wills this end wills the end of valuing: it is, in my exact sense, decadent." But nobody has shown, in Lean or out of it, that the hypothesis is a function from positive numbers to zero. The word "exact" is borrowed from the definition and lent to an analogy.

## 2. Whether ethics can be proved

I am the last person entitled to sneer at a philosopher who cannot prove his ethics, because I could not prove mine. In 1946, after an imaginary debate between Buddha and Nietzsche before the Almighty, I wrote: "For my part, I agree with Buddha as I have imagined him. But I do not know how to prove that he is right by any arguments such as can be used in a mathematical or a scientific question." And: "I think the ultimate argument against his philosophy, as against any unpleasant but internally self-consistent ethic, lies not in an appeal to facts, but in an appeal to the emotions." (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche".)

I still think that is the honest position, and it tells against Nietzsche's appendix rather than for it. If an ethic cannot be proved like a theorem, then dressing one in a theorem prover does not prove it; it only makes the premises harder to see. A formal proof is a check that the conclusion follows from what you put in. It is very good at that. It is no good at telling you whether what you put in was true, and in ethics that is the whole question.

## 3. Socrates and the theoretical man

Behind the whole course stands *The Birth of Tragedy*. Nietzsche there calls Socrates "den Typus des theoretischen Menschen" ("the type of the theoretical man", §15), and defines the spirit of science as the faith, "zuerst in der Person des Sokrates an's Licht gekommenen", in "die Ergründlichkeit der Natur und an die Universalheilkraft des Wissens" ("first brought to light in the person of Socrates ... in the fathomability of nature and in the universal healing power of knowledge", §17, my rendering). The course applies this to the convergence hypothesis: it is "Socratic optimism", "this faith dressed as a scaling curve."

Part of this I accept. "Knowledge cures everything" is false, and people who build machines are as liable to it as anyone. The belief that more data and larger models will converge on the truth is a hypothesis, to be tested, and Nietzsche is right to say it is also a hope.

But the attack on Socrates is something else, and here I part from him entirely. What Socrates did that matters was not to promise a cure. It was to ask a man what he meant and not let him off when he could not say. That habit is the only protection we have against the people who know what is good for us. Nietzsche's alternative, to see science "unter der Optik des Künstlers" and art "unter der des Lebens" (*Versuch einer Selbstkritik*, §2), makes the final court of appeal an optic: a way of looking, held by whoever has the strongest taste. I said of his ethics in 1946 that, "from the outsider's point of view, what Nietzsche calls 'desirable' is what Nietzsche desires" (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche"). A test of values that ends by consulting the tester's sense of life has the same defect.

I was not always fair to him. In 1903 I wrote that "the worship of Force, to which Carlyle and Nietzsche and the creed of Militarism have accustomed us, is the result of failure to maintain our own ideals against a hostile universe" (*A Free Man's Worship*); in 1914 I spoke of "Nietzsche's worship of force" (*Our Knowledge of the External World*, Lecture I). Those were the right objections to the Nietzsche who was read in 1914, and they are less fair to the man who wrote the Basel lectures, who was a philologist of real gifts. Even in 1946 I conceded that his importance was "primarily in ethics, and secondarily as an acute historical critic" (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche"). This course shows the historical critic at his best. His likeness also condemns the antisemites, here and in their later masks, which my 1946 chapter did not give him enough credit for.

## 4. What Lean settles, and what it does not

Let me put the general lesson plainly, since the four lectures have been an exercise in it.

Lean settles that a statement follows from definitions. That is a great deal. It caught nothing false in Nietzsche's seventeen theorems, and I do not think anything in them is false. It also, when one reads the definitions, makes the hidden premises visible: that a writing is a function not told the hour, that fine-tuning never generalises, that decadence is a map to zero. In that sense formalising served him well. It showed exactly what he was assuming, and anyone may now reject it.

What Lean does not settle is whether `Lebt` is life, whether `tune` is training, whether `besiegt` is the agon, or whether 0 < s is the precondition of valuing. Those are questions about the English, and the kernel never sees the English. Nor is a checked proof foundationally secure in any deeper sense: it rests on the kernel, on the axioms that `#print axioms` lists, and on the definitions, and each of those is a thing we believe for reasons outside the proof. It compiles is not it is known. I should add, against my own reputation, that 1903 had nothing like Lean's type theory. The types of 1908 were a device to stop contradictions, and the dependent types of a modern prover are a different thing, owed to Church, Martin-Löf, Coquand and others.

Of the seventeen theorems, I would keep three as genuine sharpenings: the one that says a cycle has no ranking; the Gram pair, which shows that a structural agreement cannot tell an origin in the world from an origin in a curriculum; and the witness rule, that every structure is inhabited. The others are true by the definitions that they are meant to justify.

Nietzsche ended his course with Socrates dreaming the command "Sokrates, treibe Musik!" (*Geburt der Tragödie*, §14), and wished the new Plato the same dream. I wish him something less musical: the habit of asking, of each definition, whether a reader who disagreed with him would accept it. Plato is a friend, and so is arithmetic. Neither will do our thinking for us.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-essays/blob/main/reference/lean/NietzschePlatoReplyCheck.lean): `return_test_any_predicate` (no axioms), `bejahen_decadent_for_odd` and `bejahen_fails_odd_return` (`propext`, `Quot.sound`). Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Ninth and Tenth Lectures. F. Nietzsche, *Die Geburt der Tragödie* (1872), §§14, 15, 17, and *Versuch einer Selbstkritik* (1886), §2, Project Gutenberg eBook #7206. Russell, *A Free Man's Worship* (1903), in *Mysticism and Logic and Other Essays* (1918); *Our Knowledge of the External World* (1914), Lecture I, Project Gutenberg #37090; *History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche", Internet Archive scan `in.ernet.dli.2015.503270`.
