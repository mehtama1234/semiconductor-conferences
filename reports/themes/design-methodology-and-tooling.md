# Design methodology and tooling

This article explains the subject first. Then it links to the 29 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## Design tools make many choices, and together the choices decide the result

- A **compiler** turns a program from one form into another while keeping its intended behavior.
- A **synthesis tool** builds a circuit implementation. An implementation is a concrete design that carries out the required behavior.
- An **optimizer** picks among implementations by a stated goal.

Together these choices decide run time, memory use, circuit size, and the effort needed to get a result.

## How a design is written down decides what a tool can see and change

A **representation** is the form in which a design is written down for a tool. Each representation shows some properties of the design and hides others.

- A **graph** is a set of objects with links between them. It can show which operations depend on which other operations.
- A **schedule** assigns operations to times or resources.

A tool may remove work that is repeated or not needed. This can also change memory traffic, which is the amount of data moved to and from memory. It can also change the available parallelism, which is the amount of work that can run at the same time. So a tool needs two things. One is a rule for which changes keep the design correct. The other is a cost model for picking useful ones. A cost model is a method that estimates how expensive each option is.

## The subthemes change the steps, the search, the structure, or the benchmarks

- **Compilation and synthesis** methods change the sequence of transformations. A transformation is one step that rewrites the design into a new form.
- **Search** methods choose configurations or implementations. A configuration is one set of settings.
- **Graph and partitioning** methods arrange connected pieces of work. Partitioning means splitting the work into groups.
- **Benchmark and artifact** methods publish inputs, expected outputs and steps so that others can compare results. A benchmark is a fixed set of test inputs. An artifact is the code and data released with a paper.

All these groups share one question. Can another designer or user get the claimed benefit by following a defined process?

## A fair test keeps the time to run the tool apart from the time its output saves

1. State inputs, versions, settings, hardware, and the total time to get a valid output. A valid output is one that meets every requirement.
2. Separate time spent running the tool from time saved by its output.
3. Compare correctness and output quality, not only run time.
4. Test on inputs the method has not seen before. Development examples are the inputs the authors used while building the method. Adjusting the settings again on those same examples is a weaker test.

## A design choice that looks best early can fail a limit checked later

A design is chosen in stages. A candidate is one possible design. A candidate that looks best at an early stage can break a limit that is checked at a later stage.

A design process:

1. starts with required behavior and constraints;
2. builds candidate implementations;
3. evaluates them;
4. selects a result.

The output of each stage is the input to the next stage. A candidate can look good in an early representation. It can still become invalid or expensive once the implementation step reveals more costs.

> **Worked example.** An arithmetic block must return a result within 10 nanoseconds and take at most 100 area units. Area units measure how much chip surface the block uses.
>
> | Candidate | Area units | Time (ns) | Valid? |
> | --- | --- | --- | --- |
> | A | 80 | 12 | No: too slow |
> | B | 95 | 9 | Yes |
>
> A is smaller. A is not a valid solution, because it is too slow. A report that looks only at the smallest area would pick the wrong candidate.

A paper must keep three things separate:

- the **required behavior**;
- the **limits** that a candidate must meet to be acceptable;
- the **objective**, which is the goal used to choose among acceptable candidates.

**Be careful:** the numbers in this discussion are teaching calculations, not measurements from the linked papers.

## The way a problem is written down decides which costs a tool can see

How a problem is written down decides which costs a tool can see.

- A **graph** describes objects and links between pairs of them.
- A **hypergraph** lets one link connect several objects.

In a circuit, one signal can connect a driver to several receivers. The driver is the part that sends the signal. The receivers are the parts that take it in. Partitioning places the objects into groups, called partitions. Each partition has a capacity limit on how much it can hold. Within those limits, partitioning can reduce the number of connections that cross from one partition to another. Each crossing connection is counted as one **cut**.

The representation does not include the cost of every effect in the real implementation. One crossing signal can drive ten distant receivers. Another can drive one nearby receiver. Each can count as one cut. Their physical load, traffic and timing can differ. A lower cut count is evidence about that one objective. It is not proof of a faster final system.

The [optimization and search chapter](../observed-subthemes/optimization-and-search-methods.md) connects this point to Impart's multilevel partitioning and to the other search methods recorded there. Their current descriptions do not state all the conditions of the later design steps. The useful question is this. Which costs that the representation leaves out could change the selected solution?

**Coarsening** merges several objects into fewer, larger ones before the search starts. This makes the problem cheaper to solve. It also hides, for a time, the choices that depend on how the merged objects differ. Here, **refinement** is the later step that restores the detail and allows adjustments. So a good solution on the coarse version is only a first answer that later steps adjust. Its quality depends on what the grouping kept. It also depends on what refinement can recover.

## A changed design must first be shown correct, and only then be ranked by cost

Before asking whether a changed program is faster, show that it still computes the right result.

Two implementations can compute the same intended result with different operation orders or storage. Whether they are equivalent depends on the arithmetic and execution rules:

- Integers are whole numbers. Overflow happens when a result is too large to store. Changing the order of exact integer additions, without overflow, keeps the result the same.
- Floating-point numbers are stored with a limited number of digits, so each addition is rounded. Changing the order of these finite-precision additions can change the result, because the rounding changes.

A kernel is a small program that does one heavy computation step. An array is a list of values in memory. A kernel built for arrays whose elements are stored side by side needs a plan for arrays whose elements are spaced apart. The spacing between elements is the **stride**. The kernel must handle a larger stride correctly, or refuse it. Two arrays with matching dimensions can still have different memory layouts. So matching dimensions do not make the layouts interchangeable. A cache key is the label used to look up a stored implementation for reuse. It must include every condition that affects whether the implementation is valid. The most convenient label is not enough.

A tensor is an array of numbers with several dimensions. Its shape is its size in each dimension. [DyTuner's expanded explanation](../observed-subthemes/compiler-and-runtime-optimization.md#explanation-dac-2026-research127) uses tensor shapes that change to explain this point. The official description gives a proposed adaptive tuning method. Tuning means adjusting settings so that code runs faster. The description also names the methods it is compared against. Its exact rules for adaptation and reuse have not been recovered.

**Be careful:** this theme must not supply those missing rules by treating a plausible specialization policy as the paper's implementation. A specialization policy is a rule for building a separate version of the code for each case.

So validation is not a last step that has no effect on the result. It affects how candidates are built and reused. A cost model should rank only candidates whose behaviour is already checked. Otherwise it must mark which ranked candidates are still unchecked.

## A fast estimate is useful only if it leads to the right decision

An error in an estimate matters when it changes a decision. This matters most near a hard limit, which is a requirement that must be met with no exceptions.

A **cost model** predicts an expensive quantity, such as run time, area, energy or circuit delay. Small errors near a hard limit can matter more than large errors far from it.

> **Worked example.** Timing requirement: 100 picoseconds.
>
> - True arrival time of the signal: 100.2, so the design fails.
> - Estimate: 99.9, so the design passes.
> - The error is only 0.3 picoseconds. But the direction of the error changes the decision between accept and reject.
>
> For a maximum-delay limit, an estimate that is too early does not have the same effect as an estimate that is safely late.

The [segment-level timing reuse explanation](../observed-subthemes/compiler-and-runtime-optimization.md#explanation-dac-2026-research2566) is based on the paper's manuscript, which is its full text. It applies this point to sharing timing calculations. A reused result must come from the same electrical conditions. These conditions include the transition behavior, which is how a signal changes between low and high. The transition behavior affects later stages. Its discussion keeps discrepancies between the stated checks and unresolved conditions on how error spreads.

> **The general bound (triangle inequality).**
>
> - A stored result differs from a predicted query result by at most `τ`.
> - The predictor's error is at most `e` over that query domain, meaning the range of queries it is used for.
> - Then the stored result can differ from the true result by up to `τ + e`.
>
> Checking only `τ` does not establish that total bound.

An average prediction error is not the same as the needed worst-case bound. The worst-case bound is the largest error that can happen.

This connects tooling to [verification](verification-and-validation.md), which is the work of checking that a design is correct. The claim must say what was checked and under which assumptions. It must also say what happened to unresolved cases. Each such case was rejected, re-checked exactly, or accepted without a guarantee.

## Tool runtime and output runtime are different costs

Time spent preparing a faster result is made up by later savings only if the result is reused enough times.

A compiler can take longer to produce code that runs faster. A search can try more candidates and deliver a better circuit. Whether the extra time is worth spending depends on how often the result is used. It also depends on the user's budget.

> **Worked example (illustrative, not DyTuner results).** Tuning costs 10 seconds. It cuts each later run from 5 to 4 milliseconds.
>
> - Break-even, where the time saved equals the time spent: 10 seconds ÷ 1 millisecond saved = **10,000 compatible runs**.
> - If the input or hardware changes after 100 runs, the result cannot be reused. Only 100 × 1 ms = **0.1 second** is saved.

The same counting applies to a design tool. The tool can be used once per product, or many times while designers explore options. Record total preparation and validation costs, as well as the final result's performance. Reuse assumptions must name the changes that make the stored work invalid. A change in any of these may matter: shape, layout, target hardware, constraints, library versions or model parameters.

## A fair measure of search quality counts failed and expensive attempts

Compare search methods at a stated budget, counting every failed and invalid attempt.

An optimizer chooses which candidates to evaluate. A predictor is a cheap method that estimates how good a candidate is. It can screen many candidates before the expensive implementation step. Screening means a quick check that discards weak candidates. Random changes or a learned policy can try other candidates. A learned policy is a rule for choosing candidates that was trained on earlier results. A higher predicted score does not, by itself, show a better valid implementation.

> **Worked example.**
>
> - Method A: 100 candidates × 1 minute = **100 minutes** of serial evaluation. Serial means one candidate after another.
> - Method B: 20 candidates × 10 minutes = **200 minutes**.
> - B tries fewer candidates but uses twice the serial time.
> - On ten machines at once, B finishes sooner in elapsed time, but uses the same resources. Elapsed time is the time from start to finish.

So compare output quality at stated time and resource budgets. Do not pick whichever unit of comparison makes one method look better.

Invalid candidates and failed runs must be recorded. As an example, nine runs fail and one gives a good result. Reporting only that one run hides the chance, and the cost, of getting a usable output. To show how much the results vary, record:

- the distinct random seeds (a seed is the starting value for the random choices in a run);
- failures;
- timeout rules;
- how the final result was selected.

Search also tests a predictor in a different way than random sampling does. Search picks candidates with unusually good predictions. Some of those predictions can be good only because the predictor made an unusually optimistic error. A held-out test measures error on randomly chosen examples that were not used to build the predictor. That error does not describe the candidates the optimizer picks. Re-check the predicted best candidates with the intended, more trustworthy method. Keep a record of the cases where their ranking changes.

## An improvement at one stage must still hold at the later stages

Each stage gives something new, but leaves something still unproven.

| Stage | What becomes available | What remains unproven |
| --- | --- | --- |
| Candidate generation | A proposed representation or implementation | Valid behavior and constraint satisfaction |
| Cheap evaluation | A ranking under a model or simplified objective | Accuracy on selected candidates and downstream costs |
| Implementation and validation | A result under stated tools, targets, and checks | Transfer to different configurations or untested conditions |
| Deployment or repeated use | Measured benefit under the chosen workload | Broader generality, future workload stability, and independent reproduction |

These stages can repeat. A failed implementation can give information for building a new candidate. The information sent back must include the reason for the failure. Suppose a broken rule is treated as only a low score. Then the search can keep picking invalid outputs, because a high value in another part of the score can cancel the low score for the broken rule.

An accelerator is a circuit built for one kind of computation. An accelerator generator is a tool that builds such circuits. The [architecture theme](architecture-and-accelerators.md) adds the next requirement. A faster compiled step, or a good result from an accelerator generator, must still work well in the whole application. This includes the cost of moving data, the numerical quality of the results, and set-up costs.

**Be careful:** gains at several stages cannot be multiplied when they use different baselines or overlapping work. A baseline is the method that a result is compared against.

## Three long-term hypotheses to test, and what would weaken each

A hypothesis is an idea that has not yet been tested. Three hypotheses are worth testing. Each row names a result that would weaken it.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Conditional reuse helps more as contexts vary but keep revisiting related cases | Record reuse frequency, invalidations, lookup cost, preparation cost and output validity | Contexts change too often, applicability checks take most of the cost, or reuse harms the required result |
| Early estimates are worth more when their uncertainty explicitly changes later decisions | Compare exact evaluation everywhere with screening plus exact fallback, at fixed accepted-result requirements | Screening rejects valuable candidates, admits invalid ones, or spends the saved budget on rework |
| Reusable tooling depends on keeping context across stages, not just exchanging files | Can an independent user reproduce a result from recorded versions, constraints, representations, seeds and validation steps? | An undocumented manual fix or unavailable component is still needed |

These are interpretations based on how the mechanisms work. They are not established ISCA–DAC–ICCAD trends. A comparison across conferences needs compatible problems, objectives, input populations, source depth and budgets. Source depth is how much of each paper's source was read.

**Be careful:** a compiler paper, a partitioner paper and a physical implementation paper may each add evidence about a different part of the problem. They do not form one connected process just because their subjects are related.

The two [compiler/runtime explanations](../observed-subthemes/compiler-and-runtime-optimization.md) are the most detailed reading available here. The timing reuse explanation is based on the paper's manuscript. The DyTuner explanation is still based only on the official description. The other tooling subthemes below still need fuller writing for each paper, recovery of the evidence, and independent review. This summary does not supply that missing work. It does not establish accepted conclusions over time.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Optimization and search methods](../observed-subthemes/optimization-and-search-methods.md)

7 selected records in this theme. Start with [Impart: Integration of Memetic Operations into Multi-Level Framework for Large-k-Way Hypergraph Partitioning](../observed-subthemes/optimization-and-search-methods.md).

### [Graph and hypergraph optimization](../observed-subthemes/graph-and-hypergraph-optimization.md)

3 selected records in this theme. Start with [Compart: Community-Guided Post-Coarsening for High-Quality Hypergraph Partitioning](../observed-subthemes/graph-and-hypergraph-optimization.md).

### [Logic synthesis and optimization](../observed-subthemes/logic-synthesis-and-optimization.md)

3 selected records in this theme. Start with [Transsyn: Scalable, Area-Oriented Transistor Network Synthesis via Cut-Based Mapper with SAT-Based Refinement](../observed-subthemes/logic-synthesis-and-optimization.md).

### [Compiler and runtime optimization](../observed-subthemes/compiler-and-runtime-optimization.md)

2 selected records in this theme. Start with [Optimizing Dynamic-Shape Neural Networks: A Unified Approach to Adaptive Tuning](../observed-subthemes/compiler-and-runtime-optimization.md).

### [High level synthesis and compilers](../observed-subthemes/high-level-synthesis-and-compilers.md)

2 selected records in this theme. Start with [Dataflowgen: An MLIR-Based Compiler for Efficient Dataflow Accelerator Generation](../observed-subthemes/high-level-synthesis-and-compilers.md).

### [Synthesis and compilation](../observed-subthemes/synthesis-and-compilation.md)

2 selected records in this theme. Start with [Search Smarter, Not Harder: A Scalable, High-Quality Zoned Neutral Atom Compiler](../observed-subthemes/synthesis-and-compilation.md).

### [Architecture modeling and exploration](../observed-subthemes/architecture-modeling-and-exploration.md)

1 selected records in this theme. Start with [Idealsim: Efficient Ideal Scenario Modeling for Processor Upper-Bound Performance Analysis](../observed-subthemes/architecture-modeling-and-exploration.md).

### [Cell and circuit design](../observed-subthemes/cell-and-circuit-design.md)

1 selected records in this theme. Start with [Celle: Automated Standard Cell Library Extension via Equality Saturation](../observed-subthemes/cell-and-circuit-design.md).

### [Compilation and mapping](../observed-subthemes/compilation-and-mapping.md)

1 selected records in this theme. Start with [RAM-CGRA: Reachability-Aware Mapping for CGRAs](../observed-subthemes/compilation-and-mapping.md).

### [Cross layer design automation](../observed-subthemes/cross-layer-design-automation.md)

1 selected records in this theme. Start with [L2L: Logic to Layout Exploration of Standard Cell Library Design](../observed-subthemes/cross-layer-design-automation.md).

### [Hardware generation and compilation](../observed-subthemes/hardware-generation-and-compilation.md)

1 selected records in this theme. Start with [FSGen: Agile Fused and Sparse Accelerator Generator with Accurate Power Model for LLM Applications](../observed-subthemes/hardware-generation-and-compilation.md).

### [Partitioning and placement](../observed-subthemes/partitioning-and-placement.md)

1 selected records in this theme. Start with [Ihyperg: Incremental Hypergraph Partitioning on GPU](../observed-subthemes/partitioning-and-placement.md).

### [Power and thermal design](../observed-subthemes/power-and-thermal-design.md)

1 selected records in this theme. Start with [An Agile and Accurate Energy Estimation Methodology for CGRA-Mapped Algorithms: The Synchoros Approach](../observed-subthemes/power-and-thermal-design.md).

### [Reproducibility artifacts and benchmarks](../observed-subthemes/reproducibility-artifacts-and-benchmarks.md)

1 selected records in this theme. Start with [Capbench: A Multi-PDK Dataset for Machine-Learning-Based Post-Layout Capacitance Extraction](../observed-subthemes/reproducibility-artifacts-and-benchmarks.md).

### [Simulation and numerical methods](../observed-subthemes/simulation-and-numerical-methods.md)

1 selected records in this theme. Start with [EastPCG: An Efficient and Self-Tuning Graph Sparsification Based PCG Solver for Circuit Simulation](../observed-subthemes/simulation-and-numerical-methods.md).

### [Verification and debugging tools](../observed-subthemes/verification-and-debugging-tools.md)

1 selected records in this theme. Start with [Schemacoder: Automatic Log Schema Extraction Coder with Residual Q-Tree Boosting](../observed-subthemes/verification-and-debugging-tools.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [CODO: An Automated Compiler for Comprehensive Dataflow Optimization](../observed-subthemes/high-level-synthesis-and-compilers.md#paper-isca-2026-program-002) — ISCA 2026.
- [FSGen: Agile Fused and Sparse Accelerator Generator with Accurate Power Model for LLM Applications](../observed-subthemes/hardware-generation-and-compilation.md#paper-dac-2026-research868) — DAC 2026.
- [Delay-Constrained Area Optimisation Using SAT-Based Local Improvement](../observed-subthemes/logic-synthesis-and-optimization.md#paper-dac-2026-research754) — DAC 2026.
- [Idealsim: Efficient Ideal Scenario Modeling for Processor Upper-Bound Performance Analysis](../observed-subthemes/architecture-modeling-and-exploration.md#paper-dac-2026-research690) — DAC 2026.
- [Shared Logic Unleashed: Multiple-Node Boolean Optimization for Next-Gen Synthesis](../observed-subthemes/logic-synthesis-and-optimization.md#paper-dac-2026-research3091) — DAC 2026.
- [Automated Design Space Exploration in High-Level Physical Synthesis](../observed-subthemes/optimization-and-search-methods.md#paper-iccad-2025-109) — ICCAD 2025.
- [Orthrus: Dual -Loop Automated Framework for System -Technology Co - Optimization](../observed-subthemes/optimization-and-search-methods.md#paper-iccad-2025-437) — ICCAD 2025.
- [Hyperefs: Adaptive Clique Sampling for Scalable Effective Resistance Estimation in Large Hypergraphs](../observed-subthemes/graph-and-hypergraph-optimization.md#paper-dac-2026-research2887) — DAC 2026.
- [An Agile and Accurate Energy Estimation Methodology for CGRA-Mapped Algorithms: The Synchoros Approach](../observed-subthemes/power-and-thermal-design.md#paper-dac-2026-research2851) — DAC 2026.
- [Celle: Automated Standard Cell Library Extension via Equality Saturation](../observed-subthemes/cell-and-circuit-design.md#paper-dac-2026-research278) — DAC 2026.
- [Hyspecpro: Scalable Hypergraph Partitioning via Spectral Projection Optimization](../observed-subthemes/graph-and-hypergraph-optimization.md#paper-dac-2026-research2694) — DAC 2026.
- [Path-Based Timing Analysis Acceleration via Segment-Level Timing Arc Reuse](../observed-subthemes/compiler-and-runtime-optimization.md#paper-dac-2026-research2566) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
