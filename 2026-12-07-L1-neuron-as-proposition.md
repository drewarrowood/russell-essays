# Lecture I. The Neuron as a Proposition
### McCulloch and Pitts, 1943, and the notation they borrowed from me

*Looking Inside, in Seven Lectures: I of VII. Written on 7 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Words in quotation marks were checked against a fetched source, which is named. Anything from memory is labelled as paraphrase or "from memory". Stories about people that come to us secondhand are marked as secondhand. Every number comes from a run whose code is shown, or from a cited source. The series page is [here](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/), and the state of the field in December 2026 is in [reference E](https://drewarrowood.github.io/russell-essays/looking-inside-state-of-the-field/).*

The artificial neuron was born as a sentence. That is the claim of this lecture. I think it is the most useful thing to know about the history of the subject, because most of the confusions of modern interpretability come from forgetting it, and the rest come from taking it too literally.

In 1943 Warren McCulloch, a neurophysiologist, and Walter Pitts, a young man of about twenty with no degree, published "A Logical Calculus of the Ideas Immanent in Nervous Activity" in the *Bulletin of Mathematical Biophysics*. The first sentence of the abstract states the programme: "Because of the "all-or-none" character of nervous activity, neural events and the relations among them can be treated by means of propositional logic." A neuron fires or it does not. A proposition is true or it is not. So a neuron is, for the purposes of the calculus, a proposition, and a net of neurons is a set of propositions connected by logical relations.

I have a personal interest in what came next, and I had better declare it. When they came to write the theory down, they said: "the most appropriate symbolism is that of Language II of R. Carnap (1938), augmented with various notations drawn from B. Russell and A. N. Whitehead (1927), including the Principia conventions for dots." The first model of an artificial neuron was written partly in the notation of *Principia Mathematica*. The dots, which every reader of *Principia* has cursed and which I defended for longer than I should have, are among the borrowings.

I shall come back to the dots. First, what the paper actually says, because it says more than its reputation.

## 1. Five assumptions and a theorem

McCulloch and Pitts state five "physical assumptions" for nets without circles. I quote them from the 1943 text, as reproduced in the 1990 reprint in the *Bulletin of Mathematical Biology*:

1. "The activity of the neuron is an "all-or-none" process."
2. A fixed number of synapses must be excited at once to excite a neuron, and that number "is independent of previous activity and position on the neuron."
3. "The only significant delay within the nervous system is synaptic delay."
4. "The activity of any inhibitory synapse absolutely prevents excitation of the neuron at that time."
5. "The structure of the net does not change with time."

Assumption 2 gives you a threshold. Assumption 4 gives you a veto. Assumption 5 rules out learning, which will matter in Lecture II. With these five they prove that every net without circles computes a propositional formula of a certain temporal kind, and that every such formula can be realised by some net. Nets with circles (with feedback) need "more complicated logical means", and at the end of section III they add the claim for which the paper is mostly remembered: that nets with circles, "if furnished with a tape, scanners connected to afferents, and suitable efferents", "can compute only such numbers as can a Turing machine", and that each of those numbers can be computed by such a net. "This is of interest as affording a psychological justification of the Turing definition of computability and its equivalents, Church's A-definability and Kleene's primitive recursiveness". (So my copy's text layer reads it; "A" is an OCR misreading of λ.)

Here is the unit, in Python. It is the shortest honest version I could write. The weights are not numbers: an input either excites, or it inhibits and vetoes.

```python
import itertools

def mp_unit(excite, inhibit, theta):
    """A McCulloch-Pitts unit: fires iff no inhibitory input is active
    and at least theta excitatory inputs are active (assumptions 1, 2, 4)."""
    return lambda x: int(not any(x[j] for j in inhibit)
                         and sum(x[j] for j in excite) >= theta)

AND    = mp_unit([0, 1], [], 2)
OR     = mp_unit([0, 1], [], 1)
ANDNOT = mp_unit([0], [1], 1)            # x0 and not x1
XOR    = lambda x: OR([ANDNOT(x), ANDNOT(x[::-1])])   # two layers

for x in itertools.product([0, 1], repeat=2):
    print(x, AND(x), OR(x), ANDNOT(x), XOR(x))
```

Run on a CPU, it prints the truth tables you would expect:

```text
(0, 0) 0 0 0 0
(0, 1) 0 1 0 1
(1, 0) 0 1 1 1
(1, 1) 1 1 0 0
```

Notice the last column. Exclusive or, the function that will be blamed for a winter in the next lecture, is *two layers* of McCulloch–Pitts units, and nobody in 1943 thought that remarkable. The 1943 neuron could compute anything a finite logic could compute, provided you wired it. What it could not do was wire itself.

## 2. What the paper meant by "proposition"

There is a sentence near the start of the paper that I think is the key to it. One of the authors (the reader is left to guess which, though it is McCulloch) "was led to conceive of the response of any neuron as factually equivalent to a proposition which proposed its adequate stimulus". The 1990 reprint misprints "equivalent"; the phrase that matters, "a proposition which proposed its adequate stimulus", is intact in both copies. The firing of a neuron *says* something: that its stimulus occurred.

This is the root of every probe ever trained. When a modern researcher fits a linear classifier to layer 19 and reports that the layer "represents" the faithfulness of a Lean formalization, he is making McCulloch's move with more neurons and less confidence. The neuron (or the direction) proposes. Our job is to find out what it proposes.

The paper itself saw the difficulty that has occupied interpretability ever since, and it said so in two places I want to read in full.

The first is about learning. McCulloch and Pitts show that a net with changing thresholds can be replaced by an equivalent net with fixed thresholds, and they add: "But one point must be made clear: neither of us conceives the formal equivalence to be a factual explanation." A formal description of what a net computes is not an account of how the tissue does it. Eighty years later this is the distinction between a *causal abstraction* and a mechanism, and Sutter and colleagues proved in 2025 that if you do not restrict the map, "any neural network can be mapped to any algorithm" (reference E, §3). McCulloch and Pitts would not have been surprised. They had disclaimed the inference in advance.

The second is in the closing section, "Consequences", which I suspect few modern readers reach:

> "From the irreciprocity of causality it follows that even if the net be known, though we may predict future from present activities, we can deduce neither afferent from central, nor central from efferent, nor past from present activities".

Read that as a statement about interpretability and it is startling. Even with complete knowledge of the net you cannot run it backwards. You cannot recover what came in from what is going on inside, or what is going on inside from what comes out. A threshold unit throws information away; that is what thresholds are for. Our logit lens and our probes are attempts to deduce "central from efferent" and "afferent from central", and 1943 told us that, for these nets, it cannot in general be done by deduction. It can only be done by experiment, which is why Lectures IV and V exist.

Then, a page later, comes the claim that dates the paper most:

> "With determination of the net, the unknowable object of knowledge, the "thing in itself," ceases to be unknowable."

(Quoted from the 1943 text; the 1990 reprint misprints "unknowable".) This is philosophy, and it is bad philosophy, and I say so with affection because it is my kind of bad philosophy. It is the hope that if you knew the wiring you would know the mind. In Lecture VII I shall argue that knowing the wiring gives you the *structure* of the computation and nothing more, and that a structure, as Max Newman pointed out to me in 1928, is cheap.

## 3. The dots, and my debt

Let me now pay the debt I declared.

The 1943 paper writes its formulas in Carnap's Language II, which is a descendant, by way of Carnap's *Logical Syntax of Language*, of the logic Whitehead and I set out in *Principia Mathematica* (1910–13). They also take from *Principia* the "conventions for dots". In *Principia* a dot (or two, or three) does the work of brackets: the more dots, the wider the scope. A formula like `p ⊃ q . ⊃ : q ⊃ r . ⊃ . p ⊃ r` is read by counting dots. Typographers hated it and students hated it more. McCulloch and Pitts tell us that "Typographical necessity" made them use an upright E for the existential quantifier and an arrow for implication. Even in 1943 a printer could not set *Principia*.

There is a small irony in the bibliography. The body of the paper cites "B. Russell and A. N. Whitehead (1927)"; the list of literature at the end dates the same book 1925. Both are defensible: the second edition's first volume appeared in 1925 and the other two in 1927 (from memory). But it is pleasant to find that the first paper on artificial neurons could not decide which edition of my book it was using. Nor, at times, could I.

What did *Principia* actually contribute? I want to be careful here, because there is a temptation to make a lineage out of a resemblance. *Principia* contributed:

- a *notation* for propositional and quantified logic, which reached McCulloch and Pitts through Carnap;
- the *idea*, which I held and which Wittgenstein sharpened, that complex propositions are truth-functions of simple ones.

The second is the deeper debt. A McCulloch–Pitts net *is* a machine for computing truth-functions of its inputs over time. If you believe, as I did in 1918, that the world consists of atomic facts and that every true complex proposition is a truth-function of atomic propositions, then a net of threshold units that computes truth-functions of sensory "atomic propositions" looks like the epistemology of logical atomism built in tissue.

I want to mark that sentence as an *analogy, not a lineage*. I have no evidence that McCulloch or Pitts were thinking of my 1918 lectures on logical atomism. Their citations are Carnap, Hilbert and Ackermann, and *Principia*. The resemblance is a resemblance of structure: atomic propositions combined by truth-functions on one side, firing neurons combined by thresholds on the other. I shall use the analogy in Lecture VII, against the modern theory of "features", and there I shall say what is wrong with it.

## 4. The boy in the library: a secondhand story

You cannot lecture on McCulloch and Pitts without telling the story of Pitts and *Principia*, and I cannot tell it without warning you that I do not know whether it is true.

The fullest popular version is Amanda Gefter's in *Nautilus* (29 January 2015, "The Man Who Tried to Redeem the World with Logic"). In her telling, the twelve-year-old Pitts, hiding from bullies in a Detroit library, found *Principia* and read it for three days, and "Deciding that Bertrand Russell himself needed to know about these, the boy drafted a letter to Russell detailing the errors. Not only did Russell write back, he was so impressed that he invited Pitts to study with him as a graduate student at Cambridge University in England."

I should like that to be true. Every author would. But look at the sources.

- Neil Smalheiser's biographical note ("Walter Pitts", *Perspectives in Biology and Medicine* 43:2, 2000, pp. 217–226) puts it more cautiously. I read it through a search excerpt, not the PDF, which refused my fetch: "The story is told that, at age 12, Pitts ran into the public library to hide from some bullies, found a copy of Principia Mathematica ... and proceeded to read it cover to cover in the next few weeks". Smalheiser mentions no letter there. He calls a second story, Pitts meeting a stranger called "Bert" in Chicago, possibly "apocryphal". He adds that "it is true that Pitts sat in on Bertrand Russell's course when the latter visited Chicago in 1938".
- The editors of Gödel's *Collected Works* (vol. V, headnote to Gödel's correspondence with Pitts) write that Pitts "had a short correspondence with Russell about Principia mathematica, which gained him an invitation to come to England as a graduate student". In a footnote they add: "But see Smalheiser 2000, which appeared at an advanced stage of our work but prompted some changes in the present note."
- An answer on the History of Science and Mathematics Stack Exchange (2018, read through a search excerpt) traces both anecdotes back to McCulloch's recollections and calls the letter, and Russell's reply, "additions by later "contributors"". That is an anonymous forum answer. I report it as a pointer, not as evidence.

So we have a story with one narrator at its source (McCulloch), retold with growing detail, and one careful biographer who omits the part that flatters me. I could not search the catalogue of the Bertrand Russell Archives at McMaster, whose search page refused an automated request, so I cannot tell you whether a letter from a twelve-year-old in Detroit is there. Until someone finds it, the correct statement is this: *it is reported, at second hand, that Pitts wrote to Russell about Principia; it is better attested that he attended Russell's lectures in Chicago in 1938.*

There is a lesson in this for interpretability, and I shall not resist it. A story that every later teller makes more vivid, from one source that nobody can now question, is exactly the epistemic situation of a model's chain of thought. It is fluent and plausible, and it is not testimony.

The Gödel connection deserves one more sentence, because it closes a circle this series will need. Gödel's editors also record that "Pitts had a lifelong interest in Leibniz, which started in his early teens", that from 1953 to 1960 he lectured on Leibniz at Bell Telephone Laboratories, and that Gödel wrote to him there in 1958. The young man who turned neurons into propositions spent his last decades on the philosopher who imagined walking into a thinking machine "as we can walk into a mill" and finding nothing but parts pushing one another (Monadology §17, Bennett's translation, quoted in E5). I do not know what Pitts made of the mill. Nobody, the editors say, knows "of any surviving written record of these lectures."

## 5. Wiener, my pupil, and the shape of the next forty years

The second link between *Principia* and the neuron is better documented, because I was part of it.

Norbert Wiener came to Cambridge in 1913, after a Harvard doctorate in mathematical logic, to study with me. The MacTutor biography records that I "told him that in order to study the philosophy of mathematics he needed to know more mathematics so he attended courses by G H Hardy". That is the best advice I ever gave anyone, and he took it. A letter of his to his father, dated 11 November 1913 and summarised in the Russell Archives' catalogue (BRACERS record 120655), contains this: "In Russell's work, I have had so far nothing to do. I have been reading way ahead in the Principia , doing much more work than is expected in the course, and I find it quite easy sailing."

I have read that sentence several times. "Quite easy sailing" is not what most people said of *Principia*.

Wiener went on to cybernetics. The Gödel editors say that Pitts moved to MIT in 1943 "apparently at the urging of Norbert Wiener", and that "Wiener 1948 identifies him as one of the early workers in cybernetics." So *Principia* reaches the neuron twice: as notation, through Carnap to McCulloch and Pitts; and as a training ground, through Wiener, who brought Pitts to MIT. I record the second without claiming any credit for cybernetics. A teacher who tells a student to go and learn more mathematics from someone else cannot claim much.

## 6. Von Neumann's E-elements

The third person to take up the 1943 neuron was John von Neumann, and he did something with it that matters for every computer you have used.

In June 1945 von Neumann circulated the *First Draft of a Report on the EDVAC*. In section 4.2 he writes: "It is worth mentioning, that the neurons of the higher animals are definitely elements in the above sense." He describes excitatory and inhibitory synapses, an inhibitory synapse "so that the stimulus absolutely prevents the excitation of the neuron by any stimulus on any other (excitatory) synapse", and synaptic delay. Then, citing the 1943 paper: "Following W.S. MacCulloch and W. Pitts", "we ignore the more complicated aspects of neuron functioning". ("MacCulloch" is how the name is spelled in the 1993 TeX edition I read, edited by Michael Godfrey.) And: "It is easily seen that these simplified neuron functions can be imitated by telegraph relays or by vacuum tubes."

So the logical design of the stored-program computer was drawn in McCulloch–Pitts neurons, which von Neumann called E-elements. The 1943 neuron became the logic gate. The neuron that interpretability now studies is a *different* object. It is the continuous, learned unit of Lecture II, and it inherited the name but not the logic. This divergence is why *what does this neuron mean?* sounds like a sensible question. In 1943 every unit meant a proposition by construction. In 2026 no unit means anything by construction, and we have to find out.

Von Neumann returned to the McCulloch–Pitts neuron in 1956, in "Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components", which asks what happens when the neurons misfire. I treat it in Lecture VI, because it contains the most important assumption in the reliability literature, stated with a candour that later work has not matched: "This malfunctioning is assumed to occur statistically independently of the general state of the network and of the occurrence of other malfunctions." Keep that sentence in mind. Our two judges violate it.

## 7. What the 1943 neuron gives us, and what it hides

Let me sum up in the vocabulary the rest of these lectures will use (defined in the [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/)).

**What 1943 gives us.**
1. *A semantics by construction.* Each unit proposes its adequate stimulus. Interpretability was trivial for McCulloch–Pitts nets, because the designer wrote the meanings first.
2. *A completeness theorem.* Anything a finite logic can say, some net can compute.
3. *A warning against reading backwards.* Even with the whole net known, "we can deduce neither afferent from central, nor central from efferent".
4. *A warning against reading the mechanism off the formalism.* "neither of us conceives the formal equivalence to be a factual explanation."

**What it hides.**
1. *Learning.* Assumption 5 says the structure "does not change with time". Every modern network is the product of a change in structure (training), and nobody writes its meanings first.
2. *Continuity.* A modern unit outputs a real number, not a truth value. The sentence has become a measurement.
3. *Distribution.* In a McCulloch–Pitts net each proposition has an address, a single neuron. In a transformer the "propositions", if there are any, are directions spread across thousands of units, and many more of them than there are units. That is superposition, the subject of reference D §5.

The history of the artificial neuron from 1943 to 2026 is the history of losing the first item on the first list. We built machines whose units no longer mean anything by construction, and then we built a science to find out what they mean anyway. The rest of this series is about that science: how you wire it up (Lecture III), how you measure (IV), how you experiment (V), and what it has and has not shown (VI). Lecture II is about the forty years in which the units stopped being propositions, and about the book that is blamed for interrupting them.

## 8. An error of my own

I end each lecture with something I got wrong, since the series is supposed to be honest about its author.

The essay this series extends, *What Looking Inside Means* (E5), never mentions McCulloch and Pitts. Its history of looking inside starts with the probes and lenses of the last decade, and the oldest technical work it cites is Minsky's memo of 1979. That made the field look younger than it is, and it made its central confusion look new. The two warnings in §2 of this lecture are the ones E5 spends most of its length rediscovering: that a formal equivalence is not a factual explanation, and that you cannot read the inside back from the outside. Both were in print in 1943. I set out to describe what looking inside means and left out the paper that first said what a neuron means, and that it was written partly in my own notation is no excuse.

**Sources for this lecture.**
- McCulloch, W. S. & Pitts, W. (1943), "A logical calculus of the ideas immanent in nervous activity", *Bull. Math. Biophys.* 5: 115–133. Read in the 1943 scan (aemea.org) and the 1990 reprint, *Bull. Math. Biol.* 52: 99–115 (cs.cmu.edu course copy).
- von Neumann, J. (1945), *First Draft of a Report on the EDVAC*, §4.2, in Godfrey's 1993 TeX edition (archived Stanford copy).
- von Neumann, J. (1956), "Probabilistic Logics …", in *Automata Studies*: the text reproduced in the von Neumann lecture sources (§7, "The role of error", for the independence assumption).
- Smalheiser, N. R. (2000), "Walter Pitts", *Perspect. Biol. Med.* 43(2): 217–226, read through search excerpts.
- Gefter, A. (2015), "The Man Who Tried to Redeem the World with Logic", *Nautilus*, fetched.
- Gödel, *Collected Works* vol. V, headnote "Walter Pitts" (pp. 157–158 of the scan).
- MacTutor biography of Norbert Wiener (fetched); BRACERS record 120655 (fetched).
- Hist. Sci. Math. Stack Exchange question 7393, read through a search excerpt only.
- The Python above is the first section of the series' `toys.py`; its output is reproduced unedited.
