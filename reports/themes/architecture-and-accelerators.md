# Architecture and accelerators

This article explains the subject first. Then it links to the 103 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## A processor gets values, computes, and stores or sends the result

A program is a list of operations on stored values. For each operation the processor must:

1. get the input values;
2. carry out the operation;
3. store the result, or send it to the next operation.

An operation that depends on an earlier result must wait for that result. Operations that do not depend on each other can run at the same time. This works only if enough hardware is free and their input values are ready.

An **accelerator** is hardware built to do one kind of computation. Its benefit comes from one of three things. It does less work. It moves data fewer times. Or it does more useful operations at the same time.

## More arithmetic units help only if their inputs arrive in time

An **arithmetic unit** is the part of a chip that carries out a calculation. An operation cannot start until its inputs have arrived. If they have not arrived, the arithmetic unit stays idle and waits.

Adding arithmetic units raises the highest number of operations the machine can do each second. It also raises the number of input values that must arrive each second to keep those units working. So the time to finish a job depends on two things. One is how fast the units compute. The other is how fast their inputs arrive.

Some operations cannot run in parallel at all. Running in parallel means running at the same time as other operations. A **matrix** is a table of numbers. Good performance on one large matrix calculation does not show good performance on a whole application. The reason is that the application also contains operations that cannot run in parallel.

## Each subtheme changes a different part of the computation

- **Precision methods** change how many bits represent a number. A bit is the smallest unit of digital data. These methods also change how much numerical error the application accepts.
- **Sparse computation** skips values or operations that are known to be unnecessary. It must still find the remaining values. The remaining work is uneven, so it must also divide that work among the arithmetic units.
- **Dataflow methods** choose when operations run. They also choose where intermediate results are kept. An intermediate result is a value computed partway through the job.
- **Hardware and software co-design** changes the machine and the program together. The evaluation must then show which change caused the improvement.

## A fair test holds the job fixed and measures the whole cost

1. Hold the application, the required answer quality and the input sizes fixed.
2. Compare completion time, energy per completed job, memory use and hardware cost.
3. Vary the inputs that affect reuse or parallelism. Reuse means using a stored value more than once. Parallelism means how many operations can run at the same time.

Suppose a specialized design is faster only when all inputs fit in a small memory. Then that memory size is part of the result. The evidence cards below record the test conditions that each paper reported. Read them before applying a result to a different application.

## A dot product shows the four choices every accelerator makes

The small sum below shows four choices that every accelerator makes.

A **dot product** multiplies matching entries of two lists, then adds the products.

> **Worked example.** For `[2, 3]` and `[5, 7]`: `2·5 + 3·7 = 10 + 21 = 31`.

To compute it, the hardware must hold four inputs, find them, move them to arithmetic units, multiply, and add. A later operation that uses 31 must get the finished sum, not just the first product, 10.

| Choice | What it decides |
| --- | --- |
| Representation | How many bits describe each value, and which rules turn those bits back into the value |
| Data placement | Where those bits are stored |
| Scheduling | When each operation runs |
| Arithmetic | How the stored inputs become a stored output |

A paper can improve one choice while making another more expensive.

**Be careful:** the explanations below use these four choices to connect the evidence from different papers. They do not show a historical trend. They do not rank results across unrelated applications. The numbers in this theme are teaching calculations, not paper measurements.

## Three separate limits can slow a job, and each needs a different fix

A job can be slowed by the time its arithmetic takes. It can be slowed by data traffic, which is the bytes moved between memory and the arithmetic units. These bytes pass through a memory interface, the connection that carries data in and out of a memory. A job can also be slowed by a chain of steps that must wait for each other.

> **Worked example.** A job needs 100 million operations and moves 200 million bytes through its slowest memory interface.
>
> - Arithmetic at ten billion useful operations per second: at least 100 million ÷ 10 billion = **10 milliseconds**.
> - Traffic at ten billion bytes per second: at least 200 million ÷ 10 billion = **20 milliseconds**.
> - If the two happen fully at the same time, 20 milliseconds is a lower bound, not a prediction. A lower bound is the shortest time possible.
> - If they do not happen at the same time at all, they could take 10 + 20 = **30 milliseconds**, before other costs.

Now suppose a chain of dependent operations takes thirty milliseconds. Adding any amount of extra arithmetic cannot finish that chain sooner. Only two changes can: changing the operations, or changing how long each one takes. This is the third limit. It is the time taken by the longest chain of steps that must run one after another.

So each limit needs a different fix:

- more multiplying units help with the arithmetic limit;
- wider memory interfaces help with the traffic limit;
- faster task start-up helps with the waiting limit.

A useful evaluation measures the work actually done, the traffic actually moved through a named interface, and the time actually spent waiting. Counting operations in the source program does not give those numbers. Counting bytes in a stored model does not give them either.

### Storing values in fewer bits can reduce data movement but adds decoding work

In an AI model, a **weight** is a stored number that the model uses in its calculations. Decoding means turning stored bits back into a usable number. Using fewer bits per value saves storage and traffic only if the extra description and the decoding cost less than that saving.

> **Worked example.** Four 8-bit integer weights take 4 bytes, before any metadata (extra stored information that describes the data).
>
> - At 4 bits each, they take 2 bytes. This works only if 4 bits can express the needed values, or if approximate values are acceptable.
> - Add a 2-byte group descriptor, and the saving for this tiny group is gone: 2 + 2 = 4 bytes.
> - Larger groups share one descriptor among more values. But one shared representation then has to fit more values.

Decoding also uses hardware and time. A compact format gives a net saving only when its storage or traffic saving is bigger than the decoding and coordination cost. The evidence that counts is the number of bytes actually stored and moved. The nominal bits per weight, meaning the bit count the format is named for, is not that evidence.

Two papers study this question in different ways:

- [HAP's individual explanation](../observed-subthemes/approximate-and-precision-aware-compute.md#explanation-dac-2026-research1999) separates two goals. An activation is a value computed inside an AI model, and a quantized value is one rounded so that it fits in fewer bits. The first goal is exactly recovering an activation that was already quantized. The second goal is preserving the original floating-point result, meaning the result in a number format that can hold fractions. Its evaluation uses synthesis and simulation. Synthesis is the automatic conversion of a design into a circuit, and simulation is running a computer model of it. The evaluation does not measure fabricated silicon.
- [Duet](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research1419) asks the same question about individual bits. Which digits are redundant? How are signs and positions recovered? What work remains after skipping? Its manuscript is still missing.

**Be careful:** HAP and Duet raise a shared question. Their evidence is not equally complete. Their results are not interchangeable.

### Skipping zeros still requires recording positions and finishing every sum

Skipping zeros saves arithmetic. But the hardware must still know where each kept value belongs.

In the dot product above, replace 3 with zero. The second multiplication disappears. But the sparse format must record which position remains, so 2 is still multiplied by 5, not 7. If finding one kept value costs more than the skipped arithmetic, sparsity makes the job slower.

Matrix operations add a second problem. Several kept products may be added into one output. If these products are computed at the same time, they must still all be added correctly. Adding independent products in a different order is allowed. Leaving out a product is not allowed. Reading a sum before it is finished is not allowed either.

- [PFGEMM](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research138) handles the compressed record of positions and the order in which operations run.
- [TRIDENT](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research149) keeps intermediate sparse products near the operations that use them next.

Both records currently rely on descriptions of the papers. Their manuscripts have not been recovered. Together they raise one question. Is the saving in address work or traffic larger than the cost of the added control and stored state?

### Keeping workers busy and keeping data close can conflict

A **scheduler** decides which task runs on which worker, and when. A worker is a piece of hardware that runs tasks. The scheduler must balance two goals: keeping workers busy, and keeping data close to the worker that uses it.

An idle worker can run a ready task only after fetching its inputs.

- Sending the task elsewhere may keep workers busier, but adds transfers.
- Keeping it near its inputs may improve reuse, but leaves another worker idle.

A cache is a small, fast memory placed near a worker. Neither busy workers nor cache reuse is the goal. The goal is finishing the job within time, energy and correctness limits.

- [SALUT](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research935) makes it explicit when each task's inputs are ready, in sparse factorization. Factorization splits a matrix into simpler matrices that multiply back to it.
- [BSGCN](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research1242) and [LTMiner](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research240) make explicit the order of requests and which data is kept.

**Be careful:** these papers do not prove one best scheduler. They name competing costs that a scheduler must count, for different computations. Their source evidence is still incomplete.

## Exact compression and approximation are separate claims

"Preserving the answer" has at least three meanings. Proving one of them does not prove the others.

| Kind of preservation | What it means |
| --- | --- |
| Exact codec (a method that compresses data and then restores it) | Recovers exactly the bits it received |
| Exact arithmetic | Keeps the result defined for those bits |
| Application quality | Keeps an acceptable quality score, even if many outputs change |

Two examples:

- Compressing and exactly recovering the integer 7 says nothing about whether rounding the original real value to 7 was acceptable.
- Two generated videos can both score well on quality while showing different content.

So a speed claim must state how the benchmark defines quality. A benchmark is the standard test used to compare methods.

[SPADE's manuscript-backed explanation](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research680) shows why. Its standard and Turbo settings use different sparse-step schedules. The recovered table reports their timing and output fidelity separately. A perceptual-quality score rates how good the output looks to people. The dense reference is the output computed without skipping anything. A higher perceptual-quality score does not show closer similarity to the dense reference. Inference means running a trained model to produce output. So this evidence does not support one single claim of "faster, unchanged inference".

This is also why the taxonomy needs secondary links. The taxonomy is the set of categories that this atlas uses to sort papers. In a language model, attention is the step that compares items in the input with each other. Sparse attention may leave out chosen comparisons, which gives an approximate result. Bit-level sparsity may remove redundant digits exactly, within an integer format. Both are filed under sparsity. But they must prove different things about correctness.

**Be careful:** the navigation pages keep the historical classifications. These links between ideas do not move records into new categories. They do not count any record twice.

## Three long-term hypotheses that still need testing

These are limited readings of the linked mechanisms. They are not accepted findings from long-term studies. Each says what evidence would weaken it.

| Hypothesis | Why the mechanism could matter | Evidence that would weaken it |
| --- | --- | --- |
| Representation and scheduling increasingly need to be evaluated together when arithmetic becomes a smaller part of the cost | Fewer stored bits or indices can change decoding, task size, and how many operations can run at the same time | Matched workloads where decoding and coordination cost more than the transfer savings, or where traffic was already very small |
| Starting each task as soon as its own inputs are ready helps mainly when broad synchronization holds back a large amount of independent work (broad synchronization makes many tasks wait for each other at once) | A task can start after its own inputs finish without waiting for unrelated tasks | Dependency chains that take up most of the run time, too few ready tasks, or a cost of signalling task completion that is larger than the waiting removed |
| For approximate methods, speed measured at a required quality carries over to other uses better than top speed measured with no quality requirement | An application needs a usable result, not simply fewer executed operations | Gains disappearing at the required quality threshold or under shifted inputs, longer contexts, or different models |

Finding more papers with matching titles is not enough to test them. Within each application:

1. compare equivalent input sets, numerical requirements and hardware budgets;
2. measure the complete job, with the same boundaries;
3. report the spread of results and the cases that got worse, not only good averages;
4. across editions, use the same collection rules, and tell missing manuscripts apart from measured negative results.

**Be careful:** the current sample cannot show that ISCA, DAC or ICCAD is first in a trend. It also cannot show that a mechanism is growing. The conference where a paper appeared is not an experimental control, meaning a condition held fixed so that results can be compared. A useful link between conferences asks whether separately tested parts can meet one compatible set of requirements. A compiler result, an accelerator result and a layout result are separate evidence. They can be combined only when their interfaces, formats, sizes and test conditions match.

## An end-to-end comparison must count every step of the job

A fast middle step speeds up the whole job only as much as the other steps allow.

> **Worked example.** A baseline job takes 100 milliseconds: 20 for preparation, 50 for accelerated computation, 30 for everything else.
>
> - Make the middle stage five times faster: `20 + 10 + 30 = 60` milliseconds, about **1.67×** overall.
> - Add 15 milliseconds of format conversion: 75 milliseconds, about **1.33×** overall.
> - Reusing the preparation work changes the comparison again, and must be reported.

So a complete account follows one input through preparation, conversion, execution, output handling and quality checking. It states:

- which steps are timed;
- which costs are reused;
- where bytes cross an interface;
- which failure conditions remain.

Faster arithmetic is a result about one component. It becomes a result about the application only when this accounting supports it.

The [precision-aware chapter](../observed-subthemes/approximate-and-precision-aware-compute.md) and [sparse/irregular chapter](../observed-subthemes/sparse-and-irregular-compute.md) now give expanded explanations for each of their papers. The other architecture subthemes below are still explained to uneven depth. This summary of the theme does not finish their rewrites. It does not recover their sources. It does not settle differences in their classification. It does not provide their independent review.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Specialized accelerators and dataflow](../observed-subthemes/specialized-accelerators-and-dataflow.md)

35 selected records in this theme. Start with [Leveraging AI-Inspired Hardware Architecture to Enhance LPN Acceleration in Post-Quantum Cryptography](../observed-subthemes/specialized-accelerators-and-dataflow.md).

### [Approximate and precision aware compute](../observed-subthemes/approximate-and-precision-aware-compute.md)

14 selected records in this theme. Start with [Algorithm and Hardware Co-Design for Efficient Complex-Valued Uncertainty Estimation](../observed-subthemes/approximate-and-precision-aware-compute.md).

### [Architecture software co design](../observed-subthemes/architecture-software-co-design.md)

13 selected records in this theme. Start with [UniNL: Unifying Fragmented Non-Linear Operators for Efficient Edge LLM Inference](../observed-subthemes/architecture-software-co-design.md).

### [Sparse and irregular compute](../observed-subthemes/sparse-and-irregular-compute.md)

11 selected records in this theme. Start with [BSGCN: Taming Diverse Sparsities in GCNs via Adaptive Band-Segmentation and Tailored Caching](../observed-subthemes/sparse-and-irregular-compute.md).

### [Quantum architectures and control](../observed-subthemes/quantum-architectures-and-control.md)

9 selected records in this theme. Start with [Compiler Framework for Directional Transport in Zoned Neutral-Atom Systems with AOD Assistance: A Hybrid Remote CZ Approach](../observed-subthemes/quantum-architectures-and-control.md).

### [Specialized AI accelerators](../observed-subthemes/specialized-ai-accelerators.md)

9 selected records in this theme. Start with [DIA-CIM: A Dynamic Iterative Aggregation Graph Neural Network and Its Hardware Co-Design for Energy-Efficient Graph Processing](../observed-subthemes/specialized-ai-accelerators.md).

### [AI accelerator microarchitecture](../observed-subthemes/ai-accelerator-microarchitecture.md)

4 selected records in this theme. Start with [AMBER: A Unified Accelerator for Multi-Precision LLM Inference Exploiting Bit-Level Redundancy and Reconfigurability](../observed-subthemes/ai-accelerator-microarchitecture.md).

### [Memory and data movement](../observed-subthemes/memory-and-data-movement.md)

3 selected records in this theme. Start with [REACT: Rapid Error-Tolerant Activation Compressor for Efficient Transformer Training](../observed-subthemes/memory-and-data-movement.md).

### [Emerging and nonvon neumann compute](../observed-subthemes/emerging-and-nonvon-neumann-compute.md)

2 selected records in this theme. Start with [PMTPA: An Ising Model-Based Parallel-Momentum Tempering Processing Architecture for Combinatorial Optimization](../observed-subthemes/emerging-and-nonvon-neumann-compute.md).

### [Distributed and wafer scale inference](../observed-subthemes/distributed-and-wafer-scale-inference.md)

1 selected records in this theme. Start with [Mapping and Communication Optimizations with Fault Tolerance for Wafer-Scale LLM Inference](../observed-subthemes/distributed-and-wafer-scale-inference.md).

### [Edge AI and deployment](../observed-subthemes/edge-ai-and-deployment.md)

1 selected records in this theme. Start with [Tsetlinwisard: On-Chip Training of Weightless Neural Networks Using Tsetlin Automata on FPGAs](../observed-subthemes/edge-ai-and-deployment.md).

### [Neuromorphic and emerging architectures](../observed-subthemes/neuromorphic-and-emerging-architectures.md)

1 selected records in this theme. Start with [Unispike: Accelerating Spiking Neural Networks on Neuromorphic Systems via Eliminating Address Redundancy](../observed-subthemes/neuromorphic-and-emerging-architectures.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [MTIA 300: Meta’s First Training Chip Featuring Built-in NICs and Collective Offloading Engines](../observed-subthemes/architecture-software-co-design.md#paper-isca-2026-program-069) — ISCA 2026.
- [Mapping and Communication Optimizations with Fault Tolerance for Wafer-Scale LLM Inference](../observed-subthemes/distributed-and-wafer-scale-inference.md#paper-isca-2026-program-060) — ISCA 2026.
- [Accelerating MoE with Dynamic In-Switch Computing on Multi-GPUs](../observed-subthemes/architecture-software-co-design.md#paper-isca-2026-program-058) — ISCA 2026.
- [OASIS: Outlier-Aware LUT-Based GEMM with Dual-Side Quantization for LLM Inference Acceleration](../observed-subthemes/ai-accelerator-microarchitecture.md#paper-isca-2026-program-020) — ISCA 2026.
- [ATTINA: Spatial Acceleration of Additive Number Theoretic Transform for Energy-Efficient zkSNARKs at the Edge](../observed-subthemes/specialized-accelerators-and-dataflow.md#paper-dac-2026-research983) — DAC 2026.
- [UNICON: A Unified Reconfigurable Nonlinear Architecture for Efficient Neural Network Inference](../observed-subthemes/specialized-accelerators-and-dataflow.md#paper-dac-2026-research946) — DAC 2026.
- [SALUT: Efficient Sparse LU Factorization via Asynchronous Task Triggering on HBM FPGAs](../observed-subthemes/sparse-and-irregular-compute.md#paper-dac-2026-research935) — DAC 2026.
- [Chimera: A Unified FHE Accelerator with Enhanced Compatibility for TFHE](../observed-subthemes/specialized-accelerators-and-dataflow.md#paper-dac-2026-research885) — DAC 2026.
- [Squat: Quant Small Language Models on the Edge](../observed-subthemes/architecture-software-co-design.md#paper-iccad-2025-105) — ICCAD 2025.
- [Combating the Memory Walls: Optimization Pathways for Long-Context Agentic LLM Inference](../observed-subthemes/architecture-software-co-design.md#paper-isca-2026-program-007) — ISCA 2026.
- [Cassandra: Enabling Reasoning LLMs at Edge via Self-Speculative Decoding](../observed-subthemes/architecture-software-co-design.md#paper-isca-2026-program-006) — ISCA 2026.
- [Patterns Behind Chaos: Forecasting Data Movement for Efficient Large-Scale MoE LLM Inference](../observed-subthemes/architecture-software-co-design.md#paper-isca-2026-program-005) — ISCA 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
