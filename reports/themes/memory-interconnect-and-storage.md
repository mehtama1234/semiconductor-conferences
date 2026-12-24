# Memory, interconnect, and storage

This article explains the subject first. Then it links to the 85 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## Capacity, bandwidth and latency are three different limits

A computation reads inputs and writes outputs. Those values take up space in memory or storage. The space is measured in bytes. A byte is a small, fixed unit of data.

- **Capacity** is how many bytes can be held.
- **Bandwidth** is how many bytes can be moved per second.
- **Latency** is the wait between asking for a value and getting it.

Enough capacity does not guarantee a fast transfer. High bandwidth does not guarantee a short wait for one request.

## The time to move the data is a lower limit on how long a job takes

> **The rule.** A job must move **B** bytes. Its connection sustains **W** bytes per second. The transfers alone take at least **B ÷ W** seconds, however fast the arithmetic is.

This simple lower limit assumes the job really gets the stated bandwidth. Several things can make the job slower. Other requests can share the connection. The protocol, which is the set of rules each transfer follows, adds its own work. Dependencies can force waits: a dependency means one step must wait for the result of an earlier step.

A value can be kept in memory close to the part of the chip that will use it next. This can reduce transfers. But this nearby memory is small. So keeping one value there may force another useful value out of it.

## The subthemes change where data is kept, where computation happens, or how parts are connected

- **Memory hierarchy** work decides which values are kept in faster or slower memory. A memory hierarchy is the set of memories in a system, from faster ones to slower ones.
- **Near-memory or processing-in-memory** work moves some computation closer to the stored data.
- **Interconnect** work changes the paths that carry data between components.
- **Storage** work must also ask whether a value survives power loss and whether updates stay consistent.

Each kind of change can remove one transfer but add other work elsewhere: scheduling, copying or coordination.

## A fair test measures the whole job, including the time to move the data

1. Measure the whole job, including placing data and migrating it, which means moving it from one memory to another.
2. Vary whether the input fits in each memory, and how many other jobs share the connection.
3. Approximate search returns answers that are close to the best answer but not always exact. For approximate search, hold answer quality fixed. A service is a program that answers requests. For a service, measure slow requests as well as the average.

Fewer remote bytes is useful evidence about one cost. Remote bytes are bytes fetched from a memory that is farther away. The final claim needs completion time or energy under the full conditions.

## A single read passes through several steps, and each step can take time

A read is a request for one stored value. It passes through several steps, and each one can cost time. Knowing these steps comes before comparing memory systems.

A program asks for a value by its **address**, the number that names a storage location. Then:

1. The system checks that the access is allowed, and finds where the current value is stored.
2. A cache is a small, fast memory that holds copies of values. A nearby cached copy may answer the request. Otherwise the request is sent to another memory or storage device.
3. The returned bytes must reach the right consumer, which is the part of the program that uses them.
4. A dependent operation cannot use them before they arrive.

Address translation turns the address the program uses into a physical location. Address translation, queueing, routing, fetching, checking and signalling completion can each take time. Steps for independent requests can happen at the same time. A dependent request needs the result of an earlier request. Its steps cannot freely run at the same time as the steps it waits for. Storing the bytes in a different place changes the physical route they travel. It also changes the work done along that route.

**Be careful:** the examples below are teaching calculations, not measurements of the linked papers. The paper links lead to individual explanations with source locations and evidence limits. This summary connects the mechanisms to each other. It does not show that a design combining them works.

## Capacity, latency, and bandwidth each answer a different question

Each of the three limits answers a different question.

| Limit | The question it answers |
| --- | --- |
| Capacity | Can the needed data stay in memory the whole time? |
| Latency | How long does one request wait? |
| Bandwidth | How much data can cross an interface per second? |

A system can have more than enough capacity and fast links, and still be slow. A chain of small reads, where each read waits for the one before, is enough to make it slow.

> **Worked example.** One request fetches 64 bytes and takes 100 nanoseconds.
>
> - If each request must wait for the previous value, at most ten million requests finish per second.
> - That is 10 million × 64 = **640 million useful bytes per second**.
> - A connection with a nominal 20-billion-byte-per-second rate does not change this limit. Nominal means the rate stated for the connection.
> - Independent requests can be in progress at the same time. With these sizes and this latency, an idealized model needs at least **32 requests in flight**, which means in progress at once. That is the minimum to sustain 20 billion bytes per second.

Protocol traffic, queueing and implementation limits can raise that number. They can also stop the rate from being reached.

A pointer walk is a chain of reads in which each read gives the address of the next one. So one sequential pointer walk cannot show the bandwidth a parallel matrix workload gets. Also, a benchmark that makes large transfers cannot show the response time for small reads. The experiment must match both the access size and how independent the requests are.

### More capacity can help even when each new access is slower

Adding slower memory can do better than the real alternatives. It cannot change the arithmetic limit set by capacity.

A service must keep 300 GB of data, but local memory holds 240 GB. Each of its options has a different cost:

- add slower memory;
- fetch missing data from storage;
- compress data;
- recompute some values;
- use more machines.

The fair comparison is against the real alternative, not an imaginary system with unlimited fast memory.

> **Worked example.** Local memory holds 240 GB.
>
> - If 180 GB is actively used, ideal placement keeps it all local.
> - If 280 GB becomes active, at least 280 − 240 = **40 GB** cannot be local at once.

No better predictor removes that shortfall. A predictor can only choose which accesses take the extra cost, and when data moves.

[Vistara's manuscript-backed explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-045) separates two experiments:

- adding capacity;
- replacing local memory, at fixed total capacity.

The second experiment reveals regressions in access cost that the first experiment can hide. A regression is a result that is worse than before. Its discussion also keeps a reported regression in throughput, which is the amount of work done per second. It also keeps inconsistencies in the paper's tables that are not resolved.

**Be careful:** this is stronger evidence than a claim that all addressable memory acts like local memory. It is not a result that holds for every service.

## Moving data costs time first and saves time only later

Moving data saves time overall only if enough later accesses benefit from the move.

A **placement policy** chooses where data should be stored. Here, **migration** is the work of moving it while keeping its contents and accesses correct. Copying bytes is only part of that. A page is a fixed-size block of memory. Readers and writers must never see a page that is only partly moved. They must also never update a copy that is about to be discarded.

> **Worked example (illustrative).** Moving a page costs 10 microseconds. Each later access saves 100 nanoseconds.
>
> - Break-even: 10,000 nanoseconds ÷ 100 = **100 qualifying accesses**.
> - Fewer accesses lose time, under this simple accounting.

Several things can make the result worse. Contention is other work competing for the same resources. Tracking is the work of recording accesses. Moving data can force useful data out of fast memory. And the data may later have to move back. A tier is one level of memory. Count only accesses that would really have reached the slower tier. Do not count accesses that a processor cache already answers.

A policy based on past accesses predicts future benefit. It does not know that benefit in advance. A sudden change in active data can cause repeated moves. So measure:

- correct and incorrect placement decisions;
- migration traffic;
- how long the policy takes to adapt.

[Ctxmem](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-dac-2026-research1028) works on a related choice. The choice is between handling in software and movement done on the device side. Its description does not establish the full implementation. Asynchronous handling means the processor does not stop to wait for the work to finish. It can free the processor for other tasks. The original consumer still waits for its data.

**Be careful:** asynchronous handling is not permission to read data that is not there yet, or to skip access checks.

## Compression saves space but adds a decoding step before a value can be used

Compression stores data in fewer bytes. Decoding then becomes a required step before each value can be used.

Compressed storage can shrink a value, but the next computation may need it in decoded form. So the computation must wait for the decoder to finish. Random access means reading any value directly, without reading the values before it. It may need metadata, which is extra stored information, to mark where valid decoding can start. Data can be stored in blocks that each decode on their own. This shortens the wait, but the data is compressed less well.

> **Worked example.** An 80-GB device holds 30 GB of weights and 10 GB of fixed workspace. Each admitted request needs 1 GB of state. State is the data a request keeps while it runs.
>
> - Room for requests: 80 − 30 − 10 = **40 requests**.
> - Shrink the weights to 20 GB: 80 − 20 − 10 = **50 requests**.
> - That is 25% more requests, not the one-third cut in weight bytes.

Longer requests, extra workspace or allocator overhead change this bound. The allocator is the part of the system that hands out memory.

More capacity does not decide response time. More requests at once can raise the total work done per second. At the same time, each request can wait longer. Lossless compression means the original data can be recovered exactly. [The lossless-weight-compression explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-008) keeps exactly this distinction in the serving results recovered from the paper. It also notes a conflicting batch count in the manuscript. A batch is a group of requests processed together. It also keeps whole-model serving results separate from a single-projection comparison.

This connects memory design to [architecture and accelerators](architecture-and-accelerators.md). Operands are the values that an arithmetic operation works on. A smaller format helps only if the machine can deliver usable operands fast enough. The operands must also have the required numerical behavior.

**Be careful:** exact decoding proves the encoded values are recovered. It does not prove an earlier quantization step was correct, or that every application metric improves. Quantization is a step that stores numbers with less precision.

## An interconnect must let every request finish, not only move bits quickly

Faster links cannot fix a design in which requests wait for each other forever.

An **interconnect** carries requests and responses between components. A buffer is a limited storage space. Buffers hold work waiting for its next step. If requests fill every buffer, responses cannot get space. Then generating requests faster makes things worse.

> **Example of a dependency cycle (abstract).**
>
> - Operation A holds resource X and waits for Y.
> - Operation B holds Y and waits for X.
> - Neither can finish or release its resource. More link bandwidth does not help.

A design needs rules that prevent the cycle, or rules that guarantee the cycle can be broken. The rules must cover every supported mix of traffic, not just one isolated one-way transfer.

[OpenSUN's explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-dac-2026-research1061) records a specific warning from its artifact documentation. The artifact is the code and data released with the paper. The warning is about high-throughput mutual host-memory access. That warning is not a failure that was reproduced here. The abstract cycle above is not a reconstruction of the warning's internal cause. It is still a reason to remember which kinds of traffic the platform supports when reading about it.

Being able to reach memory by its address does not answer two further questions:

- **Coherence:** are cached copies of one location handled consistently?
- **Ordering:** which orders of observations across operations are allowed?

A ready flag is a stored value that says the data is complete. A writer that stores data, then sets a ready flag, needs the right synchronization contract. A synchronization contract is the agreed set of rules about the order in which writes become visible. Only then can a reader trust the flag as proof the data is complete. Physical connectivity alone does not give that proof.

## A durable update must still be correct after a failure

A durable update must meet a stronger requirement than a successful read. After a failure, recovery must produce an allowed state.

A successful read means the consumer got the required value under the access rules. A durable update must also survive a specified failure. A volatile cache loses its contents when power is lost. Data held there may be visible now, and gone after power loss.

> **Example (conceptual, not taken from a paper in this sample)**. An update changes a stored record and an index pointing to it.
>
> - If the index survives a crash but the record does not, recovery finds a pointer to incomplete data.
> - If the record survives but the index does not, recovery needs a defined way to handle the unreferenced record.

So the system must specify ordering, all-or-nothing (atomic) updates, and recovery rules. Faster writes alone cannot provide them.

**Error correction** answers another question. Can damaged encoded data be detected or rebuilt? The answer holds only within a stated fault model, which is a list of the kinds of damage the method is built to handle. [Cerberus](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-004) and [CLUE-ECC](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-dac-2026-research676) explain why code boundaries and fault location matter.

**Be careful:** correcting some bit errors does not make a multi-write transaction atomic or durable. And a recoverable update protocol does not prove protection against every physical fault.

Persistence means that data survives a crash or power loss. The chapter historically named "memory hierarchy and persistence" includes several mechanisms that are not about surviving crashes. Its title is only a label for finding papers. It is not evidence that every paper in it addresses persistence. The work of settling how papers are sorted into chapters is still open.

## Every memory change has a benefit and a cost, and both must stay in the report

Every memory fix has a benefit. It also has a cost that the report must keep showing.

| Proposed change | Possible benefit | Cost or obligation that must remain visible |
| --- | --- | --- |
| Add a slower memory tier | Keep more data in memory and avoid storage accesses or additional machines | Active-set capacity, placement mistakes, migration, response-time limits |
| Compress stored values | Free capacity and reduce selected transfers | Decoding, metadata, access granularity, quality boundary |
| Move computation or fault handling toward data | Reduce host work or traffic over one interface | Remaining consumer wait, permissions, completion visibility, new speed limits in the device |
| Increase concurrent communication | Overlap independent waits | Buffer capacity, congestion, fairness, and guaranteed progress |
| Add recovery or correction mechanisms | Survive specified failures | Protected boundary, redundancy, update ordering, unsupported faults |

These fixes are not independent. So their reported ratios cannot be multiplied together:

- Compression can change which pages are used most often, and what migration costs.
- Migration uses the same links as application requests.
- More requests at once can overlap their waiting times, until the queues fill up.
- Recovery metadata can add writes and ordering rules that a bandwidth benchmark leaves out.

## Three long-term hypotheses to test, and what would weaken each

A hypothesis is an idea that has not yet been tested. Three hypotheses are worth testing. Each row names a result that would weaken it.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Usable capacity becomes a joint property of devices and system software, as the kinds of memory locations become more varied | Do matched systems keep needing placement, migration and admission changes to use device capacity? | Simple static placement does as well, without real restrictions |
| Representation and placement should be judged together for capacity-limited services | Compare compression alone, placement alone, and both, counting decoding and movement | One fix already removes the limit, or coordination costs erase the combined gain |
| Average transfer efficiency is not enough when systems share memory | Measure each application's completed work and slow-request latency under competing traffic | Realistic sharing causes no material interference, or existing isolation meets every service requirement |

A device can expose bytes that an application cannot use safely or efficiently under its allocation and service rules. That is the reason behind the first row.

These are interpretations to test. They are not demonstrated ISCA–DAC–ICCAD trends. An account that compares conferences must first match workloads, source depth, comparison conditions and edition coverage. Only then can it infer change over time. Source depth is how much of each paper's source was read. Edition coverage is which yearly editions of each conference are included.

**Be careful:** the current selected sample and missing sources do not support a conference ranking. They also do not support a claim of historical growth.

The expanded [memory hierarchy chapter](../observed-subthemes/memory-hierarchy-and-persistence.md) gives more detailed explanations for fourteen records. Other memory, storage and interconnect subthemes below still need fuller explanations and recovery of their sources. This overview does not replace that work. It also does not replace independent review of the science and of how easy the text is to understand.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Data movement and locality](../observed-subthemes/data-movement-and-locality.md)

34 selected records in this theme. Start with [Marlin: I/O-Efficient Prefix KV Cache Retrieval for Long-Prefix LLM Serving](../observed-subthemes/data-movement-and-locality.md).

### [Memory hierarchy and persistence](../observed-subthemes/memory-hierarchy-and-persistence.md)

14 selected records in this theme. Start with [HybriMoE: Hybrid CPU-GPU Scheduling and Cache Management for Efficient MoE Inference](../observed-subthemes/memory-hierarchy-and-persistence.md).

### [Storage and data movement](../observed-subthemes/storage-and-data-movement.md)

14 selected records in this theme. Start with [HDDB: Efficient In-Storage SQL Database Search Using Hyperdimensional Computing on Ferroelectric NAND Flash](../observed-subthemes/storage-and-data-movement.md).

### [Memory compute and reliability](../observed-subthemes/memory-compute-and-reliability.md)

10 selected records in this theme. Start with [DRCA: Reliable Bitwise Logic in DRAM via Dual-Rail Compute and Access](../observed-subthemes/memory-compute-and-reliability.md).

### [Processing in memory and memory centric compute](../observed-subthemes/processing-in-memory-and-memory-centric-compute.md)

4 selected records in this theme. Start with [Freebit: Unleashing the Performance Potential of Low-Bit LLMs Through PIM](../observed-subthemes/processing-in-memory-and-memory-centric-compute.md).

### [Memory and data movement](../observed-subthemes/memory-and-data-movement.md)

3 selected records in this theme. Start with [Toki: Profiling HBM Performance on FPGA Systems with RISC-V Soft Cores and PCIe Host DMA Traffic](../observed-subthemes/memory-and-data-movement.md).

### [Storage and memory systems](../observed-subthemes/storage-and-memory-systems.md)

3 selected records in this theme. Start with [From Block to Range: Rethinking the Fundamental Unit of Log-Structured File Systems for ZNS SSDs](../observed-subthemes/storage-and-memory-systems.md).

### [Chiplet and on chip interconnect](../observed-subthemes/chiplet-and-on-chip-interconnect.md)

2 selected records in this theme. Start with [C2C-Explorer: An Exploration Framework for Chip-to-Chip Interconnect Architectures in LLM Cloud Computing Systems](../observed-subthemes/chiplet-and-on-chip-interconnect.md).

### [Interconnect and networking](../observed-subthemes/interconnect-and-networking.md)

1 selected records in this theme. Start with [Credix: A Credit-Driven Distributed Buffer Management for Large-Scale Switching Chips](../observed-subthemes/interconnect-and-networking.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [DisDP: Disaggregating Compute, Network, and Storage for Model-Sharded Data-Parallel Training](../observed-subthemes/data-movement-and-locality.md#paper-isca-2026-program-155) — ISCA 2026.
- [Vistara: Making CXL Real—Full Path from ASIC Design and OS Support to Hyperscale Deployment](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-045) — ISCA 2026.
- [A Silicon-Proven Unified Low-Latency CXL Controller and Port-Based Routing Switch for Memory-Centric Fabrics](../observed-subthemes/chiplet-and-on-chip-interconnect.md#paper-isca-2026-program-044) — ISCA 2026.
- [Approaching Shannon Bound with Lossless LLM Weight Compression](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-008) — ISCA 2026.
- [WILL: Write Invalidation Skipping for QLC NAND by Leveraging Data Lifespan and Latency Awareness](../observed-subthemes/storage-and-memory-systems.md#paper-dac-2026-research931) — DAC 2026.
- [Credix: A Credit-Driven Distributed Buffer Management for Large-Scale Switching Chips](../observed-subthemes/interconnect-and-networking.md#paper-dac-2026-research837) — DAC 2026.
- [Prism: Reducing Arithmetic for High-Recall Approximate Nearest Neighbor Search on Processing-in-Memory](../observed-subthemes/memory-compute-and-reliability.md#paper-dac-2026-research796) — DAC 2026.
- [CQ-CiM: Hardware-Aware Embedding Shaping for Robust CiM-Based Retrieval](../observed-subthemes/processing-in-memory-and-memory-centric-compute.md#paper-dac-2026-research752) — DAC 2026.
- [GAIA: Glass-Aware I/O Middleware](../observed-subthemes/storage-and-data-movement.md#paper-iccad-2025-1144) — ICCAD 2025.
- [Cerberus: Cross-Layer ECC Co-Design for Robust and Efficient Memory Protection](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-004) — ISCA 2026.
- [COSM: A Cooperative Scheduling Framework for Concurrent PIM and CPU Execution on Mobile Devices](../observed-subthemes/data-movement-and-locality.md#paper-isca-2026-program-003) — ISCA 2026.
- [RAGNMP: Leveraging Elimination Tree to Accelerate RAG with Near-Memory Processing](../observed-subthemes/data-movement-and-locality.md#paper-dac-2026-research701) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
