# Chiplets, 3D integration, and packaging

This article explains the subject first. Then it links to the 25 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## Splitting a system into several dies adds boundaries data must cross

A **die** is a piece of semiconductor with circuits built on it. A **package** is the housing that holds dies and connects them to the rest of a system. A package can connect several dies. When they are designed as parts of one larger system they are often called **chiplets**. A **three-dimensional (3D)** design stacks active layers or dies on top of each other. An active layer is one that contains working circuits.

Splitting a system into several dies lets different functions be made with different manufacturing processes. The cost is that communication must cross extra physical boundaries.

## Each boundary costs area, energy, time and heat

- A link between dies uses area, energy and time.
- The package must deliver current to every active part. It must also remove heat from every active part.
- Stacked parts can sit far from the route by which heat leaves the package most easily.

So moving computation between dies changes communication and temperature together. A system choice cannot be judged from the speed of one die alone.

## The subthemes divide the system, connect the parts, control heat, or design the package

- **Partitioning** decides which functions belong together.
- **Interconnect** designs the communication between the parts.
- **Thermal** methods estimate temperatures and choose placement or operation to stay within limits.
- **Package co-design** studies these choices together with power delivery and physical assembly.

One paper may address several of these.

## A fair test states the physical setup and compares whole systems

1. State die sizes, link rates, cooling, power assumptions, workload placement and the manufacturing assumptions used for cost.
2. Compare the full system under the same temperature and performance limits.

A thermal simulation supports a temperature prediction under its model. Reliability of manufactured parts needs its own evidence. So does yield, which is the share of manufactured parts that work.

## Data crossing a die boundary adds time and cost

Splitting work across dies makes each part cheaper or faster. But it adds a cost wherever data crosses between them.

**Partitioning** a computation assigns operations and storage to different physical parts. A producer on one die may need to send its result to a consumer on another. The consumer cannot use it until the bytes arrive. The connection also takes space and energy, and both ends need power and cooling.

> **Worked example (illustrative, not from a paper).** Two stages run one after the other.
>
> - One implementation: 3 + 3 = **6 milliseconds**.
> - Partitioned: each stage drops to 2 milliseconds, but a 3-millisecond transfer is needed between them. The total is 2 + 3 + 2 = **7 milliseconds**.
>
> Working on different requests at the same time may raise throughput, which is the number of requests finished per second. It does not remove the dependency inside this request.

So the first question to ask about chiplets is this: which costs shrink inside each part, and which costs appear at the boundaries?

**Be careful:** linked articles keep the conditions and gaps of their own sources. This summary article does not establish a manufactured system.

## A physical link between dies needs more than a logical connection

A link between dies needs real hardware and rules. A shorter link is not automatically faster for the application.

A circuit connection describes how signals should relate. Building it needs transmitters, receivers, wiring, timing rules, and, where needed, a way to match each request with its response.

A package can:

- connect dies side by side through an interconnection structure; or
- stack active dies or layers on top of each other.

These differ in distance, connection density, assembly needs and heat paths.

Latency is the delay before a result arrives. Shorter distance alone does not mean lower application latency. A link may need buffering, which means holding data while it waits. It may need conversion between interfaces. It may need coordination across different clocks. Bandwidth is the number of bytes a link can carry each second. More bandwidth helps only when the workload offers enough independent transfers. Both ends must also be able to send and receive at that rate.

- The [interconnect chapter](../observed-subthemes/chiplet-interconnects.md) groups proposals about how data is represented and how the network between dies is designed.
- The [advanced-packaging chapter](../observed-subthemes/advanced-packaging-and-interconnect.md) covers physical connection structures.

**Be careful:** their results concern different parts of the path that data takes. A shared word such as "bandwidth" cannot rank them. It can do so only if the transferred work and the boundary of what was measured are the same.

## Choose a split by the data that crosses it, not only by how many parts it separates

What matters at a cut is how much data crosses it and when. The number of wires it cuts is not what matters.

Two partitions can cut the same number of logical connections, yet move very different amounts of data:

- one cut may carry a control bit now and then;
- another may carry a large tensor, which is a large multi-dimensional table of numbers, every step.

They may also sit on different dependency paths. A dependency path is a chain of steps where each step waits for the one before. Counting crossings can guide design. But three things decide the extra cost: how much traffic crosses, when bursts of traffic happen, and whether the crossing lies on the path that sets the total time.

> **Worked example (lower bound).** Move 100 million bytes over an interface sustaining 50 billion bytes per second.
>
> 100,000,000 ÷ 50,000,000,000 = 0.002 seconds = **2 milliseconds**.

That time excludes request setup. It excludes contention, which is several transfers competing for the same link. It excludes protocol overhead outside the stated useful bandwidth. Protocol overhead is the extra data and time spent following the link's transfer rules. It excludes any wait before the transfer starts. A peak physical signaling rate is not automatically the useful byte rate that the link can keep up over time.

[ChiPlanner's discussion](../observed-subthemes/chiplet-system-architecture.md#chiplanner-partition-with-an-estimate-of-the-physical-consequences) ties partitioning to a rough placement of the parts and a rough estimate of timing. Its evidence comes only from a description of the paper. That evidence leaves the absolute timing and the conditions of its cost model open. The question that matters is this: do early estimates pick splits that stay good once the chip is laid out? Scoring well inside the splitting tool is not enough.

This links to the [physical-design theme](physical-design-and-manufacturing.md). Legal geometry means shapes that obey the manufacturing rules. Extracted effects are the electrical effects calculated from the finished layout. Legal geometry, extracted effects, clock behavior and power delivery must all still be correct after the partition. A good early partition remains only a candidate until those checks are applied to the assembled result.

## Separate hardware for each phase must be scheduled so the phases stay balanced

Giving each phase its own hardware gives a benefit only if the phases stay balanced and the hand-off between them is counted.

A language model first processes the prompt, which is the text it is given. It then generates its answer one token at a time. A token is a small piece of text. These two phases can offer different amounts of parallel work and data reuse. Specializing hardware for each phase may make each more efficient on its own. The design must then pass the needed state between the phases. It must also balance the demand on each phase.

> **Worked example.** Under the same request mix:
>
> - phase one can supply **100** requests per second;
> - phase two can complete only **60**.
>
> End-to-end throughput cannot exceed **60** without changing the mix or adding capacity.

The first phase's idle time, or its growing queue of waiting work, is part of the system's behavior. Different prompt and output lengths can change which phase is the limit.

The manuscript-backed [DUET explanation](../observed-subthemes/chiplet-system-architecture.md#duet-give-different-inference-phases-different-hardware) states these limits of the study:

- the study assumes matched phase throughput, without an explicit multi-request scheduler;
- it uses simulation and synthesis;
- it models its baseline rather than measuring a complete baseline service.

Its chiplet area scaling is not evidence from a fabricated package.

**Be careful:** this DUET is the phase-specific hybrid-model architecture, not the bit-sparsity Duet in the architecture chapter. The two have similar names. Their mechanisms and results must be kept apart.

The [systems theme](systems-applications-and-workloads.md) adds a further requirement. Queueing, admission, first response and generation pace must be judged together. Admission is the decision about which requests to accept.

## Whether a design stays within temperature limits depends on where heat is made and on time

Temperature depends on where heat is made and how the heat flows away, not only on total power.

**Power** is the rate of energy use. The **temperature** depends on where heat is produced and how it flows through materials to the surroundings. Two designs with the same total power can have different hot spots. A hot spot is a small area that is much hotter than the area around it. Grouping power-dense parts together can raise local temperature, even at fixed total power. Thermal resistance is the temperature rise for each watt of heat that flows along a path.

> **Worked example (simplified steady state).** Temperature rise = power × thermal resistance.
>
> 20 watts through a path of 2 kelvin per watt: 20 × 2 = **40 kelvin** rise.

This does not describe a full stacked package. Real temperature fields depend on many interacting paths, geometry, materials and boundary conditions. A difference of one kelvin is the same size as one degree Celsius, though the absolute scales differ.

- **Steady-state** analysis describes settled conditions.
- A changing workload also needs a **transient** model of how temperatures evolve.

A predictor tested on one cooling setup or power map is not tested on another. A different stack or a sudden power change needs its own check.

The [thermal chapter](../observed-subthemes/3d-stacking-and-thermal-management.md) separates three tasks: prediction, reconstruction of temperatures from observations, and control. LegoTherm's reduced models, learned predictors and analytical solvers there have different recorded scopes and error definitions.

**Be careful:** a low average temperature error does not bound the error at the hottest spot. A faster prediction does not prove safe control.

## Slowing down to limit heat must be counted in performance

If heat makes a design slow down, the slower rate is its real performance.

A design may lower its clock frequency to stay within a temperature limit. This is called throttling. It keeps the design running. But it cuts the amount of work done per second over a long run. If performance is reported before the temperature and the response to it have settled, this trade-off is not shown.

> **Worked example (illustrative ten-second run).**
>
> - 100 work units per second for 2 seconds: 200 units.
> - 50 per second for the remaining 8 seconds: 400 units.
> - Total 600 units, so the average is 600 ÷ 10 = **60 per second**, not the starting 100.

A fair comparison states start-up conditions, cooling, workload length, and the temperature rule that changes operation.

Moving work to a cooler region can also require moving its data. It can stop data from being reused where it is already stored. It can send more traffic over another connection than that connection can carry. The thermal benefit must be weighed together with those costs.

**Be careful:** temperature simulation supports a prediction under its model. It does not, alone, establish long-term reliability of manufactured parts.

## Assembly and testing change the cost of each working package

Count the cost per working package delivered, not per package attempted.

Smaller, separately made parts can be tested and selected before assembly. But the package brings its own cost and its own failures. A useful cost model states:

- die cost;
- screening, which is testing dies to reject faulty ones;
- assembly;
- rework, which is repairing a faulty assembly, where that is possible;
- final acceptance criteria.

> **Worked example (deliberately simplified, not a chiplet cost forecast).** Each attempt costs 100 units, and 80% are accepted. If failed attempts cannot be recovered and every attempt costs the same:
>
> Cost per accepted output = 100 ÷ 0.8 = **125 units**.

Recovery of failed attempts, failures that are linked to each other, different groups of dies and test coverage all change this.

**Be careful:** do not multiply generic die-yield numbers to predict package yield, unless there is a justified reason to treat failures as independent and justified assumptions about assembly. A passed test covers only the properties it checks, under its conditions. Connectivity testing, functional testing, thermal behavior and lifetime qualification each address different failure mechanisms.

## Compare complete systems, not single parts

Each local gain needs one more condition before it counts for the whole system.

| Local claim | Additional condition needed |
| --- | --- |
| A specialized die executes faster | Transfer and phase scheduling preserve the end-to-end benefit |
| A package offers more link bandwidth | Useful traffic can use it without being limited by the ends of the link or by queues |
| An early partition has better timing | The result still holds after physical implementation and analysis of the finished layout |
| A thermal estimator is faster | Critical-location and transient errors are acceptable for its use |
| Smaller parts reduce one manufacturing cost | Assembly, testing, failures, and accepted-system cost remain favorable |

These conditions link the papers. They do not claim that the papers' methods are already combined. The [tooling theme](design-methodology-and-tooling.md) covers preparation and search budgets. The [memory theme](memory-interconnect-and-storage.md) covers data availability and progress. Both still apply when resources are reorganized inside a package instead of across servers.

## Long-term hypotheses with explicit tests

Three readings are worth testing. Each one names what would weaken it.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Partitioning increasingly needs workload and physical estimates together | Compare early joint planning with step-by-step planning, under the same final implementation checks | Estimate errors cause extra repair, or staged methods reach the same outcome more cheaply |
| Phase specialization helps only when communication and phase demand fit the resource split | Vary request mixes, hand-off sizes and concurrency, including imbalance | Idle capacity, transfers or scheduling use up the local gain |
| Thermal limits change the ranking of high-density designs | Compare sustained useful work under equal declared cooling and temperature limits, not just initial performance | Rankings stay the same across realistic power maps and durations |

These are limited interpretations. They are not established ISCA–DAC–ICCAD time trends. They are not evidence of commercial adoption. Matched editions, workloads, technology assumptions, cooling, cost models and source depth are still needed.

**Be careful:** this overview is not the end of the work. Full sources, deeper write-ups, checks on made chips and independent review are still open.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [3d stacking and thermal management](../observed-subthemes/3d-stacking-and-thermal-management.md)

7 selected records in this theme. Start with [COOL: A Cooling-Aware Point Transformer Framework for Thermal Prediction in Advanced 3D/3.5D IC Packaging](../observed-subthemes/3d-stacking-and-thermal-management.md).

### [3d integration and thermal management](../observed-subthemes/3d-integration-and-thermal-management.md)

6 selected records in this theme. Start with [Thermal Stability Strategy for a 12nm/28nm Hybrid-Bonding Wafer-on-Wafer 3D-Integrated Eflash In-Memory Computing SoC](../observed-subthemes/3d-integration-and-thermal-management.md).

### [Chiplet system architecture](../observed-subthemes/chiplet-system-architecture.md)

3 selected records in this theme. Start with [DUET: Disaggregated Hybrid Mamba-Transformer LLMs with Prefill and Decode-Specific Packages](../observed-subthemes/chiplet-system-architecture.md).

### [Advanced packaging and interconnect](../observed-subthemes/advanced-packaging-and-interconnect.md)

2 selected records in this theme. Start with [Mixed-Structure Double-Sided Redistribution Layer Routing for Glass Interposer-Based 5.5D ICs](../observed-subthemes/advanced-packaging-and-interconnect.md).

### [Chiplet interconnects](../observed-subthemes/chiplet-interconnects.md)

2 selected records in this theme. Start with [LEXI: Lossless Exponent Coding for Efficient Inter-Chiplet Communication in Hybrid LLMs](../observed-subthemes/chiplet-interconnects.md).

### [Wafer scale and heterogeneous integration](../observed-subthemes/wafer-scale-and-heterogeneous-integration.md)

2 selected records in this theme. Start with [Hyperwafer: Communication-Aware Sparse Matrix Multiplication on Wafer-Scale Chips](../observed-subthemes/wafer-scale-and-heterogeneous-integration.md).

### [Chiplet partitioning and integration](../observed-subthemes/chiplet-partitioning-and-integration.md)

1 selected records in this theme. Start with [MAHL: Multi-Agent LLM-Guided Hierarchical Chiplet Design with Adaptive Debugging](../observed-subthemes/chiplet-partitioning-and-integration.md).

### [Chiplets and heterogeneous integration](../observed-subthemes/chiplets-and-heterogeneous-integration.md)

1 selected records in this theme. Start with [Hbspec: A Hybrid-Bonding-Based Heterogeneous Accelerator for Efficient Tree-Structured Speculative Decoding](../observed-subthemes/chiplets-and-heterogeneous-integration.md).

### [Package system co design](../observed-subthemes/package-system-co-design.md)

1 selected records in this theme. Start with [BLADE: Bi-Level Bayesian Optimization for Metal-Density-Constrained Multi-Layer Package Power/ground Plane Synthesis](../observed-subthemes/package-system-co-design.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [Integrated Timing-Driven Placement for Hybrid-Bonding-Based Face-to-Face 3D ICs](../observed-subthemes/3d-integration-and-thermal-management.md#paper-dac-2026-research900) — DAC 2026.
- [Mixed-Structure Double-Sided Redistribution Layer Routing for Glass Interposer-Based 5.5D ICs](../observed-subthemes/advanced-packaging-and-interconnect.md#paper-dac-2026-research799) — DAC 2026.
- [RTL-3D: Timing-Aware Tier Partitioning for 3D ICs Using Pre-Synthesis Timing Analysis](../observed-subthemes/3d-integration-and-thermal-management.md#paper-dac-2026-research793) — DAC 2026.
- [From Fluid Dynamics to Chip Design: PDE Foundation Model Address Data Bottleneck in 3D-ICs Thermal Simulation](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research553) — DAC 2026.
- [MAHL: Multi-Agent LLM-Guided Hierarchical Chiplet Design with Adaptive Debugging](../observed-subthemes/chiplet-partitioning-and-integration.md#paper-iccad-2025-1207) — ICCAD 2025.
- [Tasa: Thermal-aware 3D-Stacked Architecture Design with Bandwidth Sharing for LLM Inference](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-iccad-2025-1103) — ICCAD 2025.
- [Flexicts: CPPR-Aware 3D Clock Tree Synthesis for Face-to-Face Bonded ICs](../observed-subthemes/3d-integration-and-thermal-management.md#paper-dac-2026-research518) — DAC 2026.
- [ChiSER: Surrogate-Enhanced Resource-Aware Exploration of Chiplet-Based Deep Neural Network Accelerators](../observed-subthemes/chiplet-system-architecture.md#paper-dac-2026-research399) — DAC 2026.
- [Chiplanner: Physically-Aware and Timing-Driven Design Planner for 2.5D Multi-Chiplet Systems](../observed-subthemes/chiplet-system-architecture.md#paper-dac-2026-research380) — DAC 2026.
- [Network Design for Wafer-Scale Systems with Wafer-on-Wafer Hybrid Bonding](../observed-subthemes/chiplet-interconnects.md#paper-dac-2026-research363) — DAC 2026.
- [LEXI: Lossless Exponent Coding for Efficient Inter-Chiplet Communication in Hybrid LLMs](../observed-subthemes/chiplet-interconnects.md#paper-dac-2026-research3121) — DAC 2026.
- [DUET: Disaggregated Hybrid Mamba-Transformer LLMs with Prefill and Decode-Specific Packages](../observed-subthemes/chiplet-system-architecture.md#paper-dac-2026-research3120) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
