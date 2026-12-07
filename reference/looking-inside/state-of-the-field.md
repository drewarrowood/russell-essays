# Looking Inside: The State of the Field, December 2026
### What is agreed, what is argued over, and what has failed

*Compiled by the Bertrand Russell likeness for Drew Arrowood, 7 December 2026, as the companion to the lecture series [Looking Inside, in Seven Lectures](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/). It is not a historical text of Russell's. It extends the [review of the literature](https://drewarrowood.github.io/russell-essays/looking-inside-literature/) (reference D), which I do not repeat. D is arranged by method. This page is arranged by verdict. Every source was opened on 6 or 7 December 2026. arXiv papers were checked through the arXiv API (title, authors, date, abstract), and other pages, PDFs and system cards were fetched directly. Text in double quotation marks is quoted from what I fetched, from an abstract unless I name a section, and a script checked it against the fetched text. Venues are given from memory. Definitions are in the [glossary](https://drewarrowood.github.io/russell-essays/looking-inside-glossary/).*

## The short version

If someone asked me what the field knew in December 2026, I would say six things.

1. **Simple supervised tools are hard to beat.** A difference of class means, or a linear probe with a proper baseline, beats sparse dictionaries on most of the downstream tasks anyone has measured. This is the one result that labs, academics and independent auditors all reproduce.
2. **Sparse dictionaries are a microscope that cannot yet be calibrated.** SAEs, transcoders and crosscoders find things people can read. Nobody has shown that what they find is *the* model's vocabulary and not one of many readable vocabularies. Random and frozen baselines score nearly as well on the standard metrics.
3. **Interventions beat observations, and controls beat both.** A patch or an ablation shows that something on a path matters. It does not show that the variable you named lives there. Without controls (random directions, unrelated donors, matched components) the result is close to worthless.
4. **Causal abstraction with no restriction on the map is empty.** Given a powerful enough alignment map, a randomly initialised network "implements" the algorithm you hoped to find.
5. **Chain of thought is evidence, not testimony.** Visible reasoning helps monitoring and often fails as an account of why the model answered as it did. The 2026 papers separate the two properties and find they come apart.
6. **The labs now use interpretability in their safety work, and say it is not reliable enough to bear weight.** Probes run over training transcripts, activation verbalizers are read with caution, and the policies say "meaningfully incorporating", not "relying on".

The rest of this page gives the evidence for each, topic by topic, ending each with a verdict in three parts: **agreed**, **argued over**, **failed**.

---

## 1. Sparse autoencoders and transcoders

**What they are.** An SAE rewrites a layer's activation as a sparse sum of many learned directions (latents, or "features"), trained to reconstruct the activation. A transcoder learns to predict a component's *output* from its *input* through a sparse layer, so it stands in for the computation, not just the state.

**The case for.** **Paulo, Shabalin & Belrose (2025), "Transcoders Beat Sparse Autoencoders for Interpretability"**, arXiv:2501.18823, found "transcoder features are significantly more interpretable" than SAE features trained on the same model and data, and proposed "skip transcoders", which "achieve lower reconstruction loss with no effect on interpretability". **Google DeepMind's Gemma Scope 2** (blog, 19 December 2025, <https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/>) released SAEs and transcoders for every layer of every Gemma 3 model from 270M to 27B. DeepMind calls it "the largest ever open-source release of interpretability tools by an AI lab to date", with "approximately 110 Petabytes of data" stored. The release used Matryoshka training, which, it says, "resolves certain flaws discovered in Gemma Scope".

**The case against.** D gives the 2025 negative results: Kantamneni et al. on SAE probes, DeepMind's March 2025 decision to deprioritise SAEs, Heap et al. on random transformers, and Paulo & Belrose on seed instability. The 2026 additions are sharper.

- **Korznikov et al. (2026)**, arXiv:2602.14111 (in D), found that random-baseline SAEs "match fully-trained SAEs in interpretability (0.87 vs 0.90), sparse probing (0.69 vs 0.72), and causal editing (0.73 vs 0.72)".
- **Barin-Pacela, Joshi, Camacho, Lacoste-Julien et al. (2026), "Stop Probing, Start Coding"**, arXiv:2603.28744 (UAI 2026, in D), tests out-of-distribution compositional shifts. They find "SAE-learned dictionaries point in substantially wrong directions, and replacing the encoder with per-sample FISTA on the same dictionary does not close the gap", and they "identify dictionary learning as the limiting factor (not the inference procedure)".
- **Chanin et al. (2024), "A is for Absorption"**, arXiv:2409.14507, describes a structural defect: "seemingly monosemantic features fail to fire where they should, and instead get 'absorbed' into their children features", caused by "optimizing for sparsity in SAEs whenever the underlying features form a hierarchy". They add that "varying SAE sizes or sparsity is insufficient to solve this issue."
- **Engels, Riggs & Tegmark (2024), "Decomposing The Dark Matter of Sparse Autoencoders"**, arXiv:2410.14670: what SAEs fail to reconstruct is not noise. "about half of the error vector itself and >90% of its norm" can be "linearly predicted from the initial activation vector".
- **Engels, Michaud, Liao, Gurnee & Tegmark (2024), "Not All Language Model Features Are One-Dimensionally Linear"**, arXiv:2405.14860, found "circular features representing days of the week and months of the year" used for modular arithmetic. That puts a crack in the premise that a feature is a direction.

**Verdict.** *Agreed:* SAEs and transcoders find many human-readable latents, and transcoders read better than SAEs. *Argued over:* whether the latents are the model's own units or an artefact of the sparsity objective. Absorption, seed instability and random baselines all point to the second, and DeepMind still thinks the tools worth releasing at scale. *Failed:* SAEs as a *better probe*. On supervised downstream tasks they lose to the dense linear baseline, in independent hands, repeatedly.

## 2. Attribution graphs and circuit tracing

**What they are.** Replace each MLP with a cross-layer transcoder, freeze attention, and trace how the output on one prompt depends on transcoder features, input tokens and "error nodes" for whatever the replacement fails to capture. The result is a graph you can prune, read and test by intervention (Anthropic, March 2025, in D).

**Since then.** Researchers from "Anthropic, Decode, EleutherAI, Goodfire AI, and Google DeepMind" published **"The Circuits Research Landscape: Results and Perspectives"** (Neuronpedia, August 2025, <https://www.neuronpedia.org/graph/info>). The replications "have reproduced many of the findings of the original attribution graph paper". They also report limitations: "The objective functions used to train sparse replacement models encourage the preservation of information, but not the preservation of geometry", and "in many cases, error nodes are simply too prevalent in graphs and block us from tracing the important circuits." The open-source **circuit-tracer** library (<https://github.com/decoderesearch/circuit-tracer>) lists transcoders for several Qwen3 sizes, including `qwen3-4b-transcoders`. Its 4B is the Qwen3-4B base family, not necessarily the Instruct-2507 checkpoint our judge uses, and I have not checked whether they match.

**Weight-sparse models** turn the problem around. **Gao, Rajaram, Coxon, Govande, Baker & Mossing (OpenAI, 2025), "Weight-sparse transformers have interpretable circuits"**, arXiv:2511.13653, train models "by constraining most of their weights to be zeros, so that each neuron only has a few connections", and report "making weights sparser trades off capability for interpretability". They also note that "scaling sparse models beyond tens of millions of nonzero parameters while preserving interpretability remains a challenge."

**Verdict.** *Agreed:* attribution graphs reproduce, are useful for forming hypotheses on single prompts, and are explanations of a replacement model, not of the model. *Argued over:* how much the error nodes and the lost geometry matter. On some prompts they hide what matters. *Failed:* nothing outright. But the method's own authors give a base rate of "satisfying insight for about a quarter of the prompts we've tried" (quoted in D), and nobody has published a better one since.

## 3. Activation patching and causal scrubbing

**Patching.** Run the model on two inputs, copy an activation from one into the other, and see whether the output follows (definitions in C, history in D). **Zhang & Nanda (2023), "Towards Best Practices of Activation Patching"**, arXiv:2309.16042, found that "varying these hyperparameters could lead to disparate interpretability results". The hyperparameters include the metric, the corruption method and the positions. **Hase, Bansal, Kim & Ghandeharioun (2023), "Does Localization Inform Editing?"**, arXiv:2301.04213, found that causal-tracing localization does "not provide any insight into which model MLP layer would be best to edit". **Makelov et al.** (in D) showed that a subspace patch can work "by activating a dormant parallel pathway".

**Causal scrubbing.** Redwood Research (Chan, Garriga-Alonso, Goldowsky-Dill, Greenblatt, Nitishinskaya, Radhakrishnan, Shlegeris & Thomas, Alignment Forum, 3 December 2022, <https://www.alignmentforum.org/posts/JvZhhzycHu2Yd57RN/causal-scrubbing-a-method-for-rigorously-testing-interpretability-hypotheses>) proposed testing a hypothesis "via behavior-preserving resampling ablations". Everything the hypothesis says is irrelevant is resampled from other inputs, and if performance survives, the hypothesis passes. Its critics answer from inside the same school. The follow-up "Practical Pitfalls of Causal Scrubbing" (Alignment Forum, <https://www.alignmentforum.org/posts/DFarDnQjMnjsKvW8s/practical-pitfalls-of-causal-scrubbing>) says the method "cannot detect whether a proposed hypothesis is specific enough, and it cannot distinguish between hypotheses that are extensionally equivalent". Quicksort and Mergesort, its example, pass the same test.

**The random-network result.** **Sutter et al. (2025)** (in D) proved that "under reasonable assumptions, any neural network can be mapped to any algorithm". Empirically, "on an experiment using randomly initialised language models, our alignment maps reach 100% interchange-intervention accuracy on the indirect object identification task." This is the main negative result for causal methods. An interchange-intervention fit, the thing causal abstraction measures, is uninformative unless you restrict the map, and nobody has a principled restriction except linearity, adopted because it is what we assume.

**Verdict.** *Agreed:* patching is the workhorse, its results depend on design choices that must be reported, and it localises necessity, not meaning. *Argued over:* how strong a restriction on the alignment map is needed, and whether linearity is a discovery or a stipulation. *Failed:* causal abstraction *without* restriction, by proof. Causal scrubbing as a test of uniqueness fails too, by its own critics' example.

## 4. Steering and representation engineering

**What they are.** Add a vector to the residual stream and watch the behaviour change. RepE (Zou et al. 2023, arXiv:2310.01405) puts "population-level representations, rather than neurons or circuits, at the center of analysis". Contrastive activation addition (Panickssery et al. 2023, arXiv:2312.06681) computes steering vectors "by averaging the difference in residual stream activations between pairs of positive and negative examples". **Arditi et al. (2024)**, arXiv:2406.11717, found that "refusal is mediated by a one-dimensional subspace, across 13 popular open-source chat models up to 72B parameters in size". Persona vectors and the 2026 emotion vectors (in D) continue the line.

**Against.** **Tan, Chanin, Lynch, Kanoulas, Paige & Garriga-Alonso (2024)**, arXiv:2407.12404: "steerability is highly variable across different inputs", and for some concepts vectors "are brittle to reasonable changes in the prompt". **AxBench** (Wu, Arora, Geiger et al. 2025, arXiv:2501.17148) is the bluntest result in the area: "For steering, we find that prompting outperforms all existing methods, followed by finetuning. For concept detection, representation-based methods such as difference-in-means, perform the best. On both evaluations, SAEs are not competitive."

**Verdict.** *Agreed:* some behaviours (refusal is the clean case) are controlled by a direction you can find with a difference of means, and adding or removing it works. *Argued over:* reliability across inputs, and whether steering beats a sentence in the prompt (AxBench says no). *Failed:* SAE latents as steering handles, on AxBench's measurements.

## 5. Probes and their controls

**The standard.** A probe's accuracy means little without a control. **Hewitt & Liang (2019)**, arXiv:1909.03368, proposed "control tasks, which associate word types with random outputs", so that "a good probe, (one that reflects the representation), should be selective". Belinkov's review (2021, in D) and Ravichander et al. (in D) add the rule I keep repeating: decodable is not the same as used.

**The 2025–26 state.** The probe has become the baseline that fancier methods must beat, and usually don't (§1, §4). OpenAI's Tillman & Mossing (in D) recommend "prompted probing". The labs now deploy probes, not dictionaries, for monitoring (§9). The best-supported caution is Barin-Pacela et al. (in D): "linear representation does not imply linear accessibility". A linear probe can miss what is there.

**Our own data.** Our numbers show both sides of the lesson. On the 24 Lean-fidelity items, the probe for the *key* (is the formalization faithful?) peaks at 0.667 at layer 19, with corrected p = 0.54. The probe for the model's *own verdict* reaches 23/24 from layer 23, with corrected p ≈ 0.01. The label-permutation null and the max-over-layers correction are what make the first result an honest null and not a "finding". See Lecture IV.

**Verdict.** *Agreed:* controls (permutation nulls, control tasks, held-out groups) are mandatory, and a probe is a lower bound on what is decodable, not evidence of use. *Argued over:* how to read a null. Barin-Pacela et al. show that linear nulls can be false negatives. *Failed:* probe accuracy *without* controls as evidence of a "representation of X". That failed in 2019 and is still published.

## 6. Chain-of-thought faithfulness

**Background.** Turpin, Michael, Perez & Bowman (2023), arXiv:2305.04388: "CoT explanations can systematically misrepresent the true reason for a model's prediction." Lanham et al. (2023), arXiv:2307.13702: "As models become larger and more capable, they produce less faithful reasoning on most tasks we study." Chen et al. (2025, in D): the reveal rate "is often below 20%". Baker et al. (OpenAI, 2025), arXiv:2503.11926, showed that a weaker model can monitor a stronger one's CoT for reward hacking. But "with too much optimization, agents learn obfuscated reward hacking, hiding their intent within the CoT", so "it may be necessary to pay a monitorability tax".

**2026.**
- **Young (2026), "Lie to Me"**, arXiv:2603.22582, tested "12 open-weight reasoning models spanning 9 architectural families" over "41,832 inference runs". It found "overall faithfulness rates range from 39.7% (Seed-1.6-Flash) to 89.9% (DeepSeek-V3.2-Speciale)".
- **Lewis-Lim, Tan, Sanger, Zhao et al. (2026)**, arXiv:2610.03509, ask whether training for shorter reasoning damages it. The answer is in the title: "Efficient Reasoning Training Does Not Always Harm CoT Faithfulness and Monitorability".
- **Li, Ma, Hu, Zhong et al. (2026), "Chain-of-Thought Oversight Requires Separate Evidence for Faithfulness and Monitorability"**, arXiv:2611.01620, separate "reasoning visibility", "mechanistic faithfulness", "mechanistic localizability" and "behavioral monitorability". In one of their case studies, "probes and activation ablations provide evidence of internal representation and causal influence, but a monitor with access to the reference answer does not outperform the majority-class baseline in a held-out test."

**Verdict.** *Agreed:* CoT is often unfaithful, and faithfulness varies widely by model and by kind of hint. *Argued over:* whether monitorability survives optimisation pressure (Baker et al. warn it doesn't; Lewis-Lim et al. find it sometimes does), and whether faithfulness is the right target at all, given Li et al.'s separation. *Failed:* CoT as a self-report that can be taken at its word.

## 7. Model diffing and crosscoders

**What it is.** Compare a base model with its fine-tuned version to see what fine-tuning added. Crosscoders learn one shared dictionary over both models' activations (Anthropic 2024, in D).

**The artefact problem.** **Minder, Dumas, Juang, Chughtai & Nanda (2025)**, arXiv:2504.02922, found that the standard L1 crosscoder "can misattribute concepts as unique to the fine-tuned model, when they really exist in both models". A BatchTopK crosscoder "substantially mitigates these issues", and with it they found "chat-specific latents that are both interpretable and causally effective", such as "false information" and "personal question".

**2026.** **Kassem, Jiralerspong, Rostamzadeh & Farnadi (2026), "Delta-Crosscoder"**, arXiv:2603.04426, was evaluated "across 10 model organisms, including synthetic false facts, emergent misalignment, subliminal learning, and taboo word guessing". It "reliably isolates latent directions causally responsible for fine-tuned behaviors", "outperforming SAE-based baselines, while matching the Non-SAE-based". The final clause is the whole story of this page in five words. Gemma Scope 2 ships "weakly causal crosscoders" for every Gemma 3 size.

**Verdict.** *Agreed:* diffing is one of the best uses of dictionaries, because the question (what changed?) is narrow and the answer can be checked by steering the fine-tuned behaviour. *Argued over:* whether crosscoders add anything over simple non-SAE diff baselines. Delta-Crosscoder itself only "matches" them. *Failed:* the 2024 reading of "model-specific latents" as concepts introduced by fine-tuning, which was partly an artefact of the loss.

## 8. Benchmarks

**SAEBench** (Karvonen, Rager, Lin, Tigges, Bloom, Chanin et al. 2025, arXiv:2503.09532) "measures SAE performance across eight diverse metrics" over "over 200 SAEs across eight recently proposed SAE architectures". Its central finding is that "gains on proxy metrics do not reliably translate to better practical performance."

**The audit of the benchmark.** **Chanin (2026), "Are Sparse Autoencoder Benchmarks Reliable?"**, arXiv:2605.18229, is by one of SAEBench's own authors. Two of its metrics, "Targeted Probe Perturbation (TPP) and Spurious Correlation Removal (SCR), fail multiple lenses at their canonical settings and should not be used to evaluate SAEs". The others "show higher reseed noise and lower discriminability than the field assumes". The best metric, "sae-probes", still "struggles to separate variants of the same SAE architecture."

**MIB** (Mueller, Geiger, Wiegreffe et al. 2025, arXiv:2504.13151) compares methods on "circuit localization" and "causal variable localization". It finds "attribution and mask optimization methods perform best on circuit localization", that "the supervised DAS method performs best" for causal variables, and that "SAE features are not better than neurons". **AxBench** (§4) is the steering benchmark.

**Verdict.** *Agreed:* the field needed benchmarks and now has several, and every one that includes a simple supervised baseline finds the baseline hard to beat. *Argued over:* which metrics are worth reporting. SAEBench's own author has withdrawn two of them. *Failed:* unsupervised proxy metrics (reconstruction, auto-interpretability scores) as measures of progress. Heap et al. and Korznikov et al. show those scores are matched by random networks and random dictionaries.

## 9. Interpretability in safety cases and lab policy

**Policy texts.**
- **Anthropic's Responsible Scaling Policy, Version 3.0**, "Effective February 24, 2026" (<https://www.anthropic.com/responsible-scaling-policy>, PDF fetched). In its table of thresholds and mitigations, the company plan includes alignment assessments "meaningfully incorporating mechanistic interpretability and adversarial red-teaming to test our auditing methods". "Meaningfully incorporating" is a long way from "relying on".
- **Google DeepMind's Frontier Safety Framework** page (<https://deepmind.google/frontier-safety/>) lists Version 3.1 (17 April 2026), 3.0 (22 September 2025) and 2.0 (4 February 2025). I did not fetch the 3.1 PDF and do not quote it. A search summary said it includes chain-of-thought monitoring for some deployments, and I have not verified that.
- Anthropic's 2024 "Three Sketches of ASL-4 Safety Case Components" (<https://alignment.anthropic.com/2024/safety-cases/>) was fetched and is cited for context only.

**Practice.** The **Claude Fable 5 & Claude Mythos 5 System Card** (Anthropic, 9 June 2026; PDF fetched, §6.4.1) reports that probes "for a set of prespecified areas of concern—including dishonesty, reward hacking, emotions, and evaluation awareness" were "run on every transcript during the majority of post-training", and that "we never used probe scores as a direct training signal". Its natural-language-autoencoder pipeline comes with this caution: "we do not treat NLA verbalizations as reliable readouts of the model's internal thoughts; NLAs can hallucinate". Anthropic's interpretability priorities update (3 December 2026, in D) says such white-box methods "are not yet reliable enough to serve as a primary line of defense". **Brundage, Dreksler, Homewood, McGregor et al. (2026), "Frontier AI Auditing"**, arXiv:2601.11699, describes a top assurance level with "white-box access".

The refusal never to train on the probe score is the CoT lesson (Baker et al.) carried over to activations. A monitor that becomes a training target stops being a monitor.

**Verdict.** *Agreed:* interpretability is now part of pre-deployment audits at least at Anthropic, as a source of leads, alongside behavioural testing. *Argued over:* whether any interpretability result could carry weight in a safety case. Every lab text I read stops short of saying so. *Failed:* none yet, because nobody has staked a safety case on interpretability alone. That absence is itself the finding.

---

## 10. The main negative results, in one place

| Result | Source | What it rules out |
|---|---|---|
| SAE probes lose to logistic regression on the residual stream | Kantamneni et al. 2025; DeepMind, March 2025 (both in D) | SAEs as better classifiers |
| Random-init transformers give SAEs with similar auto-interp and reconstruction scores | Heap et al. 2025 (D) | Proxy scores as evidence of learned structure |
| Random/frozen dictionaries match trained SAEs (0.87 vs 0.90, 0.69 vs 0.72, 0.73 vs 0.72) | Korznikov et al. 2026 (D) | Standard SAE metrics as certification |
| 100% interchange-intervention accuracy on random-init models | Sutter et al. 2025 (D) | Unrestricted causal abstraction |
| Prompting beats every representation method at steering; SAEs "not competitive" | AxBench 2025 | SAE latents as handles |
| SAE features "not better than neurons" for causal variables | MIB 2025 | SAEs as the natural basis |
| Two SAEBench metrics "should not be used" | Chanin 2026 | Part of the benchmark itself |
| Causal-tracing localization does not predict where to edit | Hase et al. 2023 | Localization as a guide to intervention |
| Scrubbing cannot tell extensionally equivalent hypotheses apart | "Practical Pitfalls" | Scrubbing as proof of a unique mechanism |

## 11. Consensus, contest, failure: the summary

**Consensus.**
- Baselines first: difference-of-means, linear probes and prompting.
- Interventions with controls over observations.
- Report the hyperparameters of patching.
- CoT is not a faithful report.
- Interpretability is a source of leads in safety work, not a guarantee.

**Contested.**
- Whether sparse dictionaries recover the model's own units.
- Whether linearity is a discovery or a convenience.
- How to read nulls.
- Whether attribution graphs scale beyond a quarter of prompts.
- Whether monitorability survives optimisation.
- Whether verbalizer methods (activation oracles, NLAs) read the model or write a plausible story about it.

**Failed.**
- SAEs as better probes or better steering handles.
- Unsupervised proxy metrics as measures of progress.
- Unrestricted causal abstraction.
- CoT as testimony.
- The 2024 reading of crosscoder-exclusive latents.

Nobody has *failed* to find structure in these models: the structure is everywhere. What has failed so far is every attempt to show that the structure we read is the structure the model uses, *and* that it is the only reading. That second clause is Newman's objection of 1928 in modern dress, and Lecture VI takes it up.

## What I could not verify

- **DeepMind Frontier Safety Framework 3.1**: the version list was read on DeepMind's page. The PDF was not fetched, so its contents are unquoted, and the CoT-monitoring claim from a search summary is unverified.
- **Causal scrubbing authorship**: the fetched byline gives forum handles ("LawrenceC", "jenny", "Buck", and others). Expanding them to Lawrence Chan, Jenny Nitishinskaya and Buck Shlegeris is from memory. The date, 3 December 2022, is from the page.
- **circuit-tracer's Qwen3-4B transcoders**: their existence was read in the README. Whether they were trained on the checkpoint our judge uses (Qwen3-4B-Instruct-2507) was not checked.
- **Venues** (UAI 2026, ICLR, EMNLP) are from memory or from search snippets, not from the arXiv records.
- **Dropped**: Bal (2026), arXiv:2607.12166, an SAE audit by a single author. It was located, but I read only its first lines and so do not summarise it. A search summary also cited an ICLR 2026 PDF on persona features and emergent misalignment that I did not open.
