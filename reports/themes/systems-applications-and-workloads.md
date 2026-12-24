# Systems, applications, and workloads

This article explains the subject first. Then it links to the 71 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## A system is judged by the work it must do and the limits it runs under

A **workload** is the work asked of a system: its operations, input sizes, arrival times and required output quality.

A **deployment** is the actual place and setup where a system runs. A deployment adds limits. These limits include memory size, battery energy, network access and response deadlines. An **algorithm** is a fixed series of steps for a calculation. The same algorithm can face very different limits when requests arrive together. It can also face very different limits when its inputs change over time.

## An average speed does not show the slow requests that miss deadlines

A **request** is one piece of work that a user or a program asks the system to do. Requests share processors, memory and communication paths. When a part is busy with one request, another request must wait for it. So a request may wait even when its own computation is short.

- **Throughput** is work completed per unit of time.
- **Response latency** is the time one request takes.
- **Tail latency** is the time taken by the unusually slow requests. It matters when deadlines apply, because a slow request can miss its deadline.

**Batching** means collecting several requests and processing them together. Batching can raise throughput. It can also make each request wait longer.

## The subthemes differ in where the system runs and what limits it

- **Edge** systems run near the data or the users. They often have little power or memory.
- **Cloud** systems run on remote computers that many users share.
- **Distributed** systems split work across several machines and coordinate it.
- **Application-specific** systems are built around the known structure of the work in one field, such as robotics, sensing or scientific computing.

The workload decides which resource limits the system. It also decides which output errors are acceptable.

## A fair test states the expected demand and checks the targets as demand changes

1. State the request patterns and the **concurrency** (how many requests are active at the same time). Also state the input sizes, the quality targets, the hardware and the network conditions.
2. Count the costs of scheduling, loading, communication and recovery.
3. Measure whether the service meets its target as demand changes.

All selected records in this theme come from DAC. So these records alone cannot show a pattern across the three conferences.

## A request passes through several stages before its result can be used

A request spends time in several stages. Speeding up one stage cuts only that stage's time. So the total time falls by much less.

A request:

1. arrives;
2. waits for resources;
3. gets its inputs;
4. runs its computation;
5. produces an output.

Some applications need one more step. A robot must carry out the command. A database must store an update so that it can be recovered after a failure. A user must receive the answer over a network. Measuring only the arithmetic leaves out part of the work the application needs done.

> **Worked example (illustrative fixed wait)**. A request waits 20 milliseconds, transfers data for 10, computes for 30 and returns its result in 5.
>
> - Total, if the stages run one after another: 20 + 10 + 30 + 5 = **65 milliseconds**.
> - Make computation three times faster: 20 + 10 + 10 + 5 = **45 milliseconds**.
> - That is about **1.44×** faster overall, not 3×.

**Queueing** is waiting in line for a resource. The amount of queueing may also change once service gets faster. So this is a teaching example. It does not predict the time under any particular amount of demand.

**Be careful:** this theme's coded records are all DAC records. Some links below go to explanations in related themes that are based on ISCA papers. Those links give context from other themes. They do not make the sample a balanced comparison of the three conferences. Numerical examples that are not marked as paper results are teaching calculations.

## Every rate must say which unit of useful work it counts

Requests differ in size. So every rate must say what it counts.

Requests are not equal units. A **language model** is a program that reads and writes text. The text given to it is called the **prompt**. A **token** is a short piece of text, such as a word or part of a word.

- One language-model request may have a short prompt and a long answer. Another may have a long prompt and a short answer.
- One image may need different processing from another.

So two queues of ten requests each can hold very different amounts of work.

A rate must name its unit. Possible units include:

- requests per second;
- input tokens per second;
- output tokens per second;
- processed frames per second;
- successfully completed tasks.

One of these units cannot replace another unless the workload and a conversion rule are known. Systems can produce the same number of outputs and still differ in output quality.

Here, **offline processing** starts with all the work already available. It usually aims for the shortest total completion time. **Online service** receives requests over time. So it must also deal with arrival times, waiting and response limits. A fast offline batch does not show good online service when requests arrive irregularly. It also does not show good online service when requests need different amounts of work.

## Higher throughput can come with longer response times

Finishing more requests per second can still make each request wait longer.

> **Worked example.** A machine finishes a batch of four requests every 40 milliseconds.
>
> - Steady rate: 4 ÷ 0.04 s = **100 requests per second**, or 10 milliseconds per request on average.
> - But a request that starts with the batch waits **40 milliseconds** for its result.
> - That is before counting the wait for the batch to form.
>
> The reciprocal rate (one divided by the rate) is not its response time.

A larger batch can make hardware more efficient. It can do this by sharing setup work across requests. It can also do this by reusing **weights** (the stored numbers a model uses in its calculations). A larger batch can also:

- need more memory;
- delay **admission** (the moment a request is accepted for processing);
- lengthen the time until any one request finishes.

So a report should give both the amount of completed work and the spread of request times.

Two records in related chapters show this:

- The memory chapter's [lossless-weight-compression explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-008) records a case from the manuscript. In that case throughput improves while the median time per output token rises. The **median** is the middle value when all values are sorted.
- The [robotics discussion of ActionFlow](../observed-subthemes/robotics-and-edge-ai.md#pipelining-throughput-is-not-a-timestamp) separates a frame rate (frames processed per second) from an observation-to-command timestamp (the recorded time from an observation to the command based on it). It also records a discrepancy in the timing units used in the source.

**Be careful:** these records show what every measurement in this area should report. Their results cannot be compared directly as a speed ranking.

## A deadline target must say which requests count and what counts as a miss

A service target means something only if it says which requests count and what counts as missing it.

A **service-level objective** is a target for a defined group of requests. For example: at least 99% of admitted requests finish within 100 milliseconds. The objective should state whether these requests count:

- rejected requests;
- cancelled requests;
- retries;
- requests still unfinished when measurement ends.

Leaving out difficult work can improve the reported latency. The service itself does not improve.

> **Worked example.** 980 of 1,000 admitted requests finish within the target.
>
> - Attainment: 980 ÷ 1,000 = **98%**.
> - That fails the illustrative 99% requirement, even if the average response is fast.

A report that counts only completed requests leaves out the requests that are still waiting. A **percentile** is the value below which a stated share of the measurements falls. A percentile also needs a documented calculation and enough observations. A short measurement run cannot show how the system behaves in every future **burst** (a short period when many requests arrive at once).

The [eLLM discussion](../observed-subthemes/datacenter-and-cloud-systems.md#ellm-let-temporary-activations-and-saved-attention-data-share-capacity) is based on the paper's manuscript. It records how the paper defines its latency thresholds and its goodput. Its **goodput** (useful completed work) uses one particular rule for deciding when a request meets its target. That rule is not a universal definition. The same discussion keeps online service results separate from offline decode results and total-throughput results. **Decode** is the stage in which a language model produces its output tokens one at a time.

## The benefit of a speed-up depends on how much demand the system faces

When requests arrive faster than the server can handle them, the queue keeps growing. A speed-up in another part of the system does not stop this.

> **Worked example.** A server can sustain 100 equal requests per second. Requests keep arriving at 110 per second.
>
> - Once the server is at capacity, waiting work grows by about 110 − 100 = **10 requests per second**. This assumes no rejection or cancellation.
> - A tenfold faster routing decision cannot fix this, if routing was not the limiting work.

Temporary queues can still form when the average arrival rate is below capacity.

> **Worked example.** 100 requests arrive together. Each takes 10 milliseconds on a server that handles one at a time.
>
> - Completion times range from **10** to 100 × 10 = **1,000 milliseconds**.
> - The same 100 requests, spread far enough apart, avoid the queue entirely.

So the workload definition should include arrival timing as well as input size.

Routing and scaling decisions are made while this queue state keeps changing:

- A **router** chooses where a request goes.
- A **scaler** changes the available resources.

A measurement can become out of date before a decision based on it takes effect. Starting a new copy of a service (a replica) may need allocation, loading and start-up. The method must say what happens during that delay. It must also say what happens when no available choice can meet the target.

- The [HW-Router discussion](../observed-subthemes/datacenter-and-cloud-systems.md#hw-router-choose-using-current-queues-as-well-as-model-capability) records its evaluation under overload and its definition of quality. It also records its differing timing boundaries (the start and end points of each time measurement).
- The [sMoE discussion](../observed-subthemes/datacenter-and-cloud-systems.md#smoe-scale-individual-experts-without-ignoring-the-rest-of-the-request) notes which test conditions from the full paper are still missing.

**Be careful:** both address related decisions about how to allocate resources. Their sources were read to different depths. Their service guarantees cannot be swapped for one another.

## A cheaper, changed computation is a different claim from a faster one

Running a cheaper, changed computation is a different claim from running the same computation faster.

A system may cut cost by:

- choosing a smaller model;
- skipping selected work;
- returning an answer early;
- lowering numerical precision (storing each number with fewer digits).

These can change output quality as well as run time.

A **benchmark** is a fixed set of test tasks with a scoring rule. If a benchmark score stays similar, check what the score measures. Also check which cases it averages. The overall difference can be small even when quality drops a lot on a hard or important subset of cases. Such a drop is called a **regression**. Some evaluations use a model to grade the outputs. A model used as a judge gives evidence under its own judging procedure. It is not a universal test of correctness.

The [SPADE explanation](../observed-subthemes/sparse-and-irregular-compute.md#explanation-dac-2026-research680) separates similarity to a dense-generated output (the output of the full, unreduced computation) from perceptual quality (how good the output appears to a person). The [architecture theme](architecture-and-accelerators.md) makes the same kind of distinction, between exact recovery of a result and an acceptable approximation. A systems result must state which output requirement was actually tested when its latency and cost were measured.

## In a control system, the time when information was collected matters

For a robot, a correct answer that arrives late can still be the wrong action.

A robot's command is computed from an earlier observation. The physical situation can change after that observation. So an answer identical to a reference answer can fit the current physical state less well if it arrives later. The delay can include sensing, admission, processing, communication and **actuation** (the robot physically carrying out the command).

> **Worked example (illustrative, constant speed).** An object moves at 1 meter per second. During a 100-millisecond delay it moves 1 × 0.1 = **10 centimeters**.

This example does not set a general safe deadline. Acceleration, uncertainty, obstacles and the controller's compensation all matter. The example shows only that the same numbers produced at different times do not automatically give the same physical behavior.

The [robotics chapter](../observed-subthemes/robotics-and-edge-ai.md) keeps numerical behavior, information timing and physical outcome separate. It also separates training experiments from decisions on a deployed robot.

**Be careful:** the chapter keeps its simulations, hardware measurements and missing physical conditions as separate levels of evidence. This summary does not turn them into validated claims about robot safety.

## An efficiency figure must name the quantity it divides by

An efficiency figure compares useful work with the resources used. It needs a stated unit of useful work. It also needs a stated boundary that says which parts of the system are counted.

**Power** is energy used per unit of time. Energy per completed task also depends on how long the task takes. It also depends on which parts of the system are included.

> **Worked example.**
>
> - 100 watts for 1 second: **100 joules**.
> - 60 watts for 2 seconds: **120 joules**.
>
> Lower power does not necessarily mean less energy per task.

Using fewer servers can cut cost. It can also raise interference between **tenants** (separate users or applications that share the same machines). Interference here means that one tenant's work slows down another tenant's work. **Utilization** is the share of available capacity that is in use. Total utilization can improve while one application gets a worse response time. The [Vistara explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-045) in a related chapter connects capacity-driven **consolidation** (moving work onto fewer machines) to where each container is placed and to its service conditions. A **container** is a packaged program that runs separately from other programs on a shared machine. Extra capacity has value only if the result still does the required work. The result must also still tolerate the required failures.

Within the declared boundary, count:

- preparation;
- transfers;
- retries;
- idle capacity kept ready for bursts;
- any computation done elsewhere.

Billing units are the units a provider charges for. If billing units differ from physical resource use, report both. Do not call them the same efficiency measure.

## A faster component does not by itself show a faster application

A **component** is one part of a system. A faster component still leaves open questions about the whole application. In the table below, a **kernel** is a small program that runs one calculation on a processor.

| Component observation | Application question still unanswered |
| --- | --- |
| A kernel finishes sooner | Does total request time improve after waiting, transfer, and return costs? |
| More requests fit in memory | Can the additional requests still meet their response and quality targets? |
| A router predicts lower latency | Does the prediction remain accurate after concurrent decisions and changing queues? |
| A batch produces more outputs per second | How old is each input when its output becomes usable? |
| A device draws fewer watts | What energy and complete-system cost are paid per acceptable result? |

These questions connect to the [memory theme](memory-interconnect-and-storage.md), [tooling theme](design-methodology-and-tooling.md) and [verification theme](verification-and-validation.md). A system takes on the capacity limits, preparation costs and correctness assumptions of its parts.

**Be careful:** the table is a checklist for evidence that fits together. It is not proof that separately proposed methods have been combined into one working system.

## Three ideas to test over time, and what would count against each

Three possible readings of the evidence are worth testing. Each row names what would weaken its reading.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Workload-aware allocation helps more when request sizes, arrival rates or model choices vary a lot | Compare adaptive and fixed policies at equal hardware and output requirements, including transitions and observation overhead | A fixed policy already meets the targets, or adapting costs more than it saves |
| Capacity-saving methods increasingly give up each request's speed to gain total service capacity | Test across input lengths, admission policies and latency thresholds, keeping cases with no trade-off | Matched systems keep improving both, without shifting quality or excluding hard requests |
| For interactive and physical applications, speed-ups must target when useful information is ready, not just execution rate | Test timestamped inputs and outputs together with task outcomes | Timing changes do not affect usefulness under the application's real constraints |

These are limited interpretations. They are not demonstrated trends across conference editions. Testing them still needs papers collected in the same way from ISCA, DAC and ICCAD. It also needs evidence read to matching depth. It also needs clearly defined groups of workloads.

**Be careful:** this theme's coded sample contains only DAC records. By itself it cannot show how common a topic is across a conference. By itself it also cannot show a direction shared by the three conferences.

The cloud and robotics chapters give detailed discussions based on specific sources. Many individual records and other systems subthemes still have only brief explanations or lack test conditions. This overview article does not complete their rewriting. It does not complete the checking of their sources against each other. It does not complete an independent review of whether readers understand them. It does not give them scientific acceptance.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Edge AI and deployment](../observed-subthemes/edge-ai-and-deployment.md)

14 selected records in this theme. Start with [On-Demand Multi-Task Sparsity for Efficient Large-Model Deployment on Edge Devices](../observed-subthemes/edge-ai-and-deployment.md).

### [LLM systems and runtime](../observed-subthemes/llm-systems-and-runtime.md)

10 selected records in this theme. Start with [An Efficient Heterogeneous Co-Design for Fine-Tuning on a Single GPU](../observed-subthemes/llm-systems-and-runtime.md).

### [Multimedia and edge systems](../observed-subthemes/multimedia-and-edge-systems.md)

9 selected records in this theme. Start with [PEL: A 4K@120FPS Palette-Based Enhancement Layer Validated with JPEG XS Achieving 18.13% Bdrate Reduction](../observed-subthemes/multimedia-and-edge-systems.md).

### [Distributed and disaggregated systems](../observed-subthemes/distributed-and-disaggregated-systems.md)

7 selected records in this theme. Start with [Adahuff-GNN: A Convergency-Aware Adaptive Huffman Compression for Communication Reduction in Distributed GNN Training](../observed-subthemes/distributed-and-disaggregated-systems.md).

### [Robotics and edge AI](../observed-subthemes/robotics-and-edge-ai.md)

7 selected records in this theme. Start with [SpRDA: An Efficient Sparse Accelerator for Robotics Diffusion Model](../observed-subthemes/robotics-and-edge-ai.md).

### [Edge embedded and mobile systems](../observed-subthemes/edge-embedded-and-mobile-systems.md)

6 selected records in this theme. Start with [Pegasus: Personalized and Communication-Efficient Mixture-of-Experts System for Distributed Edge LLM Inference](../observed-subthemes/edge-embedded-and-mobile-systems.md).

### [Datacenter and cloud systems](../observed-subthemes/datacenter-and-cloud-systems.md)

5 selected records in this theme. Start with [eLLM: Elastic Memory Management Framework for Efficient LLM Serving](../observed-subthemes/datacenter-and-cloud-systems.md).

### [Embedded and edge systems](../observed-subthemes/embedded-and-edge-systems.md)

4 selected records in this theme. Start with [Celestialeye: A Synergistic CPU-FPGA Engine for Accurate Frequency Measurement in High-Speed Data Streams](../observed-subthemes/embedded-and-edge-systems.md).

### [Real time and networked systems](../observed-subthemes/real-time-and-networked-systems.md)

3 selected records in this theme. Start with [Per Flow Asynchronous Traffic Shaping in Time Sensitive Networking](../observed-subthemes/real-time-and-networked-systems.md).

### [Biochips and specialized systems](../observed-subthemes/biochips-and-specialized-systems.md)

2 selected records in this theme. Start with [Lipcon: A Physics-Aware Spatially Resolved Light Penetration Compensation Method for Low-Cost 3D-Printed Microfluidics](../observed-subthemes/biochips-and-specialized-systems.md).

### [Bioinformatics and scientific computing](../observed-subthemes/bioinformatics-and-scientific-computing.md)

1 selected records in this theme. Start with [Pangaea: A Unified Memory-Efficient Accelerator for Pangenome Chaining and Alignment](../observed-subthemes/bioinformatics-and-scientific-computing.md).

### [Confidential and trusted computing](../observed-subthemes/confidential-and-trusted-computing.md)

1 selected records in this theme. Start with [Towards Practical Live Migration for Heterogeneous Confidential Virtual Machines](../observed-subthemes/confidential-and-trusted-computing.md).

### [Scientific and engineering computing](../observed-subthemes/scientific-and-engineering-computing.md)

1 selected records in this theme. Start with [A Levelized Load-Balanced and Structure-Adaptive GPU LU Factorization Method for Circuit Simulation](../observed-subthemes/scientific-and-engineering-computing.md).

### [Signal processing and sensing](../observed-subthemes/signal-processing-and-sensing.md)

1 selected records in this theme. Start with [Accelerating AI+SAR Applications Through Enhanced Graph Optimization](../observed-subthemes/signal-processing-and-sensing.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [Galaxydit: Efficient Video Generation with Guidance Alignment and Adaptive Proxy in Diffusion Transformers](../observed-subthemes/multimedia-and-edge-systems.md#paper-dac-2026-research999) — DAC 2026.
- [Procyon: Promoting Fine-Grained Multi-Tenancy to Optimize Sparse Streaming Accelerators](../observed-subthemes/distributed-and-disaggregated-systems.md#paper-dac-2026-research986) — DAC 2026.
- [GreenLLM: SLO-Aware Dynamic Frequency Scaling for Energy-Efficient LLM Serving](../observed-subthemes/datacenter-and-cloud-systems.md#paper-dac-2026-research976) — DAC 2026.
- [Energyhdc: Intermittent Hyperdimensional Inference on Energy-Harvesting IoT](../observed-subthemes/embedded-and-edge-systems.md#paper-dac-2026-research962) — DAC 2026.
- [Timing-Driven Scheduling and Placement Under Pressure-Path Interference for Fully Programmable Valve Array Biochips](../observed-subthemes/biochips-and-specialized-systems.md#paper-dac-2026-research959) — DAC 2026.
- [Deltasight: Architecting Efficient Video AIoT Systems via Cross-Stage Consistent Redundancy Elimination](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research952) — DAC 2026.
- [Adaptive Spiking Neural Networks for Real-Time Multi-Object Detection Tasks](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research920) — DAC 2026.
- [Semcom: Semantic-Enhanced On-Board Satellite Image Compression at Ultra-Low Bitrates](../observed-subthemes/embedded-and-edge-systems.md#paper-dac-2026-research791) — DAC 2026.
- [sMoE: Elastic MoE-Based Inference with Serverless Computing via Fine-Grained Expert Scaling](../observed-subthemes/datacenter-and-cloud-systems.md#paper-dac-2026-research734) — DAC 2026.
- [LiveVLM: Efficient Online Video Understanding via Streaming-Oriented KV Cache and Retrieval](../observed-subthemes/multimedia-and-edge-systems.md#paper-dac-2026-research670) — DAC 2026.
- [Faster-MoA: Low-Latency Tree-Structured MoA Serving with Early Exit and Agent-Aware Prefill-Decode Overlap](../observed-subthemes/llm-systems-and-runtime.md#paper-dac-2026-research628) — DAC 2026.
- [Amoeba: Runtime Tensor Parallel Transformation for LLM Inference Services](../observed-subthemes/llm-systems-and-runtime.md#paper-dac-2026-research538) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
