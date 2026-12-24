# AI-assisted EDA

This article explains the subject first. Then it links to the 59 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## Chip design is a long series of choices, and software helps make them

A designer states what a circuit must do and which limits it must meet. Here, **electronic design automation (EDA)** is the software that turns that statement into a circuit, and then into a physical layout. A **layout** is the exact shape and position of every part on the chip.

The software makes many choices along the way:

1. how to represent the logic;
2. which circuit elements to use;
3. where to place them;
4. how to connect them.

Each choice can affect whether the circuit is correct. It can affect how much chip area the circuit uses. It can affect its timing, which means whether its signals arrive in time. It can also affect how much power it uses.

## A learned model can propose a choice or predict a result, and these are different jobs

A learned model is a program that finds patterns in past examples or past evaluations. It uses those patterns to suggest a new choice.

- A **language model** is a learned model trained on text. It may write hardware-description code, which is text that describes a circuit. It may also change a design program.
- A **predictor** may guess which candidate design is worth an expensive evaluation.

The **specification** is the written statement of what the circuit must do. Writing code does not show that the code meets the specification. Predicting a good timing score does not show that the built circuit meets timing.

## Each check answers a different question, so record which check failed

- **Synthesis** turns a description of what the circuit does, or of its logic, into circuit elements.
- **Simulation** runs a model of the circuit on selected inputs.
- **Formal verification** uses mathematics to check that a stated property holds, within a defined model.

A design method should record which check rejected a candidate. It should record what that check reported. It should also record how the report changed the next attempt. A weak test can accept a wrong design. The search then looks successful when it is not.

## A fair test counts every model call, every check and every retry

1. Give the competing methods the same design tasks.
2. Count the whole time and computing budget. This includes model calls, training, checking and retries.
3. Report how many valid designs were completed, and their measured quality.
4. Test on new circuits that were not used to tune the method.

The long-term question is this: can better choices be made with less total engineering and evaluation effort, while the design stays correct?

## A model's proposal is not proof that the design has the required properties

What a model outputs is only a proposal. Only a check turns it into a result.

A learned model can produce four kinds of output. Each kind means something different:

| Model output | What it actually is |
| --- | --- |
| A proposed circuit | A candidate |
| A predicted delay | An estimate |
| A chosen search action | A suggestion of what to try next |
| A suggested proof statement | An obligation to check |

None of them becomes a validated result because the model states it with confidence.

> **Worked example.** A task asks for a four-bit counter that returns to zero after fifteen and resets when asked. A counter is a circuit that holds a number and increases it step by step. Generated code might:
>
> - compile, which means the tools accept and translate it, but ignore the reset request;
> - count correctly in a short simulation, but handle inputs that arrive at the same time wrongly;
> - behave correctly, but use more chip area than the limit allows.
>
> Correct syntax means the code follows the rules of its language. Correct syntax, correct behavior and staying within physical limits are separate conditions. A design must meet each of them to be accepted.

**Be careful:** the calculations and examples here were made up to explain the ideas. They are not results from the papers. This theme links to recorded proposals. It does not treat their evidence as stronger than it is. Several linked groups of papers still have only description-level sources and brief explanations. Those limits remain part of what a reader must take into account.

## Name the job the learned model does before comparing methods

First name the job the model does. Each job needs its own check.

| Learned role | Output supplied to the design process | Required check |
| --- | --- | --- |
| Generator | Code, geometry, or candidate parameters | Required behavior and implementation constraints |
| Predictor | Estimated delay, power, area, or another property | Error under the relevant target conditions and decisions |
| Search controller | Which candidate or tool to try next | Final valid solution at a stated total budget |
| Proof assistant | A candidate lemma (a smaller statement used inside a proof) or proof step | Validity under the actual formal model and assumptions |

Naming the job keeps readers from comparing accuracy scores that measure unrelated things. A predictor with lower average error and a generator with more valid outputs do not improve the same quantity. Both can be used in one design process. Their effects can be combined there only if their inputs, checks and cost accounting are compatible.

The [learned EDA chapter](../observed-subthemes/learned-eda-and-optimization.md) uses this separation of jobs for predicting electrical properties, for inverse design, for choosing which algorithm to run and for suggesting proof steps. Inverse design means starting from a wanted result and working out a design that gives it.

**Be careful:** its recorded proposals raise questions worth investigating. They do not show a common improvement that experiments have established.

## Feedback is useful only when the check examines the requirement

Feedback helps only if the check examines the property that matters.

A generated candidate is checked. The check result is then used to make the next attempt. Feedback can report:

- invalid syntax;
- a failed functional test;
- a timing violation;
- a violation of a physical layout rule.

These error messages mean different things. One cannot stand in for another. A useful repair fixes the cause of the error. It also keeps the properties that were already correct.

> **Worked example (illustrative layout rule: spacing must be at least four units).**
>
> - Moving a wire raises one spacing from three units to the required four.
> - The same move reduces another spacing from five to three.
> - One violation is removed. Another violation is created. If the first repair is counted as "done", the new violation goes unreported.
>
> The wire connections and the circuit's behavior also need their own checks.

[Drcagent's captured record](../observed-subthemes/llm-assisted-design-flows.md#paper-dac-2026-research2145) raises this issue. Its method repairs layouts using information about the layout rules. Its current explanation does not show full closure, which means removing every violation. It does not show that the method works for other processes. It does not show the final layout quality. Verilog is a hardware-description language. The [Verilog-generation discussion](../observed-subthemes/llm-assisted-design-flows.md#generated-code-needs-several-kinds-of-checking) also keeps these things separate: text the tools accept, behavior in simulation, completed synthesis and hardware quality.

Feedback also changes which candidates are kept. A method may be improved again and again against one test that it can see. It can then produce designs that pass that test only because the test misses some cases. So the evaluation should:

1. hold back checks that were designed independently;
2. try requirements the method has not seen before.

Passing the same tests that guided every edit is useful. It is weaker evidence than an independent check of the intended behavior.

## A requirement that must hold should reject a candidate, not only lower its score

If a requirement must hold, a candidate that breaks it has to be rejected. Lowering its score is not enough.

A search can give promising candidates a **reward**, which is a number that says how good the candidate looks. Suppose wrong behavior lowers the reward only a little. Then a high score on another measure can still make the total reward high. When correctness is required, a faster circuit that is wrong cannot be used in place of a slower circuit that is correct. The process must reject invalid candidates, or keep them marked as not yet resolved.

Power, performance and area also trade off against each other. Improving one can make another worse.

> **Worked example.**
>
> | Candidate | Area units | Delay |
> | --- | --- | --- |
> | A | 80 | 12 |
> | B | 100 | 8 |
>
> - Neither is better on both measures.
> - If delay must be at most 10, only B of the two meets the limit, so only B is feasible.

A **Pareto comparison** shows the trade-offs among the candidates that were evaluated. It does not decide the user's limits. It does not prove that no better design exists.

High-level synthesis turns a description written in a programming language into a circuit design. [Paretopilot's recorded proposal](../observed-subthemes/llm-assisted-design-flows.md#paper-dac-2026-research865) guides the choices made in high-level synthesis. The conditions in its current source do not show that its search is better in every case. Compare designs that meet the limits, using the same goals, the same evaluated inputs and the full budget. Do not compare a summary that shows only the favorable candidates.

## A predictor must stay accurate on new designs and on the candidates it selects

A predictor must be tested on the kind of new design it will be used on. It must also be tested on the winning candidates it picks.

A model trained on one family of similar circuits can rely on features those circuits share. Testing it on close variants shows that it can predict designs that lie between its examples inside that family. That test says little about a new topology, which is a different way of connecting the parts. It also says little about a new technology or a new operating condition. So state which changes the evaluation actually tests.

The training data is used to build the model. The test data is used to measure it. The way the data is divided between these sets must match the claim about which new designs the model works on:

- Putting near-duplicate variants in both sets makes the test easier than real use on a new design.
- A deliberately harder split answers a different question. Do not compare it with an easier split without saying so.

A search also selects candidates whose predictions are unusual. A candidate predicted to have very low delay may look that good partly because the prediction error is in its favor. Accurate predictions on randomly chosen candidates do not show that the chosen winners are ranked accurately. Re-check the winners with a more trustworthy method. Record when their ranking changes, or when they stop being feasible.

The [tooling theme](design-methodology-and-tooling.md) explains why a small error in predicted delay, close to a limit, can change whether a design is accepted. Learned prediction should be judged as part of that record of decisions. That record includes falling back to exact calculation, and it includes the rejected candidates. One average-error score cannot replace that record.

## Retrieval and multiple model roles do not create independent evidence

Several model roles that share the same sources can share the same mistake.

**Retrieval** means looking up selected reference material and giving it to the model. It can make rules or examples available. But the references may be incomplete. They may be out of date for the target. They may also be applied wrongly. So record:

- what was retrieved;
- which version applies;
- whether the evaluation gave help specific to the task, which a new use of the method would have to provide again.

Work can be split among named model roles that generate, criticize and repair. That does not make their judgments independent if they share a mistaken reference, checker or assumption. A second well-written explanation of the same candidate is not a separate check of its function or of its physical properties.

The [verification theme](verification-and-validation.md) states these limits:

- when checks disagree, the cause must be found;
- when checks agree, they can still share the same error;
- a proof holds only for its model and its assumptions.

For [Legend's learned lemma proposal](../observed-subthemes/learned-eda-and-optimization.md#paper-dac-2026-research523), a suggested statement must itself be proved before it can be used in a proof.

**Be careful:** the captured record does not independently establish the method's soundness or success rate.

## Count the accepted designs and all the effort spent to get them

Report how many attempts end as accepted designs. Also report everything that was spent to get them.

> **Worked example.** 100 generated candidates:
>
> | Stage passed | Candidates |
> | --- | --- |
> | Syntax | 80 |
> | Functional tests | 50 |
> | Implemented constraints | 20 |
>
> Final acceptance is 20% of attempts, not 80%.

If only the designs that passed are reported, the reader cannot see where the work was spent. The reader also cannot see which stage still limits how many designs are accepted.

Total cost includes:

- preparing data and references;
- training or tuning, where used;
- model calls and tool runs;
- retries and human investigation.

A one-second model call followed by a 100-second physical evaluation is not a one-second attempt. Running steps in parallel, which means at the same time, changes elapsed time and resource use in different ways.

If the method is used many times, the preparation cost is divided among more tasks. This holds only while the prepared model and references still apply. Record how many new tasks share that cost. Record what stops the method from being reused. Record what happens when a tool or process changes. A method that can be reused is stronger evidence than a demonstration that people repaired by hand. It still needs stated limits.

## Three long-term ideas to test, not to assume

Three possible interpretations are worth testing. For each one, the table says what result would weaken it.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Learned guidance helps most when it reduces expensive evaluations while keeping final acceptance | Compare with search that uses no learned model, at equal checking and preparation budgets | The evaluations saved are cancelled out by the cost of making data, by rejected candidates, or by lower quality of the valid outputs |
| Structured feedback helps the method work on new tasks more than extra generation without limits does | Remove or change parts of the feedback, while keeping model access, tools and computing power the same | The gains come from stronger checkers or from task examples that a real user would not have, not from better use of feedback |
| Trustworthy automation needs clear separation between proposing, checking and accepting | An independent user runs it again with the same declared requirements and tools | Acceptance still depends on hidden intervention, or a checker misses the claimed property |

These are interpretations with stated limits. They are not measured ISCA–DAC–ICCAD growth trends. They are not evidence that a design can be brought to meet all its requirements without human help (autonomous design closure). Comparable conference editions, tasks, data access, budgets and review standards are still needed.

**Be careful:** this overview is not the end of the work. The paper write-ups below, the search for full sources, the label clean-up and independent review are still open.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Learned design space exploration](../observed-subthemes/learned-design-space-exploration.md)

21 selected records in this theme. Start with [Agenticdse: A Multi-Agent Design Space Exploration Framework with Multi-Phase Bayesian Optimization for Chiplet Accelerators](../observed-subthemes/learned-design-space-exploration.md).

### [Learned EDA and optimization](../observed-subthemes/learned-eda-and-optimization.md)

10 selected records in this theme. Start with [Attentioncap: Transformer Based Capacitance Matrix Learning Toward Full-Chip Extraction](../observed-subthemes/learned-eda-and-optimization.md).

### [LLM assisted design flows](../observed-subthemes/llm-assisted-design-flows.md)

8 selected records in this theme. Start with [Drcagent: A Design Rule Aware LLM Agent for DRC Auto-Fix with Adversarial Reinforcement Learning](../observed-subthemes/llm-assisted-design-flows.md).

### [Generative design and synthesis](../observed-subthemes/generative-design-and-synthesis.md)

7 selected records in this theme. Start with [Shortcircuit: Alphazero-Driven Generative Circuit Design](../observed-subthemes/generative-design-and-synthesis.md).

### [Generative design automation](../observed-subthemes/generative-design-automation.md)

6 selected records in this theme. Start with [PCBgen3D: A Self-Correcting Graph-Based MLLM Framework for Automated PCB 3D Models Generation](../observed-subthemes/generative-design-automation.md).

### [Graph learning for EDA](../observed-subthemes/graph-learning-for-eda.md)

5 selected records in this theme. Start with [TRACE: Learning to Compute on Circuit Graphs](../observed-subthemes/graph-learning-for-eda.md).

### [Architecture modeling and exploration](../observed-subthemes/architecture-modeling-and-exploration.md)

1 selected records in this theme. Start with [Hades: Harnessing Architecture Design Automation for Application-Specific FHE Accelerators](../observed-subthemes/architecture-modeling-and-exploration.md).

### [Verification and debugging tools](../observed-subthemes/verification-and-debugging-tools.md)

1 selected records in this theme. Start with [Akirarust: Re-Thinking LLM-Aided Rust Repair Using a Feedback-Guided Thinking Switch](../observed-subthemes/verification-and-debugging-tools.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [Exploiting Function-Family Structure in Analog Circuit Optimization](../observed-subthemes/learned-eda-and-optimization.md#paper-dac-2026-research951) — DAC 2026.
- [Hades: Harnessing Architecture Design Automation for Application-Specific FHE Accelerators](../observed-subthemes/architecture-modeling-and-exploration.md#paper-dac-2026-research912) — DAC 2026.
- [LEAP: A Self-Supervised Per-Cycle Toggle Propagation Model Supports Fast, Transferable, and Early Analysis of Layout Power](../observed-subthemes/learned-design-space-exploration.md#paper-dac-2026-research906) — DAC 2026.
- [RTL-Sequencer: Towards Scalable RTL Timing Prediction with the Sequence-Based Paradigm](../observed-subthemes/learned-design-space-exploration.md#paper-dac-2026-research883) — DAC 2026.
- [VeriOpt: PPA-Aware High-Quality Verilog Generation via Multi-Role LLMs](../observed-subthemes/llm-assisted-design-flows.md#paper-iccad-2025-1222) — ICCAD 2025.
- [VERIRL: Boosting the LLM-based Verilog Code Generation via Reinforcement Learning](../observed-subthemes/llm-assisted-design-flows.md#paper-iccad-2025-110) — ICCAD 2025.
- [Paretopilot: Global Optimization Reasoning on HLS Design Space Exploration with LLMs](../observed-subthemes/llm-assisted-design-flows.md#paper-dac-2026-research865) — DAC 2026.
- [Soberdse: Sample-Efficient Design Space Exploration via Learning-Based Algorithm Selection](../observed-subthemes/learned-eda-and-optimization.md#paper-dac-2026-research859) — DAC 2026.
- [GSR-GNN: Training Acceleration and Memory-Saving Framework of Deep GNNs on Circuit Graph](../observed-subthemes/graph-learning-for-eda.md#paper-dac-2026-research795) — DAC 2026.
- [Stochastic Diffusion Prior: Knowledge Elicitation and Local Adaptation for Transistor Sizing](../observed-subthemes/learned-design-space-exploration.md#paper-dac-2026-research739) — DAC 2026.
- [DiffDEG: Diffusion-Enhanced Design Evolution Graph Representation Learning for Post-Layout Optimization](../observed-subthemes/learned-eda-and-optimization.md#paper-dac-2026-research692) — DAC 2026.
- [Closing the Loop: Hybrid NAS Guided by Analytical and Hardware-Calibrated Quantum Cost Modeling](../observed-subthemes/learned-design-space-exploration.md#paper-dac-2026-research577) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
