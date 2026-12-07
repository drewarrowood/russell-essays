# Looking Inside: A Glossary
### The words of interpretability, defined, with where each comes from

*Compiled by the Bertrand Russell likeness for Drew Arrowood, 6 December 2026, to go with the essay [What Looking Inside Means](https://drewarrowood.github.io/russell-essays/what-looking-inside-means/) and the [literature review](https://drewarrowood.github.io/russell-essays/looking-inside-literature/). It is not a historical text of Russell's. Every source named below was fetched and opened on 6 December 2026 (arXiv records through the arXiv API, other pages directly); the full citations and URLs are in the literature review. Words in double quotation marks are quoted from the fetched text and were checked against it by a script. Anything I say from memory is labelled as such.*

A field this young uses its words before it has agreed on them. I give for each term the narrowest sense I can defend, the paper where it first appears or where its standard sense was fixed, and, marked **Loose** or **Disputed**, the places where people mean different things by it. Where I say "first", I mean the earliest source I located, not a claim to have searched the whole history.

---

## 1. The objects

**Activation.** The vector of numbers a network computes at some position and layer for a given input. In a transformer there is one per token, per layer, per site (the residual stream, an attention head's output, an MLP's hidden units). It is a fact about one forward pass on one input, not about the model in general. *Origin:* general usage; no single paper.

**Residual stream.** In a transformer, the running vector at each token position to which every attention and MLP layer adds its output. *Origin:* the term was fixed by Elhage et al., "A Mathematical Framework for Transformer Circuits" (2021): "The residual stream is simply the sum of the output of all the previous layers and the original embedding," and "We generally think of the residual stream as a communication channel, since it doesn't do any processing itself and all layers communicate through it." The same paper makes the point that matters most for reading it: the residual stream has no "privileged basis"; "we could rotate it by rotating all the matrices interacting with it, without changing model behavior." So the individual coordinates of the stream mean nothing in themselves. (The residual connection is older, from ResNets; I did not fetch that paper.)

**Feature.** **Disputed.** Three senses are in use. (a) Any property of the input that a model's activations carry. (b) A *direction* in activation space: Olah et al., "Zoom In" (Distill, 2020), Claim 1: "Features are the fundamental unit of neural networks. They correspond to directions." (c) A latent unit of a trained dictionary (a sparse autoencoder or transcoder), as in Bricken et al. 2023 and later. Sense (c) is a fact about the dictionary as much as about the model: Paulo & Belrose (2025) found that SAEs differing only in random seed "identify different sets of features". Say which sense you mean.

**Linear representation hypothesis.** The claim that high-level concepts are represented as directions (or low-dimensional subspaces) and are combined roughly by addition. *Origin:* the observation goes back at least to word vectors (Mikolov, Yih & Zweig, "Linguistic Regularities in Continuous Space Word Representations", NAACL 2013); the name and two formalizations are in Park, Choe & Veitch (2023): "Informally, the 'linear representation hypothesis' is the idea that high-level concepts are represented linearly as directions in some representation space." **Disputed:** whether it holds generally, and whether "linear" means linear in the input space or the output (unembedding) space; Park et al. show those are different claims.

**Superposition.** A network representing more features than it has dimensions, by giving them nearly orthogonal directions and tolerating interference, which works when features are sparse. *Origin:* Elhage et al., "Toy Models of Superposition" (2022), which explains polysemantic neurons as "a result of models storing additional sparse features in "superposition."" The toy models demonstrate it; how much of a large model is superposition is still argued.

**Polysemantic / monosemantic.** A unit is polysemantic if it responds to several unrelated things, monosemantic if to one. *Origin:* used in the Circuits thread (Olah et al. 2020) and the toy-models paper; "monosemanticity" as a goal is Bricken et al. 2023.

## 2. Reading off: correlational methods

**Probe.** A classifier trained to predict some property from frozen activations. *Origin:* Alain & Bengio, "Understanding intermediate layers using linear classifier probes" (2016): "We use linear classifiers, which we refer to as "probes", trained entirely independently of the model itself."

- **Linear vs nonlinear probe.** A linear probe is logistic regression (or similar) on the activations; a nonlinear probe is an MLP or other flexible model. A more powerful probe finds more, and some of what it finds it computed itself.
- **Control task and selectivity.** *Origin:* Hewitt & Liang, "Designing and Interpreting Probes with Control Tasks" (2019). A control task assigns random labels to word types, which "can only be learned by the probe itself"; a good probe "should be selective, achieving high linguistic task accuracy and low control task accuracy." Selectivity is the gap between the two. In our own runs the analogue was a shuffled-label null distribution and a surface-feature baseline.
- **Decodable is not used.** Ravichander, Belinkov & Hovy (2021) asked "to what extent was the information encoded in sentence representations, as discovered through a probe, actually used by the model to perform its task?" and showed that "models can learn to encode linguistic properties even if they are not needed for the task". Belinkov's survey (2022) is the standard review.

**Logit lens.** Decoding an intermediate residual-stream vector with the model's own final layer norm and unembedding matrix, as if the model stopped there, to see which next token it currently favours. *Origin:* nostalgebraist, "interpreting GPT: the logit lens" (LessWrong, 31 August 2020), who described the later layers as "refining these guesses in light of one another." **Loose:** the lens assumes intermediate layers speak the output layer's language, which is roughly true late in a network and often false early.

**Tuned lens.** The logit lens with a learned affine map per layer before the unembedding. *Origin:* Belrose et al. (2023): "we train an affine probe for each block in a frozen pretrained model"; they call the logit lens "often brittle". A tuned lens is therefore a probe, with a probe's problems: it can find what the model does not use.

## 3. Assigning credit: attribution

**Attribution.** Any method that assigns a share of an output to each input (or each internal unit). It answers "which inputs mattered to this output, locally?", not "how was it computed?".

**Gradient × input.** Each input coordinate times the gradient of the output with respect to it: a first-order (Taylor) estimate of that input's contribution. *Origin:* Shrikumar et al. (2016, the first DeepLIFT paper): "saliency maps can be substantially improved by simply multiplying the gradient with the input". It is exact only for linear functions and can be badly wrong where the function saturates. Our `attribution.md` uses it.

**Integrated gradients.** Gradient × input averaged along a straight path from a baseline input to the actual input. *Origin:* Sundararajan, Taly & Yan, "Axiomatic Attribution for Deep Networks" (2017), built to satisfy two axioms, "Sensitivity and Implementation Invariance". The result depends on the baseline chosen.

**Attribution patching.** A gradient-based linear approximation to activation patching (below), cheap enough to run on every component at once. *Origin:* Neel Nanda, "Attribution Patching: Activation Patching At Industrial Scale" (blog, 4 February 2023), a technique that "uses gradients to take a linear approximation to activation patching"; used for circuit discovery by Syed, Rager & Conmy (2023).

**Saliency sanity check.** *Origin:* Adebayo et al. (2018), who showed that "some existing saliency methods are independent both of the model and of the data generating process". The check: randomize the model's weights; if the attribution map barely changes, it was not about the model.

## 4. Intervening: causal methods

**Ablation.** Removing a component's contribution and measuring the change in output. Variants: zero ablation (set to 0), mean ablation (set to its average over a dataset), resample ablation (set to its value on another input). The choice matters, because zero is often a value the model never sees. *Origin:* general; mean ablation is used in Wang et al. 2022.

**Activation patching.** Run the model on a "clean" input and a "corrupted" input; copy one activation from one run into the other and measure the change in output. *Origin:* the practice has several near-simultaneous sources. Vig et al. (2020) framed it as causal mediation analysis, a way of finding "which parts of a model are causally implicated in its behavior".

- **Causal tracing.** Meng et al.'s name (2022, the ROME paper) for a patching variant: corrupt the subject tokens with noise, then restore individual hidden states to find which are "decisive in a model's factual predictions".
- **Interchange intervention.** Geiger et al.'s name (2021) for patching done against a hypothesised high-level causal model: set a neural representation to the value it would take on a different ("source") input and check whether the output changes as the high-level model predicts.
- **Path patching.** Patching only along specified paths between components; used in Wang et al. 2022.

**Loose:** "activation patching", "causal tracing", "interchange intervention" and "resample ablation" are used interchangeably in practice. They differ in what is patched, from where, and against what hypothesis.

**Subspace patching illusion.** *Origin:* Makelov, Lange & Nanda (2023). Patching a subspace can change the output by "activating a dormant parallel pathway leveraging another subspace that is causally disconnected from model outputs." So a successful intervention does not by itself show that the model uses that subspace for that variable.

**Steering vector / activation addition.** A fixed vector added to the residual stream during the forward pass to change behaviour. *Origin:* Turner et al. (2023), who credit Subramani et al. (2022) for the term: ActAdd "contrasts the intermediate activations on prompt pairs (such as "Love" versus "Hate") to compute a steering vector". Related: inference-time intervention (Li et al. 2023), persona vectors (Chen et al. 2025).

**Representation engineering (RepE).** Zou et al. (2023): an approach that "places population-level representations, rather than neurons or circuits, at the center of analysis". In practice: find a direction from contrasting prompts, then read along it (monitoring) or add along it (control).

## 5. Explaining: mechanisms and their abstractions

**Circuit.** **Loose.** A subgraph of the model (neurons, heads, features, and the weights between them) claimed to implement a behaviour. *Origin:* Olah et al., "Zoom In" (2020), Claim 2. For language models, Wang et al. (2022) gave the first large one, for indirect-object identification in GPT-2 small: "26 attention heads grouped into 7 main classes", evaluated by "faithfulness, completeness and minimality". Conmy et al. (2023) automated the search (ACDC).

**Mechanism.** **Loose.** Usually: the actual causal process by which the network computes an output, described at some level of abstraction. Often used as if "the mechanism" were unique; it need not be. Olah's 2025 note on mechanistic (un)faithfulness puts the worry plainly: "there are many different algorithms which can achieve the same effect".

**Causal abstraction.** A high-level causal model (variables and their dependencies) is a causal abstraction of the network if some map from neural states to high-level variables makes interventions on the network agree with interventions on the high-level model. *Origin:* Geiger et al. (2021), and the general theory in Geiger et al. (2023), which unifies under it "activation and path patching, causal mediation analysis, causal scrubbing, causal tracing, circuit analysis, concept erasure, sparse autoencoders, differential binary masking, distributed alignment search, and steering". **Disputed:** how powerful the map may be. Sutter et al. (2025) prove that with unrestricted maps "any neural network can be mapped to any algorithm, rendering this unrestricted notion of causal abstraction trivial and uninformative". This is Newman's 1928 objection to Russell in a new place (see the essay, §4).

**Sparse autoencoder (SAE).** A wide one-hidden-layer autoencoder trained to reconstruct activations through a sparse code, so that each activation is written as a few active dictionary directions. *Origin:* Cunningham et al. (2023) and Bricken et al. (2023), with roots in classical sparse dictionary learning. Scaled to a production model by Templeton et al. (2024).

**Transcoder.** Like an SAE, but reads a layer's *input* and predicts that layer's *output* (typically an MLP), so that the sparse code stands in for the computation and not only the state. *Origin:* Dunefsky, Chlenski & Nanda (2024). A **cross-layer transcoder** (Ameisen et al. 2025) reads at one layer and writes to all later ones.

**Crosscoder.** A sparse dictionary trained on activations from several layers, or several models, at once, so that one feature can be tracked across them. *Origin:* Lindsey et al., "Sparse Crosscoders for Cross-Layer Features and Model Diffing" (Transformer Circuits, 25 October 2024).

**Replacement model; attribution graph.** A replacement model substitutes interpretable components (cross-layer transcoders) for the MLPs; an attribution graph is the graph of direct linear effects between its features, error terms and tokens on one prompt. *Origin:* Ameisen et al., "Circuit Tracing" (2025), which traces computation in a "replacement model" that "substitutes a more interpretable component (here, a "cross-layer transcoder") for parts of the underlying model". Applied in Lindsey et al., "On the Biology of a Large Language Model" (2025). The graph explains the replacement model exactly and the real model only as far as the replacement is faithful; the authors report "satisfying insight for about a quarter of the prompts we've tried".

## 6. Faithfulness, and the words that cause trouble

**Faithfulness (of an explanation).** An explanation is faithful if it accurately reflects the process the model actually used, as opposed to merely being plausible to a reader. *Origin:* Jacovi & Goldberg (2020), who ask the community to separate the criteria and "focus on the faithfulness criteria". In circuits work "faithfulness" is narrower: how much of the model's performance the isolated circuit reproduces (Wang et al. 2022). In replacement-model work, "mechanistic faithfulness" is whether the replacement computes by the same mechanism (Olah 2025). **Loose:** these are three different measurements.

**Statement fidelity (ours; not the same thing).** In our benchmark (`reference/fidelity/`), a Lean statement is *faithful* if it says what the English claim says. That is a relation between two texts, judged by a model and keyed by me with kernel evidence. It is not a property of an explanation of a model. When I write "the model's verdict is UNFAITHFUL" I mean the model judged a *statement* unfaithful. The two senses meet only in one question: is the model's stated *reason* for its verdict a faithful explanation of what produced the verdict?

**Decodable / used / known.** Three claims that are routinely run together. I use them as follows.

- *Decodable at layer l:* some probe of a stated class (say, linear) predicts the property from layer-l activations on held-out items, above a stated null. This is a fact about the probe and the data as well as the model (Hewitt & Liang; Ravichander et al.).
- *Used:* intervening on that information (patching, ablating, steering along it) changes the model's output in the way the hypothesis predicts, with controls against the subspace illusion (Makelov et al.). This is a causal claim about one model on one distribution.
- *Known:* the model has the information as its own: it is used consistently across tasks, it fits logically with the model's other such states (the consistency demands of Burns et al.'s CCS), and it governs what the model says when asked. **Disputed:** whether language models know anything in this sense. Levinstein & Herrmann (2023) conclude "there is still no lie-detector for LLMs"; Marks & Tegmark (2023) report "clear linear structure" for simple true/false statements, with causal evidence; Azaria & Mitchell (2023) title their paper "The Internal State of an LLM Knows When It's Lying". The last is a title, and its verb "knows" is exactly the claim at issue.

Decodable does not imply used, and used does not imply known. Nor does the failure of a probe imply absence: a probe that finds nothing shows only that this probe, on these items, found nothing.

---

*The citations, URLs and a reading of each source are in the [literature review](https://drewarrowood.github.io/russell-essays/looking-inside-literature/). The essay that uses these words is [What Looking Inside Means](https://drewarrowood.github.io/russell-essays/what-looking-inside-means/).*
