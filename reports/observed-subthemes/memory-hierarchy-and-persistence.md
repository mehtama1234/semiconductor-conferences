# Memory hierarchy and persistence

This subject has 14 records in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [Memory interconnect and storage](../themes/memory-interconnect-and-storage.md)

## Why a system uses more than one kind of memory

This chapter's selected group contains 14 evidence records. All fourteen now have individual explanations, but source completeness varies and independent comprehension review remains open. Description-backed mechanisms are not promoted to verified implementations. HybriMoE is a DAC 2025 comparison case, not a DAC 2026 paper.

A computation needs values at different times and frequencies. Some values are reused many times within a short interval. Others occupy a large amount of space but are rarely accessed. Providing the fastest possible storage for every value is constrained by physical area, cost, and power. It is also constrained by how storage connects to the processor.

A memory hierarchy places some data in smaller, faster storage and other data in larger or slower storage. The benefit depends on choosing the right values for the fast part. A large fast memory with poor placement can still spend time waiting for data that resides elsewhere.

### Follow a request before assigning a performance number

An operation needs a value at a particular time. If that value is already accessible where the operation executes, it can proceed once the local access completes. Otherwise, the system must obtain the value from another location or move the computation to a location that has it. Either choice has a cost. Reading memory, transferring between devices, and executing arithmetic are different stages.

Latency is the time one request takes to finish. Bandwidth is the rate at which data can be moved over an interval. A transfer can have a large fixed starting delay but a high sustained rate once moving. A useful first approximation for an isolated transfer is `start delay + bytes / transfer rate`. It omits contention and software overhead, so it is a model to check, not a universal timing guarantee.

For an illustrative 8-megabyte transfer at 16 gigabytes per second, using decimal units, the data-movement term is 0.5 milliseconds. Suppose the operation that needs it takes 0.1 milliseconds on the destination device. Transferring and then computing costs at least 0.6 milliseconds before other overheads. Faster arithmetic alone cannot remove the transfer. These numbers are not measurements of a paper's hardware.

The amount moved may exceed the amount immediately requested. A system can fetch a cache line, memory page, tensor, or entire expert weight array as its transfer unit. Larger units can reduce bookkeeping or support efficient transfers. However, they also move unused data when only a small portion is needed. The transfer unit is therefore part of the policy, not a detail to omit from a comparison.

## A cache is a prediction about reuse

A cache keeps a copy of a value because the system expects to use it again. A hit means the requested value is present. A miss requires fetching it from another location. Fetching may also require choosing an existing cached value to discard, a decision called eviction.

The hit rate alone does not determine application performance. Missing a value on a dependency-critical path can matter more than missing a value whose transfer overlaps other work. A policy can also improve hit rate by fetching unnecessarily large amounts of data or by delaying another application's requests. Count the resulting movement and waiting time.

Suppose one policy has 90 hits in 100 requests. Each of its ten misses causes ten units of unavoidable waiting. Another has only 80 hits, but its twenty misses each cause one unit of waiting. Their miss-related waiting totals are 100 and 20 units respectively. This constructed example omits hit costs and overlapping work to isolate the point. The higher hit rate need not mean lower execution time. A real comparison must account for those omitted costs as well.

## Moving a value should repay its cost

Memory tiering assigns data to storage with different capacity and access costs. Moving a value to the faster tier incurs a transfer and may displace another value. Promotion helps only when later accesses save enough time or energy to justify those costs.

Prefetching starts a transfer before the application requests the value. A correct early prediction can hide the wait. A wrong or late prediction uses bandwidth and space without supplying the intended benefit. The useful question is therefore when the prediction becomes available and what it costs to act on it. It is also whether the value is still needed when it arrives.

If promotion costs 12 units and each later access saves two units, six accesses only recover the transfer cost. More than six are required for a strict benefit under that simplified model. Evicting another useful item or competing with foreground traffic raises the break-even point. Counting predicted future accesses without considering when they occur can also overstate the benefit. The data must arrive before those accesses to help them.

The working set is the collection of data needed during the interval being considered. A policy tuned to a working set that fits in fast storage may behave very differently just beyond that capacity. At that point, repeatedly bringing one item in can repeatedly remove another item that is about to be used. Testing only one size can conceal this change in behavior.

<span id="explanation-dac-2025-research1019"></span>

## HybriMoE connects model behavior to cache decisions

### Why selecting fewer experts does not make all their weights disappear

A mixture-of-experts layer contains several learned functions called experts. A routing function selects which ones process an input and how their outputs contribute to the result. The model can therefore use only part of its total parameters for one input. It still needs access to every expert that routing might select later.

Weights are the stored numerical parameters of these functions. Activations are the intermediate values being processed. Moving an expert's weights and moving its input activations are different operations, often with very different data sizes. A system short of GPU memory can keep some experts in CPU-accessible memory. It must then decide what to do when they are selected.

Three decisions follow. One is which weights to retain on the GPU. Another is which future weights to transfer early. The last is where to execute the currently selected work. They influence one another. Caching an expert changes the cost of executing it on the GPU. Deciding to compute it on the CPU can eliminate the need to transfer its weights for that use.

### Compare complete routes, not processor labels

Return to the illustrative 8-megabyte expert whose transfer takes 0.5 milliseconds and GPU execution takes 0.1 milliseconds. Suppose CPU execution with the weights already available takes 0.4 milliseconds, including the required input/output handling for this example. For a single use, the CPU route finishes in 0.4 milliseconds while transfer-then-GPU takes at least 0.6. The GPU's arithmetic is faster, but that route is slower.

Now suppose the transferred weights remain cached and serve ten otherwise equivalent uses. Ignoring overlap and additional costs, the GPU route takes `0.5 + 10×0.1 = 1.5` milliseconds, while ten CPU executions take 4 milliseconds. Reuse changes the decision. Neither route is always better merely because one processor has higher peak arithmetic throughput.

Real scheduling also depends on existing queues. A nominally faster device can be busy, while a slower one can begin immediately. Take independent CPU and GPU work that starts together. Completion is determined by the later finishing branch, not the sum of both execution times. Transfers required by GPU work must finish before that work can begin; overlap cannot violate the dependency.

### The paper's scheduling change

HybriMoE measures processing and transfer behavior during warmup. Its scheduling rules favor high-load cached experts on the GPU. They favor low-load uncached work on the CPU. They favor high-load uncached experts for transfer. It simulates CPU, GPU, and transfer timelines to choose an allocation. [Version-1 manuscript, Section IV-A–B and Figures 4–5](https://arxiv.org/html/2504.05897v1#S4.SS2).

The purpose of a timeline model is to estimate when the complete layer finishes. It is not to maximize how busy every device appears. Keeping the CPU busy with work that delays a more useful transfer or overloads memory access can hurt the objective. Likewise, sending everything to the GPU can leave it waiting for weights.

The model's estimates are assumptions that need checking under execution. Warmup under an idle system can mispredict a loaded system. Expert size, number of inputs assigned to an expert, CPU memory behavior, and competing transfers can change timing. A scheduling heuristic that works well on measured cases is not an unrestricted proof of optimal scheduling across devices.

### Prefetching asks when a future miss would matter

The paper estimates the benefit of prospective expert prefetches through scheduling simulation and uses routing information to predict later-layer demand. Its score-aware cache retains experts using an updated priority. The priority is based on routing scores rather than only past access frequency or recency. [Section IV-C–D, Figure 6 and Equation 3](https://arxiv.org/html/2504.05897v1#S4.SS3).

A routing score is a model-generated indication used in selecting an expert. It is not the same measurement as how much time loading that expert will cost. A good prediction may have little performance value if the expert could run cheaply on an idle CPU. A less frequent miss can be more important if it would delay all later work. This is why predictive accuracy, cache hit rate, and total saved time are distinct evaluation quantities.

Prefetching too early can occupy scarce GPU memory for too long. Prefetching too late leaves the transfer on the waiting path. An incorrect prediction can consume the link while urgently required data waits. The correct baseline must therefore charge for unused prefetches and any useful weights they displace.

### Prompt processing and token generation have different work patterns

Prompt processing, often called prefill, processes the supplied input tokens before the first output token is produced. A token is a unit of the model's input or output representation, often corresponding to a word fragment or punctuation. Subsequent decoding generates output incrementally, so later work can depend on earlier generated tokens.

Many prompt tokens can create a larger set of expert work than one incremental decoding step. The number of tokens assigned to each expert changes the amount of arithmetic performed for the same stored weights. Consequently, a placement decision that is efficient for one phase need not be efficient for the other.

Time to first token measures the initial wait. Time between tokens measures incremental output delay. A throughput number is another aggregation and must state the request and concurrency conditions. Combining an initial-latency speedup with a decoding-throughput gain into one universal speedup loses these distinctions.

### What was evaluated and what remains unresolved

The identified setup is an RTX A6000 and Xeon Gold 5220R using ten CPU cores. The reported averages against kTransformers are 1.33× first-token speedup and 1.70× decoding-throughput improvement. Cache-ratio variation is not a demonstration across different physical platforms. [Section VI-A–B, Figures 7–8](https://arxiv.org/html/2504.05897v1#S6).

The preserved assessment records three models and the tested input/cache configurations. It leaves repeat counts, concurrency settings, accuracy parity, aggregation weights, and exact software commits unresolved. [Primary condition assessment](../../dac/data/hybrimoe-primary-conditions-v1.json). It remains a selected-section assessment, not an independently reproduced experiment or confirmation of the final proceedings version.

A useful follow-up would hold model, numerical representation, input workload, and available memory constant while comparing the complete policies. Separate cache, prefetch, and scheduling effects; include warmup and policy-decision overhead; and measure slow requests as well as averages. Test changing expert demand and contention, not only stationary repeated inputs. The [paper evidence record](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2025-research1019) preserves the source conditions without making those missing tests disappear.

<span id="explanation-dac-2026-research2945"></span>

## RememTier: protect useful residency from competing access bursts

### Why a frequently touched page may still be a poor placement choice

A page is a unit in which a system can manage address translation, placement, or transfers. Its size and role must be specified for the particular implementation. A memory-tiering policy uses observations about accesses to decide which pages deserve scarce faster storage. A page that was accessed frequently in a short recent interval will not necessarily be used again.

Consider a small trace with fast storage for four pages. A main application repeatedly needs A, B, C, and D. An auxiliary task briefly accesses X, Y, Z, and W and then stops using them. Suppose the policy replaces all four main-application pages with the four auxiliary pages. The next main-application pass must then recover A through D. The newly admitted pages have displaced data with continuing reuse.

Admission means keeping a fetched page in the cache; replacement chooses which resident page to remove when space is needed. A least-recently-used policy removes the page whose last access occurred furthest in the past. With admission on every miss, the sequence `A B C D X Y Z W A B C D` produces twelve misses from an empty four-page cache. If the four known one-time auxiliary requests bypass the cache, the same sequence produces eight misses and four final hits. This is a constructed trace with perfect knowledge of which requests are one-time. It is not RememTier's algorithm or measured gain. Real policies must infer future reuse without that knowledge.

The challenge is therefore a prediction problem as well as a capacity problem. A policy that rejects every burst can harm a newly started application whose burst is the beginning of sustained work. A useful classifier must distinguish transient demand from continuing reuse early enough to avoid waste. It must do so without permanently excluding data that becomes important.

### What the recovered description proposes

DRAM, or dynamic random-access memory, holds working data while powered. Host memory here means memory belonging to the main computer. CXL, short for Compute Express Link, is a connection standard. It allows processors to communicate with attached devices, including devices containing memory. These names identify components and connections, not their measured access times. The separate CXL protocols are explained below.

RememTier assigns CXL DRAM as the fast tier for main applications while isolating auxiliary tasks in host memory. It adds a sparse-burst-resistant page-replacement policy and cacheable/streamed CXL.io accesses with data reordering. The description reports up to 35% lower execution time and over 60% lower swap-in latency. These are on mixed workloads including K-means, Radiosity, and ResNet50. [Official DAC description](https://63dac.conference-program.com/presentation/?id=RESEARCH2945&sess=sess169).

“Fast tier” is relative to the system and path being compared. This placement claim is not proof that attached CXL DRAM has lower isolated access latency than host DRAM. The proposed benefit can depend on reduced interference, allocation policy, or avoiding a still slower path. Those effects need measurement rather than inference from a tier's name.

Separating main and auxiliary allocations can protect residency, but it does not necessarily isolate every shared resource. The tasks may still share processor time, memory controllers, links, or software queues. Conversely, reserving capacity for one class of work can leave that capacity underused when the class is idle. A comparison must state both the priority policy and what happens to unused reservations.

### Large transfers trade per-request cost against unnecessary movement

A storage-backed path can pay an overhead for each request in addition to the time required to move its bytes. Combining nearby requests into a larger transfer can reduce the number of such overheads. But if most of the larger region is unused, it consumes bandwidth and memory capacity without corresponding useful work.

Take an illustrative 64 KiB transfer containing only one useful 4 KiB region. In this case, 16 times as many bytes move as the immediate request requires. If all sixteen 4 KiB regions are subsequently needed before eviction, the larger transfer can instead serve all of them. The same transfer size can therefore be wasteful for sparse accesses and useful for dense reuse. This arithmetic is not a reported RememTier block size.

Data reordering may seek to make accesses easier to service together. Correctness still requires the application to receive the specified values in an allowed order. A read-only rearrangement and reordering writes with synchronization requirements are different cases. The description does not disclose enough to establish which transformations the implementation permits.

### CXL names do not specify the complete access path

CXL includes distinct protocols: CXL.io supplies PCIe-like I/O semantics, CXL.cache supports caching semantics, and CXL.mem supports memory-access semantics. They must not be treated as interchangeable labels. [CXL Consortium protocol overview](https://computeexpresslink.org/webinars/memory-challenges-and-cxl-solutions-345/).

The description specifically names CXL.io; this writeup preserves that statement. It does not silently reinterpret the design as an ordinary CXL.mem expansion device. Establishing how its cacheable and streamed accesses work requires the actual request path, host mappings, device behavior, and software implementation. Whether a particular access is served by DRAM, an SSD-backed path, or a software-managed transfer also needs to be stated.

An SSD is a solid-state storage device. Its presence is not a persistence contract. Using storage that retains bits without power does not by itself guarantee recovery. An application may still be unable to recover its last completed update. A system can use that storage for paging while losing the information that maps addresses to stored pages. It can also leave some writes incomplete. Durable application updates require an ordering and recovery definition separate from tier-placement performance.

### Execution time and swap-in latency are different results

Swap-in latency concerns obtaining data from a lower storage layer when needed. Application execution time also includes computation, other memory accesses, scheduling, and any overlap between them. A large reduction in one type of wait need not cause an equally large application speedup.

Suppose a hypothetical application takes 100 seconds, including 20 seconds of unhidden swap-in waiting. Reducing only that waiting by 60% saves 12 seconds, leaving 88 seconds, or about 1.14× speedup. This example is not the paper's workload decomposition. It explains why the two reported percentages cannot be substituted for one another or multiplied into a combined gain.

“Up to” also identifies a best observed case under the reported comparison, not the expected improvement for a new workload. Reported improvement for the main task must be read alongside the effect on auxiliary tasks. A policy can improve a priority task while reducing aggregate throughput. Whether that is desirable depends on the declared service objective.

### What the full comparison still needs

Fresh title/name searching did not recover a matching manuscript. The [evidence record](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research2945) remains description-backed, with device generation, topology, capacities, page sizes, firmware, software path, and baseline tuning unresolved. No complete implementation or paper-specific classifier is reconstructed from the short description.

A useful experiment would hold device capacity and workload mix constant. It would then separate the effects of placement isolation, burst classification, access mode, and reordering. Include workloads with genuine sustained bursts as well as scans, and measure mistaken admissions and mistaken exclusions. Report per-task latency, total throughput, transferred bytes, migrations, and recovery after demand changes. This would test whether the policy recognizes useful reuse rather than merely favoring the benchmark's predefined main task.

<span id="explanation-dac-2026-research675"></span>

## SAEM: choose when to change expert placement

### Start with the computation, not the phrase “stage-aware”

A language model generates a sequence of tokens, the text units its tokenizer represents as numbers. During ordinary sequential decoding, the next token depends on the tokens already generated. A long answer therefore involves many successive model evaluations. Producing intermediate mathematical steps does not remove that dependency.

Within a mixture-of-experts layer, routing selects a few expert functions to process each token's numerical representation. Each selected function needs its trained weights. The function can execute where those weights reside, or the system can move the weights elsewhere. The routing decision and the placement decision answer different questions: which function must run, and where will it run? Moving an expert does not authorize replacing it with a different function.

Suppose consecutive portions of a generated answer repeatedly select similar experts. A memory policy could retain those experts across many decoding steps instead of reconsidering placement after every access. But the word “stage” needs an operational definition. A human division into derivation, checking, and conclusion is not automatically observable by the runtime. It is also not necessarily the division that best predicts memory demand.

### The recovered method and its version boundary

The recovered preprint explicitly extends DAC with additional detection detail, datasets, and an oracle analysis. [Version note, PDF p. 1](https://arxiv.org/pdf/2608.21614v1#page=1).

Its detector matches model-calibrated textual cues. At boundaries, completed-stage expert counts rank replacements within fixed per-layer GPU slots. Transfers overlap computation; CPU execution and per-layer token repacking complement placement. [Method, PDF pp. 4–6](https://arxiv.org/pdf/2608.21614v1#page=4). The [updated evidence record](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research675) gives the recovered setup and distinguishes the two reported throughput averages. Its previous description-only record remains available for provenance.

The following examples derive the consequences of these choices. They are not reconstructed SAEM traces or measured timings. They are also not claims that its detector produces a faithful account of a model's internal reasoning.

### A boundary is a trigger, not knowledge of the future

Consider a hypothetical layer with four experts A, B, C, and D and room for two on the GPU. During one completed interval, 100 single-expert requests selected them 45, 35, 15, and 5 times. Retaining A and B would have served 80 of those requests locally. That is a statement about the past, not yet a prediction score.

If the next interval has counts 40, 40, 10, and 10, the same choice serves 80 of its 100 requests. If instead its counts are 5, 5, 45, and 45, it serves only ten. A perfect detector of interval boundaries cannot fix this second case: the previous interval simply predicts the next one poorly. The policy needs both useful update timing and useful demand information.

This also explains why “experts are stable within a stage” is insufficient by itself. Stability within the completed stage makes its measured counts less noisy. Successful placement for the next stage additionally requires similarity across the boundary, or another predictor of the change. A stage could be internally consistent and still be followed by a completely different demand pattern.

A text marker has its own failure modes. The same phrase can appear without a meaningful change in expert demand; a demand change can occur without that phrase. The first case may cause unnecessary updates. The second may leave an unsuitable placement unchanged. A phrase-based policy should therefore be tested against actual routing demand, not accepted because the phrase seems linguistically reasonable.

### Updating less often trades overhead for delayed adaptation

Imagine that one placement decision takes 20 microseconds of unavoidable processing time. Repeating it after each of 200 generated tokens costs four milliseconds. Doing it once for the whole interval costs 0.02 milliseconds, saving 3.98 milliseconds. This is an illustrative accounting model with no overlap.

Now suppose delaying adaptation causes eight additional misses, each adding one millisecond of unhidden waiting. That eight-millisecond penalty is larger than the decision-time saving. Fewer updates are beneficial only when the avoided bookkeeping and movement exceed the cost of stale placement. A long interval can make bookkeeping cheap per token while allowing a wrong decision to persist for longer.

Transfers introduce a further deadline. Suppose a required transfer takes two milliseconds and can start only 0.5 milliseconds before the expert is needed. Then at least 1.5 milliseconds remains exposed under this isolated model. Calling a transfer asynchronous means other work may proceed while it runs. It does not guarantee that the transfer finishes soon enough. The next operation must still wait for valid weights.

### Group ready work without changing token dependencies

Repacking changes the organization of work already available at a layer. It cannot safely collect a future token from the same sequence before the preceding token has been generated. The distinction matters because a large group of independent requests offers grouping opportunities that one sequential request may not.

For a constructed batch of three ready token representations, let routing select the following expert pairs:

| Ready token | Selected experts | Where its contributions must return |
|---|---|---|
| u | A and B | Output slot u |
| v | B and C | Output slot v |
| w | A and C | Output slot w |

The runtime can form input groups `A: [u, w]`, `B: [u, v]`, and `C: [v, w]`. Each expert processes its group. The runtime must then return each result to the correct token and combine it using the prescribed routing weights. Token u still requires contributions from A and B; grouping does not reduce six required token–expert evaluations to three.

What can decrease is repeated launch and data-indexing overhead. A kernel launch starts a piece of GPU work. Very small jobs can spend a substantial fraction of time getting started. Grouping can replace several small launches with fewer larger ones. However, constructing groups, moving representations, and restoring output order also take time and temporary memory. The complete comparison includes all those steps.

For example, suppose the two contributions for u are numerical values 2 and 6 with routing weights 0.25 and 0.75. Its combined value is `0.25 × 2 + 0.75 × 6 = 5`. An incorrect output mapping that substitutes v's contribution changes the model computation even if every expert ran quickly. Correct indexing and combination are part of the method's obligations, not optional postprocessing.

### CPU execution can avoid weight movement without eliminating communication

Running an expert on the CPU can leave its large weight array in host memory. The token representations and results may still have to move between devices. The comparison is the complete CPU route against the complete GPU route, including waiting and synchronization. It is not CPU arithmetic time against GPU arithmetic time alone.

Suppose the CPU route takes 0.6 milliseconds including input and output transfers. Suppose moving the weights and executing on the GPU takes 1.2 milliseconds for the same request. CPU execution saves 0.6 milliseconds in isolation. But suppose the CPU has two milliseconds of queued work. Its effective completion time becomes 2.6 milliseconds, and that preference reverses. These numbers illustrate a scheduling dependency, not the paper's hardware.

A token requiring results from both devices cannot advance until both are ready. Suppose one branch finishes in 0.2 milliseconds and another in 0.8. Their combined result is unavailable before 0.8, even when the branches overlap fully. Improving a branch that already finishes early may not improve the layer's completion time.

### What a controlled comparison would establish

The first question is whether the same required work is completed. Keep model weights, routing, prompts, output limits, and quality criteria explicit. Then compare placement policies under the same available memory and device resources. A reduced expert cache is not by itself a measurement of total memory. Other weights, saved attention state, temporary grouping space, and transfer buffers also occupy storage.

Next separate three questions. Does the boundary signal identify a useful time to update? Do past counts predict future demand? Does the selected placement reduce total runtime after all movement and processing costs? A good score on one question does not answer the other two. Remove or vary each mechanism while preserving the other resources to identify its actual contribution.

A diagnostic policy with advance knowledge of future requests can estimate how much a predictor might improve. It is not deployable, and it is not automatically the fastest possible system. It may retain the same update schedule and placement restrictions. It may optimize a cache statistic rather than total completion time. Comparing such policies on the same prerecorded sequence isolates placement effects. Evaluating freely generated answers is separately necessary for deployment claims.

Calibration uses example workloads to choose policy settings before deployment. A comparison on similar workloads asks whether those settings are useful under matching conditions. A held-out workload asks whether that usefulness transfers. Neither setting alone establishes long-term stability across new model versions, languages, prompting styles, or traffic mixtures. Report calibration cost and its reuse period, not just steady-state tokens per second.

### How SAEM changes the question raised by HybriMoE

The comparison in this chapter suggests three separable decisions. These are which work must execute, where it should execute, and when placement should change. The first is part of the model's required computation; the latter two are runtime choices. This is a conceptual synthesis, not a measured ranking between papers.

A useful next experiment would hold the execution backend and model constant while exchanging the placement-update rule. It would then measure transfer volume, queue delays, end-to-end throughput, and answer quality. Otherwise, gains from better grouping or CPU execution could be mistaken for gains from better boundary detection. A durable research insight would identify the demand conditions under which each update rule helps. It would not merely conclude that using model structure is beneficial.

<span id="explanation-dac-2026-research461"></span>

## MoE-Balance: schedule for completion time, not equal task counts

### The same required expert work can finish at different times

A CPU and a GPU are different processors with different execution and memory costs. Assigning half the experts to each does not imply that they finish together. An expert's time also depends on how many token representations it processes and whether its weights are already accessible. It also depends on which earlier operations occupy the processor or transfer connection.

The immediate objective for a layer is to produce all required outputs. If several expert outputs must be combined, the next dependent operation waits for the last required contribution. An early-finishing processor can therefore be idle even though another processor still has substantial work. That waiting is a symptom to explain, not proof that moving any available task to the idle processor will help.

The official description proposes a dynamic scheduler driven by current load, together with cross-layer prefetching and chunked PCIe weight transfers. It reports Mixtral-8x7B throughput and latency improvements under memory constraints. [Official DAC description](https://63dac.conference-program.com/presentation/?id=RESEARCH461&sess=sess109). PCIe is the device connection carrying transfers here; naming that connection does not specify its achieved transfer rate.

The following schedules are constructed explanations of the design problem, not executions of MoE-Balance or reconstructions of its unspecified scheduler.

### Count time and dependencies before distributing tasks

Consider four independent, ready expert tasks, with illustrative complete-route costs in milliseconds:

| Task | CPU route | GPU route |
|---|---:|---:|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 8 | 2 |
| D | 8 | 2 |

Assume each processor runs its assigned tasks sequentially, the two processors run concurrently, and all route costs are independent. These assumptions deliberately omit shared-link contention. Assigning A and B to the CPU takes four milliseconds, while C and D on the GPU also take four. All outputs are ready after four milliseconds.

Reversing the assignment still gives each processor two tasks. Now, however, the CPU takes sixteen milliseconds and the GPU takes two. Equal task counts conceal a fourfold difference in completion time between these assignments. Running all four on the GPU would take six milliseconds. Using the CPU badly can be worse than leaving it unused.

For this example, the objective is `max(CPU finish time, GPU finish time)`. Four milliseconds is the best assignment. Assigning C or D to the CPU already takes at least eight. Assigning neither leaves the choice among A and B. Assigning both of those to the CPU produces the four-millisecond solution. This small proof does not establish optimality for the paper's larger, shared-resource problem.

In an actual runtime, a route's finish time includes when its inputs become ready and when the processor becomes available. It also includes any necessary transfer, execution, and delivery of its output. A measurement of current utilization alone does not give those quantities. A busy processor may soon finish; an idle processor may be a poor choice for the available task. A dynamic policy needs predictions whose errors are measured as conditions change.

### Smaller scheduling units introduce their own cost

An expert task could mean all tokens assigned to an expert. It could mean a smaller token group. It could also mean a supported portion of the expert's arithmetic. Those alternatives have different dependencies. The recovered description does not specify which units its scheduler may divide or move. This writeup therefore does not equate fine-grained scheduling with an arbitrary split of a neural network.

Smaller units can create more opportunities to overlap work, but every decision, launch, and synchronization can cost time. Suppose scheduling a unit adds ten microseconds and the unit performs only five microseconds of useful work. Overhead is then twice the useful work before any transfer is counted. If a unit instead performs 500 microseconds, the same overhead is two percent of useful work. These illustrative ratios explain why the smallest possible unit need not be the fastest choice.

Nor does “real-time load” establish a hard deadline guarantee. Reacting to current conditions and proving that every request meets a deadline are different obligations. The latter would require specified arrival limits, execution bounds, and an admission policy for work that exceeds capacity.

### What chunking can—and cannot—overlap

Moving all weights before starting all computation produces a transfer phase followed by a compute phase. Dividing a transfer into chunks can allow computation on an earlier chunk while a later chunk moves. This works only if the computation can legally consume that earlier chunk independently or maintain valid partial results.

For an ideal example with three chunks, let each transfer take one millisecond and each corresponding computation take two. Assume one transfer engine, one compute engine, sufficient separate buffers, and no contention between the engines. Moving all three chunks and then computing takes `3 + 6 = 9` milliseconds. A valid overlapping schedule is:

| Chunk | Transfer interval, ms | Compute interval, ms |
|---|---|---|
| 1 | 0–1 | 1–3 |
| 2 | 1–2 | 3–5 |
| 3 | 2–3 | 5–7 |

The last result is ready after seven milliseconds. The schedule saves two milliseconds, not the entire three-millisecond transfer time. The first computation still waits for its input, and the final computation must finish. The general result for this ideal equal-chunk, two-engine case is `transfer time per chunk + compute time per chunk + (chunk count − 1) × max(transfer time per chunk, compute time per chunk)`.

This result relies on the assumptions. A buffer cannot be overwritten while computation still reads it. If the compute operation requires the whole weight array, receiving the first chunk does not make it runnable. If transfers and arithmetic compete for memory bandwidth, their concurrent times may exceed their isolated times. Smaller transfers may also pay repeated setup overhead. The paper's actual partition, buffer ownership, and synchronization rules are therefore necessary evidence. They are not implementation details that can be filled in from the word “chunked.”

### Prefetching across layers still needs a trustworthy prediction

A later layer can use different experts from the current layer, and its routing input depends on earlier computation. Starting a weight transfer before that later routing decision is available requires some other information about future demand. A prediction may be useful without being certain, but its benefit depends on both accuracy and lead time.

Suppose a correct early transfer avoids one millisecond of future waiting. Suppose an incorrect transfer causes 0.5 milliseconds of extra delay by occupying a shared connection. With correctness probability `p`, the simplified expected saving is `p × 1 − (1 − p) × 0.5` milliseconds. It becomes positive only when `p > 1/3`. This is a constructed one-request model; it excludes cache eviction, scheduler overhead, late correct predictions, and interactions among transfers.

Those omissions explain why prediction accuracy alone is insufficient. A correct transfer that finishes after demand arrives hides less waiting. An incorrect transfer that displaces valuable weights can cost more than its own transfer time. A practical comparison should separate useful-and-timely, useful-but-late, and unused prefetches, then measure their effect on required work.

### Read the reported throughput and latency together

The description reports 1.6× higher throughput and 37.5% lower end-to-end latency. Its [evidence card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research461) preserves the missing hardware, workload, and baseline conditions.

For fixed work processed sequentially, throughput is work divided by time. A 1.6× throughput ratio then corresponds to a new time of `1 / 1.6 = 0.625` times the old time, a 37.5% reduction. The numerical agreement means these could describe the same underlying time change. It is not evidence of two independent gains to multiply together.

Under concurrent requests, that reciprocal relationship need not hold. A system can increase total tokens per second while making one request wait longer in a batch. The source needs to specify whether latency includes queueing, prompt processing, decoding, or an entire request. It also needs to specify whether the two metrics use matching workloads. No particular measurement protocol is inferred here from the matching percentages.

### What remains unknown, and what would make the comparison useful

Fresh title, author, repository, and artifact searches recovered the official description and a matching [author publication listing](https://www.essex.ac.uk/people/SINGH42308). They did not recover a full manuscript or implementation. A publication listing confirms identity; it does not reveal the scheduling rule. Related work on expert balancing is not substituted for this paper.

A useful experiment would first measure the scheduler with fixed weight placement, then add cross-layer prediction and chunked movement separately. Keep processor resources, memory budgets, model representation, inputs, and required output quality comparable. Report processor and transfer timelines, decision overhead, bytes moved, unused predictions, and complete request times. Include workloads that change routing demand and background CPU load.

The comparison with HybriMoE and SAEM is therefore a set of questions, not a speed ranking. How much of the gain comes from choosing the execution device? How much comes from deciding when to change placement? How much comes from moving data early enough? Which choice remains useful after shared bandwidth and queueing are included? Answering those questions under matched conditions could support a lasting insight about hybrid inference; three positive headlines cannot establish it.

<span id="explanation-dac-2026-research2686"></span>

## Adaptive flash read retry: recover a readable interpretation of stored charge

### A stored bit is inferred from an electrical measurement

Flash stores information using charge that affects a cell's threshold voltage: the gate voltage needed to make its transistor conduct. Reading compares the cell against reference voltages to infer its stored state. Several states can encode multiple bits per cell. Variation and charge loss can move or broaden the ranges associated with those states. This makes the original read references less effective. Error-correcting codes add redundant information that can recover data despite some incorrect raw bit decisions. These are background principles, not measurements of the DAC device. [Cai et al., background and retention characterization, PDF pp. 1–4](https://users.ece.cmu.edu/~omutlu/pub/flash-memory-data-retention_hpca15.pdf#page=2).

Changing a read reference changes the interpretation of the electrical state. It does not restore lost charge or rewrite the data. This is why a failed read can sometimes be recovered without repairing the cell. It is also why retrying cannot guarantee recovery after arbitrarily severe information loss.

### A small threshold example explains both the opportunity and its limit

Consider eight hypothetical cells storing two possible states, L and H. Their measured threshold voltages are:

| Intended state | Four measured thresholds, volts |
|---|---|
| L | 0.8, 1.0, 1.2, 1.4 |
| H | 1.3, 1.6, 1.7, 1.9 |

For this constructed example, classify values below the chosen reference as L and values at or above it as H. At a reference of 1.8 volts, three H cells are misclassified as L. At 1.5 volts, only the H cell at 1.3 is misclassified. At 1.1 volts, two L cells become incorrect. Lowering the reference helped at first, but lowering it further did not continue to help.

No single threshold perfectly separates these observations: the H cell at 1.3 is below the L cell at 1.4. A read reference cannot simultaneously place both on their intended sides. Suppose a hypothetical code guarantees correction of one raw error in the protected group. Reducing three errors to one then brings the group within that guarantee. That does not mean the threshold alone recovered every bit, or that three errors are always uncorrectable under every code.

The numbers and code condition above are educational assumptions, not the DAC experiment. In an actual controller, the original data is usually unavailable for counting errors directly. A diagnostic experiment can program known values and compare recovered data against them. A deployed decoder must rely on the code and its validation procedure. A claimed successful recovery should be checked against known written data during evaluation. This includes the possibility of an incorrectly accepted output.

### What extending a retry table changes

A retry table is a finite collection of candidate read settings. If a read fails, the controller can try another candidate and attempt decoding again. Exhausting the table establishes that the tested candidates failed; it does not establish that every supported read setting would fail.

The DAC description proposes extending that search using wordline-aware interpolation and multidimensional guidance. It reports up to 99% recovery of failed pages. It also reports up to 99% and 84% usable capacity at 12- and 30-month retention, respectively. The stated baseline's figure is 90% or end-of-life. [Official description](https://63dac.conference-program.com/presentation/?id=RESEARCH2686&sess=sess162). The description does not supply the complete candidate-generation or stopping algorithm.

The central design question is therefore not simply whether more candidates can be tried. It is how to select promising candidates cheaply and decide when to stop. It is also how to establish that the additional successful reads are correct.

### Interpolation needs a relationship worth interpolating

A wordline is a control connection shared by a group of cells. Using its position to guide a read setting assumes that position provides useful information about the electrical behavior being corrected. That assumption needs measurement at the relevant cell organization, wear, temperature, and retention conditions.

Take a purely illustrative interpolation. Suppose a useful setting at position 10 is 1.2 volts and at position 12 is 1.6 volts. Linear interpolation predicts 1.4 volts at position 11. The calculation is easy; the engineering question is whether behavior changes smoothly enough for this estimate to be useful.

If position 11 instead needs 1.8 volts because of a local variation, the interpolated candidate is wrong. A useful controller might still benefit if interpolation starts a short search near the answer. However, it needs a way to recognize failure and continue safely. This example does not assert that the paper uses immediate neighbors, linear interpolation, these voltages, or a particular fallback.

### Multiple settings turn retry into a constrained search

A candidate may contain several adjustable references. Changing one setting may then fix decisions near one state boundary while leaving another boundary poorly placed. A single shift applied identically to all references is not necessarily sufficient.

Suppose a hypothetical candidate has three independently adjustable coordinates, each with five allowed choices. Exhaustive enumeration has `5 × 5 × 5 = 125` combinations. With seven coordinates, the same five choices produce 78,125 combinations. These are search-space examples, not the paper's voltage counts or table sizes.

Guidance is useful when it reduces the number of costly reads needed to reach an acceptable combination. But a local improvement signal need not identify a globally best candidate. A decoder's success/failure output may also reveal less than an exact error count. To understand the actual method, the manuscript must identify the available feedback, valid parameter ranges, candidate order, and stopping conditions. It must also say what happens when the search budget expires.

### Recovery rate and usable capacity answer different questions

“Recovered failed pages” conditions the denominator on pages that already failed the earlier procedure. If 100 of 10,000 pages initially fail and a new procedure recovers 99 of those, failed-page recovery is 99%. Across the original population, 9,999 of 10,000 pages are now readable: 99.99%, not 99%. Neither percentage by itself specifies how much capacity the controller exposes for continued use.

Capacity can depend on the controller's treatment of larger allocation units. Consider a hypothetical device with 100 blocks of 100 pages each. Its policy retires an entire block if any page remains unreadable. One hundred unreadable pages confined to one block retire one percent of the raw blocks. The same hundred pages spread one per block retire every block. Identical page-failure counts can therefore have very different capacity effects.

If the spread-out case recovers 99 of its hundred failed pages, 99 blocks become eligible again under this toy policy. Real controllers can reserve spare space, apply different retirement rules, or require further checks before reuse. These examples explain why the paper's page-recovery and capacity statements require separate denominators, failure locations, and management policies. They do not reconstruct its capacity calculation.

### Reliability improvements can make rare reads much slower

Every additional sensing, transfer, and decoding attempt consumes time and energy. For a serial illustrative model, suppose an attempt takes 60 microseconds in total. One attempt takes 60 microseconds; an initial attempt plus twenty retries takes 1,260 microseconds. Overlap or variable decoder effort would change this model and must be measured.

If 95% of reads need one attempt and 5% need twenty-one, the mean is two attempts, or 120 microseconds. Yet the slow five percent still take 1,260 microseconds. An average alone conceals the delay experienced by requests that require recovery. It also conceals the queueing they may cause for later requests.

A device intended for offline recovery can reasonably accept a different retry budget from one serving interactive requests. A fair result should state the service objective, maximum retries, and successful-recovery delay distribution. It should also state the residual failure rate when the budget is enforced. Comparing an unlimited search with a tightly bounded baseline would not isolate the value of better candidate selection.

### Retention age is not a complete lifetime specification

Retention concerns time since programming under specified conditions. It is distinct from the number of program/erase cycles. It is also distinct from the amount of data written by a host. It is distinct from time that a device has been in service too. A month count without the temperature history, prior wear, stored patterns, and test procedure cannot determine another device's reliability.

If accelerated aging is used, the experiment must disclose how the accelerated condition is converted to an equivalent age. It must also disclose why the conversion applies to the failure mechanism. This is a requirement for interpreting such an experiment, not a claim that the DAC study used accelerated aging. Likewise, “end-of-life” needs a defined failure or capacity threshold; it is not a universal physical event at a particular month.

Fresh exact-title and author searches recovered the official description and an [author publication listing](https://faculty.csie.ntust.edu.tw/~jenwei/), but not the full manuscript. The earlier background paper studies a different flash generation and is not substituted for this missing experiment. The [DAC evidence card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research2686) therefore remains description-backed.

The next useful comparison would hold cells, programmed data, prior wear, decoder, and total retry budget constant. It would then compare candidate selection. Report independently verified recovered bytes, retired blocks, remaining usable capacity, added delay, and failures at each retention condition. This would distinguish a better search from simply spending more time or changing the retirement rule.

<span id="explanation-dac-2026-research1986"></span>

## REFLEX: fewer selected tokens do not necessarily mean fewer activated rows

### Follow an attention computation to the stored values

Attention forms an output by comparing a query vector with key vectors. It converts the comparison scores into weights. It then sums the corresponding value vectors with those weights. A vector is an ordered list of numbers. In scaled dot-product attention, each score comes from multiplying matching query/key components, summing them, and applying a scale factor. Softmax exponentiates the scores and divides by their total so that the resulting weights sum to one. [Attention definition, Section 3.2.1](https://arxiv.org/html/1706.03762v7#S3.SS2.SSS1).

During decoding, a key-value cache retains previously computed keys and values so later steps can reuse them. This differs from the expert-weight caches discussed above. Those hold trained parameters. The KV cache holds representations associated with the processed sequence. Longer retained sequences can require more stored representations and more work to access them.

Sparse attention uses a selected subset rather than every available position. That can reduce arithmetic and requested data. However, the memory system does not necessarily fetch or activate storage at the granularity of one selected position. The layout of the retained keys and values therefore matters alongside the number selected.

### Why a DRAM row is a meaningful unit of cost

DRAM organizes cells into rows. Opening a row makes its contents available through a row buffer, from which column accesses select data. Reusing the open row can avoid opening another one; changing rows requires additional operations and obeying memory timing constraints. [DRAM background, PDF pp. 7–10](https://faculty.cc.gatech.edu/~hyesoon/fall11/lec_dram.pdf#page=7).

Consider a constructed layout with sixteen entries, four per row, in one bank. Assume each selected entry fits wholly in one row, no row is initially open, and unrelated accesses do not intervene:

| Row | Entry positions |
|---|---|
| 0 | 0, 1, 2, 3 |
| 1 | 4, 5, 6, 7 |
| 2 | 8, 9, 10, 11 |
| 3 | 12, 13, 14, 15 |

Selecting positions 0, 1, 2, and 3 needs one row opening. Selecting 0, 4, 8, and 12 needs four. Both selections contain four entries and have the same token-level sparsity. Their row-access costs differ because one selection is concentrated and the other scattered.

This example is not a REFLEX layout or device specification. A real key or value vector can span rows. Dimensions can be distributed among banks. Several attention heads can access different data. A claimed row reduction needs the actual address mapping, selected positions, vector sizes, and memory command trace. A percentage of tokens removed is not enough.

### What the recovered description proposes

REFLEX proposes rewrite-free row-aligned KV placement and activation-aware PIM scheduling. Its description claims unchanged hardware and preserved accuracy. It claims up to 1.64× PIM throughput, 1.36× energy efficiency, and 1.37× GPU-PIM throughput. [Official DAC description](https://63dac.conference-program.com/presentation/?id=RESEARCH1986&sess=sess138).

Processing-in-memory, or PIM, means that some computation is performed within or near memory. Not all operands need to be sent to a separate processor. It does not remove the need to access the underlying storage. If the computation repeatedly opens different rows, reducing traffic outside memory can leave substantial work inside memory.

The description does not expose the mapping algorithm, supported sparse selection rule, or exact unit covered by its single-row claim. The following constraints explain what those missing details must resolve; they do not invent an implementation.

### A fixed layout cannot place every arbitrary selection in one small row

Suppose eight entries each have one fixed location, a row holds four entries, and every possible pair may be selected. Requiring every pair to share a row would force all eight entries into the same row. Whichever row contains entry 0 must also contain every entry that can be paired with it. That exceeds capacity.

This simple argument shows why the scope of a row-alignment guarantee matters. A design could restrict which entries are selected together. It could align only a portion of each vector. It could duplicate data. Or it could use a mapping appropriate to a particular access pattern. These are possible design choices, not claims about REFLEX. Each has a different cost and correctness condition.

A stable layout can also exploit structure without guaranteeing one row for every request. The useful measurement would then be how many row activations it avoids over the evaluated workload. This includes cases that do not fit the favorable pattern.

### “Rewrite-free” does not mean there are no writes

As a sequence grows, new keys and values must be stored somewhere if later computation will use them. Avoiding repeated relocation of existing entries is distinct from eliminating those initial writes, metadata updates, or normal DRAM maintenance. The exact scope of the paper's rewrite-free claim remains to be established from its manuscript.

To see why relocation cost matters, imagine that repacking existing entries costs six units of work. It saves two units on each later use. Three uses only repay the repacking cost; a fourth gives a strict saving in that simplified model. If the selected set changes before enough reuse occurs, repeating the repack can consume more work than it avoids.

A fixed placement avoids that particular recurring cost, but may leave less favorable future selections spread across rows. An honest comparison includes initial placement, sequence growth, address bookkeeping, unused reserved space, and any replication. It does not cover just the attention kernel after its inputs have already been organized.

### Scheduling can reduce row switches without changing placement

Placement determines addresses. Scheduling determines the order in which ready operations use them. Take a one-bank illustrative request sequence `A, B, A, B`, where A and B denote different rows. Servicing the sequence literally requires four activations from a closed starting state. Servicing the same independent reads as `A, A, B, B` requires two under an open-row policy.

The second order is valid only when dependencies and output association permit it. A later operation cannot move ahead of the computation that produces its input. Results must still return to their correct sequence positions. With several banks, concentrating work in one bank may also lose parallelism even while reducing row switches. Row locality and total completion time are related, but they are not identical objectives.

For PIM attention, the command sequence must additionally obey the supported operations, accumulation dependencies, and coordination with any GPU work. An activation count alone cannot establish that these constraints are met or that they fit entirely behind other work.

### Preserve a chosen sparse calculation before judging its approximation

Reordering key-value pairs consistently does not change the exact mathematical weighted sum. Each score must remain paired with its value. The normalization must cover the same selected set. Floating-point execution can still differ slightly with reduction order, so implementation equivalence needs a stated numerical tolerance.

Selecting a different set is a different matter. Take an illustrative scalar-value attention calculation with four equal scores and values 0, 0, 0, and 100. Dense attention returns 25. Keeping only the first three positions and renormalizing returns zero. A convenient memory layout does not make the omitted contribution irrelevant.

Consequently, “accuracy preserved” needs a reference: preservation relative to the same sparse algorithm is different from parity with dense attention. The evaluation should separately test faithful execution of the selected sparse rule. It should also test the rule's effect on model outputs across relevant tasks and sequence lengths. This example is not evidence that REFLEX drops an important token; it establishes what its accuracy claim must specify.

### Interpret efficiency with the correct system boundary

Energy efficiency usually expresses useful work per unit energy, but the actual numerator and measured components must be stated. Under fixed useful work, a 1.36× efficiency ratio corresponds to `1 / 1.36`, about 0.735, times the original energy. That is roughly 26.5% less, not 36% less. This conversion is conditional on a matching work definition and energy boundary.

An attention-only result and a complete decoding result are also different. Suppose a hypothetical request spends half its time in attention. Doubling only that part leaves total time at `0.5 + 0.5 / 2 = 0.75` of the original, a 1.33× speedup. The GPU, PIM, transfers, sparse selection, and synchronization must all be accounted for. This must happen before converting a local gain into an end-to-end claim.

### What the next source-backed comparison needs

Fresh exact-title searches and the [author-lab publication page](https://iris.skku.edu/publication/c94_dac_2026/) recovered the same description, but no full manuscript or artifact. The record remains description-backed. Search snippets suggesting paper/code links were checked against the live author page; its REFLEX entry did not provide those links.

A useful comparison would keep the selected tokens, numeric representation, row capacity, bank organization, and supported PIM operations fixed. It would vary placement and scheduling separately. Count row activations, useful bytes, relocation writes, reserved space, and end-to-end time and energy. Then vary the sparse rule under explicitly checked output-quality conditions. That separates a better physical execution of the same work from a change in the work itself.

This paper therefore belongs in the chapter's data-layout and near-memory-computation branch, not its flash-recovery branch. Both concern memory. One seeks to execute a chosen computation efficiently. The other seeks to recover correct stored information under errors. Their results cannot be pooled into a single memory-efficiency percentage.

<span id="explanation-dac-2026-research676"></span>

## CLUE-ECC: make the correction unit match the fault it must survive

### Redundancy helps only when it distinguishes possible original data

An error-correcting code stores extra information derived from the data. A decoder uses the relationships between data and redundancy to identify a valid original value after some bits change. Detecting an inconsistency and identifying the correct replacement are different tasks.

For a minimal example, encode one bit as three identical bits: zero becomes `000`, and one becomes `111`. Any single flipped bit leaves the result closer to the original than to the other codeword. Majority decoding therefore recovers it. But changing two bits of `000` can produce `110`, which is closer to `111`. The same decoder then returns the wrong original bit. A correction guarantee always needs a limit on the allowed faults.

That example is not a memory ECC implementation. It makes a general obligation concrete. A decoder must either recover correctly within its guaranteed fault set or report that recovery is not established. Outside that set, silent miscorrection may be possible; the name “ECC” does not eliminate it.

### A symbol is a group of bits, not necessarily a transferred word

Reed–Solomon codes operate on symbols, each representing a fixed-size group of bits. One wrong bit or several wrong bits within one symbol still count as one erroneous symbol. With `r` parity symbols, conventional bounded-distance decoding guarantees correction of up to `floor(r / 2)` symbols with unknown error locations. Known-location erasures have a different budget. [Riley and Richardson, Reed–Solomon properties and decoding](https://www.cs.cmu.edu/~realworld/reedsolomon/reed_solomon_codes.html).

The distinction matters when one physical event corrupts a group of neighboring bits. Twelve wrong bits contained in one code symbol create one demand on that decoder. Twelve wrong bits spread across several symbols create a different demand. Counting physical fault events, wrong bits, and wrong symbols are three different measurements.

LPDDR is a family of low-power DRAM interfaces. A data beat is one transfer unit on an interface. CLUE-ECC's description identifies a 12-bit beat and a mismatch with common Reed–Solomon symbol widths. It proposes pooling on-die and system parity, including the stated 16-bit on-die budget. [Official DAC description](https://63dac.conference-program.com/presentation/?id=RESEARCH676&sess=sess130). This description is not a substitute for the normative LPDDR6 specification or a standards-compliance assessment.

### Work through the alignment problem

Assume, for a constructed example, that consecutive 12-bit beats are placed in a linear bit sequence. Four beats occupy bits 0 through 47. Now divide that sequence into fixed 8-, 12-, or 16-bit symbols, all starting at bit zero:

| Beat's bit positions | 8-bit symbols touched | 12-bit symbols touched | 16-bit symbols touched |
|---|---|---|---|
| 0–11 | 0 and 1 | 0 | 0 |
| 12–23 | 1 and 2 | 1 | 0 and 1 |
| 24–35 | 3 and 4 | 2 | 1 and 2 |
| 36–47 | 4 and 5 | 3 | 2 |

Suppose every bit in the second beat is corrupted. It affects two 8-bit symbols and two 16-bit symbols, but only one aligned 12-bit symbol. A code guaranteed to correct one unknown symbol error is sufficient for the last mapping. It does not guarantee correction for the first two. Interleaving or a different mapping would change the table and must be specified.

For an illustrative Reed–Solomon design, guaranteeing one unknown symbol correction requires two parity symbols. That is 16 parity bits with 8-bit symbols or 24 parity bits with 12-bit symbols. Guaranteeing two unknown 8-bit-symbol corrections requires four parity symbols, or 32 bits. These are mathematical budgets for the stated examples. They are not recovered CLUE-ECC code parameters. They are also not a proof that a particular device must use these layouts.

This explains the tension. A narrower symbol can save parity bits per symbol while allowing one physical fault to cross more symbols. A wider aligned symbol can contain the fault but require wider parity and arithmetic. The correct design target is the required physical-fault coverage after mapping, not the smallest symbol width in isolation.

### On-die and system ECC protect different parts of the path

“On-die” means inside the memory chip. System ECC is handled at a wider system boundary, commonly involving the memory controller. To determine their actual coverage, follow a write from the controller into the chip and a read back out. Mark where each check is generated and where each decoder operates.

An error introduced after a check has already been verified cannot be prevented by that earlier verification alone. Similarly, an outer decoder receives the output of the inner processing, not necessarily the original physical error pattern. The three-bit example shows why this can matter. Two raw flips can cause a local majority decoder to select the wrong codeword. This changes what a later checker observes.

That is a conceptual example, not a claim that CLUE-ECC uses repetition coding or suffers that exact failure. A joint scheme needs to analyze the composed path. This covers internal faults, transfer faults, parity faults, decoder outcomes, and any error-location information passed between stages. Separate guarantees for isolated components do not automatically prove the combined guarantee.

### Pooling parity requires useful, available checks

Two stored checks need not provide two independent pieces of information. Take two data bits `a` and `b`. Let both check bits equal `a XOR b`, where XOR is one exactly when its inputs differ. The second check merely repeats the first. Both `a,b = 0,0` and `a,b = 1,1` satisfy two zero checks, so the checks cannot distinguish those originals.

Joint parity design must therefore specify what relationships are checked, not just their total stored bit count. The decoder must also be able to obtain the needed redundancy at the time it makes its decision. Redundancy physically present inside a chip is not automatically visible to a system decoder.

Sharing or repurposing checks can change where computation occurs and how information crosses the interface. Those changes may affect reads, writes, partial updates, and error reporting. The recovered description does not provide the code equations, parity layout, or exchange protocol. This writeup therefore does not claim a specific algebraic construction or implementation.

### Read the savings with their measurement boundaries

The description states “33.3% on-die parity storage,” 14.83% area savings, and 24.18% power savings. It states the same bandwidth impact as its comparison. The first phrase should not silently become a 33.3% reduction. Using one third of a baseline and saving one third are different claims. The [evidence record](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research676) retains the source's wording and unresolved boundaries.

Take a hypothetical 48-bit baseline. Using one third means storing 16 bits. Reducing storage by one third means storing 32. Neither interpretation is assigned to the paper without its full accounting. Likewise, the area of a decoder, all ECC logic, a memory die, and a complete controller are different denominators. Reduced parity storage does not imply that the whole chip shrinks by the same percentage.

Equal bandwidth overhead also does not guarantee equal read latency, energy per request, or sustained throughput. For example, ten added decoder cycles at an assumed 1 GHz are ten nanoseconds. This holds even if no additional bits cross the interface. That calculation illustrates the distinction; it is not CLUE-ECC's clock or latency. A pipelined decoder might sustain the same request rate while increasing the delay of each request.

### What would establish the claimed protection

Fresh exact-name, manuscript, and artifact searches found the official description and a matching [author-lab publication listing](https://dates.yonsei.ac.kr/publications/conference), but no full manuscript. The actual error model, code parameters, controller changes, and measurement conditions remain unresolved. No normative standard, circuit implementation, or decoder has been verified here.

A useful validation would define the fault classes first and map each class into the protected codewords. It would then prove or exhaustively check the claimed small-fault guarantees. Fault injection should distinguish correct recovery, detected uncorrectable data, and silently incorrect output. It should include corruption of the parity and multiple faults outside the guaranteed set. Random testing alone cannot prove coverage of every supported pattern.

Then compare schemes at the same required protection level, data capacity, interface timing, and implementation conditions. Include both sides of the joint decoder, parity storage, metadata transfers, update handling, and power measurement activity. Otherwise, reduced cost could come from weakening the fault guarantee or moving uncounted work outside the reported block.

CLUE-ECC and adaptive flash read retry thus address two distinct parts of reliable storage. Retry changes the measurement used to obtain raw bits; coding uses redundancy to recover from specified errors in those bits. Either can reduce visible failures, but neither result can substitute for the other's fault model or recovery proof.

<span id="explanation-dac-2026-research1061"></span>

## OpenSUN: make cross-node memory behavior experimentally accessible

### The contribution is an experimental platform

A memory-system proposal may change the processor interface, network transport, address mapping, operating-system allocation, or several of these together. Studying only one component can miss the costs and correctness requirements imposed by the others. An experimental platform is useful when researchers can change a component and observe the consequences along the complete request path.

OpenSUN's official description presents an FPGA-based platform for this purpose, spanning controllers, switches, protocols, and software. It does not present a numerical performance comparison. [DAC description](https://63dac.conference-program.com/presentation/?id=RESEARCH1061&sess=sess147). An FPGA is a chip whose digital logic can be configured after manufacture. Hardware designs can then be changed without fabricating a new custom chip.

Public repositories have now been recovered. The root documentation describes synchronous cross-node load/store access, asynchronous DMA, and separate hardware, kernel, and userspace components. [Pinned root repository](https://github.com/memory-of-star/OpenSUN/tree/ffa257f9ec39edc86af4113b4b2721fc2f11c462). The updated evidence card records the documented platform. These are source-inspection findings. They are not a claim that the hardware has been built or operated here.

### Follow a remote read and its response

A load requests the value stored at an address; a store requests an update. Suppose the address refers to memory reached through another node. The system must then translate that operation into transport requests. It must return the result to the correct requester. A node here is one participating computer or hardware endpoint, not necessarily an entire rack or commercial server configuration.

The FPGA documentation connects host requests, network requests, and a traffic generator through an internal crossbar. The crossbar leads to local memory, host memory, or the network. A crossbar routes requests among several input and output ports. [FPGA README, Sections 2–4.1](https://github.com/memory-of-star/OpenSUN-FPGA/tree/a18c22c08606fb40e6fe1a16a48dd9c1a7babc97).

To understand such a path, consider a hypothetical read from node A to memory attached to node B. A mapping identifies the destination and address. A's controller issues a request carrying enough identity to match the eventual response. The network transports it; B accesses the target memory and returns data or an error. A completes the original operation only after the applicable response and ordering conditions are met.

This sequence is a conceptual decomposition, not a recovered packet format. It identifies what a complete measurement needs to include: request handling, network traversal, destination memory service, return traversal, and completion. Reporting only link transmission time omits most of those steps.

### Direct access does not make remote memory local in cost

Suppose an illustrative remote read spends 0.2 microseconds in request handling and 0.3 traveling outward. It spends 0.1 at memory, 0.3 returning, and 0.1 completing. Total latency is one microsecond. Suppose each result supplies 64 useful bytes. Suppose the program waits for that result before issuing the next request. Useful bandwidth is then at most 64 megabytes per second under this model.

Now allow 32 independent requests in flight. The latency-based bound becomes `32 × 64 bytes / 1 microsecond = 2.048 gigabytes per second`, before link, controller, and memory limits. The same hardware latency can therefore produce very different bandwidth depending on available concurrency. A pointer-following workload whose next address comes from the previous result cannot automatically exploit that concurrency.

These numbers are not OpenSUN results. They explain why a streaming traffic generator and an application with dependent accesses answer different questions. Both can be useful tests, but their bandwidth figures should not be presented as interchangeable.

### Address routing and response identity are different mappings

An address identifies where a request should go. A transaction identifier distinguishes outstanding requests and allows responses to return to the right source. If two sources reuse the same local identifier, the fabric must preserve enough source information to distinguish them.

The inspected crossbar declaration defaults include a 64-bit address, 12-bit identifier, and source masks `0x000`, `0x400`, `0x800`, and `0xc00`. [Selected source declarations](https://github.com/memory-of-star/OpenSUN-FPGA/blob/a18c22c08606fb40e6fe1a16a48dd9c1a7babc97/OpenSUN_IO_Controller/axicb_top_split.sv#L4). This is a header inspection, not verification of the instantiated design or all parameter overrides.

As an illustrative interpretation of separate source bits, local identifier 7 could be represented as `0x007` for one source. It could be `0x407` for another. A correct design must preserve the distinction until the response is routed back. It must also avoid identifier reuse that collides with an outstanding transaction. The example does not establish that every source can safely issue 1,024 requests. Buffer limits, protocol rules, and allocation logic impose additional constraints.

### Software exposure is part of the experiment

The OS documentation describes ConfigFS-based memory-node management and distinguishes a full kernel installation from loading only the register-management module. The tools repository contains a control utility and C library. [Pinned OS documentation](https://github.com/memory-of-star/OpenSUN-OS/tree/15ef865106144e9e075c2d869da0bcc65d9aed97), [pinned tools](https://github.com/memory-of-star/OpenSUN-Tools/tree/1dd8e92a2dec3af362a114ab29789d20e72b3044).

Making a range visible to an operating system requires more than transporting a read. Software must know which physical addresses are valid and which allocation policy may use them. It must also know whether existing allocations can be removed safely. NUMA, or non-uniform memory access, describes memory regions whose access costs depend on location. Describing a range as a NUMA node does not make its physical delay disappear.

Similarly, a command successfully writing a device register is not proof that an application can allocate and use remote memory. Tests should distinguish device discovery, configuration, mapping, allocation, read/write correctness, and behavior when memory is removed. Kernel installation or memory hotplug should not be attempted on an unrelated working machine. It is not needed merely to check that the repository exists. No such changes were made here.

### Load/store access alone does not establish coherence or ordering

If two processors cache copies of the same value, coherence concerns how their copies are kept consistent when writes occur. Ordering concerns which observations are allowed across multiple operations. Exposing a remote address does not by itself specify either contract.

For a conceptual test, a writer stores `data = 42` and then publishes `ready = 1`. A reader waits for `ready` and then reads `data`. Whether seeing `ready = 1` guarantees seeing 42 depends on the synchronization operations, compiler rules, processor memory model, and interconnect behavior. An ordinary unsynchronized program cannot establish that guarantee by assertion.

The platform needs an explicit supported contract and tests written for that contract. Likewise, an Ethernet transport in an implementation does not imply that every listed scale-up protocol is implemented. It also does not imply that the system reproduces a commercial coherence domain. The current inspection does not establish those properties.

### The documented deadlock warning changes the usable experiment space

The FPGA README warns that simultaneous high-throughput mutual access to host memory can deadlock because of a CXL-IP dependency restriction. [Host-memory target warning, Section 4.1](https://github.com/memory-of-star/OpenSUN-FPGA/tree/a18c22c08606fb40e6fe1a16a48dd9c1a7babc97). This is a documented limitation, not a reproduced failure or a claim that every bidirectional operation fails.

A simple abstract deadlock has two resources. A retains resource X while waiting for Y. B retains Y while waiting for X. Neither can progress without the other releasing its resource. Adding faster links does not remove that dependency cycle. This example explains the class of failure, not the exact internal cycle of the OpenSUN design.

A stress test must therefore identify the target memory type and traffic directions. One-way access to a remote target cannot demonstrate unrestricted bidirectional host-memory progress. If an experiment avoids the warned configuration, its conclusion must retain that restriction. A timeout can reveal lack of progress but does not by itself repair the outstanding operations safely.

### What an FPGA platform can prove—and what still needs measurement

Executing a design in configurable hardware can reveal interactions between real software, finite buffers, and concurrent hardware operations. Its clock rates, resource mapping, and memory/link interfaces may differ from a custom chip. Multiplying an FPGA result by a clock ratio is not sufficient to predict a fabricated system. Some delays do not scale with that clock.

A useful report would publish exact source revisions, generated hardware configuration, software build, and node connections. It would also publish memory types, request sizes, outstanding-request limits, and traffic patterns. It would check correctness before comparing latency and bandwidth, and separate unrestricted supported configurations from known exclusions. An injected delay can test sensitivity to that delay; it does not establish fidelity to all behavior of another network.

The recovered root revision pins FPGA `a18c22c`, OS `15ef865`, and Tools `1dd8e92`, linked above. Documentation and selected declarations were inspected; no build, kernel installation, device access, workload run, or protocol validation occurred. Correspondence to the final conference artifact remains unverified. The [current reading card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research1061) preserves those limits and the earlier description-only capture.

OpenSUN's potential contribution to the broader atlas is experimental access. It may let placement, protocol, and software hypotheses be tested together. That is distinct from proving that a particular scale-up architecture is faster or that a long-term trend has been established.

<span id="explanation-dac-2026-research1081"></span>

## KEEP: reusing a model's computation when remembered facts change

### Textual memory and model state are not the same thing

An embodied planner chooses actions using a task instruction and information about its environment. Between actions, that information can change. An object may have moved, an action may have failed, or a previously unknown location may have been observed. The next decision should use the revised information.

There are two distinct things to store. One is the record itself, such as an object's location. The other is the numerical state produced when a language model processes that record. Storing the record avoids forgetting the observation. Storing the numerical state can avoid repeating computation. But the second is reusable only under conditions imposed by the computation that produced it.

In a transformer, each layer transforms the current representation of a token into a query, key, and value. A query is compared with keys to determine attention weights; those weights combine the corresponding values. A token is a unit of model input, not necessarily a complete word. A layer is one stage in the model's sequence of transformations. Later layers operate on representations already influenced by earlier attention operations.

The KV cache stores keys and values. It is not a cache of final answers, and it is not the same as the model's learned weights. Reusing KV can save prompt-processing work, called prefill. Time to first token, or TTFT, measures the wait before the model starts producing its response. It does not include all subsequent action execution.

### Why unchanged text can still have an invalid cached representation

Consider a causal model: a token can use preceding tokens but not future ones. Suppose a prompt contains record A followed by record B. In higher layers, B's representation may depend on A through attention. Changing A can therefore change B's correct representation even if B's text remains identical.

To isolate this dependency, use an illustrative calculation, not a transformer implementation. Let A supply the number 2. Let B supply 3. Let the contextual representation of B be their sum, 5. If A becomes 7, the correct sum becomes 10. A cache indexed only by B's unchanged value of 3 would wrongly reuse 5. The dependency changed even though the local input did not.

Exact reuse consequently needs more than a matching piece of text. Relevant preceding context, positions, attention rules, model parameters, and numerical configuration must remain compatible. Adding a suffix to an unchanged causal prefix differs from editing the middle of that prefix. Likewise, computing two blocks separately and joining their caches does not automatically reproduce computing the concatenated text together.

This is why cache validity matters separately from cache capacity. More memory can retain more states, including states that are no longer appropriate. A high hit rate does not establish correct planning.

### Smaller groups reduce the cost of an update but remove interactions

KEEP groups stable records together and computes changing records separately. A ten-step unchanged interval controls the stable classification. [Manuscript v2, PDF pp. 3–4, Section 4.1](https://arxiv.org/pdf/2602.23592v2#page=3).

The tradeoff can be understood without assuming the grouping algorithm is perfect. Imagine four records of 100 tokens each. Suppose the first changes and the four were cached as one causally connected unit. As many as 400 token positions may then need reconsideration. Separate record caches could limit rebuilding the changed record to 100 positions. These counts illustrate affected input positions, not a fourfold runtime guarantee. Attention work, cache transfer, and reconstruction of interactions have their own costs.

Separation also changes what was computed. If record B needs information from record A, B's independently produced cache omits that contextual contribution. Making every group smaller can therefore reduce update work while making the cached state a poorer approximation to joint processing.

Conversely, grouping records that rarely change can preserve useful interaction within the group. The saving depends on future stability, not merely past stability. An object remaining stationary for ten steps does not prove that it will remain stationary at step eleven. A sound implementation must detect an update and change the affected state. The historical stability label is not permission to ignore new evidence.

There is also a transition cost. Suppose rebuilding a group costs six milliseconds and avoids one millisecond on each later request. Six requests then only recover that cost in an otherwise unchanged toy system. Frequent changes between grouping modes could consume the benefit. These are explanatory numbers, not KEEP timings.

### Why choosing only directly relevant records can miss a dependency

Suppose the instruction is to collect an object. One record identifies its container; another identifies the container's location. The second can matter because the first matters, even if its wording has little direct similarity to the instruction. This is a dependency within the planning task, not an analogy.

KEEP repeatedly updates record-importance scores using attention from a selected relevant set, then recomputes selected records at the next layer. [PDF p. 4, Section 4.2](https://arxiv.org/pdf/2602.23592v2#page=4).

For a numerical illustration of indirect importance, take records A, B, and C. Let their direct scores be 0.8, 0.1, and 0.1. Selecting one record initially chooses A. If A's attention to those records is 0.1, 0.8, and 0.1, the next selection chooses B. B was weakly selected directly but strongly connected to the initially relevant record. This example illustrates propagation only; it is not a recovered KEEP execution trace.

Attention-based importance remains a numerical selection rule, not a proof that the selected statements form a valid logical argument. A needed fact can receive a low score; a strongly attended record can be irrelevant or incorrect. Recomputing selected states also cannot recover an observation that was never retrieved.

A stopping rule needs scrutiny too. A selected set becoming unchanged is a fixed point of the selection procedure, not proof of planning correctness. Iteration is not automatically convergent. If A points only to B and B points only to A, a top-one update alternates forever. This constructed counterexample does not show that KEEP encountered a cycle. It identifies a reproduction question. Verify iteration limits, tie handling, and cycle behavior in the implementation. Do not assume that every attention matrix stabilizes.

### Why doing less computation can expose more transfer time

Recomputing a state uses execution resources. Reusing a state stored in host memory requires loading it to the GPU. Avoiding one kind of work can increase dependence on the other.

KEEP discards a record's intermediate state once it stops recomputing that record; subsequent layers must reuse its caches. It uses early transfer slack to preload those future caches. [PDF pp. 4–5, Section 4.3](https://arxiv.org/pdf/2602.23592v2#page=4).

The consequence of discarding the intermediate state is important. Computing a new state at layer five generally requires its input from layer four. Keeping only an old key and value does not necessarily retain everything needed to reconstruct that input. Restarting computation later would require additional retained state or repeated earlier work. The restriction is a system design choice, not a theorem that the record has become permanently unimportant.

Consider a simplified schedule. An early computation takes four milliseconds; loading the immediately next layer's required data takes one. If the transfer engine would otherwise sit idle, there are three milliseconds available for data needed farther ahead. Assume a later layer needs a three-millisecond transfer. Its immediate predecessor provides only one millisecond of computation to overlap it. A next-layer-only schedule exposes two milliseconds of waiting. An early preload can remove that wait. This works if the future data is already known, buffers are available, and no other critical transfer is delayed.

None of the transfer bytes disappeared. Their timing changed. Loading future data too early can occupy scarce GPU space or delay nearer work. A complete timing analysis must include those resource constraints and the point at which the decision becomes available. It must not merely add nominal compute and transfer rates.

### What the reported numbers mean

The evaluation uses ALFRED/WAH-NL, Qwen-2.5 14B/32B, and one A6000; 32B uses INT4 weights. For ALFRED 32B, CacheBlend and KEEP respectively report 41.37%/45.50% success and 1.209/0.635-second TTFT. The 2.68× full-recomputation comparison is the 40-segment case. [PDF pp. 5–6, Table 1 and Figure 9](https://arxiv.org/pdf/2602.23592v2#page=5).

From the table, the success-rate difference is `45.50 − 41.37 = 4.13 percentage points`. Relative to 41.37%, that is approximately 9.98%, not 4.13%. Likewise, `1.209 / 0.635 ≈ 1.90` is a latency ratio; the corresponding reduction in waiting time is approximately 47.5%. Stating the denominator prevents superficially similar percentages from being confused.

A faster first response is not automatically a proportionally faster completed physical task. Take an illustrative action cycle with one second of planning and nine seconds of execution. Halving planning produces a 9.5-second cycle. That is only about 1.053× faster overall. Failed actions and replanning can further change the total. This example is not a reconstruction of ALFRED timing.

### The artifact still needs accuracy–latency equivalence checks

The matching title and authors connect the preprint to the [DAC program entry](https://63dac.conference-program.com/presentation/?id=RESEARCH1081&sess=sess137), but final-proceedings equivalence has not been established. The public repository, inspected at revision `493388b11e9cbbe0b323a4eb770e2b9bd0a25ed7`, explicitly separates Transformers-based accuracy evaluation from vLLM-based latency evaluation and requires different environments. [Pinned README, installation section](https://github.com/PKU-SEC-Lab/KEEP_Embodied_Memory/blob/493388b11e9cbbe0b323a4eb770e2b9bd0a25ed7/README.md#install).

Separate implementations can be useful, but combining their results requires checking that they make equivalent selections and updates. Reproduction should compare model and tokenizer revisions, prompts, retrieved records, and grouping transitions. It should also compare recomputation decisions, positional handling, numerical precision, and output behavior. Otherwise, the measured speed and measured success might describe different effective methods. README inspection alone neither proves nor disproves that equivalence.

No model or planner was executed here. The [current evidence card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research1081) now identifies the recovered source; historical capture remains available. The broader lesson is a testable dependency between reuse, update scope, and computation placement. It is not an established claim that every agent should use this design.

<span id="explanation-dac-2026-research1028"></span>

## Ctxmem: who handles a memory access when the data is on flash?

### An addressable capacity is not a uniform access cost

A program issues a load to obtain a value or a store to change one. Its address identifies the requested bytes. That interface does not specify how the machine ultimately obtains them. A requested value might already be in a processor cache. It might be fetched from DRAM. Or it might require a much longer operation behind a memory-expansion device.

DRAM is working memory; an SSD supplies storage through a controller and flash media. Combining the two can provide a fast resident subset backed by a larger capacity. The combined system still needs to identify which data is resident and fetch absent data. It must also preserve modified data before reusing its space. A byte-addressable interface does not make every physical transfer one byte long or give flash the service time of DRAM.

For example, suppose an eight-byte load causes a 4,096-byte page to be fetched. The transfer then supplies 512 times the immediately requested bytes. If subsequent loads use the rest, that larger transfer can be worthwhile. If none do, most transferred bytes provided no immediate application benefit. These are constructed sizes, not Ctxmem's recovered page or transfer sizes.

The DAC description identifies Ctxmem as an OS–hardware design combining CXL, DRAM, and flash. Its stated components are asynchronous page-fault handling with device-side data movement, a dynamic direct-mapped cache, and hardware access profiling. [Official description, first two paragraphs](https://63dac.conference-program.com/presentation/?id=RESEARCH1028&sess=sess162). A full manuscript was not recovered, so the following explains the necessary concepts and obligations without inventing its exact implementation.

### A page fault is a request for resolution, not necessarily a program error

A virtual address belongs to the address space presented to a program. The processor uses translation information to determine the backing location and allowed operations. A page is a range managed as a unit by that translation system. If a required mapping is absent or does not allow the access, execution can enter a page-fault handler.

Some faults are legitimate parts of memory management. The system may need to obtain a valid page before allowing the instruction to continue. Other faults are invalid accesses and must not be converted into successful reads. This distinction matters when fault handling is moved partly into hardware: faster service cannot replace permission checking.

A cache miss inside a device and a processor-visible page fault are also different events. The former says that a particular internal copy is absent. The latter arises from address translation or access control. Connecting them requires a defined mechanism. The description does not expose enough detail to establish how Ctxmem creates, communicates, and resolves each kind of event.

### Asynchronous handling does not let an instruction use missing data

An operation is asynchronous when its initiation and completion are separated, allowing some other activity between them. That does not remove the dependency of a load on its result. The thread needing an absent page may still wait. Meanwhile another thread, the operating system, or a device performs useful work.

Imagine that serving a fault involves ten microseconds of host processing and a 100-microsecond storage operation. It also involves ten microseconds of completion work. Serial elapsed time is 120 microseconds. Suppose an offload reduces the host work to two microseconds at each end. Elapsed time then becomes 104 microseconds under this simplified model. Host processing falls from 20 to four microseconds, an 80% reduction, while elapsed time falls by only about 13.3%. These are not Ctxmem measurements.

With many independent requests, freeing host processing can improve throughput even when each request still waits substantially for storage. With only one dependent request at a time, that concurrency benefit may be unavailable. Neither behavior can be inferred from the word “asynchronous” alone.

### Moving the bytes and publishing the mapping are separate responsibilities

The data movement portion obtains the page contents and places them at their destination. Other responsibilities include deciding whether the access is allowed and reserving destination space. They also include preventing conflicting changes and announcing that the page is safe to use. Calling the first portion a data plane does not imply that a device independently owns all those decisions.

A conceptual fill has a dependency sequence:

| Stage | Required condition before proceeding |
| --- | --- |
| Accept the request | The requested range and permissions are valid. |
| Reserve a destination | Its old contents are no longer needed there, or have been preserved. |
| Transfer the page | Readers cannot mistake incomplete contents for a valid resident page. |
| Publish availability | Data and mapping metadata describe the same completed version. |
| Resume waiting work | The instruction can access the intended bytes under the intended permissions. |

This is a correctness checklist, not Ctxmem's recovered state machine. Two threads faulting on the same page may require shared completion handling. Two competing fills must not overwrite each other's destination. Suppose the program unmaps an address while a transfer is pending. A late completion must not publish obsolete data into a newly assigned mapping.

Linux's userfaultfd documentation gives a concrete, separate example of the publication obligation. Its page-delivery operations prevent a reader from seeing a partly populated page. They normally wake blocked faults after resolution. [Kernel documentation, “Resolving Userfaults”](https://docs.kernel.org/admin-guide/mm/userfaultfd.html#resolving-userfaults). This supports the explanation of atomic visibility; it is not evidence that Ctxmem uses userfaultfd or follows that API.

### Direct mapping makes lookup simple but can waste available capacity

A direct-mapped cache gives each backing item one eligible slot under the current mapping. The controller can calculate that slot and check its tag, which identifies the stored item. Suppose two frequently used items map to the same slot. They cannot remain resident together under that mapping even when other slots are empty.

Consider four slots with the illustrative rule `slot = page number modulo 4`. Pages 0 and 4 both map to slot 0. Starting empty, the access sequence `0, 4, 0, 4, 0, 4` misses six times if each request replaces that slot. Slots 1–3 remain unused. The requested set has only two pages, smaller than the cache capacity, yet conflicts prevent reuse.

Suppose a different placement allowed the two pages to occupy distinct slots. The same sequence could then incur two initial misses followed by four hits. This is a comparison between toy placement rules, not a claim about Ctxmem's dynamic mapping algorithm. The word “dynamic” leaves important questions unanswered. What changes? How is the new location found? What metadata is needed? How does an in-flight access survive a mapping change?

Remapping also has a cost. Suppose rearranging data costs 20 microseconds and prevents a five-microsecond miss on each later reuse. Four avoided misses merely repay the move. A rapidly changing workload may not provide enough reuse before the next rearrangement. A better utilization percentage is therefore insufficient without movement and lookup costs.

### Access profiling observes the past; placement spends resources on the future

A hot page is one expected to be used enough to justify fast-memory space. Hardware profiling can count or sample accesses. A counter is an observation over a particular interval, not direct knowledge of the next interval.

Suppose page A receives 100 accesses in one interval and none in the next. Page B goes from zero to 100. A cumulative policy may retain A too long. A short recent window adapts more quickly but can respond to brief bursts that never repeat. Comparing policies therefore requires the observation window, sampling rate, update cost, and behavior when the workload changes.

Raw access counts can be misleading too. Ten avoided misses saving two microseconds each are worth 20 microseconds of serial waiting in a toy calculation. Five avoided misses saving ten each are worth 50. A frequency-only choice favors the first page even though the second offers more saved time under those assumptions. Overlap and interference can change the comparison again.

Profiling and migration need to be evaluated together. A perfectly accurate classification arriving after the relevant accesses is not useful for those accesses. A timely but noisy classification may still help, provided its unnecessary transfers do not displace more valuable work.

### Modified pages add correctness, traffic, and endurance questions

A clean cached page matches its backing copy and can potentially be discarded. A dirty page contains modifications not yet reflected in that copy. Reusing its slot without preserving those modifications loses data. Preserving them generates traffic and may require waiting for another resource.

In a constructed example, an application changes eight bytes in each of 100 otherwise separate pages. Suppose eviction writes 4,096 bytes per page. It transfers 409,600 bytes for 800 bytes of application changes. That is a ratio of 512. This describes a hypothetical page-write policy, not flash's internal physical write amplification and not Ctxmem's actual policy. Flash management may add further writes; coalescing could reduce repeated writes. Neither behavior is established by the description.

Preserving dirty data during normal eviction is also distinct from guaranteeing durability after power loss. A value copied into volatile device DRAM may still disappear on failure. A persistence claim needs a completion contract, failure model, and recovery test beyond ordinary read/write correctness.

### The evaluation claim remains simulation-backed and condition-incomplete

The official description reports gem5 evaluation, a 1.4× execution-time improvement, and doubled throughput against conventional CXL-SSD. It does not specify the benchmark suite, simulator configuration, or aggregation behind those figures. [Official description, final paragraph](https://63dac.conference-program.com/presentation/?id=RESEARCH1028&sess=sess162).

The bounded conclusion is therefore OS–hardware co-designed CXL tiered-memory evaluation, not demonstrated general end-to-end memory-system improvement. The result still needs workload-level latency distributions, migration and page-fault counts, queue and bandwidth accounting, and dirty-page behavior. It also needs energy, endurance, and a real-device check. Only then can the two headline ratios be treated as portable system gains.

Suppose “1.4×” means baseline time divided by proposed time. A 140-second baseline then becomes 100 seconds. That is a 28.6% time reduction, not 40%. That interpretation needs the missing measurement definition. A 2× throughput result can coexist with a smaller single-job speedup if concurrency, host utilization, or workload mix differs. Those are possible explanations, not recovered experimental conditions.

A useful reproduction would separately measure fault detection, host processing, queueing, flash service, page transfer, mapping publication, and application progress. It would vary working-set size, conflict-heavy addresses, dirty-page frequency, concurrent faults, and workload changes. Device queues, DRAM capacity, link bandwidth, storage timing, and simulated operating-system paths need explicit configurations. The name of a simulator alone establishes none of those choices or their agreement with hardware.

Exact-title and author searches, including [Kan Zhong's older publication page](https://zhongkan.github.io/), did not recover the manuscript or artifact in this pass. An unrelated software package with the same name is excluded. The [evidence card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research1028) therefore remains description-backed; there are no paper-page locators to supply honestly. No kernel changes, memory migration experiment, or simulator run was performed here.

Ctxmem and RememTier both concern hybrid memory capacity, but that alone does not make their gains comparable. The useful joint question is whether access granularity, placement, and ownership of migration reduce total application waiting. The capacity and workload must be the same. Answering it requires the missing conditions and a common experiment, not combining their headline ratios.

<span id="explanation-dac-2026-research270"></span>

## 3D-ReSAC: nearby memory still needs refresh and communication

### Why a small batch changes the balance between arithmetic and movement

A linear model layer multiplies an input by a matrix of weights. For one input vector and a matrix with `M × N` entries, it performs approximately `2 × M × N` arithmetic operations. This counts multiplication and addition separately. If each weight occupies two bytes and must be fetched once, weight traffic alone is `2 × M × N` bytes. That is about one operation per byte moved, before input and output traffic.

Suppose eight input vectors can share one fetched copy of the matrix. Arithmetic then rises eightfold while that weight traffic can remain the same. The idealized ratio becomes eight operations per weight byte. This assumes sufficient local storage and a schedule that actually reuses the weights; batching does not guarantee it. The example explains why a low-batch workload can demand considerable memory traffic without using all available arithmetic capacity.

Placing processing near stacked DRAM can shorten some transfers and expose more parallel memory access. It does not remove the need to maintain the stored bits or exchange results between processing regions. Those are the two overheads addressed by the official 3D-ReSAC description: sequential refresh-skip and ArrowMesh communication. [DAC description, problem and method paragraphs](https://63dac.conference-program.com/presentation/?id=RESEARCH270&sess=sess116).

### Refresh preserves a physical state, not a software copy

A DRAM cell represents data using stored electrical charge, which leaks over time. Refresh restores the state before leakage makes the stored value unreliable. Accessing a row involves sensing and restoring its cells; refresh also consumes memory resources that may otherwise serve requests. [RAIDR, PDF pp. 1–2, introduction and DRAM background](https://istc-cc.cmu.edu/publications/papers/2012/raidr-isca12.pdf#page=1). This older paper supports the physical explanation, not 3D-ReSAC's unrecovered policy or hardware assumptions.

Skipping refresh is safe only in one case. The required data must remain valid until it is restored again or is no longer needed. Several distinct arguments could support a skip. A qualifying operation has already restored the row. Or the data will be overwritten before it is used. Or validated retention information permits a longer interval. These are possible classes of justification, not claims about which one 3D-ReSAC implements.

An ordinary processor cache hit does not establish that a DRAM row was recently restored. The request may never reach DRAM. Similarly, accessing one row says nothing about an untouched row. A correct skip decision must track the physical event that matters, at the granularity it actually protects.

### The worst gap matters more than the average access frequency

Use a deliberately simplified retention model: a row must be restored within ten milliseconds of its previous restoration. Restorations at times 0, 8, and 16 milliseconds have eight-millisecond gaps. Removing the middle event creates a sixteen-millisecond gap and violates the model. Conversely, an independent qualifying restoration at time 7 could make a separately planned event at time 8 redundant. This holds provided the next event still meets the deadline.

These are illustrative deadlines, not a DRAM specification. The important quantity is the largest gap for each affected row. A region accessed heavily for one second and then left idle can have a high average access count. It can still contain rows overdue for refresh.

Retention characterization itself needs margins and appropriate operating conditions. Primary retention research identifies dependence on stored data patterns and variation over time. [Authors' retrospective, abstract](https://arxiv.org/abs/2306.16037). A past successful test is therefore not automatically a permanent bound for every cell and temperature. The missing 3D-ReSAC manuscript must establish its particular correctness argument; the phrase “refresh-skip” is not that argument.

### Sequential control can save metadata only under a usable access structure

Keeping one status bit for each of one million rows takes 125,000 bytes. A single pointer into that range needs only 20 bits. That arithmetic explains why replacing per-row state with a compact sequential description could save storage. However, the pointer cannot describe every possible subset of restored rows.

For example, one boundary can represent “all rows before this position have been handled”. Without extra state or restrictions, it cannot represent arbitrary holes. Such holes are caused by skipped, reordered, or interrupted accesses. A compact design must either exploit a real ordering property, record exceptions, or conservatively perform extra work.

This is an information-representation tradeoff, not a reconstruction of 3D-ReSAC's controller. Its title does not establish whether it uses a pointer, bitmap, counter, or another scheme. To evaluate the claimed area efficiency, the missing evidence needs actual state size, control logic, and timing. It also needs behavior when the assumed sequence is disrupted.

### Partitioning a matrix determines which results must move

Suppose two processing regions split the columns of a weight matrix. Each has different weights and the corresponding part of the input. They compute partial outputs that must be added to obtain the full result.

For a concrete dot product, let weights be `[1, 2, 3, 4]` and input be `[5, 6, 7, 8]`. The first region computes `1×5 + 2×6 = 17`; the second computes `3×7 + 4×8 = 53`. The required output is 70. Producing 17 and 53 locally is not completion: some communication and addition must combine them.

A reduction combines contributions into a result. An all-reduce additionally makes the combined result available to every participating region. Whether all regions need it depends on where the next operation runs. A row-wise matrix partition has different requirements. Each region can compute complete but different output elements. It may still need the entire input. Placement can therefore exchange output-combination costs for input-distribution costs.

These are mathematical consequences of partitioning, not recovered ArrowMesh routes. The name alone does not establish its links, routing rules, collective schedule, buffering, or deadlock avoidance.

### High link utilization is useful only when it advances required work

Suppose 64 megabytes of required data must cross a network cut whose aggregate usable bandwidth is 16 gigabytes per second. Transmission across that cut then takes at least four milliseconds, using decimal units. Adding links elsewhere does not change this bound. Improving routing can help if it reduces unnecessary crossings or uses available capacity at the constrained cut.

Utilization measures how busy a resource is over an interval. A link can be fully busy carrying duplicated data, retransmissions, or work that is not delaying completion. Conversely, a short critical transfer can matter even when average utilization is low. A communication comparison should measure useful completed collectives and application latency alongside link occupancy.

Numerical correctness also needs attention. Changing a reduction order can change floating-point rounding even when exact real-number sums are equal. A performance result should retain its arithmetic precision and output-quality checks instead of assuming every schedule is bit-identical.

### The two overhead reductions cannot simply be added

Consider a hypothetical 100-millisecond execution. It has 70 milliseconds of other work, ten of exposed refresh delay, and twenty of exposed communication delay. Eliminating the refresh delay and halving communication gives `70 + 0 + 10 = 80` milliseconds, or 1.25× speedup. It does not produce a 150% total-time reduction by adding the component percentages.

Even this calculation assumes disjoint exposed delays. If communication already overlaps refresh, independently counted savings can refer to the same waiting interval. Faster memory service can also move the limiting resource to the network. Joint evaluation must measure the new schedule, not sum isolated optimizations.

The official description reports 7–100% lower refresh overhead and 53–75% lower communication overhead. It also reports latency ratios of 1.12–2.02× across unspecified low-batch workloads. [DAC description, results paragraph](https://63dac.conference-program.com/presentation/?id=RESEARCH270&sess=sess116). A 100% overhead reduction does not establish that refresh is physically unnecessary indefinitely. It may concern a bounded measured cost whose definition is unavailable. Nor should the largest values from separate ranges be assumed to come from one configuration.

### What remains necessary to judge the proposal

A reproducible assessment needs model names, batch and sequence sizes, numerical formats, and matrix partitioning. It also needs stack organization, process assumptions, refresh deadlines, temperature conditions, and link topology. Refresh safety requires per-row timing or an equivalent proof under the supported execution model. Communication needs correctness and progress tests under the same partitioning used for latency measurement. Area and power claims need their own implementation evidence.

Fresh exact-name and author/topic searches recovered the official description, not a full manuscript or artifact. The [current evidence card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-dac-2026-research270) remains description-backed. No paper pages, controller algorithm, device test, or network simulation are claimed here.

The connection to the wider chapter is specific. Moving computation closer to stored weights can expose maintenance and inter-region dependencies. These were previously less visible in total runtime. That is a testable design interaction. It is not proof that every low-batch model benefits from this architecture. It is also not proof that its ratios transfer to another stack.

<span id="explanation-isca-2026-program-004"></span>

## Cerberus: making several error decoders cooperate

### Extra bits help only through a defined relationship to the data

An error-correcting code stores a constrained representation of the data. Some bit strings are valid codewords; others are not. A decoder uses these constraints to detect inconsistency and, within a specified error model, identify the original value. Redundancy is the extra stored information that makes those constraints possible.

For a simple example, store data bits `a` and `b` with `p = a XOR b`. XOR is addition modulo two: equal bits produce zero and unequal bits produce one. The valid triples are `000`, `011`, `101`, and `110`. Checking `a XOR b XOR p` yields zero for every valid triple.

If one bit flips, that check becomes one, revealing an error. But it does not identify which bit flipped: all three single-bit possibilities produce the same check result. If two bits flip, the check returns zero and the corruption can be missed. Adding a check is therefore not equivalent to obtaining arbitrary correction capability.

### A syndrome records which constraints fail

A syndrome is the collection of check results. Each possible single-bit error has a syndrome determined by the checks that include that bit. If two locations have identical syndromes, the decoder cannot distinguish their single-bit errors from those observations alone.

Consider an illustrative three-bit repetition code with valid words `000` and `111`. Use checks `x1 XOR x2` and `x2 XOR x3`. Starting from `000`, a flip in bit 1 produces syndrome `10`; bit 2 produces `11`; bit 3 produces `01`. The distinct syndromes allow single-bit correction.

Now flip bits 1 and 2, producing `110`. Its syndrome is `01`, the same as a single flip in bit 3. A decoder assuming one error flips bit 3 and produces `111`, a valid but wrong word. It has increased the distance from the original from two wrong bits to three. This is a miscorrection, not merely a failure to detect an error.

The example explains why placing two decoders in sequence does not automatically combine their correction strengths. The second receives the first decoder's output, including any new damage it introduced.

### Fault location determines which decoder can observe it

On-die protection operates inside the memory device. Link protection concerns transmission. System protection is checked at the controller. A fault introduced after an on-die decoder has finished cannot be corrected by that earlier invocation. Conversely, a write-path fault detected before storage can potentially be retried before it becomes stored corruption.

Cerberus uses shared redundancy across write-link detection/retry, on-die read correction, and controller recovery. Its 32-bit-redundancy configuration protects 256 data bits in a 288-bit codeword. [Preprint v1, PDF p. 7, Section V-B](https://arxiv.org/pdf/2605.02220v1#page=7).

The stages have different opportunities. Retransmission requires a trustworthy source copy and a recoverable transfer failure. Stored corruption may lack that source. Retrying a permanent fault can repeatedly return bad data. A retry policy therefore needs an eventual failure outcome. It should not assume every retry succeeds.

### Containing a local mistake can preserve system-level recoverability

Cerberus constrains on-die miscorrection for errors within one 16-bit symbol to that symbol. The controller corrects one symbol or two bit errors. [PDF pp. 7–8, Sections V-B and V-C](https://arxiv.org/pdf/2605.02220v1#page=7).

A symbol is a defined group of bits treated as one unit by a code. To see why containment matters, use three illustrative four-bit symbols initially equal to `0000 | 0000 | 0000`. A fault produces `1100 | 0000 | 0000`. Suppose a local decoder wrongly changes another bit in the first symbol, producing `1110 | 0000 | 0000`. More bits are wrong, but only one symbol is affected. A downstream code capable of correcting any one symbol still has an applicable guarantee.

If instead the local decoder changes the second symbol, producing `1100 | 1000 | 0000`, two symbols are affected. The same downstream single-symbol guarantee no longer applies. The issue is the shape of residual errors, not only their bit count.

This toy example is not a Cerberus codeword or decoder run. It also does not extend a single-region containment argument to arbitrary simultaneous faults across regions. A complete guarantee must state which input error patterns it covers. It must also prove that earlier stages keep those patterns within the later stage's correction set.

### Sharing parity requires compatible constraints

The manuscript requires device checks to be linear combinations of system checks. [PDF p. 8, Section V-C3](https://arxiv.org/pdf/2605.02220v1#page=8).

Here is the meaning without assuming familiarity with matrix algebra. Suppose the system enforces two equations: `a XOR b XOR p = 0` and `b XOR c XOR q = 0`. XORing the equations cancels the two copies of `b`, giving `a XOR c XOR p XOR q = 0`. Every word satisfying both original equations necessarily satisfies this derived check.

An intermediate device can therefore use the derived check without requiring a new independent parity bit. But one derived check cannot distinguish every error that the two original checks distinguish. Shared encoding does not give each layer all the information available to the final decoder.

Duplicating the same parity calculation twice also does not create two independent constraints. Compatibility and independence are different properties. The co-design task is to choose checks that are compatible across layers while retaining the distinctions each decoder needs.

### Correction, detection, and retry are different outcomes

Correction returns the intended data. Detection without correction reports that the data cannot safely be supplied. Silent corruption returns wrong data without an adequate warning. A system can improve detection while correcting no more cases. That can still prevent an application from silently accepting a wrong answer. It does not improve availability in the same way as successful recovery.

The evaluation uses ten million random injections per scenario and counts link-detected failures as corrected through retry. Performance uses Accel-Sim with a V100-derived/HBM4 configuration; normal-path timing includes detection, not rare correction. [PDF pp. 9–10 and 12, Sections V-E and VI](https://arxiv.org/pdf/2605.02220v1#page=9).

Consequently, a reported corrected fraction must be read with its retry assumption. It does not necessarily mean the decoder repaired the originally received bits without another transfer. A deployment with persistent link faults or a retry deadline needs separate measurements.

Random injection is also conditional on the sampled fault model. Even zero observed failures in ten million independent representative trials would not prove zero failure probability. Under those assumptions, an approximate 95% upper bound is `3 / 10,000,000`, or three in ten million. That calculation is illustrative statistical reasoning, not a confidence interval supplied by the paper. Nonrepresentative or dependent trials weaken the interpretation further.

Similarly, a rounded percentage displayed as 100% is not automatically a mathematical guarantee. The reliable distinction is among three things. These are a proved covered set and sampled outcomes within a set. The third is assumptions about how often real hardware enters that set.

### Storage savings are not proportional application-speed savings

The paper compares 32 versus 48 redundancy bits per 256 data bits. It reports 0.7% geometric-mean IPC improvement for the 32-bit configuration. Energy is modeled using HBM2E currents and scaling assumptions. [PDF pp. 12–13, Section VI-B](https://arxiv.org/pdf/2605.02220v1#page=12).

From those bit counts, redundancy falls by one third: `(48 − 32) / 48`. Total stored bits fall from 304 to 288, only `16 / 304 ≈ 5.26%`. These denominators answer different questions. Neither percentage directly determines die-area savings, because storage layout and peripheral circuits also occupy area.

IPC means completed instructions per clock cycle. If instruction count and clock rate are fixed, a 1.007× IPC ratio corresponds to about a 0.695% runtime reduction. Other delays can dilute even a substantial reduction in an encoder's own latency. The result should not be described as a one-third application speedup.

A modeled current estimate also differs from measured energy on a fabricated device. Sensitivity to transfer widths, activity, idle time, and current-scaling assumptions needs to accompany any extrapolation. A V100-derived simulation configured with a different memory model is not a measurement. It does not measure a retail V100 fitted with that memory.

### What this adds to the chapter—and what remains unverified

The [current card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-004) now points to selected method and evaluation sections rather than only the abstract. No encoder, decoder, fault-injection experiment, or hardware model was executed here; final-proceedings equivalence and independent validation remain open.

Cerberus and CLUE-ECC both raise a deeper question than how many parity bits are present. Which errors remain after an earlier protection stage? Can the next stage distinguish them? Their code layouts, physical interfaces, and evidence completeness differ. A joint comparison needs matching fault locations and residual-error definitions before ranking their protection or overhead.

<span id="explanation-isca-2026-program-008"></span>

## Lossless weight compression: a smaller representation must still feed computation

### Lossless relative to which input?

A weight is a numerical parameter used by the model. Its stored representation might be a floating-point bit pattern or a quantized integer accompanied by a scale. Lossless compression changes how that representation is stored while allowing its exact reconstruction. Quantization changes the set of representable values and can change the weights themselves.

These operations can be combined without becoming equivalent. Suppose an original weight is 0.37 and quantization represents it by integer 4 with scale 0.1, reconstructing 0.4. Losslessly compressing the integer preserves 4 exactly; it does not recover the original 0.37. The scale, offsets, and other required metadata must also remain available.

Bit-identical reconstructed weights are a strong local correctness condition. They do not alone prove bit-identical model outputs in some cases. This applies if the replacement computation changes accumulation order, arithmetic precision, kernels, or nondeterministic execution. A complete test should separate codec round-trip equality from operator equality and end-to-end model behavior.

### Why unequal frequencies create an opportunity to save bits

Four equally likely symbols need two bits each under a fixed-width representation. Suppose their probabilities are instead one half, one quarter, one eighth, and one eighth. A prefix code can then assign `0`, `10`, `110`, and `111`. No codeword is the start of another, so a decoder can identify boundaries without separators.

The average length is `0.5×1 + 0.25×2 + 0.125×3 + 0.125×3 = 1.75` bits per symbol. For this distribution it equals the entropy, calculated as the sum of each probability multiplied by `−log2(probability)`. Entropy describes an average under a source model, not a promise that every individual value gets a fractional-bit codeword.

The example uses an elementary prefix code to explain compression; it is not the paper's ANS codec. The key point is that common values can receive shorter representations while rare values consume longer ones. This holds provided decoding remains unambiguous.

### The measured histogram is not a universal limit on every possible compressor

The paper estimates per-tensor symbol entropy and weights the aggregate by tensor size. [Preprint v1, PDF p. 2, Section II-B](https://arxiv.org/pdf/2606.15789v1#page=2).

This is a useful reference for symbol-frequency coding. It does not exhaust every possible dependency in a sequence. Consider a million-bit string alternating `010101...`. Its individual-bit histogram is half zero and half one, giving one bit of marginal entropy per bit. But a representation that records the alternating pattern and its length can be much smaller. Correlation between positions supplies information that the marginal histogram ignores.

Conversely, a short payload close to its histogram bound may still need a frequency table, restart states, and tile offsets. It may also need padding and format metadata. These consume real memory. Comparing payload bits alone against the entire uncompressed allocation can overstate the usable capacity gain.

Aggregation matters too. Suppose one tensor has 100 weights at one bit each and another has 900 at four bits each. The weighted average is `(100×1 + 900×4)/1000 = 3.7` bits per weight. Averaging the two rates directly gives 2.5 and exaggerates compression of the actual model.

### Random access requires a place to start decoding

A matrix multiplication typically consumes rectangular pieces of a weight matrix, called tiles. A compressed stream may have a state that depends on everything decoded before it. Such a stream cannot be entered at an arbitrary byte offset and decoded correctly without restoring the appropriate state.

The proposed method uses independent tile streams with a shared layer codebook. It then decodes into GPU shared memory alongside matrix multiplication. [PDF pp. 5–7, Sections V-B/V-C](https://arxiv.org/pdf/2606.15789v1#page=5).

A codebook describes the symbol distribution used by the codec. A tile offset locates the encoded bytes. A decoding state identifies where the decoder is within its reversible transformation. These are distinct pieces of information. Independence at tile boundaries allows one tile to be requested without reconstructing all preceding tiles. However, it costs metadata and can limit the statistics available to compression.

For a toy calculation, 1,024 tiles with four-byte offsets require 4,096 offset bytes. Adding a 16,384-byte codebook gives 20,480 bytes before any other overhead. Against an eight-megabyte weight allocation using binary units, that is about 0.244%. Against a much smaller matrix the same shared table can be far more significant. These are illustrative sizes, not extracted model measurements.

ANS, or Asymmetric Numeral Systems, represents a sequence through reversible changes to an integer state. It also uses an associated stream of bits. Decoding identifies a symbol from the current state, updates the state, and draws more bits when needed. One stream has sequential dependencies; parallel work requires multiple states or independently decodable streams. Naming the codec does not automatically establish arbitrary access or unlimited parallelism.

### Fusing decompression avoids one kind of traffic, not every cost

Suppose an uncompressed weight tile occupies eight kilobytes and its compressed representation four. A separate decompression pass might read four kilobytes and write eight reconstructed kilobytes to global memory. Multiplication then reads those eight again. That is twenty kilobytes of weight-related global traffic before caching effects. Decoding directly into a local buffer can avoid that intermediate global write and read.

The decoder still executes instructions and uses registers, local storage, and synchronization. The local buffer also occupies space that other work might need. A reduction in global bytes does not establish a proportional speedup if decoding or arithmetic becomes the limiting step.

For three tiles, let decoding take two time units per tile and multiplication three. Serial execution takes 15 units. With two buffers, decoding can run at 0–2, 2–4, and 5–7. Computation runs at 2–5, 5–8, and 8–11, completing in 11. The third decode waits until time 5 before reusing the first buffer. This assumes no additional resource interference. If decoding rises to five units, it becomes the steady-state limit despite unchanged compressed size.

Buffer ownership is part of correctness. A producer must not overwrite a tile until the consumer has finished it. The consumer must not read before all required bytes are visible. Double buffering describes two storage slots. It is not a proof that the matching tile indices, readiness flags, and final pipeline drain are correct.

### Capacity gains and response-time gains answer different questions

Total GPU memory includes weights, KV state, temporary workspaces, and runtime allocations. Saving weight space can allow more simultaneous requests even if the operator handling each request becomes slightly slower.

Imagine an 80-GB budget with 30 GB of weights and 10 GB of other fixed allocations. Each request needs one GB of state. At most 40 requests fit under that toy model. Reducing weights to 20 GB raises the bound to 50 requests: a 25% increase, not the 33.3% weight reduction. If the per-request state doubles with longer sequences, those limits become 20 and 25.

Throughput counts total completed work per unit time. Time per output token measures how long a request waits between generated tokens. Larger batches can improve the former while worsening the latter. A serving system with a response-time requirement needs both, including slow requests rather than only the median.

### The source contains a batch-count discrepancy and a visible latency tradeoff

For Qwen-14B at length 1024 on one A100, Table II reports batch 47→60. The abstract and Section VI-C say 47→75. Table II gives throughput 1131→1217 tokens/s and median time per output token 71→81 ms. For Mixtral on four A100s, the corresponding rates are 241→391 and 110→170 ms. [PDF pp. 9–10, Table II and Section VI-C](https://arxiv.org/pdf/2606.15789v1#page=9).

The Qwen throughput ratio is approximately 1.076, while its median per-token wait grows about 14.1%. Mixtral's corresponding changes are about 1.622× throughput and 54.5% longer median wait. These are calculations from the reported pairs, not new benchmarks. Describing the result only as faster inference would hide the service-quality tradeoff.

The two Qwen batch counts cannot both describe the same maximum under identical conditions. The discrepancy remains unresolved here; the evidence card preserves the conflict rather than selecting the more favorable number. A reproduction needs exact allocator budgets, model format, framework revision, request lengths, and admission settings.

The NeuZip/DFloat11 comparison is a single-projection H200 experiment, not whole-model serving. [PDF p. 10, Section VI-D](https://arxiv.org/pdf/2606.15789v1#page=10). Its ratio must not be substituted for the end-to-end numbers above.

### What the chapter can conclude now

The [current card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-008) now records method and evaluation locators, the batch discrepancy, and the throughput/latency distinction. No codec, fused kernel, or serving workload was executed here. Final-proceedings equivalence, implementation correctness, and independent reproduction remain unverified.

The useful cross-paper connection is to placement and transfer scheduling. A compressed representation changes what must move and how much fast memory remains available. It also adds reconstruction dependencies. A valid comparison with expert offloading must include reconstruction, transfers, extra batching, and response-time constraints together. Compression ratio alone cannot decide which system is preferable.

<span id="explanation-isca-2026-program-045"></span>

## Vistara: making added capacity useful in a running service

### Capacity and access speed constrain different things

A server can run out of memory while its processors still have spare execution capacity. Adding another server provides memory but also duplicates processors, networking, power delivery, and operational overhead. Memory expansion attempts to add the constrained resource without duplicating the whole machine.

Suppose a service needs 3,000 GB of resident data and each server offers 750 usable GB. Ignoring replication, imbalance, and compute limits, four servers are required. At 1,000 usable GB each, three suffice: 25% fewer servers. This illustrates capacity-driven consolidation, not Vistara's measured fleet result. The smaller fleet is useful only if it still meets traffic, response-time, and failure-tolerance requirements.

Vistara's evaluated platform combines AMD Turin, 768 GB local DDR5, and 256 GB CXL-attached DDR4 through two ASICs. [Author-hosted paper, PDF p. 5, Table VI](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf#page=5).

An ASIC is a chip designed for a particular function. A memory expander accepts host requests through one interface and services attached memory through another. Address-based access remains available to the application, but requests cross additional controllers and links. Compatibility does not make old memory identical to local memory in latency or bandwidth.

Reused DIMMs also have costs beyond acquisition: testing, the expander board, firmware, spares, power, and cooling. Environmental benefit requires a comparison including avoided manufacturing and added operational energy, not simply a count of reused modules.

### The operating system must preserve the ability to move pages

The paper exposes CXL as a CPU-less NUMA node and uses movable-only allocations with transparent page tiering. [PDF pp. 6–8, Section IV](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf#page=6).

NUMA describes memory locations with different access costs. A CPU-less node supplies memory without an application-executing processor of its own. Keeping tiers identifiable allows software to place data according to those costs.

Migration copies a page and changes the mapping used by its consumers. It must preserve contents, permissions, and concurrent accesses. An allocation that cannot safely move can obstruct this policy if placed in a tier intended for rearrangement. Device discovery alone therefore does not establish safe, useful capacity.

Transparent tiering means applications need not place every allocation explicitly. It does not mean tracking and migration are free. Wrong predictions leave active data in a slow tier; moving it back consumes bandwidth and may displace other useful data.

### Cold capacity helps while active data still fits locally

Consider 75 GB local memory and 25 GB expanded memory. If only 60 GB of the 100-GB allocation is actively accessed, all active data could fit locally under ideal placement. At 90 GB active, at least 15 GB must lie elsewhere. No perfect hotness detector can overcome that inequality. Past inactivity helps predict placement, but does not guarantee that a page will remain idle after a workload changes.

Slower memory can nevertheless improve application latency by preventing much slower storage accesses. In a toy workload, a memory hit costs one unit and a storage miss 100. A 90% hit rate gives an average of 10.9. Suppose expansion raises the hit rate to 99%, while the average memory hit now costs two units. The new average is 2.98. Individual memory hits became slower, but many storage misses disappeared. These are illustrative timings, not paper measurements.

### Expansion and equal-capacity tests answer different questions

Production A/B tests use matched machines, CXL enabled or disabled, split traffic, and runs of at least a week. Separate equal-capacity tests vary tier ratios; at 1:1, DPP throughput falls 19%. [PDF p. 8, Section V-A; pp. 11–12, Section V-G](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf#page=8).

Enabling extra capacity asks whether expansion helps the existing machine. Holding total capacity fixed asks what happens when local memory is replaced by a slower tier. A design can win the first comparison and lose the second without contradiction. Both are needed to distinguish capacity relief from access-speed improvement.

Matched traffic and longer runs are stronger evidence than isolated peak bandwidth, but do not establish universal applicability. Reproduction still needs placement history, warm-up, admission policy, replication, and service-level targets. A production report is not an independently audited fleet experiment.

### Good aggregate utilization can conceal unfairness

The paper reports colocated-container imbalance and evaluates per-container local-memory bounds. [PDF p. 12, Section V-H and Table IX](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf#page=12).

Imagine two applications each needing 50 GB, sharing 75 GB of local memory. Giving one all 50 GB locally leaves the other only 25 GB locally. Aggregate utilization is perfect, but their access costs differ. Equal allocation is not automatically correct either: applications may have different priorities or sensitivity to delay. Fairness requires an explicit resource or service objective.

Slow requests also matter. A good mean can coexist with occasional stalls from queues or page movement. A statement about stable hardware latency does not guarantee application tails, which include software, scheduling, and network delays.

### The source's threshold numbers need reconciliation

Table X labels its baseline 273 ns but lists 258 ns. Adjacent prose alternates between roughly 75% and 60% for the threshold. [PDF pp. 12–13, Section V-I](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf#page=12).

For the reported 315-ns final row, the increase over 258 is about 22.1%; over 273 it is about 15.4%. The approximately 22% entry agrees with the former denominator, but this calculation does not authorize silently correcting the caption. The source conflict remains unresolved.

A hot-footprint threshold also depends on local capacity, competing allocations, and available bandwidth. It is not a universal CXL constant. Measure when the actual active set stops fitting and when the expanded path becomes limiting.

The [current card](../observed-subthemes/memory-hierarchy-and-persistence.md#paper-isca-2026-program-045) now uses the author-hosted manuscript instead of only the earlier social post. No device, kernel configuration, or fleet experiment was executed here. Deployment within an infrastructure containing millions of servers must not be converted into a claim. That claim would be that millions of servers have Vistara installed.

## What these fourteen papers jointly explain

The common question is not simply how to make memory faster. The system must retain a useful representation and keep it valid. It must place it where needed and transport it in time. It must also protect it against specified faults. Improving one part can increase demands on another.

| Question | Relevant papers | Boundary that must remain visible |
| --- | --- | --- |
| Where should computation and reused data reside? | HybriMoE, SAEM, MoE-Balance, RememTier | Prediction, transfer, migration, and competing work all cost resources. |
| Can stored information be reused or represented more compactly? | KEEP, lossless weight compression | Context validity and exact reconstruction differ from end-to-end quality. |
| What physical work remains near memory? | REFLEX, 3D-ReSAC | Row activity, refresh, and inter-region communication remain. |
| Can corrupted data be recovered? | Adaptive read retry, CLUE-ECC, Cerberus | Fault location and residual errors determine decoder guarantees. |
| Can the design operate as a complete system? | OpenSUN, Ctxmem, Vistara | Documentation, simulation, hardware, and production are different evidence tiers. |

These overlapping conceptual groups organize the reading; they do not silently replace the unreconciled taxonomy.

Three hypotheses follow from the explanations. First, placement should optimize avoidable waiting rather than only access frequency. Test this at fixed capacity while varying miss costs, concurrency, and prediction delay; added policy costs can invalidate the benefit.

Second, representation and placement should be evaluated together. Compression changes transfer bytes and available capacity but adds reconstruction. Cached state avoids reconstruction only while dependencies remain valid. Compare complete execution at fixed quality and response-time requirements, not merely at each design's largest possible batch.

Third, protection stages should be judged by what reaches the next stage. A local mistake confined to one symbol may remain recoverable; spreading it can invalidate the downstream guarantee. Test the composed error transformation rather than adding nominal correction strengths.

These are testable interpretations, not established long-term trends. Demonstrating a trend still requires comparable editions, source availability, workload conditions, and checks against selection effects. The fourteen-record sample does not supply that longitudinal proof.

## Persistence is a separate requirement

Persistent storage retains information across a specified failure such as loss of power. A value being present in a fast cache does not necessarily mean it has reached that persistent location. Software may need a defined ordering of updates. Then recovery cannot observe a mixture of incompatible old and new state.

The broad taxonomy label combines hierarchy and persistence, but a cache-placement result does not establish durability. A persistence claim needs its own failure model, definition of a completed update, and recovery experiment. Keep that distinction when reading papers grouped under this label.

## The current grouping is broader than one technical problem

The selected records include expert placement, CXL tiering and deployment, and near-memory execution. They also include weight compression, flash read retry, error-correcting codes, and scale-up networking. These are distinct questions about capacity, access, computation, communication, and reliability. Their shared placement under this label comes from the current coding. It is not evidence that they solve the same problem. It is also not evidence that they support a single comparative ranking.

In particular, error correction addresses recovery of data under a specified error model. Persistence addresses survival and consistency across a specified failure. Compression changes how many bits represent data. Tiering changes where data resides. Any of these can affect another, but a result in one does not establish a result in the others. The individual explanations clarify these branches; taxonomy reconciliation and independent review against primary evidence remain necessary before merging conclusions.

## The experiment that would make the result useful

Vary working-set size, reuse pattern, competing work, tier capacity, and transfer bandwidth. Include migrations, prefetches, eviction costs, and interference. Measure completion time and slow requests as well as cache hit rate. For persistent systems, also test the stated failure points and validate recovered state.

A strong conclusion explains which access behavior the policy exploits and where that behavior changes. That condition is necessary for deciding whether the method belongs in another system.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2025-research1019"></span>

### HybriMoE: Hybrid CPU-GPU Scheduling and Cache Management for Efficient MoE Inference

DAC 2025 · Record: `dac-2025-research1019`

[Read the step-by-step explanation](#explanation-dac-2025-research1019)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing HybriMoE explanation with the selected-section author-preprint assessment; separates CPU/GPU scheduling, expert prefetching and score-based caching, preserves phase-specific 1.33x and 1.70x claims, and makes accuracy, concurrency, aggregation and version boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Mixture-of-Experts inference can exceed GPU memory, forcing expert weights to move between CPU and GPU while unstable routing and uneven expert loads make fixed placement and naive offload schedules inefficient.

**Mechanism / artifact:**

HybriMoE combines dynamic intra-layer CPU/GPU scheduling, impact-driven inter-layer expert prefetching, and score-based expert caching on kTransformers and llama.cpp kernels; the selected assessment identifies 4-bit Marlin quantization as author-described, while exact commits and implementation provenance remain unverified.

**Workload — the work tested:**

Mixtral-8x7B-Instruct, DeepSeek-V2-Lite-Chat and Qwen2-57B-A14B-Instruct; prefill uses MT Bench, Vicuna Bench and ChatGPT Prompts at approximately 32, 128, 512 and 1024 input tokens, while decode uses ChatGPT Prompts. Cache ratios vary across 0.25, 0.5 and 0.75 GPU-expert residency settings.

**Hardware and manufacturing assumptions:**

NVIDIA RTX A6000 with Intel Xeon Gold 5220R and ten CPU cores; hybrid CPU/GPU inference with CPU-accessible expert storage and GPU expert cache. The assessment covers one identified hardware setup and does not establish hardware diversity or final-proceedings equivalence.

**Baseline — the comparison method:**

kTransformers

llama.cpp

Same models, prompts, token lengths, cache ratios, quantization, concurrency, software commits, warmup, measurement boundary and accuracy criterion are unspecified

**Reported measurements:**

The selected assessment reports 1.33x average TTFT/prefill speedup over kTransformers and 1.70x average decode-throughput improvement; aggregation weights, repeat count, variance, batch/concurrency settings and accuracy parity are not reported in the extracted prose.

**Limits on the conclusion:**

A cache hit, prefetch and CPU/GPU assignment are intermediate events, not an end-to-end speed guarantee. Measure policy-decision overhead, transfer bytes, unused prefetches, queueing, tail latency and complete request latency under the same workload and concurrency.

Prefill and decode have different dependency and token-count patterns; keep TTFT, time between tokens and decode throughput separate, and report quality or exact-output parity under the same numerical representation.

The selected primary assessment covers an RTX A6000/Xeon setup and selected implementation/evaluation prose. Exact commits, repeats, variance, aggregation weights, concurrency, accuracy parity and final-version equivalence remain unresolved; the evidence supports a bounded hybrid MoE scheduling/cache result, not universal CPU/GPU inference improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus selected author preprint implementation and experimental prose; final proceedings equivalence, full plotted data and independent review remain open. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://62dac.conference-program.com/?post_type=page&p=15&id=RESEARCH1019&sess=sess113)

DAC 2025 official description; arXiv v1 Sections IV-A–D, V and VI-A–B; selected primary conditions assessment; no independent reproduction or complete plotted-data transcription.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** primary_author_preprint

**Baselines:** kTransformers

llama.cpp

**Evidence locators:** DAC 2025 official description

arXiv S5

arXiv S6.SS1.SSS1

arXiv S6.SS2.SSS1-S6.SS2.SSS2

**Evidence url:** https://62dac.conference-program.com/?post_type=page&p=15&id=RESEARCH1019&sess=sess113

**Hardware or process assumptions:** NVIDIA RTX A6000 GPU and Intel Xeon Gold 5220R CPU with ten CPU cores; kTransformers and llama.cpp kernels; authors describe 4-bit Marlin quantization, but implementation provenance and exact software commits are not independently verified.

**Limits:** Only one identified CPU/GPU setup is assessed; hardware diversity is not demonstrated.

Batch/concurrency settings, repeat counts, variance, accuracy parity, and aggregation weights remain unknown.

Exact software commits and equivalence to the final proceedings version are unverified.

The selected-section extraction is not a complete full-paper adjudication or independent reproduction.

**Method or artifact:** Hybrid CPU-GPU inference system combining dynamic intra-layer scheduling, impact-driven expert prefetching, and score-based expert caching.

**Metrics:** 1.33x average TTFT speedup over kTransformers

1.70x average decode-throughput improvement over kTransformers

**Problem:** MoE expert activation and cache misses make CPU-GPU task-to-hardware mapping and offload management unpredictable under constrained GPU memory.

**Workload or benchmark:** Mixtral-8x7B-Instruct, DeepSeek-V2-Lite-Chat, and Qwen2-57B-A14B-Instruct; prefill uses MT Bench, Vicuna Bench, and ChatGPT Prompts at approximately 32, 128, 512, and 1024 input tokens; decode uses ChatGPT Prompts.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/hybrimoe-primary-conditions-v1.json)

[Assessed source](https://arxiv.org/html/2504.05897v1)

**Extraction scope**

Implementation and experimental prose; plotted data and malformed HTML ablation table not transcribed

**Identity status**

normalized_title_and_all_six_authors_match_program

**Conditions**

**Hardware:** **Gpu:** NVIDIA RTX A6000

**Cpu:** Intel Xeon Gold 5220R

**Cpu cores used:** 10

**Locator:** S6.SS1.SSS1

**Models:** **Names:** Mixtral-8x7B-Instruct

DeepSeek-V2-Lite-Chat

Qwen2-57B-A14B-Instruct

**Locator:** S6.SS1.SSS2

**Implementation:** **Base:** kTransformers and llama.cpp kernels

**Quantization:** 4-bit Marlin as described by authors; implementation provenance not independently verified

**Locator:** S5

**Prefill:** **Datasets:** MT Bench

Vicuna Bench

ChatGPT Prompts

**Approximate input tokens:** 32

128

512

1024

**Gpu expert cache ratios:** 0.25

0.5

0.75

**Locators:** S6.SS1.SSS5

S6.SS2.SSS1

**Decode:** **Dataset:** ChatGPT Prompts

**Locator:** S6.SS1.SSS5

**Metrics**

**Metric:** TTFT speedup

**Value:** 1.33

**Unit:** x

**Qualifier:** average

**Baseline:** kTransformers

**Aggregation:** across input lengths and cache configurations; weighting unspecified

**Locator:** S6.SS2.SSS1

**Metric:** decode throughput improvement

**Value:** 1.7

**Unit:** x

**Qualifier:** average

**Baseline:** kTransformers

**Aggregation:** model/cache comparison; weighting unspecified

**Locator:** S6.SS2.SSS2

**Interpretation limits**

Single identified hardware setup with cache-ratio variation is not demonstrated hardware diversity.

No attack evaluation establishes a connection to Icarus.

Selected-section extraction is not independent reproduction or complete full-paper adjudication.

Version pinned for reproducibility; equivalence to final proceedings version not verified.

**Remaining unknowns**

Exact software commits

Repeat count and variance

Batch/concurrency settings in extracted prose

Accuracy parity

Aggregation weights

**Independent review status**

pending

<span id="paper-dac-2026-research2945"></span>

### Rememtier: Rethinking Memory Tiering for CXL-Based SSD via Large Granularity Memory Access

DAC 2026 · Record: `dac-2026-research2945`

[Read the step-by-step explanation](#explanation-dac-2026-research2945)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing RememTier explanation with the official-description record; separates CXL tier placement, sparse-burst-resistant replacement, CXL.io access/reordering, execution time and swap-in latency, and makes capacity, protocol-path, contention and system-overhead boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Mixed datacenter workloads can let short-lived auxiliary access bursts pollute scarce fast memory, displace useful main-application pages, trigger swapping and increase application completion time.

**Mechanism / artifact:**

Workload-aware reversed memory tiering that dedicates CXL DRAM as a fast tier for main applications and isolates auxiliary tasks in host memory; Sparse-burst Resistant Page Replacement Policy distinguishes transient bursts from hot pages, with cacheable/streamed CXL.io accesses and data reordering. Page size, classifier state, allocation policy, reordering semantics and software path are unspecified.

**Workload — the work tested:**

Mixed K-means, Radiosity and ResNet50 workloads; contention levels, task priorities, working-set sizes, memory capacities, CXL SSD/DRAM ratio, page/transfer granularity and baseline tiering policy are unspecified.

**Hardware and manufacturing assumptions:**

CXL SSD plus CXL DRAM fast tier and host memory; CXL generation, link topology, device latency/bandwidth, firmware, host memory controllers, operating system, driver and storage software are unspecified. The source does not establish a fabricated or deployed system.

**Baseline — the comparison method:**

Conventional memory tiering

Same workload mix, memory capacity, CXL path, page size, placement priority, burst trace, software stack, warmup and execution/swap-in measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 35% lower execution time and more than 60% lower swap-in latency on mixed workloads; it does not provide absolute times, per-task effects, transferred bytes, migrations, tail latency, capacity ratios or the overlap/queueing boundary.

**Limits on the conclusion:**

CXL.io is not interchangeable with CXL.mem or a generic CXL memory-expansion path. Establish the request path, mappings, device behavior, link and software queues before interpreting a named protocol as a latency or capacity result.

Execution time includes computation, scheduling, memory accesses and overlap; swap-in latency is one component. Do not multiply or substitute the two percentages, and report main-task, auxiliary-task and aggregate effects separately under changing burst patterns.

The description omits CXL device conditions, page sizes, capacities, workload mix, baseline tuning and system overheads. The evidence supports workload-aware tiering and replacement as a proposed direction, not demonstrated general CXL-system performance or software-overhead bounds.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level conceptual explanation; no full paper extraction, cxl path measurement, burst classifier reproduction or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2945&sess=sess169)

DAC 2026 official description; existing chapter-level RememTier discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or implementation trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional memory tiering

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2945&sess=sess169

**Hardware or process assumptions:** CXL SSD plus CXL DRAM fast tier and host memory; CXL generation, link topology, device firmware, and software stack are unspecified.

**Limits:** The description omits CXL device latency/bandwidth, capacity ratios, workload mixes, page sizes, and baseline tuning.

Results may depend on the chosen burst patterns and fast-tier allocation policy.

Official description only; system-level memory and software overheads require paper-level verification.

**Method or artifact:** Workload-aware reversed memory tiering, sparse-burst-resistant page replacement, and CXL.io access modes with data reordering.

**Metrics:** Up to 35% execution-time reduction

More than 60% swap-in-latency reduction

**Problem:** Mixed datacenter workloads cause memory contention, page swapping, and memory pollution when auxiliary tasks interfere with primary applications.

**Workload or benchmark:** Mixed K-means, Radiosity, and ResNet50 workloads; contention levels, memory capacities, CXL SSD/DRAM configuration, and baseline tiering policy are unspecified.

</details>

<span id="paper-dac-2026-research270"></span>

### 3D-ReSAC: A Near-3D-Stacked-DRAM Processor with Area-Efficient Sequential Refresh-Skip and High-Link-Utilization Arrowmesh Communication for Fast Low-Batch LLM Inference

DAC 2026 · Record: `dac-2026-research270`

[Read the step-by-step explanation](#explanation-dac-2026-research270)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing 3D-ReSAC treatment into a paper-level reading; separates refresh-skip correctness from communication routing and end-to-end LLM latency, preserves the reported overhead and latency ranges, and makes stack, retention, thermal, workload and accounting boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Low-batch edge LLM inference is constrained by memory bandwidth and compute, while 3D-stacked DRAM adds refresh work and collective-communication overhead.

**Mechanism / artifact:**

Near-memory processor using 3D-stacked DRAM, an area-efficient sequential refresh-skip method, and high-link-utilization ArrowMesh communication; refresh-safety argument, controller state, routing, partitioning and collective schedule are unspecified.

**Workload — the work tested:**

Low-batch LLM inference; model suite, batch and sequence sizes, numerical formats, decode/prefill boundary, partitioning, accuracy requirement, concurrency and latency baseline are unspecified.

**Hardware and manufacturing assumptions:**

Near-3D-stacked DRAM processor with inter-region links and DRAM refresh control; stack organization, DRAM technology, process, row geometry, retention distributions, temperature, thermal limits, link topology/bandwidth, area and power accounting are unspecified.

**Baseline — the comparison method:**

Conventional 3D-stacked-DRAM accelerator

Baseline DRAM refresh policy

Baseline collective-communication scheme

Same model, batch/sequence sizes, partition, stack, retention/temperature conditions, link topology, precision, warmup and end-to-end latency boundary are unspecified

**Reported measurements:**

The official description reports 7–100% lower refresh overhead, 53–75% lower communication overhead, and 1.12–2.02× lower latency across low-batch LLM workloads; it does not map ranges to cases or provide absolute latency, throughput, accuracy, area, power, thermal or reliability results.

**Limits on the conclusion:**

Refresh skipping must preserve every affected row until its next valid restoration or overwrite. Access frequency is not proof of row restoration; require per-row timing or an equivalent retention argument across data pattern, temperature, process and variation conditions.

ArrowMesh link utilization is not collective completion. State the partition, routes, buffering, arbitration, reduction order, progress/deadlock behavior and useful bytes; a busy link can carry duplicated or non-critical traffic, and changed reduction order can change numerical results.

The refresh and communication percentages are component-level ranges and cannot be added or paired arbitrarily to infer the latency ratio. The official description omits stack, workload, controller, routing, thermal, area/power and accuracy conditions. The evidence supports a near-memory optimization direction, not demonstrated refresh safety or universal low-batch LLM acceleration.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level conceptual explanation; no full paper extraction, refresh correctness proof, thermal/device validation or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH270&sess=sess116)

DAC 2026 official description; existing chapter-level 3D-ReSAC discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, controller trace or device validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional 3D-stacked-DRAM accelerator

baseline refresh and communication schemes

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH270&sess=sess116

**Hardware or process assumptions:** Near-3D-stacked DRAM processor and high-speed links; stack organization, DRAM technology, refresh correctness, process, and thermal conditions are unspecified.

**Limits:** Wide ranges lack workload, stack, refresh policy, and communication conditions.

Refresh skipping must preserve data integrity; area, power, thermal, and reliability costs are unspecified.

Official description only; latency and correctness claims require paper-level verification.

**Method or artifact:** Near-memory processor with sequential refresh-skip and high-link-utilization ArrowMesh communication.

**Metrics:** 7–100% reduction in refresh overhead

53–75% reduction in communication overhead

1.12–2.02x latency reduction

**Problem:** Low-batch edge LLM inference is constrained by memory bandwidth and compute, while 3D-stacked DRAM adds refresh and collective-communication overheads.

**Workload or benchmark:** Low-batch LLM inference; model suite, batch sizes, sequence lengths, accuracy, and latency baseline are unspecified.

</details>

<span id="paper-dac-2026-research675"></span>

### SAEM: Stage-Aware Expert Management for Memory-Efficient MoE Inference in Chain-of-Thought Reasoning

DAC 2026 · Record: `dac-2026-research675`

[Read the step-by-step explanation](#explanation-dac-2026-research675)

**Updated source-backed reading card**

Reviewed 2026-09-07. Recovered extension; not the final proceedings version.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Expert movement during reasoning-model inference.

**Mechanism / artifact:**

Stage-based placement, token repacking, and CPU execution.

**Workload — the work tested:**

Qwen3-30B-A3B; ERNIE-4.5-21B-A3B-Thinking. MATH-500 calibration; AIME 2024 and GPQA-Diamond held out. Batches 1–8.

**Hardware and manufacturing assumptions:**

A100 80 GB; Xeon Gold 6326, 16 cores; host memory 512 GB.

**Baseline — the comparison method:**

MoE-OnDemand; Mixtral-Offloading; Fiddler; DAOP.

**Reported measurements:**

Throughput: 1.33× overall average; 1.54× calibration-matched average.

**Limits on the conclusion:**

Extension results, not automatically DAC results. Reproduction, quality parity, and independent review remain unverified.

**Source and location**

Evidence tier: Author preprint extending DAC; selected sections inspected. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/pdf/2608.21614v1)

PDF p. 1 version note; pp. 4–7 method/setup; pp. 9–10 controls/limitations.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art MoE inference runtimes

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH675&sess=sess142

**Hardware or process assumptions:** GPU plus CPU memory and transfer path for expert weights; interconnect, bandwidth, memory capacity, and CPU execution support are unspecified.

**Limits:** The description omits model and CoT trace, memory capacities, transfer cost, cache hit rate, and output-quality conditions.

Stage coherence may vary by prompt and reasoning workload, affecting generality.

Official description only; runtime and quality claims require paper-level verification.

**Method or artifact:** Stage-boundary detection, stage-aware expert placement/caching, token packing, and CPU execution integrated into an MoE serving runtime.

**Metrics:** 1.54x speedup under memory constraints

**Problem:** CoT decoding increases latency and memory use, while MoE expert weights exceed GPU capacity and token-uniform runtimes cause inefficient caching and GPU-CPU movement.

**Workload or benchmark:** Chain-of-thought MoE inference under constrained GPU memory; model, stage distributions, GPU/CPU capacities, quality metrics, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research461"></span>

### MoE-Balance: Unleashing the Full Potential of CPU-GPU Heterogeneity for Efficient MoE Inference

DAC 2026 · Record: `dac-2026-research461`

[Read the step-by-step explanation](#explanation-dac-2026-research461)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing MoE-Balance explanation with the official-description record; separates heterogeneous task scheduling, cross-layer prefetching, chunked PCIe movement, and end-to-end inference outcomes, preserves the 1.6x and 37.5% claims, and makes routing, queueing, quality and hardware-accounting boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

MoE expert weights can exceed consumer GPU capacity, while coarse CPU-GPU offload leaves resources idle and creates transfer and pipeline bubbles.

**Mechanism / artifact:**

Real-time heterogeneous CPU-GPU scheduler that distributes expert tasks by load, with cross-layer expert-weight prefetching and chunked PCIe transfers to overlap movement and computation; task granularity, prediction, buffers and arbitration are unspecified.

**Workload — the work tested:**

Mixtral-8x7B inference under memory-constrained hybrid CPU-GPU execution; batch and sequence lengths, prompt/decode boundary, routing distribution, quantization, concurrency, memory capacities and output-quality requirement are unspecified.

**Hardware and manufacturing assumptions:**

Consumer-grade GPU plus CPU memory connected over PCIe; CPU/GPU models, PCIe generation and achieved bandwidth, transfer engines, host memory, GPU memory, software stack and power boundary are unspecified.

**Baseline — the comparison method:**

State-of-the-art hybrid CPU-GPU MoE systems

Coarse expert offloading without fine-grained scheduling

Same Mixtral weights, routing inputs, model representation, memory budgets, processor resources, PCIe path, queueing, warmup and end-to-end timing/quality boundary are unspecified

**Reported measurements:**

The official description reports 1.6× higher throughput and 37.5% lower end-to-end latency on Mixtral-8x7B; it provides no absolute tokens/s, latency distribution, quality result, transfer volume, prefetch precision/timeliness, CPU/GPU utilization, scheduler overhead or baseline configuration.

**Limits on the conclusion:**

Equal expert-task counts do not imply equal completion time. Measure token routing skew, task duration, dependencies, queueing, transfer readiness and the critical-path finish time; CPU utilization alone does not establish useful overlap.

Cross-layer prefetching is a prediction and chunking is a dependency claim. Separate useful-and-timely, useful-but-late and unused transfers, and include PCIe contention, buffer capacity, synchronization, launch and scheduler overhead.

Throughput and single-request latency are not interchangeable under concurrency, and a 1.6× throughput ratio and 37.5% latency reduction cannot be treated as independent gains. The official description omits hardware, workload, quality and baseline conditions. The evidence supports hybrid MoE scheduling and movement overlap, not universal inference improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level conceptual explanation; no full paper extraction, reproduced runtime, routing trace or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH461&sess=sess109)

DAC 2026 official description; existing chapter-level MoE-Balance explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or runtime trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art hybrid CPU-GPU MoE systems

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH461&sess=sess109

**Hardware or process assumptions:** Consumer-grade GPU plus CPU memory connected by PCIe; GPU/CPU models, PCIe generation, transfer bandwidth, and memory capacities are unspecified.

**Limits:** The description omits memory capacity, PCIe conditions, request mix, expert placement, quality, and baseline tuning.

Gains may depend on Mixtral routing and CPU/GPU balance and may not transfer to other MoE models.

Official description only; runtime and quality claims require paper-level verification.

**Method or artifact:** Real-time heterogeneous scheduler, expert-task balancing, cross-layer prefetching, and chunked CPU-GPU transfer over PCIe.

**Metrics:** 1.6x higher throughput

37.5% lower end-to-end latency

**Problem:** MoE expert weights exceed consumer GPU capacity, while coarse CPU-GPU offloading leaves CPU resources idle and creates pipeline bubbles.

**Workload or benchmark:** Mixtral-8x7B inference under memory-constrained hybrid CPU-GPU execution; hardware, batch/sequence lengths, memory limits, and baseline systems are unspecified.

</details>

<span id="paper-dac-2026-research2686"></span>

### Adaptive Read Retry Table Extension for Enhanced Data Reliability in 3D NAND Flash Memory

DAC 2026 · Record: `dac-2026-research2686`

[Read the step-by-step explanation](#explanation-dac-2026-research2686)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing adaptive flash read-retry explanation with the official-description record; separates wordline-aware interpolation and multidimensional guided retry from raw-error recovery, ECC, retry latency, capacity accounting and lifetime guarantees, preserves the 99%, 12-month and 30-month claims, and makes retention and wear boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Charge leakage during retention can exhaust a fixed read-retry table, leaving pages undecodable and reducing usable 3D-NAND capacity and lifetime.

**Mechanism / artifact:**

Adaptive read-retry table extension combining wordline-aware interpolated retry and multidimensional guided retry; candidate generation, feedback, stopping rule, ECC interaction and controller policy are unspecified.

**Workload — the work tested:**

3D-NAND retention experiments at 12 and 30 months comparing a fixed read-retry table; NAND generation, cell type, layers, programmed patterns, page/block count, prior wear, temperature history, failure distribution and baseline procedure are unspecified.

**Hardware and manufacturing assumptions:**

3D-NAND flash with wordline-dependent threshold-voltage shifts, read-reference combinations, controller and ECC; NAND geometry, layer count, voltage sensing, decoder, retry budget, firmware, interface, temperature and end-of-life definition are unspecified.

**Baseline — the comparison method:**

Fixed read-retry table mechanism

Same NAND, programmed data, wear, retention temperature, ECC/decoder, read budget, controller, failure denominator and capacity-retirement policy are unspecified

**Reported measurements:**

The official description reports up to 99% recovery of failed pages and up to 99% and 84% usable capacity after 12- and 30-month retention, versus a baseline retaining 90% or reaching end-of-life; it supplies no raw-error definition, sample count, retry latency, energy, ECC contribution, retired-block rule or residual-failure distribution.

**Limits on the conclusion:**

Changing read references reinterprets stored charge; it does not restore charge or guarantee recovery after information loss. Validate recovered data against known programmed data, separate raw-read errors from ECC-corrected output, and report residual failures and false acceptance.

Page-recovery rate and usable capacity have different denominators. State page and block failure locations, spare/reservation policy, retirement threshold, retry count, added latency, queue impact, energy and endurance cost at each retention condition.

The 99%, 12-month and 30-month claims lack NAND generation, temperature, prior wear, patterns, ECC, failure count, retry algorithm, latency and capacity accounting. The evidence supports adaptive read-retry search, not demonstrated vendor-general reliability or lifetime improvement.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual explanation; no full paper extraction, raw read trace, controller experiment or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2686&sess=sess162)

DAC 2026 official description; existing chapter-level adaptive flash read-retry explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced retention run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** fixed read-retry table mechanism

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2686&sess=sess162

**Hardware or process assumptions:** 3D NAND flash with read-retry voltage reference combinations and wordline-dependent retention behavior; cell type, layers, controller, and ECC are unspecified.

**Limits:** The description omits NAND generation, retention temperature, ECC contribution, failure count, retry latency, and capacity accounting.

Retention results may not generalize across vendors, workloads, temperatures, or wear levels.

Official description only; reliability and lifetime claims require paper-level verification.

**Method or artifact:** Adaptive read-retry table expansion with wordline-aware interpolation and multi-dimensional guided retry.

**Metrics:** Up to 99% failed-page recovery

Up to 99% usable capacity after 12 months

Up to 84% usable capacity after 30 months

Baseline retains 90% or reaches end-of-life

**Problem:** Charge leakage during retention exhausts fixed read-retry voltage combinations, making pages undecodable and degrading NAND capacity and lifetime.

**Workload or benchmark:** 3D NAND retention experiments at 12 and 30 months; NAND generation, temperature, workload, page count, failure distribution, and baseline table are unspecified.

</details>

<span id="paper-dac-2026-research1986"></span>

### REFLEX: Rewrite-Free Row-Aligned Sparse Attention for Efficient LLM Execution on PIM

DAC 2026 · Record: `dac-2026-research1986`

[Read the step-by-step explanation](#explanation-dac-2026-research1986)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing REFLEX explanation with the official-description record; separates row-aligned KV placement and activation-aware PIM scheduling from DRAM command traffic, sparse-attention semantics, accuracy equivalence and end-to-end LLM performance, preserves the 1.64x, 1.36x and 1.37x claims, and makes mapping and hardware boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Sparse attention reduces computation but irregular KV-cache accesses span DRAM rows, causing unnecessary row activations and cache rewrites when combined with PIM.

**Mechanism / artifact:**

Rewrite-free row-aligned KV placement with activation-aware PIM scheduling for sparse attention; address mapping, selected-token rule, row granularity, scheduling overhead and PIM command interface are unspecified.

**Workload — the work tested:**

LLM decoding with sparse attention and KV caches on PIM and GPU-PIM systems; models, sequence lengths, attention sparsity, recall/accuracy target, heads, KV dimensions, batch size, context distribution and cache state are unspecified.

**Hardware and manufacturing assumptions:**

DRAM-based PIM and GPU-PIM systems without hardware changes; DRAM organization, row size, banks, channels, PIM logic, controller, GPU, host interface, refresh, bandwidth, energy model and command timing are unspecified.

**Baseline — the comparison method:**

Sparse-attention PIM execution without row alignment

GPU-PIM baseline

Dense or conventional sparse-attention execution with the same model, sparsity rule, cache, hardware, mapping, compiler/runtime, batch, sequence and measurement boundary are unspecified

**Reported measurements:**

The official description claims preserved accuracy, up to 1.64x PIM throughput, 1.36x PIM energy-efficiency improvement and 1.37x GPU-PIM throughput; it supplies no model-level accuracy, row-activation trace, bytes moved, latency, energy/query, mapping overhead or end-to-end condition.

**Limits on the conclusion:**

Row alignment changes physical placement and access scheduling but does not define which sparse tokens are selected. Compare the same sparse rule with dense and reference outputs, and report accuracy by task, context length, head and sparsity; preserved accuracy against one sparse baseline is not dense-attention equivalence.

Measure selected entries, vector spans, row activations, precharges, cache rewrites, duplicate or unused reads, mapping/metadata storage, scheduler overhead, PIM utilization and host/GPU traffic. A reduction in activated rows must include the cost of creating and maintaining the mapping.

The 1.64x, 1.36x and 1.37x claims lack model, sequence, sparsity, DRAM, PIM, mapping, command, energy and accuracy conditions. The evidence supports row-aware sparse-attention execution, not demonstrated general LLM throughput, energy or accuracy preservation.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual explanation; no full paper extraction, dram command trace, accuracy suite or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1986&sess=sess138)

DAC 2026 official description; existing chapter-level REFLEX explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced PIM trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** PIM sparse-attention execution without row alignment

GPU-PIM baseline

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1986&sess=sess138

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** The description omits model/sequence suites, sparsity patterns, row-mapping overhead, memory technology, and accuracy measurements.

**Method or artifact:** Rewrite-free row-aligned KV placement and activation-aware PIM scheduling for sparse attention, preserving accuracy without hardware changes.

**Metrics:** up to 1.64x PIM throughput

up to 1.36x PIM energy-efficiency improvement

1.37x GPU-PIM throughput

accuracy preservation

**Problem:** Sparse attention reduces work, but irregular KV-cache accesses span DRAM rows and cause unnecessary activations and cache rewrites when combined naively with PIM.

**Workload or benchmark:** LLM decoding with sparse attention and KV caches on PIM and GPU-PIM systems.

</details>

<span id="paper-dac-2026-research676"></span>

### CLUE-ECC: Low-Cost LPDDR6 Reliability Enhancement by Integrating System ECC with On-Die ECC

DAC 2026 · Record: `dac-2026-research676`

[Read the step-by-step explanation](#explanation-dac-2026-research676)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the existing CLUE-ECC explanation with the official-description record; separates pooled on-die/system parity and LPDDR6 symbol alignment from the composed fault model, decoder guarantee, bandwidth, latency, area, power and standards boundaries, preserves the 33.3%, 14.83% and 24.18% claims, and makes correction-unit accounting explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

LPDDR6's 12-bit data beat does not align cleanly with common Reed-Solomon symbol widths, creating a trade-off between on-die parity budget and guaranteed symbol correction under peripheral faults.

**Mechanism / artifact:**

CLUE-ECC pools 16-bit on-die and system ECC parity for symbol-level correction under LPDDR6 constraints; code construction, error-location information, decoder composition, interface and controller protocol are unspecified.

**Workload — the work tested:**

LPDDR6 memory reliability and ECC evaluation; fault locations and patterns, data-beat population, codeword layout, correction target, traffic, bandwidth definition, technology, die organization and comparison configurations are unspecified.

**Hardware and manufacturing assumptions:**

LPDDR6 DRAM with on-die ECC, system ECC and Reed-Solomon coding; DRAM process, die organization, controller, PHY, timing, decoder implementation, parity storage, area/power accounting, voltage/frequency and standards assumptions are unspecified.

**Baseline — the comparison method:**

Conventional 8-bit Reed-Solomon ECC

Conventional 12-bit Reed-Solomon ECC

Same LPDDR6 interface, fault model, data rate, codeword, decoder, controller, process, traffic, bandwidth, area/power boundary and timing conditions are unspecified

**Reported measurements:**

The official description reports 33.3% on-die parity storage, 14.83% area savings and 24.18% power savings with the same bandwidth impact versus conventional Reed-Solomon coding; it supplies no correction guarantee, fault distribution, latency, decoder area, power boundary or implementation detail.

**Limits on the conclusion:**

On-die and system ECC protect different stages. Compose the fault model across internal faults, transfer faults, parity faults, decoder failures and any error-location signal; an isolated correction guarantee does not establish the combined guarantee.

Define whether 33.3% is parity occupancy or savings, and measure decoder cycles, read latency, energy/request, sustained bandwidth, area and power under identical traffic. Equal bandwidth impact does not imply equal latency or energy.

The 33.3%, 14.83% and 24.18% claims lack fault, codeword, decoder, LPDDR6, controller, timing and accounting conditions. The evidence supports cross-layer ECC co-design, not demonstrated standards-compatible reliability or universal area/power savings.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual explanation; no full paper extraction, codeword trace, decoder implementation or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH676&sess=sess130)

DAC 2026 official description; existing chapter-level CLUE-ECC explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced ECC fault campaign.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional 8-bit or 12-bit Reed–Solomon ECC

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH676&sess=sess130

**Hardware or process assumptions:** LPDDR6 DRAM with on-die and system ECC, Reed–Solomon codes, and symbol-level faults; process, die organization, timing, and controller are unspecified.

**Limits:** The description omits fault model, correction guarantee, area/power boundary, controller overhead, and LPDDR6 implementation details.

Parity pooling and unchanged bandwidth may rely on specific error patterns and protocol assumptions.

Official description only; reliability and standards-compatibility claims require paper-level verification.

**Method or artifact:** Joint system/on-die ECC parity pooling for symbol-level correction under LPDDR6 data-beat constraints.

**Metrics:** 33.3% on-die parity storage

14.83% area savings

24.18% power savings

Same bandwidth impact claimed

**Problem:** LPDDR6’s 12-bit data beat mismatches common 8- or 16-bit Reed–Solomon symbols, creating a trade-off between correction capability and on-die parity budget.

**Workload or benchmark:** LPDDR6 memory reliability and error-correction evaluation; fault patterns, ECC configurations, controller implementation, and bandwidth model are unspecified.

</details>

<span id="paper-dac-2026-research1061"></span>

### OpenSUN: An Open Platform for Exploring Scale-Up Network Systems

DAC 2026 · Record: `dac-2026-research1061`

[Read the step-by-step explanation](#explanation-dac-2026-research1061)

**Updated source-backed reading card**

Reviewed 2026-09-07. Recovered public artifact documentation; execution and paper-version equivalence unverified.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Reproducible exploration of cross-node memory access.

**Mechanism / artifact:**

FPGA controller, Ethernet transport, Linux driver, and userspace tools.

**Workload — the work tested:**

Load/store and DMA prototyping; no validated performance comparison in this inspection.

**Hardware and manufacturing assumptions:**

Documented Agilex 7 I-Series DK-DEV-AGI027-RA and Xeon 6530; CXL host interface.

**Baseline — the comparison method:**

Commercial systems are context, not an established measured baseline.

**Reported measurements:**

Artifact structure and configurable components; no reproduced numerical result.

**Limits on the conclusion:**

FPGA README warns of possible deadlock during simultaneous high-throughput mutual host-memory access. Coherence, ordering, protocol compliance, and scaling are not verified.

**Source and location**

Evidence tier: Public artifact documentation; selected source declarations inspected, not executed. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://github.com/memory-of-star/OpenSUN/tree/ffa257f9ec39edc86af4113b4b2721fc2f11c462)

Root README; pinned FPGA README Sections 1–4.1; OS and Tools READMEs. See authored explanation for submodule pins.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** commercial scale-up interconnect solutions (contextual, not a measured baseline)

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1061&sess=sess147

**Hardware or process assumptions:** FPGA-based multi-node implementation with load/store interconnects and shared-memory scale-up semantics; exact FPGA, link, protocol, node-count, and software-stack configurations are not disclosed.

**Limits:** The public description establishes an artifact and intended research scope but does not report throughput, latency, resource cost, protocol compliance, node scale, or comparative experiments.

**Method or artifact:** Customizable FPGA-based multi-node platform exposing full-stack I/O controllers, switches, protocol stacks, and software through user-facing interfaces.

**Metrics:** platform component coverage and configurability (numeric evaluation not reported)

**Problem:** Academic researchers lack an open hardware-based platform for cross-stack experimentation with next-generation scale-up interconnect systems despite commercial solutions.

**Workload or benchmark:** Scale-up network-system prototyping across protocols, topologies, switch/controller architectures, and system-level software; no quantitative benchmark is reported in the public description.

</details>

<span id="paper-dac-2026-research1081"></span>

### KEEP: A KV-Cache-Centric Memory Management System for Efficient Embodied Planning

DAC 2026 · Record: `dac-2026-research1081`

[Read the step-by-step explanation](#explanation-dac-2026-research1081)

**Updated source-backed reading card**

Reviewed 2026-09-07. Recovered version-pinned manuscript and public README; final-proceedings equivalence and execution unverified.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Reusing contextual model state after planning-memory updates.

**Mechanism / artifact:**

Stability-dependent grouping, iterative importance selection, and cross-layer cache preloading.

**Workload — the work tested:**

ALFRED and WAH-NL; Qwen-2.5 14B and 32B.

**Hardware and manufacturing assumptions:**

One NVIDIA A6000; 32B INT4 weight-only quantization.

**Baseline — the comparison method:**

LoTA full recomputation; full reuse; CacheBlend.

**Reported measurements:**

ALFRED 32B: KEEP success 45.50%, TTFT 0.635 s; CacheBlend 41.37%, 1.209 s. The 2.68× comparison with full recomputation uses 40 retrieved segments.

**Limits on the conclusion:**

Preprint, not verified final proceedings. README separates accuracy and latency implementations; parity and reproduction unverified. TTFT is not complete physical-task duration.

**Source and location**

Evidence tier: Author preprint v2; method/results and public readme inspected, not executed. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/pdf/2602.23592v2)

PDF pp. 3–5 Sections 4–5; pp. 5–6 Section 6, Table 1 and Figure 9. Artifact README revision 493388b11e9cbbe0b323a4eb770e2b9bd0a25ed7.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional KV-cache management and recomputation strategies (not named in the description)

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1081&sess=sess137

**Hardware or process assumptions:** Layered KV-cache storage and computation for embodied-planning models; memory hierarchy, accelerator, sequence lengths, and recomputation cost model are unspecified.

**Limits:** The description omits model/task suite, latency and memory metrics, baseline implementation, hardware, and accuracy or planning-quality effects; conclusions remain mechanism-level until the paper is reviewed.

**Method or artifact:** KV-cache-centric memory-management system combining update-frequency-aware granularity, iterative memory-importance propagation for multi-hop recomputation, and layer-balanced loading scheduling.

**Metrics:** reduced cache invalidation (numeric result not reported)

reduced cross-group recomputation impact (numeric result not reported)

reduced layer-imbalance overhead (numeric result not reported)

**Problem:** Embodied-planning systems suffer cache invalidation and unbalanced KV loading/computation when memory updates at different rates and cross-attention spans groups.

**Workload or benchmark:** Embodied planning with dynamic memory updates and KV-cache recomputation; model suite, hardware platform, and quantitative benchmark conditions are not reported in the public description.

</details>

<span id="paper-dac-2026-research1028"></span>

### Ctxmem: OS-Hardware Co-Designed Tiered Memory with DRAM-SSD Hybrid CXL Devices

DAC 2026 · Record: `dac-2026-research1028`

[Read the step-by-step explanation](#explanation-dac-2026-research1028)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the existing Ctxmem treatment into a paper-level reading; separates OS-hardware CXL tiering and DRAM/flash placement from page-fault migration policy, latency tails, persistence semantics and end-to-end workload benefit, while preserving the source's 1.4x execution-time and 2x throughput claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

DRAM-flash hybrid CXL memory expansion addresses capacity but can suffer inefficient access and page-migration handling.

**Mechanism / artifact:**

OS-hardware co-designed tiered memory with asynchronous page-fault handling, a dynamic direct-mapped DRAM cache, hardware hot/cold page profiling, and CXL-device offload of page-fault data movement.

**Workload — the work tested:**

Large-scale memory expansion evaluated in GEM5 over DRAM/SSD hybrid CXL devices against conventional CXL-SSD; benchmark suite, working-set population, concurrency, fault mix and simulator configuration are unspecified.

**Hardware and manufacturing assumptions:**

Byte-addressable CXL interconnect, DRAM cache, inexpensive flash/SSD storage and a CXL device with hardware profiling and migration support; link, queue, capacity, timing, flash behavior, OS implementation and hardware prototype assumptions are unspecified.

**Baseline — the comparison method:**

Conventional CXL-SSD

Same workload, DRAM/SSD capacity, CXL link, simulator model, queueing, page size, OS path and measurement boundary are unspecified

**Reported measurements:**

The source reports 1.4x execution-time improvement and doubled system throughput in GEM5, but does not report the benchmark distribution, p50/p95/p99 latency, page-fault rate, migration volume, bandwidth, CPU/OS overhead, energy, flash endurance, persistence behavior or hardware validation.

**Limits on the conclusion:**

Asynchronous page-fault handling and device-side data movement do not by themselves establish lower application latency. Separate fault detection, host work, queueing, flash service, transfer, mapping publication and resumed execution; report page-fault latency distributions and tail behavior under concurrent faults, working-set changes and dirty-page eviction.

DRAM/flash tiering and an SSD-backed CXL path are capacity and placement mechanisms, not a persistence contract. Define clean versus dirty migration, writeback ordering, failure points, completion semantics, recovery and flash write amplification before making durability or endurance claims; none is reported here.

The GEM5 description supports OS-hardware co-designed CXL tiered-memory evaluation against conventional CXL-SSD, with 1.4x execution-time and 2x throughput claims. It does not establish general end-to-end memory-system improvement, real-hardware performance, tail-latency behavior, workload transfer, energy, endurance or durable-memory semantics because the conditions and validation are unspecified.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored ctxmem explanation; no full paper extraction, reproduced gem5 run, hardware measurement or persistence validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1028)

DAC 2026 official description, first and final paragraphs; existing Ctxmem chapter explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no full manuscript, benchmark matrix, simulator trace or hardware validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional CXL-SSD

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1028

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** The description does not identify workload suite, CXL hardware assumptions, endurance effects, or tail-latency behavior.

**Method or artifact:** OS-hardware co-designed tiered memory with asynchronous page-fault handling, dynamic direct-mapped cache, hot/cold profiling, and CXL-device migration offload.

**Metrics:** 1.4X execution-time improvement

2X system throughput

**Problem:** DRAM-flash hybrid CXL memory expansion suffers from inefficient access and migration models despite solving capacity constraints.

**Workload or benchmark:** Large-scale memory expansion evaluated with gem5 over DRAM/SSD hybrid CXL devices.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/ctxmem-primary-recovery-v1.json)

[Assessed source](https://63dac.conference-program.com/presentation/?id=RESEARCH1028&sess=sess162)

**Extraction scope**

Official description recheck and bounded source discovery; no full paper recovered

**Interpretation limits**

Simulation claims are not hardware deployment evidence.

Page-fault offload is a provisional mechanism, not proof of universal workload gains.

No source recovered in this search does not mean the paper is inaccessible or unpublished.

**Headline metric status**

withheld_pending_fullpaper_conditions

**Independent review status**

pending

<span id="paper-isca-2026-program-004"></span>

### Cerberus: Cross-Layer ECC Co-Design for Robust and Efficient Memory Protection

ISCA 2026 · Record: `isca-2026-program-004`

[Read the step-by-step explanation](#explanation-isca-2026-program-004)

**Updated source-backed reading card**

Reviewed 2026-09-07. Expanded inspection from abstract to version-pinned method and evaluation sections.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Composition of memory-protection stages.

**Mechanism / artifact:**

Shared encoding with bounded local correction and controller recovery.

**Workload — the work tested:**

Scenario-conditioned random fault injection; simulated GPU workloads.

**Hardware and manufacturing assumptions:**

V100-derived/HBM4 simulation; modeled energy, not device measurements.

**Baseline — the comparison method:**

Unity ECC, DUO, and layered LPDDR6/HBM4 configurations.

**Reported measurements:**

32-bit configuration: 0.7% geometric-mean IPC improvement. Correction/detection depend on fault scenario and retry assumptions.

**Limits on the conclusion:**

Link-detected failures count as recovered through retry; normal-path timing omits rare correction. Reproduction and final-proceedings equivalence unverified.

**Source and location**

Evidence tier: Author preprint v1; selected method and evaluation sections inspected. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/pdf/2605.02220v1)

PDF pp. 7–9 method; pp. 10–11 fault evaluation; pp. 12–13 performance/energy.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** high_primary_preprint

**Baselines:** independently layered on-die, link, and system ECC

conventional multi-layer memory-protection designs

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://arxiv.org/abs/2605.02220

**Hardware or process assumptions:** Dense high-speed DRAM and HBM-style memory stacks with on-die, link, and system ECC layers; results depend on the assumed fault model, interface organization, and controller/device cooperation.

**Limits:** The evidence is an author preprint abstract; exact codeword layouts, fault-model probabilities, decoder latency, area/energy overhead, HBM generation, and quantitative baseline tables must be extracted from the full paper before making deployment or superiority claims.

**Method or artifact:** A cross-layer ECC architecture using Encode-Once, Decode-Many, complementary parity and syndrome structures, ordered decoding, and a correction budget that coordinates recovery across the memory stack.

**Metrics:** resilience to clustered faults

resilience to peripheral faults

redundant protection overhead

mis-correction amplification control

**Problem:** Independent evolution of on-die, link, and system ECC creates duplicated redundancy, gaps, and cross-layer interference as DRAM density and I/O speed increase.

**Workload or benchmark:** Fault-injection and memory-protection evaluation for clustered and peripheral memory faults, with an HBM-oriented context; exact fault distributions and workloads require full-paper verification.

</details>

<span id="paper-isca-2026-program-008"></span>

### Approaching Shannon Bound with Lossless LLM Weight Compression

ISCA 2026 · Record: `isca-2026-program-008`

[Read the step-by-step explanation](#explanation-isca-2026-program-008)

**Updated source-backed reading card**

Reviewed 2026-09-07. Full-section inspection exposes abstract/table discrepancy and separates kernel from serving results.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Weight capacity and inference-time reconstruction.

**Mechanism / artifact:**

Tile-addressable ANS with fused decompression/multiplication.

**Workload — the work tested:**

Qwen/Mixtral serving; separate projection microbenchmarks.

**Hardware and manufacturing assumptions:**

A100 serving; H200 comparison kernels.

**Baseline — the comparison method:**

Uncompressed serving; NeuZip/DFloat11 kernel comparisons.

**Reported measurements:**

Qwen Table II batch 47 to 60 conflicts with 75 in prose. Throughput increases alongside longer median time per output token.

**Limits on the conclusion:**

Batch discrepancy unresolved; microbenchmark gains are not serving gains. Codec and operator equality not reproduced.

**Source and location**

Evidence tier: Author preprint v1; selected method/results inspected; source discrepancy retained. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/pdf/2606.15789v1)

PDF p. 2 entropy; pp. 5–7 method; pp. 9–10 Table II and Sections VI-C/D; p. 12 metadata.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** high_primary_preprint

**Baselines:** uncompressed stored weights

NeuZip

DFloat11

standard SGLang serving configuration

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://arxiv.org/abs/2606.15789

**Hardware or process assumptions:** GPU inference with tile-level decompression integrated into SGLang and multi-GPU serving; exact decompression hardware/software cost, memory bandwidth, GPU models, and quality invariance conditions require full-paper verification.

**Limits:** The evidence is an author preprint abstract; exact compression/decompression latency, CPU/GPU overhead, memory-bandwidth accounting, model-quality invariance, sequence lengths, and hardware implementation details require full-paper verification.

**Method or artifact:** Entropy analysis across model sizes and numeric formats, followed by tile-level Asymmetric Numeral Systems compression and on-the-fly decompression aligned to GPU GEMM tiling, integrated with SGLang and multi-GPU serving.

**Metrics:** effective entropy 2–10x below stored bitwidth

within 0.01–0.1 bits of Shannon limit

Qwen-14B maximum batch size 47 to 75

Mixtral-176B maximum batch size 20 to 95

up to 1.2x Qwen throughput improvement

up to 1.6x Mixtral throughput improvement

up to 11x throughput improvement over NeuZip and DFloat11

**Problem:** Trillion-parameter LLM weights can exceed GPU memory capacity, while conventional stored bitwidth overstates the intrinsic randomness of weights and lossless compression has not been tightly integrated with inference execution.

**Workload or benchmark:** LLM serving across 1.5B–405B parameter models and bf16/int4/AWQ/SQ8 formats, including Qwen-14B and Mixtral-176B batch-size and throughput evaluation; comparisons include NeuZip and DFloat11.

</details>

<span id="paper-isca-2026-program-045"></span>

### Vistara: Making CXL Real—Full Path from ASIC Design and OS Support to Hyperscale Deployment

ISCA 2026 · Record: `isca-2026-program-045`

[Read the step-by-step explanation](#explanation-isca-2026-program-045)

**Updated source-backed reading card**

Reviewed 2026-09-07. Recovered author-hosted manuscript beyond the social post; adverse conditions and source inconsistencies retained.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Capacity-limited production services.

**Mechanism / artifact:**

CXL expander with OS tiering and workload-specific configuration.

**Workload — the work tested:**

Production A/B and separate equal-capacity sensitivity tests.

**Hardware and manufacturing assumptions:**

Turin; 768 GB local DDR5 plus 256 GB expanded DDR4.

**Baseline — the comparison method:**

CXL disabled; separate equal-capacity all-local comparison.

**Reported measurements:**

Benefits vary by workload; DPP throughput falls 19% at a 1:1 tier ratio.

**Limits on the conclusion:**

Table X baseline and threshold prose conflict. Production report is not an independent fleet audit; CXL-equipped server count not established here.

**Source and location**

Evidence tier: Author hosted manuscript; selected platform, method, and evaluation sections inspected. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf)

PDF p. 5 Table VI; pp. 6–8 OS; p. 8 methodology; pp. 11–13 sensitivity, fairness, and threshold.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_company_author_source

**Baselines:** conventional server fleet for disaggregated inference

non-CXL memory-capacity provisioning

production tiering alternatives (not fully specified in the post)

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://www.linkedin.com/posts/neha-gholkar-4897b445_isca2026-activity-7477033922183458816-o8FC

**Hardware or process assumptions:** Hyperscale datacenter CXL deployment with custom silicon and OS memory tiering; exact server fleet, CXL generation, workload methodology, tail-latency distributions, and comparison design require the full paper.

**Limits:** The evidence is a lead-author/company social post, not a full paper or independently audited deployment report. Claims require paper-level verification of fleet scale, baselines, workload methodology, tail latency, overhead definitions, cost, and carbon accounting.

**Method or artifact:** An end-to-end CXL deployment path combining custom ASIC design, firmware, OS memory-management mechanisms, production workload integration, and operational rollout.

**Metrics:** up to 25% fewer servers for disaggregated inference

tiering overhead below 0.5% in the described design

deployment across five workload classes

reuse of decommissioned DIMMs as CXL memory

**Problem:** CXL’s usefulness at hyperscale depends on more than an interconnect: ASIC behavior, firmware, OS tiering, tail latency, workload diversity, and deployment operations must work together across production systems.

**Workload or benchmark:** Disaggregated ML inference, big-data processing, databases, distributed caches, and software build/test pipelines in Meta deployment context.

</details>

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
