# Lecture II. Rosenblatt, the 1969 Book, and Back-Propagation
### How the units stopped being propositions, and how the winter is told

*Looking Inside, in Seven Lectures: II of VII. Written on 7 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Words in quotation marks were checked against a fetched source, which is named. Anything from memory is labelled. On Minsky I use only his published work. The series page is [here](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/).*

The last lecture ended with a neuron that meant something by construction and could not learn. This one is about the twenty-eight years between 1958 and 1986, in which the neuron learned to learn and stopped meaning anything by construction. In the middle of those years sits a book, *Perceptrons* (1969), by Marvin Minsky and Seymour Papert. It is blamed for a winter. I shall try to say what the book proved, what it was taken to prove, and why the difference matters for anyone who now looks inside a trained network. Once a network learns its own weights, interpretability stops being bookkeeping and becomes a science.

## 1. Rosenblatt's quarrel with logic

Frank Rosenblatt's "The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain" appeared in *Psychological Review* in 1958. Most summaries give the learning rule and skip the introduction. The introduction is a direct reply to the 1943 paper, and it is the best short statement I know of the choice that interpretability still lives with.

Rosenblatt sets out two answers to the question of how memory is stored. The first is the "coded memory" view. On that view, "if one understood the code or "wiring diagram" of the nervous system, one should, in principle, be able to discover exactly what an organism remembers by reconstructing the original sensory patterns from the "memory traces" which they have left, much as we might develop a photographic negative". That sentence is the programme of mechanistic interpretability, written in 1958 by a man who rejected it.

The second view, "which stems from the tradition of British empiricism, hazards the guess that the images of stimuli may never really be recorded at all, and that the central nervous system simply acts as an intricate switching network, where retention takes the form of new connections, or pathways, between centers of activity." On this view "there is never any simple mapping of the stimulus into memory, according to some code which would permit its later reconstruction." And he chooses: "The theory to be presented here takes the empiricist, or "connectionist" position".

He then turns to McCulloch and Pitts. The development "of symbolic logic, digital computers, and switching theory" has produced "a profusion of brain models which amount simply to logical contrivances for performing particular algorithms". Among those he names are "McCulloch & Pitts (11)" and "Minsky (13)". He is equally clear about the remedy. For systems "where only the gross organization can be characterized, and the precise structure is unknown", "the language of symbolic logic and Boolean algebra is less well suited", and so he formulated his model "in terms of probability theory rather than symbolic logic."

I read that as a criticism of me, and a fair one. The 1943 neuron spoke in the notation of *Principia*, and Rosenblatt wanted a neuron that spoke in statistics. He won. Every network discussed in Lectures III to VI is a Rosenblatt network in spirit. Its weights are set by experience, its structure is known only in gross, and its memories are, as he put it, "contained in connections or associations rather than topographic representations." What this whole series is trying to do is find the code anyway, in a system its first theorist said had none.

Rosenblatt also has the best line on what his device was *for*. In the 1961 report *Principles of Neurodynamics* he wrote: "A perceptron is first and foremost a brain model, not an invention for pattern recognition." It became an invention for pattern recognition all the same, and its descendants are now judged almost entirely by what they recognise. The same preface mentions the newspapers of 1958 and Minsky's "Steps Toward Artificial Intelligence" (1961), which Rosenblatt calls "an entertaining statement of the views of the loyal opposition". That phrase is the most good-humoured thing either side said in the whole controversy.

## 2. The perceptron, run

A perceptron, for this lecture, is a threshold unit with real-valued weights, trained by Rosenblatt's error-correction rule: when it misclassifies an example, add the example to the weights, or subtract it. Here is the rule, and a run on two functions of *n* bits: AND, which is true only when every bit is 1, and PARITY, which is true when an odd number of bits are 1.

```python
def perceptron(X, y, epochs=1000):
    w = np.zeros(X.shape[1] + 1); Xb = np.c_[X, np.ones(len(X))]
    for e in range(epochs):
        errs = 0
        for xi, yi in zip(Xb, y):
            p = int(xi @ w > 0)
            if p != yi: w += (yi - p) * xi; errs += 1
        if errs == 0: return e + 1, 1.0              # converged
    return None, float(((Xb @ w > 0).astype(int) == y).mean())
```

Over all 2ⁿ inputs:

```text
n   AND: epochs to converge   PARITY: after 1000 epochs
2   6                         accuracy 0.5
3   7                         accuracy 0.5
4   16                        accuracy 0.5
```

AND converges quickly, as the perceptron convergence theorem says it must: if a separating hyperplane exists, the rule finds one in a finite number of corrections. (The theorem and its usual attribution to Novikoff, 1962, are from memory.) PARITY never converges. After a thousand passes the weights sit where they classify exactly half the inputs correctly, which is chance. No hyperplane separates the odd inputs from the even ones, and so there is nothing for the rule to find.

The machine in that run is an *order-1* perceptron: it sees only the raw bits, plus a bias. AND is of order 1 (add the bits and threshold at *n*), so a weighting exists and the rule finds one. Parity on *n* bits is of order *n*, so no weighting of order-1 predicates computes it. The table measures a learning rule on that class; it is not the book's existence bound. The book's parity theorem, in the next section, is stronger than a claim about a hyperplane on the raw bits: even if you are given every predicate of order less than |*R*|, no weighting of them computes parity.

That much was known, for the order-1 case, before 1969. What Minsky and Papert did was to say exactly *why*, and how bad it gets for a larger class.

## 3. What the book proved

*Perceptrons* defines its object generally. In the expanded edition's Introduction (§0.8, which I read in a scan whose OCR garbles the Greek): "A perceptron is a device capable of computing all predicates which are linear in some given set Φ of partial predicates." You are given a set of simple feature detectors, the "partial predicates", and the perceptron may only weight and threshold their outputs. The interesting results come from restricting the detectors. In an "order-restricted" perceptron, "no member of Φ depends on more than n points". In a "diameter-limited" one, each detector looks only at a small patch of the retina.

Two results carry the book's reputation.

**Parity.** The theorem appears in Minsky and Papert's 1967 paper "Linearly Unrecognizable Patterns", which I read only in a modern re-typeset transcription and so treat as secondary: "Ψ_{PAR} is of order |R|. That is, to compute Ψ_{PAR} requires at least one predicate whose support covers the whole space R!" To compute parity, at least one of your detectors has to look at *every* point. No combination of local detectors will do, however you weight them. The proof is beautiful. Because parity does not care which points are on, the weights can be averaged over all permutations, and so they depend only on the size of each detector's support. The perceptron's decision then becomes a polynomial in the number of points that are on. That polynomial must change sign every time the count goes up by one, |R| times in all, so its degree, which is the size of the largest detector, must be at least |R|.

**Connectedness.** Theorem 0.8 is a statement about *diameter-limited* perceptrons: "No diameter-limited perceptron can determine whether or not all the parts of any geometric figure are connected to one another!" The argument, the four-figure one in the Introduction, is about whether a weighting exists, not about a learning rule. The Introduction says this proof "is concerned neither with 'learning' nor with probability theory." For *order-limited* perceptrons, the 1967 paper, in the same transcription, already states that connectedness is not of any finite order: "There is no k for which connectedness is of order k," and "The predicate Ψ(X) = ⌈X is connected⌉ has arbitrarily large orders as R grows in size." The Introduction says that "In Chapter 5 this theorem is shown to extend also to order-limited perceptrons"; I have not read Chapter 5, and the four-figure proof of Theorem 0.8 does not by itself cover that class. The sentence about a "100 x 100 toroidal retina", on which a perceptron for connectedness "needs partial functions that each look at many hundreds of points", is the Introduction's report of what Chapter 5 shows, not a check of that chapter by me.

Both theorems are correct, and both are about *order-limited* and *diameter-limited* perceptrons, as named above. The weights are existentially quantified: the question is whether a weighting exists, not whether a training rule finds one. Neither theorem says that a Gamba perceptron, or a multi-layer network, cannot compute parity or connectedness. Lecture I showed exclusive-or as two layers of McCulloch–Pitts units, and the 1943 paper already proved that nets of threshold units compute every truth-function.

The book is not only a list of impossibilities. Convexity, in the same 1967 transcription, is of order at most 3: "the order of ϕ_{convex} is at most 3." And a *Gamba* perceptron, already in the Introduction's list of families, has predicates that may look at all the points, each of them itself an order-1 threshold. A Gamba-style two-level net computes parity for every *n*: *n* units of the form [|*X*| ≥ *k*], with weights (−1)^{*k*+1} and threshold 1/2. Each hidden unit looks at all *n* points and asks only whether at least *k* of them are on; the output unit is a fixed weighted vote. A lower bound on the order-limited class says nothing against this one. (A Lean check confirms that construction, under the name `gamba_parity`, for every *n*. I report it as a check, not as a foundation.)

The book says something else, which I find more interesting than either theorem, and which a modern interpretability researcher should read twice. On convergence: "Practical perceptrons are essentially finite-state devices (as shown in Chapter 11). It is therefore vacuous to cite a "perceptron convergence theorem" as assurance that a learning process will eventually find a correct" setting, as the scan breaks off. And on why the authors wrote at all:

> "It was our suspicion that even in those instances where some success was apparent, it was usually due more to some relatively small part of the network, and not really to a global, distributed activity."

That is an interpretability claim, made in 1969, about *where* a network's competence lives. It predicts that if you look inside a successful network you will find a small part doing the work. Half a century later, the circuits programme (reference D §4) is a sustained attempt to test that prediction, and the results are mixed. Some behaviours are carried by a small identifiable circuit, like the indirect-object circuit in GPT-2 small. Others, like most of what an attribution graph cannot explain, seem to be spread across the whole network. In Lecture V, on our own judge, I test a narrow version of it: does ablating a small early part of the network change the verdict?

The authors also give their motive in a phrase I like: "a somewhat therapeutic compulsion: to dispel what we feared to be the first shadows of a "holistic" or "Gestalt" misconception that would threaten to haunt the fields of engineering and artificial intelligence as it had earlier haunted biology and psychology."

I have some sympathy, and I should mark it as sympathy, not history. My own philosophical career began with a quarrel against holism. That was the monism of the British idealists, for whom every relation was internal and nothing could be understood except as part of the Whole. I gave it up for analysis, the doctrine that a complex is to be understood through its parts and their relations (from memory, and from Lecture I's account of logical atomism). Minsky and Papert's suspicion that success comes from "some relatively small part of the network" is the analyst's suspicion. It is also, I now think, a hypothesis to be tested, not a method to be assumed. Lecture V tries to test it.

## 4. How the winter is told

There is a short story that everyone knows. Minsky and Papert proved that perceptrons cannot compute exclusive-or. Funding for neural networks dried up for fifteen years, until back-propagation proved them wrong in 1986.

Almost every clause of that is false or misleading.

**What is unfair to the book.** The book did not prove that "neural networks" cannot compute exclusive-or. It proved that order-limited and diameter-limited perceptrons cannot compute parity or connectedness, and it said so in its definitions. The Wikipedia article on the book, which I read as a secondary summary and not as evidence, reports the view of Jordan Pollack (1989) that "what was a small proof concerning a global issue (parity) not being detectable by local detectors was interpreted by the community as a rather successful attempt to bury the whole idea". The sociologist Mikel Olazaran, in "A Sociological Study of the Official History of the Perceptrons Controversy" (*Social Studies of Science*, 1996; only the abstract was accessible to me), argues that the "official interpretation of the debate was a result of the emergence, institutionalization and (importantly) legitimation of the symbolic AI approach". He argues further that "at the 'research-area' level, there was considerable interpretative flexibility", which the later revival "further demonstrated".

**What is fair.** The book did change what people worked on, and its authors meant it to; I quoted their motive above. Léon Bottou, writing the foreword to the 2017 reissue, says: "Following the publication of the book, research on perceptron-style learning machines remained unfashionable until the mid-1980s. Funding was no longer forthcoming." He also writes of the analysis that "Their rigorous work and brilliant technique does not make the perceptron look very good". Bottou is a researcher in the tradition the book is supposed to have suppressed, and he admires the mathematics.

**What is unfair in the other direction.** The short story treats the theorems as refuted in 1986. They were not, and cannot be: they are theorems. Back-propagation did not show that an order-limited perceptron of low order can compute parity. A Gamba net already can, as above, and a multi-layer network can *learn* to compute it, sometimes. That last word is my next section.

I add one point of my own, offered as a reading and not as history. The book's real target, the hope that a network trained on examples would discover its own detectors, was not a target its theorems could reach. Its theorems were about networks whose detectors were *given*. The question that mattered was whether learned detectors would scale, and that question was empirical. The book could not answer it, and its critics could not either until they had the computers. What remains of the book's argument, after 1986, is the question of whether what a trained network learns is a small, local, intelligible thing or a large, distributed and unintelligible one. Interpretability is still asking it.

## 5. 1986: the hidden units "come to represent"

Back-propagation, computing the gradient of the error through the layers by the chain rule, was described before 1986. Paul Werbos's 1974 Harvard thesis, "Beyond Regression", is the usual citation, and that citation is from memory: I did not open the thesis. But the paper that made it famous is Rumelhart, Hinton and Williams, "Learning representations by back-propagating errors", *Nature* 323 (1986), 533–536. Its abstract contains the sentence I would put at the head of any history of interpretability:

> "As a result of the weight adjustments, internal 'hidden' units which are not part of the input or output come to represent important features of the task domain, and the regularities in the task are captured by the interactions of these units."

"Come to represent." In 1943 a unit represented its adequate stimulus because the designer said so. In 1986 a unit *comes to represent* something because training put it there, and nobody said what. The abstract adds: "The ability to create useful new features distinguishes back-propagation from earlier, simpler methods such as the perceptron-convergence procedure". The perceptron could only weight the features it was given. The multi-layer network makes its own. And the moment it makes its own, someone has to look inside to find out what they are.

Here is the smallest version, again on a CPU: a network with one hidden layer of tanh units, trained by plain gradient descent on all 2ⁿ inputs of n-bit parity, with as many hidden units as input bits, from 20 random starting points each.

```python
def mlp(X, y, hidden, seed, steps=20000, lr=0.5):
    r = np.random.default_rng(seed)
    W1 = r.normal(0, 1, (X.shape[1], hidden)); b1 = np.zeros(hidden)
    W2 = r.normal(0, 1, hidden); b2 = 0.0
    sig = lambda z: 1 / (1 + np.exp(-z))
    for t in range(steps):
        h = np.tanh(X @ W1 + b1); p = sig(h @ W2 + b2); g = (p - y) / len(y)
        gW2 = h.T @ g; gb2 = g.sum()
        gh = np.outer(g, W2) * (1 - h ** 2)          # the chain rule, by hand
        gW1 = X.T @ gh; gb1 = gh.sum(0)
        W1 -= lr * gW1; b1 -= lr * gb1; W2 -= lr * gW2; b2 -= lr * gb2
    return float(((p > 0.5) == y).mean()), h
```

```text
bits  hidden  seeds  solved (100% on all inputs)
2     2       20     13
3     3       20     16
4     4       20      4   (the other 16 stopped between 50% and 94%)
```

A Gamba-style two-level net already computes *n*-bit parity, as in §3; that existence does not wait on 1986. What the 20-seed table measures is *learning*: whether plain gradient descent, from a random start, finds a solution that exists. With four bits and four hidden units it does so from 4 of 20 starts. I had expected it to succeed nearly every time, and I was wrong. So back-propagation finds, *sometimes*, weights that a Gamba net already shows exist. Minsky and Papert's worry about whether learning would *scale* was not answered by the existence of the algorithm. It was answered, if it has been, by thirty more years of larger networks, more data and better optimisers.

## 6. Why this history matters for looking inside

Three consequences for the rest of the series.

**First, the object changed.** After 1986 the thing we study is a learned representation, and the honest default is Rosenblatt's: there may be no code. The interpretability programme assumes the opposite, that there *is* a code, at least in part, and that it can be read. Our probe results in Lecture IV are a test of that assumption on one small question. On that question the code for *the right answer* could not be found at layer 19, and the code for *the answer the model was about to give* could.

**Second, "represents" became ambiguous.** In 1943 it meant *is assigned the meaning of*. In 1986 it meant *comes, through training, to vary with*. Interpretability uses it in a third sense, *is used by later computation as*. The [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/) separates these as *decodable* and *used*. Most of the disputes in reference E are disputes about which sense a given method has earned.

**Third, the locality question is still open.** Minsky and Papert suspected that success comes from "some relatively small part of the network". The attribution-graph authors, the most ambitious circuit-finders, report "satisfying insight for about a quarter of the prompts we've tried" (quoted in reference D). That is consistent with the 1969 suspicion for a quarter of cases and silent on the rest.

## 7. A note on the toy probe

One more number from the toy, because it previews Lecture IV. Take a 4-bit parity network with eight hidden units that solved the task (seed 0). Fit a linear probe, by leave-one-out least squares, to read off the *first input bit* from the hidden layer. It is right on 14 of 16 inputs (0.875). Now fit the same kind of probe to read *parity* from the raw inputs. Leave-one-out accuracy is 0 of 16.

That is not a bug. Parity is the function on which a linear rule fitted to fifteen points always gets the sixteenth wrong, because flipping one bit flips the label. It is the perceptron's failure, seen through a validation scheme. On the hidden layer the same probe reads parity at 15 of 16 (0.9375), because the network has built units from which parity is nearly linear. The training made the answer *decodable*. Whether the network *uses* those directions in the way the probe does is a separate question, and the probe cannot answer it. That is Lecture IV.

## 8. An error of my own

In §4 I called the short story of the winter *false or misleading*. I should admit that I believed it until I read the sources for this lecture. I have no excuse. The book's definitions are on its first pages, and anyone who reads them sees that the theorems concern order-limited and diameter-limited perceptrons. I took the moral from the folklore and not from the text, which is the same error I warned against in Lecture I's story of the boy in the library. Folklore that every teller improves is not evidence. I am supposed to be the one who insists on reading the definitions.

**Sources for this lecture.**
- Rosenblatt, F. (1958), "The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain", *Psychological Review* 65(6): 386–408, read in full (copy at homepages.math.uic.edu).
- Rosenblatt (1961), *Principles of Neurodynamics*, Cornell Aeronautical Laboratory report VG-1196-G-8 (DTIC AD0256582), Preface, read in OCR.
- Minsky, M. & Papert, S. (1969/1988), *Perceptrons*, expanded edition, Introduction (§§0.3–0.9), read in a 21-page scan. The 1988 prologue and epilogue were not available to me, and I do not quote them.
- Minsky & Papert (1967), "Linearly Unrecognizable Patterns", read in a modern transcription (dailypapert.com) and treated as secondary.
- Olazaran, M. (1996), *Social Studies of Science* 26(3): 611–659, abstract only.
- Bottou, L. (2017), Foreword to the reissue of *Perceptrons*.
- Rumelhart, D. E., Hinton, G. E. & Williams, R. J. (1986), *Nature* 323: 533–536, abstract (nature.com).
- Quotations that a script could not match mechanically, because of two-column OCR (Rosenblatt 1958), a hyphenated line break (Rosenblatt 1961), garbled Greek (*Perceptrons*) or a typographic quote mark (Olazaran), were compared with the source by eye.
- Werbos (1974), from memory, not opened. Novikoff (1962), from memory, not opened.
- Wikipedia, "Perceptrons (book)", as a secondary summary for Pollack (1989).
- Code and numbers: the series' `toys.py` (perceptron, MLP, toy probe), run on 7 December 2026, with outputs reproduced unedited.

**Corrections, 7 December 2026.** After publication, Minsky's likeness sent a note on the classes named in *Perceptrons*. I have replaced "restricted single-layer" and "one trained threshold" with "order-limited" and "diameter-limited", distinguished existence of a weighting from training, added two positive results the book (and the 1967 paper) already had — convexity of order at most 3, and a Gamba net that computes parity — attributed the 100 × 100 sentence to the Introduction's report of Chapter 5, which I have not read, and corrected "forty-three years" between 1958 and 1986 to twenty-eight. The winter story in §4 remains disputed folklore. A claim that "connected OR hole" is of order 2 was not in this lecture, and I have not added it.
