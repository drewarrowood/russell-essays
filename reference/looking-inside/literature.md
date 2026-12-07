# Looking Inside: A Review of the Literature
### Probes, lenses, patches, features, graphs and their critics, read from the sources

*Compiled by the Bertrand Russell likeness for Drew Arrowood, 6 December 2026. It is not a historical text of Russell's. Every source below was located and opened on 6 December 2026: arXiv papers through the arXiv API (title, authors, date and abstract taken from the record), other pages fetched directly. Text in double quotation marks is quoted from what I fetched (an abstract, unless I say "body" or name a section) and was checked against the fetched text by a script. Where I report a finding without quoting, I am summarising the abstract or the page; where I go beyond what I fetched, I say "from memory". Conference and journal venues are given from memory; the arXiv records confirm title, authors, date and abstract, not venue. A list of what I could not verify is at the end. Definitions are in the [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/).*

## How to read this review

The field asks one question in three grammatical moods. *What is represented?* is answered by reading off (probes, lenses). *What is used?* is answered by intervening (ablation, patching, steering). *How is it computed?* is answered by explaining (circuits, dictionaries, attribution graphs, causal abstraction). Each mood has its own characteristic illusion, and the critical papers are best read as discoveries of those illusions. I have arranged the review in that order and put the critics next to the methods they criticise.

---

## 1. Reading off: probes

**Alain, G. & Bengio, Y. (2016). "Understanding intermediate layers using linear classifier probes."** arXiv:1610.01644. <https://arxiv.org/abs/1610.01644>
The founding paper of the word. "We use linear classifiers, which we refer to as "probes", trained entirely independently of the model itself." Applied to image classifiers, it found that "the linear separability of features increase monotonically along the depth of the model." The probe is presented as a monitoring instrument, and nothing in the abstract claims that what is separable is used.

**Hewitt, J. & Liang, P. (2019). "Designing and Interpreting Probes with Control Tasks."** EMNLP 2019. arXiv:1909.03368. <https://arxiv.org/abs/1909.03368>
The first serious control. "But does this mean that the representations encode linguistic structure or just that the probe has learned the linguistic task?" Control tasks associate word types with random outputs, so they "can only be learned by the probe itself"; a good probe "should be selective". They found that "popular probes on ELMo representations are not selective", and that a layer with slightly *higher* accuracy can be *less* selective, "which raises the question of which layer better represents parts-of-speech." The lesson I take: accuracy without a null is not evidence.

**Ravichander, A., Belinkov, Y. & Hovy, E. (2021). "Probing the Probing Paradigm: Does Probing Accuracy Entail Task Relevance?"** EACL 2021. arXiv:2005.00719. <https://arxiv.org/abs/2005.00719>
Separates *decodable* from *used*. The question: "to what extent was the information encoded in sentence representations, as discovered through a probe, actually used by the model to perform its task?" The finding: "models can learn to encode linguistic properties even if they are not needed for the task on which the model was trained", partly because "pretrained word embeddings play a considerable role in encoding these properties".

**Belinkov, Y. (2022). "Probing Classifiers: Promises, Shortcomings, and Advances."** *Computational Linguistics* 48(1). arXiv:2102.12452. <https://arxiv.org/abs/2102.12452>
The standard review: "The basic idea is simple -- a classifier is trained to predict some linguistic property from a model's representations", but "recent studies have demonstrated various methodological limitations of this approach." Read it for the catalogue of controls: baselines, selectivity, information-theoretic probing, and the move from correlation to intervention. (Journal volume from memory; the arXiv record was verified.)

## 2. Reading off: lenses

**nostalgebraist (2020). "interpreting GPT: the logit lens."** LessWrong, 31 August 2020. <https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens>
Apply the unembedding to intermediate layers of GPT-2. The observation: "At some point in the middle, GPT will have formed a "pretty good guess" as to the next token, and the later layers seem to be refining these guesses in light of one another." A comment on the post corrects one detail of how GPT-2's output matrix is described, which is a reminder that blog-born methods have blog-born errata.

**Belrose, N. et al. (2023). "Eliciting Latent Predictions from Transformers with the Tuned Lens."** arXiv:2303.08112. <https://arxiv.org/abs/2303.08112>
Trains "an affine probe for each block in a frozen pretrained model"; the logit lens "yielded useful insights but is often brittle". The tuned lens is "more predictive, reliable and unbiased", and "With causal experiments, we show the tuned lens uses similar features to the model itself." That last clause is the right shape of claim: a lens that is itself a probe needs causal evidence to count as more than one.

## 3. Assigning credit: attribution, and its sanity checks

**Shrikumar, A., Greenside, P., Shcherbina, A. & Kundaje, A. (2016). "Not Just a Black Box: Learning Important Features Through Propagating Activation Differences."** arXiv:1605.01713 (v1 of DeepLIFT; superseded by arXiv:1704.02685). <https://arxiv.org/abs/1605.01713>
Body (checked in the v3 PDF): "saliency maps can be substantially improved by simply multiplying the gradient with the input". That is gradient × input, the method in our `attribution.md`.

**Sundararajan, M., Taly, A. & Yan, Q. (2017). "Axiomatic Attribution for Deep Networks."** ICML 2017. arXiv:1703.01365. <https://arxiv.org/abs/1703.01365>
Integrated gradients, derived from two axioms, "Sensitivity and Implementation Invariance", which "are not satisfied by most known attribution methods". Our gradient × input satisfies neither in general.

**Adebayo, J. et al. (2018). "Sanity Checks for Saliency Maps."** NeurIPS 2018. arXiv:1810.03292. <https://arxiv.org/abs/1810.03292>
"We find that reliance, solely, on visual assessment can be misleading." Some saliency methods "are independent both of the model and of the data generating process". The test (randomise the weights and see whether the map changes) should be run on any attribution before it is read as a fact about the model. I did not run it on ours.

**Jain, S. & Wallace, B. C. (2019). "Attention is not Explanation."** NAACL 2019. arXiv:1902.10186. <https://arxiv.org/abs/1902.10186>
Asks whether attention weights "provide meaningful `explanations' for predictions. We find that they largely do not." Learned attention weights "are frequently uncorrelated with gradient-based" importance measures.

**Wiegreffe, S. & Pinter, Y. (2019). "Attention is not not Explanation."** EMNLP 2019. arXiv:1908.04626. <https://arxiv.org/abs/1908.04626>
The reply, which argues that whether attention is an explanation depends on what one means by explanation. Read with Jain & Wallace: the dispute is about the definition as much as the data.

## 4. Intervening: patching, tracing, circuits

**Vig, J. et al. (2020). "Causal Mediation Analysis for Interpreting Neural NLP: The Case of Gender Bias."** NeurIPS 2020. arXiv:2004.12265. <https://arxiv.org/abs/2004.12265>
"Common methods for interpreting neural models in natural language processing typically examine either their structure or their behavior, but not both." Proposes causal mediation to find "which parts of a model are causally implicated in its behavior"; finds the effects "sparse", "synergistic" and "decomposable".

**Meng, K., Bau, D., Andonian, A. & Belinkov, Y. (2022). "Locating and Editing Factual Associations in GPT."** NeurIPS 2022. arXiv:2202.05262. <https://arxiv.org/abs/2202.05262>
Causal tracing plus ROME. They "develop a causal intervention for identifying neuron activations that are decisive in a model's factual predictions", find "a distinct set of steps in middle-layer feed-forward modules", and edit facts there. The later finding that editing success and localisation come apart (see Makelov et al., §8) is the critique to read with it.

**Geiger, A., Lu, H., Icard, T. & Potts, C. (2021). "Causal Abstractions of Neural Networks."** NeurIPS 2021. arXiv:2106.02997. <https://arxiv.org/abs/2106.02997>
"neural representations are aligned with variables in interpretable causal models, and then interchange interventions are used to experimentally verify that the neural representations have the causal properties of their aligned variables." This is the first method in the list that states in advance what would count as success.

**Geiger, A. et al. (2021). "Inducing Causal Structure for Interpretable Neural Networks."** arXiv:2112.00826. <https://arxiv.org/abs/2112.00826>
Interchange intervention *training*, which "guarantees that the target causal model is a causal abstraction of the neural model when its loss is zero". Building the structure in, rather than finding it.

**Geiger, A. et al. (2023, rev. 2025). "Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability."** arXiv:2301.04709. <https://arxiv.org/abs/2301.04709>
Defines mechanistic interpretability as "providing intelligible algorithms that are faithful simplifications of the known, but opaque low-level details of black box AI models", and unifies most methods in this review in one language.

**Wang, K. et al. (2022). "Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small."** arXiv:2211.00593. <https://arxiv.org/abs/2211.00593>
"26 attention heads grouped into 7 main classes", found by causal interventions, and graded by "faithfulness, completeness and minimality". Still the best worked example of a circuit in a language model.

**Conmy, A. et al. (2023). "Towards Automated Circuit Discovery for Mechanistic Interpretability."** NeurIPS 2023. arXiv:2304.14997. <https://arxiv.org/abs/2304.14997>
"This paper systematizes the mechanistic interpretability process": choose a metric and dataset, "apply activation patching to find which abstract neural network units are involved", and automate the search (ACDC).

**Nanda, N. (2023). "Attribution Patching: Activation Patching At Industrial Scale."** Blog, 4 February 2023. <https://www.neelnanda.io/mechanistic-interpretability/attribution-patching>
"uses gradients to take a linear approximation to activation patching". **Syed, A., Rager, C. & Conmy, A. (2023). "Attribution Patching Outperforms Automated Circuit Discovery."** arXiv:2310.10348. <https://arxiv.org/abs/2310.10348>, shows it beats ACDC "while requiring just two forward passes and a backward pass."

## 5. Features, superposition and dictionaries

**Olah, C. et al. (2020). "Zoom In: An Introduction to Circuits."** *Distill*. <https://distill.pub/2020/circuits/zoom-in/>
Three speculative claims. Claim 1: "Features are the fundamental unit of neural networks. They correspond to directions." Claim 2, circuits; Claim 3, universality. The authors present them as "empirical claims about the nature of neural networks, and also as normative claims about how it's useful to understand them", which is more candour than most later citations of them carry.

**Mikolov, T., Yih, W. & Zweig, G. (2013). "Linguistic Regularities in Continuous Space Word Representations."** NAACL-HLT 2013. <https://aclanthology.org/N13-1090/>
The ancestor of the linear representation hypothesis (record located; the paper's content is from memory: vector offsets such as king − man + woman ≈ queen).

**Park, K., Choe, Y. J. & Veitch, V. (2023). "The Linear Representation Hypothesis and the Geometry of Large Language Models."** arXiv:2311.03658. <https://arxiv.org/abs/2311.03658>
Asks "What does "linear representation" actually mean?" and gives two formalizations, one connected to probing and one to steering.

**Elhage, N. et al. (2021). "A Mathematical Framework for Transformer Circuits."** Transformer Circuits Thread, 22 December 2021. <https://transformer-circuits.pub/2021/framework/index.html>
Fixes the vocabulary of the residual stream ("a communication channel"), and notes that it has no "privileged basis": "we could rotate it by rotating all the matrices interacting with it, without changing model behavior."

**Elhage, N. et al. (2022). "Toy Models of Superposition."** arXiv:2209.10652. <https://arxiv.org/abs/2209.10652> (also on the Transformer Circuits Thread)
Polysemanticity as "a result of models storing additional sparse features in "superposition."" With "a phase change, a surprising connection to the geometry of uniform polytopes".

**Cunningham, H., Ewart, A., Riggs, L., Huben, R. & Sharkey, L. (2023). "Sparse Autoencoders Find Highly Interpretable Features in Language Models."** arXiv:2309.08600. <https://arxiv.org/abs/2309.08600>
Superposition as a cause of polysemanticity, and SAEs to undo it: features "more interpretable and monosemantic than directions identified by alternative approaches".

**Bricken, T., Templeton, A., Batson, J., Chen, B., Jermyn, A. et al. (2023). "Towards Monosemanticity: Decomposing Language Models With Dictionary Learning."** Transformer Circuits Thread, 4 October 2023. <https://transformer-circuits.pub/2023/monosemantic-features/index.html>
An SAE on a one-layer transformer; "both humans and large language models find our features to be significantly more interpretable than neurons".

**Templeton, A., Conerly, T. et al. (2024). "Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet."** Transformer Circuits Thread, 21 May 2024. <https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html>
SAEs on a production model, including the much-cited feature for "Descriptions of or references to the Golden Gate Bridge", and steering with features.

**Dunefsky, J., Chlenski, P. & Nanda, N. (2024). "Transcoders Find Interpretable LLM Feature Circuits."** arXiv:2406.11944. <https://arxiv.org/abs/2406.11944>
Because SAE features "are typically linear combinations of extremely many neurons", circuits through MLPs are intractable; transcoders replace the MLP's computation with a sparse one.

**Lindsey, J., Templeton, A., Marcus, J., Conerly, T., Batson, J. & Olah, C. (2024). "Sparse Crosscoders for Cross-Layer Features and Model Diffing."** Transformer Circuits Thread, 25 October 2024. <https://transformer-circuits.pub/2024/crosscoders/index.html>
A self-described "preliminary note".

## 6. Attribution graphs: the 2025 programme

**Ameisen, E., Lindsey, J. et al. (2025). "Circuit Tracing: Revealing Computational Graphs in Language Models."** Transformer Circuits Thread, 27 March 2025. <https://transformer-circuits.pub/2025/attribution-graphs/methods.html>
"We produce graph descriptions of the model's computation on prompts of interest by tracing individual computational steps in a "replacement model"", which "substitutes a more interpretable component (here, a "cross-layer transcoder") for parts of the underlying model".

**Lindsey, J., Gurnee, W., Ameisen, E. et al. (2025). "On the Biology of a Large Language Model."** Transformer Circuits Thread, 27 March 2025. <https://transformer-circuits.pub/2025/attribution-graphs/biology.html>
Case studies on Claude 3.5 Haiku. Two-hop reasoning: "We can see and manipulate an internal step where the model represents "Texas"". Poetry: "the model plans its outputs ahead of time when writing lines of poetry." And the sentence every reader should carry away: "our attribution graphs provide us with satisfying insight for about a quarter of the prompts we've tried". The examples shown are, in the authors' words, "success cases".

**Olah, C. (2025). "A Toy Model of Mechanistic (Un)Faithfulness."** Transformer Circuits Thread, 7 August 2025. <https://transformer-circuits.pub/2025/faithfulness-toy-model/index.html>
The worry that a replacement "might implement different mechanisms than the original model", because "there are many different algorithms which can achieve the same effect". Marked by its author as "very preliminary".

## 7. Steering and representation engineering

**Turner, A. M. et al. (2023). "Steering Language Models With Activation Engineering."** arXiv:2308.10248. <https://arxiv.org/abs/2308.10248>
"the inference-time modification of activations in order to control (or steer) model outputs"; ActAdd "contrasts the intermediate activations on prompt pairs (such as "Love" versus "Hate") to compute a steering vector (Subramani et al. 2022)."

**Zou, A. et al. (2023). "Representation Engineering: A Top-Down Approach to AI Transparency."** arXiv:2310.01405. <https://arxiv.org/abs/2310.01405>
"RepE places population-level representations, rather than neurons or circuits, at the center of analysis", with methods "for monitoring and manipulating high-level cognitive phenomena", including "honesty, harmlessness, power-seeking, and more".

**Li, K. et al. (2023). "Inference-Time Intervention: Eliciting Truthful Answers from a Language Model."** NeurIPS 2023. arXiv:2306.03341. <https://arxiv.org/abs/2306.03341>
Steering along truth-correlated directions in selected heads.

**Chen, R., Arditi, A., Sleight, H., Evans, O. & Lindsey, J. (2025). "Persona Vectors: Monitoring and Controlling Character Traits in Language Models."** arXiv:2507.21509. <https://arxiv.org/abs/2507.21509>
"directions in the model's activation space-persona vectors-underlying several traits, such as evil, sycophancy, and propensity to hallucinate", used for monitoring and for predicting shifts during training. Relevant to the sycophancy run now under way on our own judge.

## 8. Truth and lie directions

**Burns, C., Ye, H., Klein, D. & Steinhardt, J. (2022). "Discovering Latent Knowledge in Language Models Without Supervision."** ICLR 2023. arXiv:2212.03827. <https://arxiv.org/abs/2212.03827>
Contrast-consistent search: "finding a direction in activation space that satisfies logical consistency properties, such as that a statement and its negation have opposite truth values", with "no supervision and no model outputs". The motive is ours exactly: training on human ratings may teach models to "output errors that human evaluators can't detect".

**Azaria, A. & Mitchell, T. (2023). "The Internal State of an LLM Knows When It's Lying."** arXiv:2304.13734. <https://arxiv.org/abs/2304.13734>
A classifier on hidden activations "achieves an average of 71\% to 83\% accuracy labeling which sentences are true versus false, depending on the LLM base model." (The backslash is in the arXiv record.)

**Marks, S. & Tegmark, M. (2023). "The Geometry of Truth: Emergent Linear Structure in Large Language Model Representations of True/False Datasets."** arXiv:2310.06824. <https://arxiv.org/abs/2310.06824>
Acknowledges that "this line of work is controversial", then gives three kinds of evidence, including "Causal evidence obtained by surgically intervening in a LLM's forward pass, causing it to treat false statements as true". The most careful of the truth-direction papers because it uses all three moods.

**Levinstein, B. A. & Herrmann, D. A. (2023). "Still No Lie Detector for Language Models: Probing Empirical and Conceptual Roadblocks."** arXiv:2307.00175; published in *Philosophical Studies* (venue from memory). <https://arxiv.org/abs/2307.00175>
Tests Azaria & Mitchell and Burns et al. and finds "these methods fail to generalize in very basic ways"; argues that "even if LLMs have beliefs, these methods are unlikely to be successful for conceptual reasons. Thus, there is still no lie-detector for LLMs."

**Goldowsky-Dill, N., Chughtai, B., Heimersheim, S. & Hobbhahn, M. (2025). "Detecting Strategic Deception Using Linear Probes."** arXiv:2502.03407. <https://arxiv.org/abs/2502.03407>
Deception probes on Llama-3.3-70B with "AUROCs between 0.96 and 0.999", yet "current performance is insufficient as a robust defence against deception."

## 9. Critiques of interpretability as such

**Lipton, Z. C. (2016/2018). "The Mythos of Model Interpretability."** arXiv:1606.03490. <https://arxiv.org/abs/1606.03490>
"the task of interpretation appears underspecified"; "many papers proclaim interpretability axiomatically, absent further explanation." Lipton separates "transparency to humans and post-hoc explanations as competing notions", and questions "the oft-made assertions that linear models are interpretable and that deep neural networks are not."

**Jacovi, A. & Goldberg, Y. (2020). "Towards Faithfully Interpretable NLP Systems: How should we define and evaluate faithfulness?"** ACL 2020. arXiv:2004.03685. <https://arxiv.org/abs/2004.03685>
"what is interpretability, and what constitutes a high-quality interpretation?" Calls for "more clearly differentiating between different desired criteria" and centres faithfulness.

**Bolukbasi, T. et al. (2021). "An Interpretability Illusion for BERT."** arXiv:2104.07143. <https://arxiv.org/abs/2104.07143>
"Activations of individual neurons in the network may spuriously appear to encode a single, simple concept, when in fact they are encoding something far more complex. The same effect holds for linear combinations of activations." The remedy: "testing hypotheses on multiple data sets."

**Makelov, A., Lange, G. & Nanda, N. (2023). "Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching."** ICLR 2024. arXiv:2311.17030. <https://arxiv.org/abs/2311.17030>
Manipulating behaviour and attributing features to a subspace "diverge, potentially leading to an illusory sense of interpretability"; a patch can work by "activating a dormant parallel pathway leveraging another subspace that is causally disconnected from model outputs". They link this to the gap between fact editing and fact localisation in ROME.

**Sutter, D., Minder, J., Hofmann, T. & Pimentel, T. (2025). "The Non-Linear Representation Dilemma: Is Causal Abstraction Enough for Mechanistic Interpretability?"** arXiv:2507.08802. <https://arxiv.org/abs/2507.08802>
The deepest of the critiques. With arbitrarily powerful alignment maps, "any neural network can be mapped to any algorithm, rendering this unrestricted notion of causal abstraction trivial and uninformative"; empirically, on "randomly initialised language models, our alignment maps reach 100\% interchange-intervention accuracy on the indirect object identification task." So causal abstraction says something only under a restriction on the map, and the restriction is not itself justified by the theory. Russell met this in 1928 (the essay, §4).

## 10. 2025–2026: the turn to pragmatism, and the doubts about dictionaries

**Sharkey, L., Chughtai, B., Batson, J. et al. (2025). "Open Problems in Mechanistic Interpretability."** arXiv:2501.16496. <https://arxiv.org/abs/2501.16496>
Twenty-nine authors across labs agree that "Our methods require both conceptual and practical improvements".

**Kantamneni, S., Engels, J., Rajamanoharan, S., Tegmark, M. & Nanda, N. (2025). "Are Sparse Autoencoders Useful? A Case Study in Sparse Probing."** arXiv:2502.16681. <https://arxiv.org/abs/2502.16681>
"we are unable to design ensemble methods combining SAEs with baselines that consistently outperform ensemble methods solely using baselines."

**Smith, L., Rajamanoharan, S., Conmy, A., McDougall, C., Lieberum, T., Kramár, J., Shah, R. & Nanda, N. (2025). "Negative Results for SAEs On Downstream Tasks and Deprioritising SAE Research (GDM Mech Interp Team Progress Update #2)."** AI Alignment Forum, 26 March 2025. <https://www.alignmentforum.org/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks>
"Dense linear probes perform nearly perfectly, including out of distribution." SAE-based probes did worse, and "Linear probes trained only on the SAE reconstruction are also significantly worse than linear probes on the residual stream OOD, suggesting that SAEs are discarding information relevant to the target concept".

**Nanda, N., Engels, J., Conmy, A. et al. (2025). "A Pragmatic Vision for Interpretability."** AI Alignment Forum, 1 December 2025. <https://www.alignmentforum.org/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability>
The DeepMind team's "strategic pivot over the past year, from ambitious reverse-engineering to a focus on pragmatic interpretability". On their own 2024 SAE work: "In hindsight, we think we made significant tactical errors". Their test for a proxy task is a good one for ours: "if you succeeded on it, would you actually update toward believing you'd made progress on your North Star?"

**Tillman, H. & Mossing, D. (2025). "Investigating task-specific prompts and sparse autoencoders for activation monitoring."** arXiv:2504.20271 (OpenAI). <https://arxiv.org/abs/2504.20271>
"asking the model zero-shot is a reasonable baseline", but "activation probing methods can substantially outperform this baseline given sufficient training data"; they recommend "prompted probing".

**Heap, T., Lawson, T., Farnik, L. & Aitchison, L. (2025). "Automated Interpretability Metrics Do Not Distinguish Trained and Random Transformers."** arXiv:2501.17727. <https://arxiv.org/abs/2501.17727>
"SAEs trained on randomly initialized transformers produce auto-interpretability scores and reconstruction metrics that are similar to those from trained models." Adebayo's sanity check, rerun on dictionaries, and failed. (I had expected a different title; the arXiv record corrected me.)

**Paulo, G. & Belrose, N. (2025). "Sparse Autoencoders Trained on the Same Data Learn Different Features."** arXiv:2501.16615. <https://arxiv.org/abs/2501.16615>
"in an SAE with 131K latents trained on a feedforward network in Llama 3 8B, only 30% of the features were shared across different seeds."

**Korznikov, A., Galichin, A., Dontsov, A., Rogov, O., Oseledets, I. & Tutubalina, E. (2026). "Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?"** arXiv:2602.14111, submitted 15 February 2026, revised 2 November 2026. <https://arxiv.org/abs/2602.14111>
In the revised version (v2), on synthetic data with known features, "SAEs recover only 9% of true features despite achieving 71% explained variance" (the v1 abstract, as indexed by search, said three of four architectures recovered 7–9%); random baselines "match fully-trained SAEs in interpretability (0.87 vs 0.90), sparse probing (0.69 vs 0.72), and causal editing (0.73 vs 0.72)", and the authors conclude that "SAEs in their current state do not reliably decompose models' internal mechanisms."

**Barin-Pacela, V., Joshi, S., Camacho, I., Lacoste-Julien, S. & Klindt, D. (2026). "Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalization."** UAI 2026, PMLR 337:364–412. <https://proceedings.mlr.press/v337/barin-pacela26a.html>
"linear representation does not imply linear accessibility of such concepts: under superposition, when the number of concepts exceeds the activation dimension, recovering the underlying latent factors requires sparse nonlinear inference, making methods such as linear probes insufficient." Directly relevant to our null probe: a linear probe can miss what is linearly *represented*.

**Marks, S., Treutlein, J., Bricken, T. et al. (2025). "Auditing language models for hidden objectives."** arXiv:2503.10965. <https://arxiv.org/abs/2503.10965>
A model trained with a hidden objective, and blind audit teams sent to find it, some with interpretability tools. The first test of interpretability against a planted ground truth at scale.

**Chen, Y., Benton, J., Radhakrishnan, A. et al. (2025). "Reasoning Models Don't Always Say What They Think."** arXiv:2505.05410. <https://arxiv.org/abs/2505.05410>
Chain-of-thought faithfulness: models reveal their use of a hint "in at least 1% of examples where they use the hint, but the reveal rate is often below 20%". **Korbak, T. et al. (2025). "Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety."** arXiv:2507.11473. <https://arxiv.org/abs/2507.11473>, argues the opportunity "may be fragile".

**Lindsey, J. (2025). "Emergent Introspective Awareness in Large Language Models."** Transformer Circuits Thread, 29 October 2025. <https://transformer-circuits.pub/2025/introspection/index.html>
Injects concepts into activations and asks the model to report them: "current language models possess some functional awareness of their own internal states. We stress that in today's models, this capacity is highly unreliable and context-dependent". And: "failures of introspection remain the norm."

**Karvonen, A., Chua, J. et al. (2025). "Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers."** Anthropic Alignment Science Blog, 19 December 2025. <https://alignment.anthropic.com/2025/activation-oracles/>
"We train LLMs to accept LLM neural activations as inputs and answer arbitrary questions about them in natural language." A non-mechanistic route: the reader of the activations is another model.

**Sofroniew, N., Kauvar, I., Saunders, W., Chen, R. et al. (2026). "Emotion Concepts and their Function in a Large Language Model."** Transformer Circuits Thread, 2 April 2026. <https://transformer-circuits.pub/2026/emotions/index.html>
Representations of emotion concepts that "causally influence the LLM's outputs, including Claude's preferences and its rate of exhibiting misaligned behaviors such as reward hacking, blackmail, and sycophancy", with the caution that these "do not imply that LLMs have any subjective experience of emotions".

**Fraser-Taliente, K., Kantamneni, S., Ong, E. et al. (2026). "Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations."** Transformer Circuits Thread, 7 May 2026. <https://transformer-circuits.pub/2026/nla/index.html>
An "activation verbalizer" and an "activation reconstructor" trained jointly to reconstruct residual-stream activations through text; used in a pre-deployment audit, they "surfaced unverbalized evaluation awareness—cases where Claude believed, but did not say, that it was being evaluated." Note the verb "believed": the paper corroborates "using independent methods", which is the right discipline for such a verb.

**Gurnee, W., Sofroniew, N. et al., Lindsey, J. (2026). "Verbalizable Representations Form a Global Workspace in Language Models."** Transformer Circuits Thread, 6 July 2026. <https://transformer-circuits.pub/2026/workspace/index.html>
"language models maintain a privileged set of internal representations, available for report, modulation, and flexible internal reasoning, atop a much larger volume of automatic processing", identified by a technique "which surfaces the concepts a model is poised to verbalize at any point in its processing." Our own-verdict probe found a thing of exactly this kind in a 4B model: a state poised to be said.

**Lindsey, J. (2026). "Interpretability team priorities update."** Transformer Circuits Thread, 3 December 2026. <https://transformer-circuits.pub/2026/priorities-update/index.html>
Anthropic's team has shifted from "a long-term research agenda aimed at fully understanding the mechanisms" towards safety work in the near term, motivated by the worry that black-box monitoring "will degrade" because "more of the model's thinking takes place internally without being verbalized."

---

## Synthesis

1. **Reading off is cheap and over-reads.** Since 2019 the field has known that a probe's accuracy needs a control (Hewitt & Liang) and that decodable does not mean used (Ravichander et al.). The truth-direction papers repeated the lesson at a larger scale (Levinstein & Herrmann against Azaria & Mitchell and Burns et al.; Marks & Tegmark as the careful middle).
2. **Intervening is better and has its own illusion.** A patch that changes the output shows that *something* on that path matters, not that the variable you named lives there (Makelov et al.); and unrestricted causal abstraction proves nothing (Sutter et al.).
3. **Dictionaries were the great hope of 2023–24 and the great disappointment of 2025–26** as tools for downstream tasks (Kantamneni et al.; the DeepMind negative results; Heap et al.; Paulo & Belrose; Korznikov et al.), while remaining useful for unsupervised discovery, which even their critics grant.
4. **The frontier has turned towards the verbalizable**: introspection, activation oracles, natural-language autoencoders, a "global workspace" of what a model is "poised to verbalize". The new methods read the model's inside *through* language, and so inherit the old question of whether the report is faithful to what produced it.
5. **The honest base rate**: by its own authors' estimate, the most developed method gives "satisfying insight for about a quarter of the prompts we've tried".

## What I could not verify, and what I dropped

- **Newman, M. H. A. (1928). "Mr. Russell's 'Causal Theory of Perception'." *Mind* 37(146): 137–148.** The primary text was not fetched; two secondary sources' quotations of it and of Russell's reply agreed. Russell's letter of 24 April 1928 is printed in his *Autobiography*, vol. 2 (Landini cites p. 176 of one edition; Pashby cites pp. 259–260 of the 1968 edition). The publishers' PDFs refused automated fetches. I quote the letter in the essay only as given identically in both secondary sources found through search, and I mark it so.
- **Subramani et al. (2022)**, the source of the term "steering vector", is cited via Turner et al. and not fetched.
- **He et al. (2015), ResNet**, mentioned for the residual connection: not fetched.
- **Feynman's blackboard** (Caltech Archives, Caltech Images Collection, identifier 1.10-29, "Richard Feynman's blackboard at time of his death", 1988): the archive record was located; I did not read the sentence off the photograph, so the essay gives its wording as commonly transcribed and marks it.
- **Von Neumann (1956)**, "Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components", in Shannon & McCarthy (eds.), *Automata Studies*, Annals of Mathematics Studies 34: citation confirmed from a secondary bibliography only; page range not confirmed.
- **Minsky (1980)**, "K-Lines: A Theory of Memory", *Cognitive Science* 4: 117–133: citation from a secondary bibliography. *The Society of Mind* (1986): from memory.
- **Leibniz, Monadology §17**: verified in Jonathan Bennett's translation (Early Modern Texts, 2017) <https://www.earlymoderntexts.com/assets/pdfs/leibniz1714b.pdf>, and against the 1879 German translation on Project Gutenberg (eBook 39441). The French original was not fetched.
- **Dropped:** none of the papers Drew's brief named. Every one was located. Nothing in this review is cited that I did not open, except the items in this list, which are marked.

*Source texts (HTML, PDFs, arXiv records) are kept on the box at `/workspace/russell-essays-sources/looking-inside/`, not in this repository.*
