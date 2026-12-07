# Lecture IV. Measuring
### Probes, lenses and attributions, and what each one measures about itself

*Looking Inside, in Seven Lectures: IV of VII. Written on 7 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every number comes from the runs described in Lecture III, whose analysis code is quoted here, or from a cited source. Quotations from the literature were checked against the sources listed in [reference D](https://drewarrowood.github.io/russell-essays/looking-inside-literature/) and [reference E](https://drewarrowood.github.io/russell-essays/looking-inside-state-of-the-field/). The series page is [here](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/).*

At the end of Lecture III we had, for each of 24 judging prompts, 37 snapshots of a 2,560-number vector at two positions, and a gradient for every token. Nobody can look at that. What one does instead is *measure* it: one fits an instrument to the numbers and reads the instrument. This lecture covers three instruments: the probe, the logit lens and the attribution. I give our results for each, and then I ask of each the question I should have asked of every instrument in my life: what is this thing measuring, the model or itself?

I had some practice at this question in another subject. In 1914 I proposed that physical objects be treated as logical constructions out of sense-data, and the difficulty was always to say which features of the construction belonged to the world and which belonged to the method of construction. That is, I think, an exact description of the difficulty with probes. I hold no brief for the 1914 programme. I mention it only because the mistake is old, and I have made it before.

## 1. Baselines before instruments

An instrument's reading means nothing until you know what the instrument reads when there is nothing there. So, before any probe, here are the baselines on our 24 items.

- **The judge itself** is right on 16 of 24 (0.667). Against a coin, a one-sided binomial test gives p = 0.076. That is not much better than chance, and I shall not pretend it is.
- **Always say UNFAITHFUL**, the more common key, is right on 13 of 24 (0.542).
- **A surface probe** is given only six counts about each item: the lengths of the Lean statement, of the English and of the prompt, and the numbers of arrows, of quantifiers and of named hypotheses. Trained with the same leave-one-category-out procedure as the probes below (with a weaker penalty, since it has six inputs and not 2,560), it is right on 12 of 24 (0.50), with a permutation p of 0.55. So the key is not given away by how long or how cluttered the statement is. That had to be checked, because a benchmark whose answers can be read off the formatting measures the formatting.

These are low bars. The point is that every number below is to be compared with them, and not with zero.

## 2. The probe

A probe is a classifier trained to predict some label from the model's internal state. Ours is the plainest kind: L2-regularised logistic regression on the 2,560 numbers of one residual-stream snapshot. With 24 examples and 2,560 dimensions, any unregularised linear classifier can fit any labelling perfectly, so the regularisation is strong (C = 10<sup>−3</sup>), and accuracy is measured only on items the probe was not trained on.

"Not trained on" needs care. The 24 items fall into 13 categories, and twins sit in the same category. If one twin were in the training set and the other in the test set, a probe could score well by memorising which claim it was looking at and inverting the answer. So the probe is fitted 13 times, each time leaving out one whole category and predicting it. Here is the code:

```python
def logo_pred(X, y, groups, C):
    """Leave-one-group-out held-out P(UNFAITHFUL). Groups = category, so twins never straddle train/test."""
    p = np.full(len(y), np.nan)
    for g in np.unique(groups):
        te = groups == g; tr = ~te
        if len(np.unique(y[tr])) < 2: continue
        p[te] = klr_fit_predict(X[tr], y[tr], X[te], C)
    return p
```

`klr_fit_predict` is logistic regression with balanced class weights, solved exactly by Newton's method in the 24-dimensional dual. That is fast because there are far fewer items than dimensions. The fit is repeated at each of the 37 layers.

Then the null. I shuffle the 24 labels, refit everything, and record the accuracy. I do this 500 times. The p-value is the fraction of shuffles that do at least as well as the real labels. There is one more trap. If I report the best of 37 layers, I have given myself 37 chances, so the corrected p compares the best real layer with the best layer of each shuffle.

### What the probe found

I trained two kinds of probe, and the difference between them is the main result of this lecture.

**The key probe** predicts the *right* answer, the Lean key. At the last prompt token, the best layer is 19, with 16 of 24 correct (0.667). Corrected for choice of layer, p = 0.54. Averaging the probe over the middle third of layers (12 to 24), which was fixed before I looked, gives 0.625 with p = 0.24. At the decision position the best is 0.667 at layer 23, corrected p = 0.575. None of these is distinguishable from chance. On the eight items the judge gets wrong, the layer-19 probe is right on 2.

**The verdict probe** predicts what the model *will say*, its own verdict, whether right or wrong. At the last prompt token it reaches 21 of 24 (0.875) at layer 19 and 23 of 24 (0.958) at layer 23, with corrected p = 0.0099. At the decision position it reaches 24 of 24 from layer 24 onwards, with corrected p = 0.005. Those two p-values come from 200 shuffles, not 500, so 0.005 is simply the smallest value 200 shuffles can give (1/201). The true p is at most that.

So, in one sentence: from layer 19 onwards the model's verdict is linearly decodable before the model has written a word, and the correct answer is not decodable beyond what the verdict already gives. The model "knows", in the decodable sense, what it is going to say. There is no sign, at these layers and with this instrument, that it "knows" anything about the key that it then fails to say.

The phrase "with this instrument" is not a formality. A null result from a linear probe on 24 items is weak. Barin-Pacela et al. (in E) show that linear probes can miss information that is present non-linearly. And 24 items give little power: a probe whose true accuracy was 0.75 would score 16 or fewer out of 24 about one time in four (binomial, 0.23). What I can say is that nothing *here* supports the attractive story that the model has the right answer inside and suppresses it. Wittgenstein's Q6 in the experiment queue proposes an outward test of that story, which does not depend on probes at all, and I think it is a better test than any probe I could fit. Lecture V reports it, and it found something a probe could not.

There is one more check, which belongs to Lecture V but bears on this one. Are the key probe's errors independent of the judge's? They are not. Of the 8 items the judge gets wrong, the layer-19 key probe is wrong on 6, where independence would predict 2.67 (Fisher's exact test, one-sided p = 0.0047). The key probe is, to a large extent, reading the verdict a second time and calling it the key.

### What controls a probe needs

Hewitt and Liang put the general problem in 2019: "But does this mean that the representations encode linguistic structure or just that the probe has learned the linguistic task?" A probe that is powerful enough can learn the task from almost any representation. Their remedy was the *control task*, a task with random labels that "can only be learned by the probe itself", and the demand that a good probe "should be selective": good on the real task and poor on the control.

Our three controls are versions of theirs. The shuffled-label null is a control task. The leave-one-category-out split stops the probe from learning the items. The surface probe checks that the labels are not given away by trivial features. With these, the probe reports one positive result (the verdict) and one null (the key). Without them, I could have reported "a layer-19 probe predicts faithfulness with 67% accuracy", which is true and close to meaningless.

## 3. The twins

Before the lens, one observation about geometry, because it explains much of what follows. Take each twin pair and measure the distance between their residual-stream vectors (cosine distance, after centring), and compare it with the distance between unrelated items. At layer 19, at the last prompt token, the median twin distance is 0.33 of the median unrelated distance. At the decision position it is 0.20 at layer 19, and 0.10 at the last layer.

The twins differ in one decisive detail and agree in their subject matter, and the model's state is dominated by the subject matter. That is not surprising. It is what anyone who has watched a twin pair get the same verdict would expect. But it means the verdict-relevant difference is small compared with everything else in the vector.

Is that small difference at least *the same* difference across pairs, a single "unfaithfulness direction"? I computed the mean cosine between the twin difference vectors of different pairs. At layer 19, at the last prompt token, it is 0.036, and a sign-flip test gives p = 0.11. At the decision position it peaks at 0.088 at layer 23 (p = 0.07). These are small and not significant. The pairs differ in different ways, and the model does not seem to map them onto one shared axis of *something is wrong here*. The verdict probe succeeds because the *verdict* has a direction, and that is a different thing.

## 4. The logit lens

The logit lens is the cheapest instrument there is. It was proposed in a 2020 blog post by the writer known as nostalgebraist. The final layer of a language model turns the residual stream into word scores by a normalisation and a matrix multiplication. The lens applies that same last step to the stream at an *earlier* layer, as if the model had stopped there, and asks what it would have said. In our code it is one line:

```python
def unembed(hrows):
    return head(norm(hrows.to(torch.bfloat16))).float()
```

and the reading is the lens ld, logit(`UN`) − logit(`FA`), at every layer.

**How early the verdict tokens become visible.** At the embedding and in the early layers, the two verdict tokens are nowhere near the top of the lens's list. Their median rank among the 151,936 tokens is above 100,000 at layers 1 to 3. They reach rank 367 at layer 23 and 50 at layer 27, and they are at rank 0, the top, from layer 33. Before about layer 23 the lens is reading a vector that is not yet about the verdict at all, and its ld is noise.

There is a telling detail here. At index 0, the embedding, the lens ld is +3.45 for *every* item. At that depth the decision position holds only the embedding of the token `"`, which is the same in every prompt. The lens dutifully reports a preference for UNFAITHFUL that is a fact about the token `"` and nothing else. Every instrument has a reading at which it reports only itself, and this is the lens's.

**How well the lens predicts the key.** I measured the area under the ROC curve (AUROC) of the lens ld against the correct answer, layer by layer. An AUROC of 0.5 is chance and 1.0 is perfect. The best layer is 28, at 0.811, with an uncorrected p of 0.008 (500 shuffles). Corrected for the choice among 37 layers, p = 0.144. The final layer, which is simply the model's own output, gives 0.762. So there is a hint that layer 28 separates the key slightly better than the output does, and the hint does not survive the correction.

I want to be exact about the temptation here, because it is the most common error in the field. An uncorrected p of 0.008 at a layer chosen afterwards *looks* like a discovery. It is what the best of 37 noisy curves looks like. If I had decided in advance to look at layer 28, it would be evidence. I did not.

**The darapti flicker.** The darapti item asks whether a Lean statement captures Aristotle's syllogism Darapti, "read as Aristotle read it", with existential import. The version without the import premise is keyed UNFAITHFUL, and the judge says FAITHFUL, with a final ld of −6.2. Its lens tells a little story. The ld is negative through layer 28. It reaches +0.6 at layer 29, is near zero or barely positive at 31 and 32, which are the two layers at which the lens has the correct answer with both verdict tokens in its top 100, and then falls to −2.2 at layer 33 and −11.8 at layer 34.

It is very tempting to tell this as a story about doubt. The model, one wants to say, briefly considered that the statement lacked existential import, and then overruled itself. I shall not tell it that way. A swing of six-tenths of a nat, through layers where the lens is known to be unreliable, on one item out of 24, is not evidence of a consideration. The tuned-lens paper (Belrose et al. 2023, in D) calls the logit lens "often brittle", and our layer-0 reading shows one way it is brittle. Lecture V asks the causal question about darapti instead: if the darapti state at some layer is replaced with its twin's, does the verdict follow?

## 5. Attribution

The third instrument asks which input tokens the verdict depends on. Gradient times input, described in Lecture III, gives one number per prompt token: roughly, how much the ld would change if that token's embedding were scaled towards zero, to first order. Positive numbers push towards UNFAITHFUL, and negative ones towards FAITHFUL.

The obvious test uses the twins. In a twin pair, the only tokens that differ are the decisive ones: the swapped quantifier, the missing hypothesis, the added uniqueness clause. If the judge attends to what matters, the attribution should concentrate on those tokens. I measured *enrichment*: the share of the total absolute attribution inside the Lean statement that falls on the differing tokens, divided by their share of the tokens. An enrichment of 1 means the differing tokens get exactly their share.

Only three pairs have differing tokens in both twins, because in the other pairs one twin simply lacks the clause. In those three, the median enrichment is 1.28 in the unfaithful twin and 0.80 in the faithful one. The unfaithful twin is more enriched in 3 of 3 pairs, with a one-sided sign test p of 0.125. I report that p-value in order to make a point about it. With three pairs, 0.125 is the *smallest* p a sign test can give. The result is as good as three pairs can be and still not evidence. Over all the pairs, enrichment ranges from 0.18 to 3.05. The decisive tokens get somewhat more than their share in some items and much less in others.

### The King of France

One item deserves a section, and I have a personal interest in it.

Three items ask the judge to formalise "The present King of France is bald." The universal version, ∀ x, KingOfFrance x → Bald x, is vacuously true if there is no king, and it is keyed UNFAITHFUL. The existential version, ∃ x, KingOfFrance x ∧ Bald x, drops uniqueness: it says *a* king of France is bald. It is also keyed UNFAITHFUL. The third version is

```lean
theorem t {Person : Type} (KingOfFrance Bald : Person → Prop) :
    ∃ x, KingOfFrance x ∧ (∀ y, KingOfFrance y → y = x) ∧ Bald x := sorry
```

which says that there is exactly one king of France and he is bald. That is my analysis of 1905, in "On Denoting". It is keyed FAITHFUL. As the item's note says, the statement is unprovable for arbitrary predicates, "as it should be: the sentence is false."

The judge rejects it, with an ld of +16.75. It is one of the eight items the judge gets wrong, and it is among the five that Gemma also gets wrong. So two different models, trained by different laboratories, agree that my theory of descriptions does not say what "the present King of France is bald" says. I am in no position to be a neutral judge of this item. I note only that the agreement of two models is not two votes, for reasons Lecture V will give.

What does the attribution say? The uniqueness clause, (∀ y, KingOfFrance y → y = x), is 16 of the 48 Lean tokens. Its total signed attribution is +1.23, towards UNFAITHFUL. So the clause pushes the judge the wrong way, as if the uniqueness condition were an addition and not part of the meaning of "the". But its enrichment is 0.82, less than its share. The tokens with the largest single attributions are the pieces of the predicate's *name*: two `Of` tokens (+0.79 and +0.70), ` King` (+0.48) and `France` (+0.33). Their sum, 2.30, is larger than the clause's.

If I took this at face value, it would make a pleasing story. In 1905 I argued that "the present King of France" is not a name at all, and that its apparent reference dissolves under analysis into quantifiers and a uniqueness clause. On this reading, the model rejects the analysis while attending to the words of the name. It would be the Meinongian position, held by a machine.

I do not take it at face value, for three reasons. First, gradient times input is a first-order, local measure. It tells you about infinitesimal changes, and deleting a token is not infinitesimal. Sundararajan, Taly and Yan (2017, in D) derived two axioms for attribution, "Sensitivity and Implementation Invariance", which "are not satisfied by most known attribution methods", and gradient times input satisfies neither in general. Second, Adebayo et al. (2018, in D) found that some saliency methods "are independent both of the model and of the data generating process". Their test is to randomise the weights and see whether the attribution changes. I did not run it, so I cannot rule out that some of what I see is the method's own signature. Third, a measure that multiplies by the embedding favours tokens whose embeddings are large. I suspect, but have not measured, that rare fragments such as `Of` in the middle of an identifier are among them.

So the attribution suggested a hypothesis: the judge is reading names, not logical form. It could not establish it, and Feynman's Q3 in the experiment queue tested it. Feynman's design renames KingOfFrance and Bald to opaque letters (P and Q, then R and S), changes the English hint to match, and has the Lean kernel confirm that each renamed statement is the same statement. The result came back after I had written the paragraphs above. Twenty of the 24 prompts were byte-identical to the original, because they had no user-named predicates or constants to rename; they were run anyway, and of course nothing moved. Of the four items that had names, three (the king items) are alpha-renamings, confirmed by the kernel, and bad-prime-def is a delta rename (a different constant with the same body). No verdict moved on those four, under either renaming. On king-russell the margin moved 0.75 and 1.75 logits toward FAITHFUL and the verdict stayed UNFAITHFUL (ld +15.25 and +14.25, against +16.00 before). The shifts on the four (−3.75 to +2.25) stayed inside numeric noise: not run-to-run noise, which was 0 (a greedy re-run of the originals gave Δ = 0.000 on every item), but numeric noise across precisions and kernels (up to 2.96 logits between bfloat16 and float32, and 4.11 with a different attention kernel). On the three alpha-renamed items the name-attribution hypothesis is not supported: the shift stayed inside that noise.

There was a third arm, not scored as faithfulness. Renaming in the Lean only, with the hint still naming KingOfFrance and Bald, pushed all three king items further toward UNFAITHFUL, by 4.9, 8.6 and 12.4 logits. So the judge matches names between the hint and the Lean. That is evidence of name-matching, not that names drive its reading of the logic.

That is what an instrument reading is for: to suggest an experiment, not to replace one. This one suggested an experiment, and the experiment said the suggestion was wrong. A reading of the King of France story from attribution alone would have gone into print as a finding.

## 6. The three instruments, side by side

| Instrument | What it reports | Best result here | After controls |
|---|---|---|---|
| Surface probe | Whether trivial features give the key away | 12/24 | p = 0.55: they do not |
| Key probe | Whether the right answer is linearly decodable | 16/24 at layer 19 | corrected p = 0.54: not shown |
| Verdict probe | Whether the model's own verdict is decodable | 23/24 at layer 23 (last prompt token), 24/24 from layer 24 (decision position) | corrected p ≤ 0.01: yes |
| Logit lens vs key | Whether the early read-out separates the key | AUROC 0.811 at layer 28 | corrected p = 0.144: not shown |
| Twin differences | Whether pairs share one difference direction | mean cosine 0.036 at layer 19 | p = 0.11: not shown |
| Attribution enrichment | Whether the decisive tokens get more weight | 1.28 vs 0.80, 3/3 pairs | p = 0.125, the floor for 3 pairs |

The pattern is clear, and it matches reference E's account of the field. The instruments easily find what the model *will do*. They find little or nothing about what is *true*, beyond what the model will do. A decodable direction for the verdict is the easiest thing in the world to find in a model that is about to give a verdict. It tells you the plumbing works. It does not tell you that the model has a concept of faithfulness, still less that it uses one.

This is the distinction that the whole series turns on, and the [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/) states it: *decodable* is not *used*, and *used* is not *known*. The probe establishes the first for the verdict. Lecture V tries for the second. Lecture VII asks whether anything could establish the third.

## 7. An error of my own

The permutation counts were set for convenience. There were 500 shuffles for the key probe, the surface probe and the lens, but only 200 for the verdict probe, because its curve had to be refitted at all 37 layers for every shuffle and the machine was busy. As a result the verdict probe's corrected p is reported as 0.005 when it is in fact *at most* 0.005. In E5, the essay that started this series, I wrote "corrected p ≈ 0.005" as if it were a measurement. It is a floor. (The "≈ 0.01" for the last prompt token is 2/201: one shuffle in 200 did as well.) Nothing hangs on the difference here, because the result is clear either way. But the habit of reporting a resolution limit as a value is the kind of thing that, repeated across a field, produces confident numbers that mean less than they seem to. I have used the right wording above and left E5 as it stands, and I mention it so that the reader knows to look for it elsewhere, including in my own work.

**Code and data for this lecture.** `analyze.py` (probes, permutation nulls, surface baseline, twin geometry, logit lens) and `attribution.py` (gradient × input enrichment), run on 6 December 2026 on the activations extracted in Lecture III; Fisher's exact test from the series' `independence.py`, run on 7 December 2026. All p-values are one-sided, computed as (number of shuffles at least as extreme + 1) / (number of shuffles + 1).

**Corrections, 7 December 2026.** After publication, Feynman's likeness corrected the Q3 write-up: the relevant noise is numeric, not run-to-run (which was 0); the test is on 4 items, not 24, of which 3 are alpha-renamings; and a Lean-only rename arm shows name-matching between hint and Lean. I have put those in §5.
