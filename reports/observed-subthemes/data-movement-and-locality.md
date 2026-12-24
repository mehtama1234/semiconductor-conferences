# Data movement and locality

This subject has 34 records in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [Memory interconnect and storage](../themes/memory-interconnect-and-storage.md)

## Begin with the location of a value

A calculation needs its inputs before it can produce an output. If an input is already in a register next to the arithmetic unit, the hardware can use it quickly. If it is in another memory device or another machine, the system must request it and transport it. It must also make it available to the operation. That movement can take longer and consume more energy than the arithmetic itself.

Locality describes opportunities to avoid repeated expensive access. Reusing the same value soon after reading it is useful if the value remains in nearby storage. Processing values stored next to one another can also make a transfer more efficient. Both opportunities depend on the program's order of operations and the amount of storage available.

## Three different ways to reduce the cost

One choice is to move fewer bytes. Retaining intermediate values, combining operations, or compressing a representation can do this. Compression also requires encoding, decoding, and sometimes additional numerical checks.

A second choice is to execute an operation nearer its stored inputs. This can reduce traffic over a particular connection. It requires suitable compute resources near the data and an account of how inputs arrive and results leave.

A third choice is to schedule the same transfers more effectively. Two activities can proceed together when they use independent resources. They can delay each other when they compete for the same memory bank, command path, or data connection. Scheduling must account for those specific shared resources.

These choices explain why two papers can both discuss data movement yet propose different methods. One reduces traffic, one relocates arithmetic, and another avoids interference. Their speedups answer different experimental questions.

<span id="explanation-dac-2026-research1256"></span>

## DAP: distributed SpMM needs balanced work, communication, and dependency correctness

Sparse-dense matrix multiplication is not defined only by the number of nonzeros. A distributed implementation must place sparse entries and dense operands across chips and move metadata and values. It must also accumulate partial sums and respect dependencies. Irregular nonzero locations can leave one node busy while another waits. Reducing arithmetic or metadata can move the bottleneck to links, memory banks, synchronization or accumulation order.

[DAP](../observed-subthemes/data-movement-and-locality.md#paper-dac-2026-research1256) combines a two-level partitioner for a 2-D multi-chip array with an SPU. The SPU uses CSC instead of COO and reduces redundant data replication. It also handles floating-point RAW dependencies with a reservation buffer. The captured description does not specify the partition objective, CSC layout, routing, arbitration or replication policy. It also does not specify buffer size, precision or interconnect microarchitecture.

The first gate is work and communication balance. Report per-node nonzeros and operations, dense-operand reuse, bytes, messages, link utilization, queueing and memory occupancy. Also report replication, critical-path dependencies and partition/conversion time across matrix shapes and sparsity distributions. A balanced nonzero count can still produce an imbalanced communication or memory schedule. Define the denominator and comparison boundary for the reported 1.43× partitioning improvement.

The second gate is numerical and dependency correctness. Compare outputs with a high-precision reference for duplicate indices, empty rows/columns, arbitrary sparsity, cancellation, accumulation order, precision and rounding. Exercise reservation-buffer overflow, backpressure, dependency races and partial-sum ordering; report conflict stalls, storage, control traffic and any preprocessing or fallback. CSC conversion and reduced replication must preserve the intended sparse-dense result rather than merely improve a trace statistic.

The source reports a 0.067× performance penalty attributed to memory-access conflicts. It also reports 2.69× geometric-mean throughput relative to an NVIDIA A100 at 500 MHz. Both are from simulation. It does not clarify whether the penalty is a relative loss or remaining fraction. It also does not expose the matrix suite, absolute throughput, communication, utilization or numerical error. It also does not expose area, power, energy, chip scaling or complete A100 normalization. Include format conversion, preprocessing, transfers and inter-chip communication in the same end-to-end boundary before interpreting the comparison.

The evidence supports multi-chip sparse-matrix communication co-design, not demonstrated portable end-to-end SpMM superiority, ASIC efficiency or numerical equivalence across workloads.

<span id="explanation-dac-2026-research1113"></span>

## RAF: a communication lower bound is useful only after the access model is fixed

Near-memory processing places some computation close to distributed memory. In a vault/channel organization, a tensor element may be available in the local memory region for an operator. It may instead need to cross a channel or vault boundary. That distinction matters. A design can reduce arithmetic while still spending time and energy on remote requests, synchronization, and partial-result movement.

RAF, or Remote-Access-Free, is described as a tensor-rotation dataflow for LLM operators. The rotation abstracts the distributed organization so that intra-operator remote access can be eliminated. Analytical optimization then minimizes the remaining intra-operator local access. Data partitioning targets inter-operator remote access, and operator fusion targets inter-operator local access. These are four different costs. Removing one does not prove that the others vanish. The captured description does not expose the exact tensor layout, partition constraints, fusion legality, or compiler schedule.

### “Lower bound” depends on the feasible design space

A communication lower bound is a statement about the minimum traffic under a specified model. The model must define tensor dimensions, operator graph, data layout, replication and memory capacity. It must also define the number of vaults/channels, allowed recomputation, precision and reduction order. Finally, it must define what counts as local or remote. If replication is free, the bound differs from a model that counts storage and initialization traffic. If recomputation is allowed, less communication may require more arithmetic. If a local access contends for one bank, it may be slower than an uncongested remote access.

The appropriate check is therefore not only “does RAF report zero remote accesses?” Measure bytes and requests. Also measure hops, local-bank conflicts, queueing and synchronization. Also measure barriers, metadata, partial reductions, initialization, eviction and output movement. State whether the bound covers one operator, a fused graph, or the complete model execution. A proof for an idealized operator is not automatically a bound for the deployed schedule.

### Tensor rotation changes placement, not model semantics

Rotating a tensor changes which physical location supplies each logical element. The transformation must preserve indexing, broadcasting, reductions, layout conversions, padding, masking and the order or precision of accumulated results. Partitioning must also preserve ownership and visibility when one operator produces data consumed by another. Fusion can save an intermediate write and read. However, it can increase the live working set and register or local-memory pressure. It can also increase the amount of synchronization required inside the fused region.

Validate each transformed operator and fused sequence against a trusted unfused reference. Test different tensor shapes, batch and sequence lengths, attention or reduction patterns, sparsity, precision and numerical tolerances. Report accuracy or output error separately from communication. A communication reduction is not an LLM-quality result. A numerically plausible output on one shape does not establish correctness across the graph.

### Energy and speedup need a common boundary

The official description reports energy reductions of 50.4%, 39.0% and 37.8%. It reports speedups of 3.98×, 1.72× and 1.57× over IANUS, H^2LLM and OptiPIM respectively. It does not identify which workload produces each pair, the memory technology, model and precision, or capacity pressure. It also does not identify the simulator or hardware boundary. It does not say whether compiler transformation, data movement, loading, synchronization and output handling are included. The superscript form H^2LLM is retained from the source; the packet's baseline label uses H2LLM.

An energy result should identify dynamic and static components and memory and compute contributions. It should also identify link/controller energy, idle energy, and refresh or storage work. Finally, it should identify the measurement or modeling method. A speedup should include the same model execution and preprocessing boundary for every baseline. Report per-model and per-operator traffic, latency distributions, utilization, peak storage, area, thermal behavior and failures rather than only aggregate ratios.

The evidence supports RAF as a constrained near-memory dataflow direction with reported source-level energy and speedup claims. It does not demonstrate universal LLM/NMP efficiency or communication optimality. The metric-to-workload mapping, lower-bound assumptions, accuracy, capacity, hardware implementation and complete compiler/runtime cost remain unresolved.

<span id="explanation-dac-2026-research108"></span>

## CANNON: real CXL hardware strengthens the evidence, but ANN quality and the full query path still matter

Approximate nearest-neighbor (ANN) search returns vectors or IDs close to a query under a chosen distance metric. It does so without exhaustively comparing every stored vector. A useful system must balance three outcomes. These are retrieval quality, latency/throughput, and the capacity and energy cost of storing and moving the index. A faster pipeline that returns different neighbors may be unacceptable to a retrieval or RAG application.

CANNON is described as a fully offloaded CXL near-memory-processing architecture implemented on real CXL hardware. It transforms ANN search into a fine-grained, deeply pipelined dataflow and adds asynchronous hashing. It uses speculative execution to hide hash-check latency. These mechanisms target access and pipeline stalls. However, the description does not disclose the ANN index, distance computation, candidate policy or hash function. It also does not disclose false-positive/negative handling, CXL configuration, or what work remains on the host.

### Speculation must preserve the retrieval contract

Asynchronous hashing can overlap hash generation or checking with other stages. Speculative execution can begin work before a hash check or candidate decision is final. The system must then define what happens when speculation is wrong. This covers discard cost, duplicate work, queue pressure, stale candidates and ordering. It also covers any effect on returned top-k results. Validate IDs and distances against an exact or high-quality reference. Report recall@k, precision, distance error, candidate counts, false omissions, ties and tail queries alongside performance.

### “Real hardware” still needs a reproducible configuration

The source says CANNON runs on real CXL hardware. However, the captured description does not identify the CXL generation/protocol, device memory, capacity, link width and speed, or host CPU. It also does not identify accelerator logic, vector storage format, index placement, batching or concurrency. It does not identify the software stack, power measurement, or thermal conditions either. State whether the design uses CXL.mem, CXL.io, or another path, and separate host, link, device-memory, NMP, controller and storage costs.

Measure query encoding, index traversal, hashing, candidate filtering, distance computation, synchronization, result transfer and any reranking. Report p50/p95/p99 latency, QPS, bandwidth, queueing, memory footprint, preprocessing/index-build time, update cost, power and energy per query. Compare CPU and GPU baselines at matched dataset, dimension, metric, top-k and recall target. Match batch, concurrency, index algorithm, memory capacity, software version and end-to-end boundary too. Consider a comparison that places the baseline index in slow storage but gives CANNON a resident index. That comparison is not a hardware-only improvement.

The official description reports up to two orders of magnitude performance improvement. This is over state-of-the-art CPU and GPU baselines on large-scale vector datasets. It does not expose dataset identities, absolute throughput or latency, recall/accuracy tradeoffs, or the CXL configuration. The real-hardware statement raises the evidence tier for implementation existence. However, the evidence still supports a CXL/NMP ANN architecture direction. It does not demonstrate recall-preserving end-to-end ANN/RAG acceleration across workloads.

<span id="explanation-dac-2026-research2294"></span>

## PIMA-SecDB: moving FHE SQL into memory is useful only when query semantics and cryptographic validity survive

Fully homomorphic encryption allows computation on ciphertexts. However, database queries can require scanning, comparing, rotating, multiplying and moving expanded ciphertext representations. A PIM architecture can reduce movement over a host-memory boundary. Even so, the query still has to return the same result under the declared privacy, security and correctness contract. The memory hierarchy is part of the FHE execution, not a substitute for its cryptographic semantics.

[PIMA-SecDB](../observed-subthemes/data-movement-and-locality.md#paper-dac-2026-research2294) is described as a hardware/algorithm co-design. It has multi-level, multi-channel PIM and a bootstrapping-reduced FHE SQL path. It also has quantitative selection of encryption parameters for PIM suitability. The captured description does not identify the FHE scheme, query circuit, parameter constraints or noise management. It also does not identify the memory technology or PIM operation semantics.

The first gate is cryptographic and query correctness. State the SQL/query subset, schema, predicates, joins, aggregations, selectivity and result encoding. Report scheme, security level, modulus/levels, packing, multiplicative depth, rotations, key switching, ciphertext noise, bootstrapping and decryption error. Compare decrypted results with a plaintext/database reference. Establish that removing bootstrapping does not merely defer refresh or output work outside the measured boundary.

The second gate is complete data-movement accounting. Measure encrypted bytes, ciphertext expansion, PIM operations, channel utilization, memory bandwidth, queueing and host/controller transfers. Also measure key management, preprocessing, encryption/decryption, retained bootstrapping, control and result materialization. Test dataset scale, query mix, selectivity, concurrency and parameter choices. A scan-friendly query can hide costs that dominate joins or selective predicates.

The source reports 1.98×–7.93× speedup over existing FHE accelerators. It supplies no per-query latency, absolute throughput, cryptographic parameter table, noise margin or correctness/failure rate. It also supplies no security analysis, energy, area, memory technology or implementation result. The range may mix query and parameter conditions, so it cannot be treated as a universal end-to-end gain.

The evidence supports FHE/PIM database co-design. It does not demonstrate end-to-end secure query acceleration across workloads, equivalent SQL semantics or deployable PIM efficiency.

<span id="explanation-dac-2026-research1629"></span>

## AQR-HNSW: compression and re-ranking help only when ANN recall and the full query path remain intact

HNSW search navigates a graph of vectors to find approximate nearest neighbors without comparing a query with every stored vector. At billion-vector scale, graph memory and distance computation can dominate. Quantization reduces stored representation size, while re-ranking can spend more accurate distance work only on selected candidates. Both changes alter the search approximation, so a speed result is useful only with a defined recall contract.

AQR-HNSW is described as combining density-aware adaptive quantization, multi-state re-ranking and quantization-optimized SIMD implementations. The quantizer is intended to preserve distance relationships across heterogeneous density. The re-ranking stages remove unnecessary distance computations. The SIMD path exposes 16–64 operations per cycle across architectures. The captured description does not specify density estimation, bit allocation/codebooks, candidate bounds or re-ranking states. It also does not specify update behavior, vector ISA or whether final distances are exact.

The first gate is retrieval correctness. Define the distance metric, top-k and tie handling, exact reference, recall denominator and query set. Compare returned IDs and scores with exact search and report recall/precision tails by density, distance, dimension and query difficulty. A quantized distance can preserve average relationships while changing the nearest-neighbor boundary. Also, “98%+ recall” is uninterpretable without its reference and distribution.

The second gate is complete query accounting. Measure graph traversal, quantized vector reads, codebook/metadata access, SIMD work and re-ranking states. Also measure candidate count, cache misses, memory bytes, synchronization and p50/p95/p99 latency. Include index construction, compression, allocation, warm-up, updates and rebuilds. A 35% reduction in unnecessary computations is not automatically a 35% query-speed improvement if memory or graph traversal dominates.

The source reports 4× quantization compression, 35% fewer unnecessary computations and 16–64 operations per cycle. It also reports 2.5–3.3× higher QPS than state-of-the-art HNSW and 98%+ recall. It further reports 75% index-graph memory reduction and 5× faster index construction. It does not expose absolute latency or tails, recall distribution, distance error or update cost. It also does not expose energy, hardware, dataset conditions or per-workload results. Hold out datasets, dimensions, density mixtures, query classes, graph sizes, top-k and update phases. Compare HNSW and product quantization at equal recall, memory, ef settings and hardware.

The evidence supports adaptive quantized HNSW, not demonstrated recall-preserving universal QPS, durable update efficiency or complete system superiority.

<span id="explanation-dac-2026-research1357"></span>

## 3D-DuRA: sparse attention reduces movement only when visual quality and 3D cost remain intact

Visual autoregressive generation predicts an image in successive resolutions. At each step the token map can grow, so attention repeatedly reads and combines a larger set of representations. The arithmetic may be sparse. Yet the memory traffic, token movement and synchronization needed to discover and reduce those interactions can dominate. An architecture is useful only if it reduces that path while preserving the interactions required for the generated image.

3D-DuRA is described as an algorithm–architecture co-design with a hybrid 3D near-memory and in-memory computing stack and dual-ring sparse attention. Near-memory logic places computation close to stored data. In-memory operations further reduce movement for suitable primitives. The two rings organize sparse token interactions and reductions. These choices change placement and communication. However, the captured description does not specify the sparsity rule, token mapping, ring schedule, data layout or reduction semantics. It also does not specify precision, sensing path, compiler or thermal policy.

The first gate is generation fidelity. Define which attention interactions are removed and how candidates are selected. Also define the threshold or budget, resolution transition, positional behavior and reduction order. Compare attention outputs, logits and final images with dense reference generation under matched seeds or decoding. Report image-quality metrics, diversity, long-range/high-resolution failure cases, sparsity, false omissions and quality versus speed. A lower operation count is not equivalent generation if the sparse pattern loses a visually important dependency.

The second gate is dataflow accounting. Measure token and metadata bytes, ring hops, broadcasts, partial reductions, barriers and bank/array utilization. Also measure queueing, buffer occupancy, mapping overhead, precision conversion, idle time and output movement. Report p50/p95/p99 generation latency by resolution and include sparse-index construction, model loading, warm-up and resolution changes. Account for shared-link bandwidth explicitly. A dual-ring design can move the bottleneck from memory reads to synchronization or a saturated link.

The physical boundary must include the complete 3D stack. This covers memory arrays, near-memory logic, in-memory compute, interconnect/bonding, buffers, controllers, sensing/ADC/DAC, cooling and thermal throttling. State whether area and energy are modeled, post-layout or measured, and test sustained generation and hotspot behavior. Compare with the RTX 6000 Ada and dense in-memory baselines at the same model, precision, resolution, quality target and batch. Match memory capacity, frequency, thermal limit and software/runtime boundary too.

The official description reports 4.1× area-efficiency improvement versus an RTX 6000 Ada GPU. It reports 3.5× and 9.1× speedups, and 10.1× and 13.1× energy-efficiency improvements on Infinity2B and VAR-d36 respectively. It does not expose absolute latency or energy, image quality, sparsity/recall, area definition, traffic, utilization, thermal conditions or fabrication status. The evidence supports a hybrid 3D sparse-attention architecture direction, not demonstrated quality-preserving, thermally sustainable or portable end-to-end generation efficiency.

<span id="explanation-dac-2026-research1976"></span>

## CacheParallel: reusing diffusion intermediates is useful only if the denoising trajectory and output quality remain valid

Diffusion generation repeatedly transforms a noisy sample across timesteps. Each step may reuse parts of a network’s computation. However, the current timestep, conditioning, noise state and solver history can change what an activation means. The system must therefore distinguish two cases. One is a cache hit that reuses a mathematically valid value. The other is a stale approximation that merely reduces arithmetic.

CacheParallel is described as a training-free scheme spanning two levels. A fusion node abstracts a network into pre-fusion and post-fusion computational streams. The pre-fusion stream uses CPS for intra-step caching. The post-fusion stream uses correlations between outputs at different steps. This exposes parallel work and increases computational density. An error-correction mechanism uses observed linear correlations to mitigate accumulated errors and non-orthogonality when methods are combined. These mechanisms change reuse and scheduling. They do not by themselves define the legal dependency graph. They also do not establish that the generated sample follows the uncached sampler.

The first gate is trajectory and sampler fidelity. Define the sampler/solver, timestep schedule, noise and random-seed handling, conditioning and cached tensors. Also define the reuse horizon, solver state, parallel ordering and correction coefficients. Compare fixed-seed outputs and intermediate score/noise predictions with uncached inference. Then report image-quality or task metrics, score/reconstruction error, diversity, failure cases and quality versus acceleration. A throughput improvement that changes the sampling distribution or collapses diversity is not equivalent acceleration.

The second gate is cache and parallel accounting. Measure hit/reuse rate, stale or invalid entries, cache occupancy and capacity, bytes moved, recomputation and correction work. Also measure synchronization, memory bandwidth, parallel utilization, queueing, energy, warm-up and cold-start behavior. Separate reusable precomputation from per-request work and report p50/p95/p99 latency and throughput. Test model architectures, samplers, timestep counts, prompts, resolutions, batch sizes and cache budgets. Use ones that were not used to tune the correlation policy. Correlations can disappear when the workload or denoising phase changes.

The baselines should include uncached inference, a single-level cache and structure-specific caching methods. They should use the same model, sampler, quality target, hardware, memory budget and end-to-end boundary. Include all unsupported or recomputed operators, output handling and any correction/fallback path. Peak improvement is not an average result. Improvements from separate components cannot be multiplied when they share memory or synchronization resources.

The official description presents a training-free method. It reports comparative gains across various diffusion models, with a peak improvement exceeding 100%. It does not expose absolute latency or throughput, sample quality or sampler conditions. It also does not expose cache trace, memory/energy accounting, correction error or hardware configuration. The evidence supports multi-level diffusion caching and parallelism, not demonstrated quality-preserving universal diffusion acceleration.

<span id="explanation-dac-2026-research2235"></span>

## CoX-MoE: coalescing expert work raises operational intensity only if routing, transfer, and decode tails remain correct

Mixture-of-Experts inference activates a small subset of experts for each token. However, the selected tokens may be fragmented across experts and requests. Micro-batches can reduce padding and memory pressure while leaving each expert with too little work to use the hardware efficiently. Moving some work to an AMX CPU can use otherwise idle compute. However, every offloaded tensor pays for placement, transfer, synchronization and the CPU/GPU critical path.

CoX-MoE is described as an AMX-enabled CPU-GPU collaborative system with two main scheduling choices. It uses ordinary batches for expert computation through a coalescing-aware orchestration policy. It also selectively offloads attention rather than assuming every stage belongs on the CPU. A static expert-aware stratification pre-assigns frequently activated experts to the GPU. Other work is left to be balanced between CPU and GPU. These choices target operational intensity and PCIe traffic. They do not by themselves define token dispatch/combination, capacity overflow, or routing changes. They also do not define how decode dependencies are synchronized.

The first gate is MoE correctness. Define top-k routing, expert capacity, token dropping or fallback, padding, dispatch, expert execution, combination, precision and attention state. Compare expert assignments, logits, perplexity and task quality with a GPU-only reference. Do so across prompt/prefill and decode, sequence lengths, batch/concurrency and routing skew. Ordinary-batch coalescing must not reorder tokens or silently change which expert receives them. An apparent throughput gain with altered routing or dropped tokens is not equivalent inference.

The second gate is heterogeneous critical-path accounting. Measure CPU, AMX and GPU utilization, expert load balance, GPU residency and PCIe/interconnect bytes. Also measure DRAM/cache traffic, queueing, synchronization, transfer overlap, padding and staging. Finally, measure attention-offload work, scheduling overhead and p50/p95/p99 latency. Separate time to first token from inter-token latency and include model loading, warm-up, stratification/planning and fallback. Test phase changes, prompt distributions, expert popularity shifts, concurrent requests, memory pressure and link contention. Static GPU residency can become a hotspot when routing changes.

Compare FlexGen, MoE-Lightning, GPU-only serving and uncoupled CPU/GPU offload. Use the same model, routing, precision, batch and prompt/decode workload. Also use the same memory capacity, CPU/GPU/link, kernels, quality target and end-to-end boundary. A fair result must disclose whether baseline tuning includes micro-batch size, CPU kernels, PCIe overlap and expert placement. Component gains cannot be added when they share the same transfer and synchronization path.

The official description reports AMX CPU-GPU collaboration. It reports up to 7.1× higher throughput than FlexGen and 2.4× higher throughput than MoE-Lightning. It does not expose absolute tokens/s, model/precision, routing, utilization, bandwidth, latency tails, energy, quality, scaling or baseline tuning. The evidence supports coalesced heterogeneous MoE execution, not demonstrated quality-preserving universal throughput improvement or portable CPU-GPU co-execution.

<span id="explanation-dac-2026-research368"></span>

## TriMoE: three-way expert placement helps only when routing, migration and the new bottleneck remain controlled

Mixture-of-Experts inference activates only some experts for each token. A GPU can execute hot experts efficiently. However, cold experts may exceed GPU memory, and CPU offload can be limited by host-memory bandwidth. Warm experts are a separate case. They may be requested often enough to suffer GPU I/O latency. They may also generate enough arithmetic to saturate a near-memory engine. Treating every non-hot expert as one class can therefore move the bottleneck rather than remove it.

TriMoE is described as a GPU–AMX-enabled CPU–DIMM-NDP architecture that maps hot, warm and cold experts to different compute resources. It adds bottleneck-aware expert scheduling and prediction-driven dynamic relayout/rebalancing. These mechanisms change placement and timing. However, the captured description does not specify routing traces, class thresholds, placement granularity or migration protocol. It also does not specify tensor ownership, coherence, synchronization, prediction horizon, NDP kernels or fallback. A relayout is useful only if its cost and consistency are included in the serving path.

The first gate is MoE correctness. Define top-k routing, capacity limits, token dropping/overflow, dispatch and combination, precision, expert state and attention/KV dependencies. Compare expert assignments, logits, perplexity or task quality with an exact GPU reference. Do so across prompt/prefill and decode, sequence lengths, batch/concurrency, routing skew and distribution shifts. Report stale placement, migration failures, dropped tokens, fallback and numerical error. A throughput gain with altered routing is not equivalent inference.

The second gate is heterogeneous critical-path accounting. Measure expert bytes, GPU I/O, CPU/AMX and DIMM-NDP work, and DRAM/channel/NDP/link utilization. Also measure queueing, synchronization, coherence, migration and relayout bytes, metadata and prediction work. Finally, measure p50/p95/p99 time to first token, inter-token latency, throughput, energy and warm-up. The three resources have different ceilings. Moving a warm expert can reduce GPU I/O while saturating NDP compute. It can also increase traffic and tail latency through repeated rebalancing.

Prediction-driven adaptation needs a held-out routing trace and a defined horizon, misprediction penalty, stability policy and migration budget. Test phase changes, bursty requests, concurrent tenants, memory pressure, link contention and cold starts. Report prediction precision/recall, stale placement, oscillation, relayout frequency and per-expert tail behavior. Compare GPU-only, CPU/GPU offload, GPU-NDP and static tri-level placement. Use the same model, precision, hardware, quality target, tuning, warm-up and end-to-end boundary.

The official description reports up to 2.83× speedup over state-of-the-art solutions. It does not expose model/precision, routing, absolute latency, utilization, bandwidth, energy, migration cost, quality, scale or topology. The evidence supports tri-level heterogeneous MoE offload and adaptive placement. It does not demonstrate quality-preserving universal throughput improvement or portable GPU–CPU–NDP deployment efficiency.

<span id="explanation-dac-2026-research375"></span>

## Crystal-KV: answer-aware eviction helps only when later reasoning, cache semantics and response quality remain intact

Chain-of-thought (CoT) generation can produce a long sequence of intermediate tokens before the final answer. Autoregressive attention normally retains key/value (KV) state for those tokens, so cache capacity and movement grow with the thinking sequence. But “intermediate” does not mean disposable. A later step may revisit an earlier fact. A token that looks weakly related to the answer can still be necessary for the reasoning path.

Crystal-KV is described as applying an answer-first principle to attention maps from the answer back into the think stage. It distinguishes SlipKV entries that mainly preserve reasoning flow from CrystalKV entries that contribute to final-answer correctness. It evicts SlipKV with an attention-based Least Recently Frequently Used policy when utility expires. It reallocates cache budget across layers and heads according to the dynamic CrystalKV proportion. These mechanisms change retention and budget decisions. The captured description does not define answer extraction or verification, utility thresholds or token labels. It also does not define recomputation/offload, position handling, precision or synchronization.

The first gate is reasoning fidelity. Define the answer/quality criterion. Compare full-cache generation with Crystal-KV under matched model, prompt, decoding, seeds or sampling conditions, and think budget. Report final answer accuracy and task metrics, output/logit agreement, and reasoning-step or intermediate-state error. Also report failures after eviction. Report behavior for long thinking, self-correction, evidence revisits and changed answer position. An attention preference is not by itself a causal proof that removing a KV entry cannot change a later decision.

The second gate is cache correctness and critical-path accounting. Preserve layer/head indices, sequence positions, rotary or other position semantics, attention dependencies and precision. Measure hits, evictions, stale entries, recomputation, offload/prefetch bytes, metadata and budget reallocations. Also measure queueing, memory occupancy, GPU utilization, p50/p95/p99 time to first and inter-token response, throughput and energy. Include attention analysis, eviction decisions, cache movement, warm-up and fallback. A smaller cache can increase recompute or transfer enough to erase the apparent latency gain.

Adaptive budgets need distributional validation. Test short and long think traces, answer-position changes, self-correction and branching/tool-use patterns. Also test diverse tasks and model families, batch/concurrency, memory pressure and cold starts. Compare full retention, naive eviction, uniform compression and existing importance-aware policies. Use equal capacity, precision, answer-quality tolerance, hardware and total-time boundary. Report policy-analysis overhead, calibration/training cost, budget oscillation and per-task failures.

The official description claims state-of-the-art KV-cache compression, improved throughput and faster response time. It claims this while maintaining or improving answer accuracy for CoT reasoning. It does not expose absolute memory/latency, answer or reasoning metrics, eviction error, recomputation/traffic, model/task conditions, cache budget, hardware or tails. The evidence supports answer-aware CoT KV management, not demonstrated reasoning-faithful, universally efficient or quality-preserving KV compression.

<span id="explanation-dac-2026-research2199"></span>

## Expertflow: predictive expert loading helps only when routing, cache state, and token latency are measured together

Sparse MoE inference activates only a few experts for each token, but the complete expert pool can exceed GPU memory. Offloading inactive experts to CPU memory makes the model fit while adding transfer and synchronization. A cache predictor can reduce those transfers when its forecast is correct. A wrong forecast can evict useful state, increase misses, or delay the critical path. Token scheduling adds another dependency because requests for different experts compete for memory bandwidth, compute slots and the interconnect.

Expertflow is described as combining a routing-path predictor, a routing-aware token scheduler and a predictive expert cache. The predictor anticipates future expert use. The cache loads likely-needed experts. The scheduler orders tokens to make those loads and executions overlap. This changes the placement and timing of expert data. It does not establish routing correctness or prediction accuracy under a changing workload. It also does not establish that overlap survives queueing, synchronization and tail requests.

The first gate is model and routing fidelity. State the MoE model, top-k routing, precision, capacity factor, token dropping/fallback behavior and cache hierarchy. Compare selected experts, output logits, perplexity or task quality with an uncached exact reference. Do so under diverse prompts, sequence lengths, batch/concurrency levels, expert-skew patterns and distribution shifts. Report predictor precision/recall, cache hit rate, stale or mispredicted loads, evictions, dropped tokens and fallback work. A high hit rate does not prove that the right expert outputs arrive on time.

The second gate is the complete serving path. Measure CPU/GPU memory, interconnect bandwidth, expert-load bytes, queueing, prefetch lead time and synchronization. Also measure scheduler overhead, cache metadata, initialization, p50/p95/p99 token latency, throughput, energy and quality. Separate cold and warm starts and include prompt/prefill and decode phases. Compare uncached serving, reactive scheduling, static caching and predictive caching. Use the same model, capacity, request trace, quality target, hardware, software and end-to-end boundary. Include the cost of collecting routing history and running the predictor.

The official description claims 93.72% lower GPU memory use and up to 10× higher throughput on a single GPU. It provides no model/trace conditions, cache hit rate, bandwidth, latency distribution or energy. It also provides no quality result, predictor cost or baseline accounting. The evidence supports predictive expert caching with routing-aware scheduling, not demonstrated quality-preserving end-to-end MoE serving or universal throughput benefit.

<span id="explanation-dac-2026-research1582"></span>

## SliceMoE: bit-slice caching trades off offload traffic, precision, and miss behavior

Mixture-of-Experts (MoE) inference activates only a subset of experts for each token. However, the full expert pool can exceed on-device memory. A cache must decide which expert data to retain and when to fetch the rest. A cache miss adds transfer and decode work to a token's critical path. A lower-bit representation saves capacity and bandwidth but can change the expert's numerical output. Miss rate, memory footprint, latency, energy and model quality therefore form one coupled measurement problem.

SliceMoE is described as having three parts. The first is Dynamic Bit-Sliced Caching (DBSC), which stores expert slices at different precision and assigns precision on demand. The second is Calibration-Free Asymmetric Matryoshka Quantization (AMAT), which makes truncated low- and high-bit slices compatible without calibration. The third is Predictive Cache Warmup (PCW), which reshapes cache contents during prefill to reduce early-decode cold misses. The mechanism changes both what is cached and what numerical representation is fetched. It must preserve expert routing, slice assembly, token ordering and precision semantics. It must also account for prefill work and later decode traffic.

The first gate is quality and miss-model validity. Fix tokenizer, prompts, routing policy, batch, sequence length, context, sampling and high-bit reference. Report perplexity or task accuracy, output agreement and expert-selection stability. Also report miss rate by phase and expert popularity. Also report precision assigned per slice, and worst-case degradation rather than only “near-high-bit” average quality. Test changing prompts, long contexts, bursty routing, cold starts and distributions not used to tune the predictor. A miss-rate constraint is useful only if it is measured under the deployment workload.

The second gate is complete deployment accounting. State device memory hierarchy, accelerator, host link, bandwidth, storage, precision kernels and energy instrumentation. Include expert metadata, slice assembly, quantization/dequantization, prefill warmup, cache eviction, transfers, synchronization, idle power and all decode tokens. Count these in latency and energy. Compare high-bit caching, expert prefetching, clustering and a fixed-capacity policy. Use equal model quality, memory budget, batch/sequence workload and end-to-end measurement boundary. Report p50/p95/p99 token latency, throughput, memory occupancy, traffic, energy/token and warmup overhead.

The official description reports DeepSeek-V2-Lite and Qwen1.5-MoE-A2.7B results. It reports up to 2.37× and 2.85× lower decode energy. It also reports 1.81× and 1.64× lower decode latency, while preserving near-high-bit accuracy. It does not provide absolute quality, miss rates, memory capacity, device, bandwidth or quantization settings. It also does not provide sequence workload, tail latency, prefill cost or energy boundary. The evidence supports slice-level MoE caching and precision adaptation, not demonstrated universal end-to-end on-device efficiency or quality preservation.

<span id="explanation-dac-2026-research2313"></span>

## Weaver: score-stratified MoE offload helps only when approximation and overlap preserve serving quality

Mixture-of-Experts (MoE) inference routes each token to a small subset of expert networks. However, the full expert pool can exceed accelerator memory. Offloading experts to the CPU makes more models fit, at the cost of transfers and CPU/GPU scheduling. The useful overlap window is real only when CPU work, GPU attention, memory copies and the interconnect have independent capacity. Otherwise prefetching simply moves contention earlier.

Weaver is described as ranking or stratifying experts by score. Low-score experts are executed on the CPU during GPU attention using prior-layer inputs. High-score experts remain accuracy-critical. The framework combines proactive stratified prefetching with reactive balancing of remaining work. This can use otherwise idle CPU cycles and prioritize scarce transfer capacity. It does not establish what the score means or how low-score expert inputs are approximated. It also does not establish how routing changes are handled. It does not establish whether the scheduler remains valid when expert popularity shifts.

The first gate is model correctness. Define the approximation operator. Compare exact versus scheduled expert outputs, routing decisions, perplexity and task metrics. Do so across prompts, context lengths, long sequences, bursty routing and distribution shifts. Report worst-case degradation, failed requests, numerical error and any fallback to exact execution. “Maintaining model quality” requires a stated metric and tolerance, not only a speed ratio.

The second gate is complete serving accounting. Fix model, top-k routing, precision, device memory, CPU/GPU hardware, interconnect, concurrency and quality target. Measure CPU/GPU utilization, transferred bytes, prefetch accuracy, memory pressure, queueing and synchronization. Also measure p50/p95/p99 latency, throughput, energy and the cost of score computation and scheduling. Compare GPU-only execution, unstratified offload and prefetching with the same end-to-end latency boundary. A higher average speed can coexist with worse tail latency or lower utilization under a different request mix.

The official description reports 1.47–3.58× speedup over state-of-the-art offloading systems on three MoE models while maintaining model quality. The captured evidence does not identify the models, approximation, quality metric, hardware, bandwidth or memory. It also does not identify absolute or tail latency, CPU utilization or workload conditions. It supports stratified MoE offload scheduling, not demonstrated robust quality-preserving speedup across workloads or devices.

<span id="explanation-dac-2026-research1449"></span>

## Maple: data-transfer-aware NDP mapping must survive bank, queue, and model-execution constraints

Near-DRAM processing (NDP) places some computation close to memory. An edge accelerator then does not move every operand through the same interface. That shifts the mapping problem. Performance depends not only on where an operator executes. It also depends on how tensor partitions are assigned to banks or NDP resources. It depends on which transfers are bound to which paths, and whether those transfers overlap without queueing. A mapping that minimizes an abstract byte count can still overload one bank or serialize on a shared controller.

Maple is described as an address-mapping-based exploration framework. It jointly searches resource grouping, tensor partitioning and transfer binding for a specified workload and xPU-NDP architecture. The joint search can expose interactions that a compute-centric mapper misses. It does not establish the address semantics, legal partition constraints, synchronization, DMA/coherence behavior, NDP kernel support or search budget. It also does not establish whether the objective is a measured hardware result or a model estimate.

The first gate is mapping legality and functional correctness. Check ownership and alignment of every tensor partition, bank/resource capacity, ordering and synchronization. Also check remote accesses, reductions, NDP instruction support and reconstruction of the original operator. Compare mapped outputs with a reference under the stated precision. Report unsupported operators, invalid mappings, retries, compiler failures and model-quality changes. Transfer reduction is not useful if it changes the computation or requires uncounted repair.

The second gate is complete movement accounting. Measure bytes and reuse, bank and interconnect utilization, contention, queueing, stall time, and DMA and synchronization overhead. Also measure NDP/xPU utilization, memory energy, preprocessing, kernel launch, compilation and mapping-search cost. Compare compute-centric NDP and conventional edge mappings with the same model, tensor shapes, precision and memory capacity. Use the same bandwidth, architecture, runtime and latency/energy boundary too. Include tail latency and per-workload results.

The official description reports up to 3.34× performance improvement and 1.49× energy improvement over existing approaches on mainstream NDP architectures. The captured evidence does not expose model/operator details, NDP organization, bandwidth, absolute latency or energy. It also does not expose traffic accounting, search cost, quality conditions or per-workload distributions. It supports data-transfer-aware NDP mapping exploration, not demonstrated portable end-to-end edge-LLM improvement across NDP architectures.

<span id="explanation-dac-2026-research1938"></span>

## Phantom Walk: disseminating translations trades page-walk latency for metadata traffic and coherence work

Unified virtual memory lets multiple GPUs address a shared allocation. However, a page migration changes which GPU owns or maps a page. The migration can invalidate translation lookaside buffer and page-table state on other GPUs. A later access then pays a migration-induced translation miss (M-miss). This includes a local fault, page-table walk or interconnect request before the data access can proceed. Reducing that post-migration path is different from reducing migrations themselves.

Phantom Walk is described as proactively disseminating translation information after migration. A GPU can then resolve an M-miss through a shorter path. It does not need to repeat a full local fault and page-table walk. The mechanism must define which PTEs or translation entries are sent and when dissemination occurs. It must also define how ownership and permissions are represented, and how invalidation and races are handled. A translation that arrives early can save a walk. A stale or unnecessary translation can consume metadata bandwidth, cache capacity and coherence work.

The first gate is translation correctness. Fix page size, address-space and protection semantics, migration ownership, invalidation ordering, concurrent faults, retries, prefetch races and process isolation. Verify that every served translation maps to the current physical page and permissions. Also verify that no stale entry can expose or corrupt data. Measure M-miss rate, TLB/page-walk components, dissemination hits, stale/duplicate messages and migration-induced data traffic separately.

The second gate is complete multi-GPU accounting. State GPU count and models, TLB/page-table hierarchy, interconnect, driver/runtime, page-migration policy, memory capacity, page size and workload. Include dissemination messages, invalidations, synchronization, queueing, contention, data movement and energy, and report average and tail latency plus application throughput. Compare advanced migration policies with and without Phantom Walk under matched mappings, workloads, warmup, concurrency and platform configuration. An average speedup can hide regressions when several GPUs contend for translation bandwidth.

The official description reports a 44.37% average overall performance improvement. It does not provide GPU configurations, application suite, M-miss breakdown, translation hit rate or migration traffic. It also does not provide metadata overhead, stale-state handling, tail latency or energy. The evidence supports proactive post-migration translation dissemination, not demonstrated universal multi-GPU performance improvement or bounded coherence cost.

<span id="explanation-dac-2026-research1322"></span>

## Keeping PIM Busy: removing host and bank stalls must survive the complete request path

Processing-in-memory (PIM) places arithmetic near memory arrays. However, useful throughput depends on feeding the PIM cores with operands, scheduling requests across channels and banks, and draining results. A low core-activity fraction can indicate that execution units are starved by host communication or request generation. It does not by itself identify which bottleneck dominates every workload. It also does not prove that adding parallelism will scale.

The described co-design uses Channel-Level Burst (CL) for autonomous per-channel operand generation. It uses PDMA for PIM-oriented request scheduling. It also uses an integrated PIM core for multi-batch execution. These mechanisms target different gaps: host/device serialization, insufficient DMA request production and per-bank batch serialization. They must preserve address ordering, operand placement, synchronization, visibility and numerical semantics. They must also avoid a new bottleneck in PCIe, command queues, bank conflicts, buffers or host coordination.

The first gate is request correctness and utilization accounting. Define the PIM programming model, GEMM tiling, operands, address mapping, bank/channel conflicts, batch dependencies, ordering, precision and completion semantics. Break execution into host preparation, communication, request generation, queueing, bank service, PIM arithmetic, synchronization and result transfer. Report channel/bank utilization, queue occupancy, stalls, traffic, overlap and core activity. Component speedups are not additive or necessarily multiplicative when they share the same path.

The second gate is complete system comparison. State memory technology, channels, banks, bandwidth, PCIe/interconnect, PIM frequency, host CPU, emulator fidelity and energy measurement. Compare baseline multi-channel PIM, conventional DMA, serialized bank execution, CPU and GPU. Use matched GEMM/LLM shapes, batch, sequence length, precision, memory capacity, software and thermal/power conditions. Include setup, data movement, idle power, synchronization, compiler/runtime and multi-tenant contention in throughput and energy results. Also validate emulator timing against an implementation or calibrated model.

The official description reports 6.55% baseline PIM-core activity and component speedups of 9.10×, 29.6× and 102.4×. It reports a 145.8× combined improvement over baseline across GEMM microbenchmarks and four LLMs. It says PIM surpasses CPU throughput and approaches GPU efficiency for memory-bound decode. It does not provide absolute throughput, traffic, energy, emulator validation, shapes, channel/bank configuration or component interaction conditions. The evidence supports a PIM request-generation and execution-overlap direction, not demonstrated hardware-level full-throughput or GPU-comparable efficiency.

<span id="explanation-dac-2026-research1909"></span>

## PIMony: concurrent PIM and host access needs a correctness-preserving memory schedule

Edge LLM inference can use PIM to perform matrix operations near DRAM. However, the same DRAM must also serve ordinary host loads, stores and runtime traffic. If PIM holds a bank or channel too long, a host request waits. If the controller interleaves work too aggressively, row conflicts, queueing and synchronization can erase the benefit. Stable token latency is therefore a scheduling and memory-timing claim, not simply a property of placing MACs in DRAM.

PIMony is described as combining two mechanisms. One is interrupt-based asynchronous PIM, which makes MAC execution preemptible. The other is Dual-Path Subarray Access (DPSA). It uses dual-row activation to permit PIM and conventional memory access within one bank. The design aims to avoid channel-wide stalls while allowing co-execution. It must define preemption points, partial-MAC state, priority and fairness. It must also define row activation/timing constraints, data hazards, visibility and recovery. Dual-row activation must also be checked for circuit feasibility, disturbance, retention and standard compatibility.

The first gate is memory correctness. Fix address mapping, row/bank ownership, atomicity, ordering, coherence, refresh, ECC, read/write hazards and PIM result visibility. Test concurrent PIM and host accesses with adversarial bank conflicts, preemption at every legal point, interrupts, resets and dependent loads. Report lost/duplicated operations, stale data, retries, ECC events and correctness against a CPU or non-PIM reference.

The second gate is interference accounting. State DRAM organization, timing parameters, channel/bank count, PIM frequency, host processor, interconnect, controller policy, LLM model and decode workload. Measure PIM and host throughput, token latency distribution, queue occupancy, bank conflicts and preemption frequency. Also measure channel utilization, bandwidth, energy, area and timing closure. Compare blocking PIM, host-only memory access and any conventional overlap mechanism. Use matched memory traffic, batch/sequence, power mode and measurement boundary. Average latency can hide host-tail or PIM-tail regressions.

The official description claims improved co-execution efficiency. It also claims stable LLM decoding latency under concurrent PIM and memory accesses through asynchronous preemptible MACs and DPSA. It supplies no numerical throughput, latency, energy, area, timing, interference, DRAM configuration, reliability, or silicon/simulation evidence. The evidence supports concurrent DRAM-PIM access as a design direction, not demonstrated minimal interference or deployable hardware benefit.

<span id="explanation-dac-2026-research1560"></span>

## LOHA: splitting graph traversal from re-ranking only helps when recall and the full I/O path are preserved

Graph-based approximate nearest-neighbor search (ANNS) follows links among candidate vectors. A query repeatedly chooses candidates, reads graph or vector data, computes distances, and decides which nodes to visit next. At billion-scale, random SSD reads can dominate the critical path. Product quantization (PQ) reduces vector storage and distance-work cost. However, it also introduces decoding and approximation choices that must remain part of the quality measurement.

LOHA is described as a CPU-storage hybrid. The CPU performs graph traversal, an in-storage accelerator performs PQ re-ranking using SSD-level parallelism, and speculative re-ranking pipelines the stages. Decoupling can expose parallel work, but the next traversal decision depends on the re-ranking result. A speculative result may arrive late, be unnecessary, or change candidate ordering. In each case it can add reads and buffering without reducing query latency or preserving the same search quality.

The first correctness gate is retrieval equivalence. Hold the graph, PQ codebook, distance metric, candidate queue, visited set, search parameters, termination rule and top-k output definition fixed. Report recall@k, result agreement, distance error and failures on queries with different graph traversal patterns. Suppose LOHA changes pruning or accepts an approximate ranking to gain throughput. That is an algorithmic quality tradeoff. It must be measured separately from the storage architecture.

The second gate is complete-path accounting. Include CPU traversal, SSD command setup, flash reads, and controller and accelerator work. Also include PQ decode, re-ranking, result transfer, speculation, queueing, synchronization and host scheduling. Report useful and speculative reads, read amplification, bytes moved, SSD-channel utilization, buffer occupancy, cache state, tail latency, throughput and energy/query. SSD parallelism can raise internal bandwidth while host-device transfers or dependent traversal still determine end-to-end latency.

The official description claims up to 9.6×, 6.2× and 4.0× throughput improvements over CPU, GPU and in-storage architectures. It does not provide datasets, recall targets, query distributions, or SSD or accelerator configuration. It also does not provide I/O volume, latency, energy, speculation accuracy, or baseline tuning. The evidence supports a CPU-storage ANNS co-design direction, not demonstrated recall-preserving end-to-end latency or universal throughput improvement.

<span id="explanation-dac-2026-research1365"></span>

## AiMX graph compilation: removing host movement matters only when kernel coverage and model behavior remain intact

In a hybrid PIM system, the graph describes operators and the tensors flowing between them. The hardware determines which operators can execute near memory. A tensor layout that is convenient for one AiMX kernel may require a reorder. The reorder may be needed before another kernel or before the CPU consumes the result. The useful quantity is therefore not just PIM arithmetic time. It is the complete sequence of layout changes, transfers, synchronization and execution.

The described compiler simplifies the graph to increase AiMX-kernel coverage. It uses DMA-assisted tensor reordering and layout redefinition to move preprocessing away from the CPU. It also fuses operators to suppress redundant transfers. Integrated with ONNX Runtime, it targets both LLM prefill and decode. These transformations can reduce host work, but each must preserve tensor shapes, layouts, data types, quantization, ordering and numerical semantics. An operator that is unsupported can shift work back to the CPU or change model output. The same holds for an operator fused under a different precision.

The first gate is graph and kernel correctness. Enumerate supported operators and fallback paths. Validate layout transformations and fusion boundaries against a reference execution. Test dynamic shapes, sequence lengths, batch sizes and numerical tolerances. “Kernel coverage” should identify the fraction of operations, bytes or execution time covered; a higher operation count does not necessarily remove the dominant transfer.

The second gate is end-to-end movement accounting. Include graph compilation and specialization, layout planning, DMA setup and CPU reorder work. Also include CPU–AiMX transfers, AiMX execution, synchronization, output conversion, fallback kernels, queueing and cache effects. Separate prefill from decode and report transfer bytes and reorder time. Include compiler overhead and model-loading costs when claiming user-visible latency or throughput.

The official description profiles SK hynix AiMX. It attributes 50.07% of prefill and 78.36% of decode time to CPU–AiMX communication and CPU-side reordering. It reports 2.00–2.73× prefill and 18.50–38.29× decode speedups, comparable to hand-tuned AiMX execution. It does not provide models, sequence lengths, operator coverage, AiMX configuration or transfer accounting. It also does not provide compiler cost, baseline tuning or numerical correctness results. The evidence supports graph-level PIM data-movement co-optimization, not a general LLM speedup or hardware-independent result.

<span id="explanation-dac-2026-research2432"></span>

## Hybrid PIM architecture/dataflow: Pareto search is useful only if the heterogeneous path remains correct and fully accounted

LLM inference repeatedly applies matrix and attention operations to weights, activations and state. A conventional NPU can provide substantial arithmetic throughput. However, moving operands between compute and memory can dominate. This happens when models or intermediate tensors do not fit close to the arithmetic units. Processing in memory (PIM) changes that balance by placing some computation near stored data. DRAM contributes capacity, while the described SOT-MRAM-PIM component contributes a different compute/bandwidth point. The central design question is therefore not simply whether PIM is faster. It is which operation and tensor should use each resource. It is also what transfers, reductions and synchronization that choice creates.

The paper is described as a hybrid architecture/dataflow co-design. It combines SOT-MRAM-based PIM with DRAM capacity and existing NPU-PIM resources. It then searches adaptive compute schedules and dataflow configurations with NSGA-II multi-objective exploration. That search changes the placement and scheduling proposal mechanism. It does not by itself establish that every supported operator has a legal PIM implementation. It also does not establish that partial results are reduced in the right order. It does not establish that the selected point preserves the original LLM outputs. The implementation must specify operator coverage, tensor partitioning, address mapping, precision and accumulation. It must also specify ownership and visibility, fallback execution, and how NPU, DRAM-PIM and SOT-MRAM-PIM queues synchronize.

The first gate is numerical and functional fidelity. Define the model, tokenizer, precision, quantization, attention/KV-cache handling, layer partition, reduction semantics and allowable approximation. Compare logits, perplexity or task quality with a conventional NPU reference. Do so across prefill and decode, sequence lengths, batch/concurrency and model sizes. Record unsupported operators, data conversions, retries, dropped work, partial-result errors and fallback time. A dataflow that lowers modeled traffic while changing the output is not an equivalent inference result. The same holds if it silently omits a layer.

The second gate is movement and contention accounting. Separate weight and activation transfers, KV-cache traffic, staging, bank/channel service, interconnect, queueing, launch, synchronization, reduction, idle/leakage power and thermal limits. Report NPU, DRAM-PIM and SOT-MRAM-PIM utilization, memory capacity pressure, bytes per token, p50/p95/p99 latency, throughput, energy/token and power. Include model loading, mapping compilation, runtime scheduling and any data-layout conversion in the claimed boundary. Capacity, bandwidth, density, endurance and control overhead can have an effect. They can make a SOT-MRAM-PIM resource with high nominal peak throughput a poor choice for a particular layer.

NSGA-II also needs a reproducible search boundary. State the dataflow representation, feasible hardware-resource budget, objectives and normalization, and constraint penalties. Also state the population, generations, mutation/crossover, random seeds, simulator fidelity, stopping rule and search time. Report the Pareto front and per-workload choices rather than only the best point. Compare against a compute-centric NPU, NPU-PIM, fixed-dataflow DRAM-PIM and a tuned search or exhaustive baseline. Use the same model, precision, memory capacity, hardware budget, quality target and end-to-end time boundary. Validate selected mappings with a detailed timing/energy model or hardware. A fast search is not an end-to-end speedup unless its search and validation costs are included.

The official description reports up to 8.72× lower inference latency and 11.74× lower power consumption than NPUs. It also reports 6.24× lower latency and 7.76× higher power efficiency than NPU-PIM baselines. The captured record does not expose absolute values, model or layer conditions, traffic, area, quality or memory organization. It also does not expose search budget, simulator calibration, per-workload variation or hardware evidence. The evidence supports hybrid PIM architecture/dataflow exploration, not demonstrated quality-preserving, hardware-validated end-to-end LLM efficiency or universal superiority over NPU-PIM.

<span id="explanation-dac-2026-research2489"></span>

## Nash: neighbor-aware shared memory helps only when provenance, synchronization and metadata cost are correct

GPU AI kernels often stage values in shared memory. Threads in a block can then reuse them instead of fetching each value from global memory. The benefit depends on the access trace. A later request may reuse a value already loaded by the same block. A value may be available through a neighboring SM only if the architecture provides a legal and timely path. A repeated address is not automatically a safe reuse opportunity. The value may have been overwritten, may not yet be visible, or may belong to a different synchronization phase.

Nash is described as a lightweight neighbor-aware shared-memory design. Its Source Location Table (SLT) tracks where data came from and detects subsequent requests that can reuse that data. It redirects redundant requests within or across neighboring SMs. This changes the lookup and placement path. It does not by itself define address identity, lifetime, ownership, barriers, atomic ordering, invalidation or bank mapping. It also does not define the behavior of a miss/stale entry. The implementation must also define the neighbor communication path. It must define how the SLT is updated when a thread writes or evicts a value.

The first gate is GPU memory-model correctness. Check that every redirected request receives the value written by the correct producer at the correct synchronization point. Test divergent control flow, partial tiles, writes, reductions, atomics, barriers, dynamic shapes and concurrent blocks. Compare outputs and numerical tolerances with an unmodified kernel. Report false hits, stale entries, duplicate or lost updates, retries and fallback accesses. Lower global-memory traffic is not useful if the kernel's computation changes.

The second gate is metadata and resource accounting. The SLT consumes storage, lookup energy, update bandwidth and timing; a neighbor path can add arbitration and synchronization. Measure SLT hit/redirection rate, false hits, metadata bytes, lookup latency, invalidations, extra barriers and shared-memory bank conflicts. Also measure SM/interconnect utilization, occupancy, register/shared-memory pressure, global/shared bytes, energy and p50/p95/p99 kernel latency. Include initialization, table maintenance and fallback work. A reduction in global traffic can be offset by lower occupancy or a serialized neighbor lookup.

Reuse is workload-dependent. Evaluate GEMM, convolution, attention, reductions and irregular AI kernels. Use tensor shapes, block sizes, reuse distances, batch/sequence lengths, contention and access distributions not used to tune the policy. Compare default shared-memory layout, optimized tiling/caching and global-memory execution. Use the same GPU, compiler, launch resources, synchronization, precision and output-quality target. Report per-kernel and application-level results; a peak kernel speedup does not establish end-to-end acceleration.

The official description observes that up to 60.2% of subsequent memory requests reaccess data already loaded into shared memory. It reports cycle-accurate simulation results of up to 18.3% performance improvement, 9.8% energy savings and 25.3% lower global-memory traffic. It does not expose absolute latency, bandwidth, occupancy, SLT overhead, kernel diversity, GPU configuration, simulator validation or hardware results. The evidence supports neighbor-aware shared-memory redirection, not demonstrated cross-GPU, kernel-general or end-to-end AI acceleration.

## COSM: coordinating memory use inside a device

COSM addresses concurrent CPU and processing-in-memory work. Its controller estimates available time at memory banks and the memory bus, then admits compatible work. Sections 5–6 describe interruptible execution and scheduling of computation with transfers. The causal idea is to use available resources without extending the wait for the CPU's next memory access. [COSM, sections 5–6](https://arxiv.org/html/2606.30553v2#S5)

Section 8.1 identifies Ramulator2 simulation and modeled LPDDR5 memory. Mobile application traces are collected from a phone. However, those traces do not make the proposed controller a measured phone implementation. The comparison includes All-Bank Command, Chopim, and AsyncDIMM-Bank. The abstract reports up to 2.8× throughput with less than 2.0% CPU loss. The introduction separately states 2.6× and less than 2.2%. Those statements require their experiment contexts before being combined. [COSM, sections 1 and 8.1](https://arxiv.org/html/2606.30553v2#S8.SS1)

## DisDP: separating communication from training computation

DisDP moves training communication to programmable network devices and optimizer-state storage to a parameter server. This changes which resources perform the work. Section IV-C ties the 3.98× result to ZeRO-Infinity on a 175-billion-parameter model, reporting up to 134 tokens per second. [DisDP, section IV-C and Figure 16](https://arxiv.org/html/2409.00918v2#S4.SS3)

The paper's larger scaling study uses simulation in section IV-F. Its 32-GPU cost comparison also uses simulated throughput in section IV-H. Some ablations in section IV-E are simulated because the authors could not run the isolated variants. Section IV-D reports a case favoring the comparison system. With two GPUs and no concurrent matrix computation, NCCL has 28% higher communication bandwidth. This is attributed to the tested network device's transfer capability. [DisDP, sections IV-D–IV-H](https://arxiv.org/html/2409.00918v2#S4.SS4)

<span id="explanation-dac-2026-research1331"></span>

## Marlin reduces the amount and timing of prefix KV retrieval

During autoregressive LLM inference, the model processes a prompt and produces tokens one at a time. Attention for a new token needs key and value tensors from earlier tokens. These tensors form the KV cache. A long shared prefix can make the cache larger than GPU memory. Part of it is then placed in host memory or storage. The resulting delay is not only the time to compute attention. The system must locate the needed KV data and transfer it. It must also make it available before the dependent attention work can finish.

Marlin is described as an I/O-efficient prefix KV-cache retrieval system. It uses three linked ideas. A dispersion-based token selector precomputes a compact, query-agnostic subset of important prefix tokens. A sensitivity-guided head classifier assigns different retrieval policies to prefix-sensitive and query-sensitive attention heads. An overlap-optimized pipeline transfers head-specific KV data while attention computation proceeds. [Recorded evidence](../observed-subthemes/data-movement-and-locality.md#paper-dac-2026-research1331)

## Why token selection changes the retrieval problem

Retrieving every prefix token preserves the full cache but can exceed memory and I/O budgets. Selecting fewer tokens reduces transferred data, but the selector must preserve the information that matters for the next query. A query-agnostic subset is computed before the new query is known, so it cannot optimize for every future query. The method therefore needs a stated criterion for token importance. It also needs a bound or measured effect on attention output and model quality.

Dispersion is a selection signal, not correctness by itself. Tokens that are spread out in a representation space may cover different prefix content. However, a compact subset can still omit a token that matters for a particular query. The evaluation must compare selected-cache attention with full-prefix attention. It must then compare the resulting model task quality, not only retrieval volume.

## Why heads need different policies

An attention head computes weights between the current query and stored keys, then combines the corresponding values. Different heads can use the prefix differently. A prefix-sensitive head may need information from the shared prefix regardless of the current query. A query-sensitive head may need to retrieve a smaller or more targeted set based on the new query.

The classifier assigns retrieval policies based on that sensitivity. The classification itself has a cost. It can become invalid when the model, prefix distribution, context length, or request type changes. A policy that saves I/O for one head can also change the timing of its attention computation. The system must account for head scheduling, buffer capacity, transfer granularity, and synchronization.

## Why overlap is a scheduling claim, not free latency

Overlapping KV transfer with attention is useful only when the two activities use independent resources. The computation must also have enough ready work. Suppose attention waits for a particular head's KV data. Or suppose transfers share a bus, storage queue, memory controller, or buffer. In either case the operations still serialize. The system also needs a fallback for a cache miss or a selected subset that arrives late.

The causal latency question is therefore a three-part one. How much TTFT is spent waiting for offloaded KV data? How much of that wait can be hidden behind useful attention work? What extra work is introduced by selection, classification, scheduling and reconstruction? A reduced I/O volume and an overlapped pipeline are separate mechanisms and should be measured separately.

## What the available source establishes and leaves open

The official DAC description establishes the long-prefix capacity problem. It also establishes Marlin's three-part direction. The parts are dispersion-based compact token selection, sensitivity-guided head policies, and overlap of head-specific KV transfers with attention. It claims lower TTFT than state-of-the-art methods while maintaining comparable model accuracy.

The available source does not provide model or prefix identities, context lengths, cache size, or storage/link hardware. It also does not provide selector cost, head-classification cost, overlap schedule, TTFT values or accuracy metric. It does not provide concurrency, cache reuse, or a full end-to-end energy result either. The evidence supports a precise question. Can a query-agnostic compact prefix representation and head-specific retrieval hide enough offload cost to reduce TTFT without unacceptable model-quality loss? It does not support a universal TTFT or accuracy claim.

<span id="explanation-dac-2026-research2345"></span>

## Scoutattention: layer-ahead CPU work helps only when KV dependencies and overlap remain correct

Long-context inference stores keys and values from previous tokens so each new token can perform attention. When the KV cache exceeds GPU memory, moving it to CPU/DRAM saves capacity. However, it adds transfers and can leave the GPU waiting for data or CPU computation. The useful system result is therefore the complete per-token path. It is not only the amount of cache moved or the speed of one CPU kernel.

ScoutAttention is described as combining three things. These are GPU--CPU collaborative block-wise sparse attention and a layer-ahead CPU pre-computation algorithm that starts attention one layer early. The third is asynchronous periodic recall to keep CPU work small. These mechanisms change where KV attention is computed and when its result is prepared. They require a precise dependency/version protocol. The CPU must use the correct KV and intermediate state for the corresponding layer and token. A late or stale result must trigger a defined fallback rather than silently changing the model computation.

The first gate is attention and quality fidelity. Define block sparsity, recall period, layer ordering, freshness checks, missed/late blocks, fallback, precision and synchronization. Compare logits and final model quality with exact GPU-resident attention. Do so across context and generation lengths, token positions, prompts, batch/concurrency and distribution shifts. Report attention/output error, task quality and rare failures. Also report whether the stated 2.4% accuracy difference is relative or absolute and which metric it uses.

The second gate is overlap and total serving cost. Measure CPU sparse-attention time, GPU idle time, transferred bytes, link occupancy, queueing, synchronization and precompute lead time. Also measure recall stalls, peak memory, first-token latency and per-token p50/p95/p99 latency for cold and warm cache states. Separate prefill and decode. Include CPU/GPU/link power and the cost of block selection, recall, scheduling and fallback. Compare GPU-resident KV, naive offloading and existing offload methods. Use the same model, precision, context, hardware, link, memory capacity and quality boundary.

The official description reports accuracy within 2.4% of baseline and 2.1× speedup over existing offloading methods. It does not expose model/context conditions, accuracy definition, memory reduction or transfer trace. It also does not expose CPU/GPU/link settings, tail latency, energy or complete prefill/decode accounting. The evidence supports collaborative KV offloading with layer-ahead CPU pre-computation, not demonstrated quality-preserving long-context serving or universal speedup.

<span id="explanation-dac-2026-research1632"></span>

## ECPrefix: erasure coding can spread hot KV state only if reconstruction and queueing stay within the serving path

Prefix KV caching stores the key and value tensors produced for a shared prompt prefix. Later requests then do not recompute them. Replication makes several copies available, but hot prefixes can still overload the few nodes holding those copies. Erasure coding instead divides the cache into encoded blocks distributed across nodes. A reader reconstructs the needed object after obtaining enough blocks. That can spread storage and reads, but it also introduces coding, metadata, network and reconstruction work.

ECPrefix is described as organizing hot prefixes as profile-guided objects, distributing erasure-coded blocks with adaptive striping, and pipelining reads. These mechanisms change placement and retrieval scheduling. They do not establish the code rate, block size, reconstruction threshold, consistency rules or failure behavior. They also do not establish whether reconstructed KV tensors are exactly the intended cache. A cache that is structurally available but stale, incomplete or numerically altered can change model output.

The first gate is cache correctness. Define the object version, block layout, code parameters, placement, read quorum and reconstruction path. Also define the behavior when blocks are missing or stale. Compare reconstructed KV tensors and model outputs with the replicated or recomputed reference. Do so across long prefixes, attention heads, numerical precision and cache updates. Report reconstruction failures, retries, dropped requests and output-quality differences.

The second gate is serving-system accounting. Measure per-node compute, memory, network and storage load. Measure encoded bytes and read amplification, encoding/decoding cost and queue depth. Also measure throughput, p50/p95/p99 TTFT, inter-token latency and recovery time. Vary prefix skew, context length, concurrency, cache hit rate, node count, link capacity and failures. Compare replication and existing serving systems with the same model, prompts, cache state, cluster, scheduler and complete latency boundary. A lower average TTFT can coexist with worse tail latency or higher total resource use.

The official description reports up to 52.3% lower time-to-first-token than existing systems. The captured evidence does not expose absolute or tail latency, workload traces, coding parameters or cluster conditions. It also does not expose overhead, load distribution, failure recovery or model-output correctness. It supports an erasure-coded prefix-cache load-balancing direction, not demonstrated robust end-to-end LLM serving improvement across clusters or failures.

<span id="explanation-dac-2026-research1441"></span>

## Adaptive token-fluctuation prediction: a small KV cache helps only if recovery and prefetch preserve the dependency path

During autoregressive decoding, a language model produces one output token at
a time. Attention for the next token reads keys and values produced for earlier
tokens. The collection of those tensors is the key-value (KV) cache. A long context can make the full cache too large
or too expensive to read from the fastest memory. A system may therefore retain only a small resident
portion and fetch other entries when needed.


Evicting a KV entry is not equivalent to forgetting an irrelevant token. Its
importance depends on the future query, attention head, layer, numerical
representation and task. A static predictor can therefore make a locally
reasonable choice that becomes wrong after token demand changes. If eviction is
irreversible, the system may preserve the wrong subset and permanently change
the attention result. A predictor that scores every request synchronously has a
different failure mode. Its decision work can sit directly in front of the attention operation it is meant to accelerate.


The described method combines three ideas. Adaptive Prediction models changes
in token demand rather than assuming a fixed access pattern. Reuse-based
recovery attempts to make previously evicted KV entries useful again instead of
treating an eviction as permanent loss. Decoupled Prefetching separates the
prediction/transfer path from attention so that data movement can proceed while
ready attention work executes. These are related but distinct mechanisms. A better
prediction can reduce misses. Recovery can limit the damage of a miss. Overlap can hide a transfer only when
the required data arrives before its dependent computation.


The cache contract must be explicit. Define what “256 tokens” means. It could be tokens per layer,
per request, per sequence, or a shared system budget. State whether keys and values, metadata, and temporary buffers are
included. Also specify precision and eviction granularity.
 “Matches full-KV accuracy” also needs an accuracy
quantity, task set, tolerance, decoding settings and whether the comparison is
exact output, likelihood, retrieval quality or downstream task score. A compact
cache can match one aggregate score while changing rare but important requests.

Prefetching is a deadline problem. Suppose a KV transfer takes `t_transfer` and the
attention work that can safely overlap it takes `t_overlap`. The exposed wait is
then at least `max(0, t_transfer - t_overlap)` in a simple isolated model. The
actual path adds predictor time, queueing, memory contention, synchronization,
reconstruction and late or incorrect prefetches. A “decoupled” implementation
does not prove zero latency; it changes where the wait may be hidden. Measure
transfer completion relative to the exact attention dependency, not merely
average link utilization.

The comparison must separate full-KV execution, static token prediction,
on-the-fly scoring and the proposed adaptive/recovery/prefetch combination.
Hold model, context length, prompt distribution, decoding parameters, memory
capacity, transfer path, batch and concurrency constant. Ablate adaptive
prediction, recovery and decoupled prefetching individually. Report predictor accuracy or miss quality, recovered-entry
usefulness, transferred bytes, prefetch precision/recall and cache occupancy. Also report exposed transfer time, TTFT,
time-between-tokens, tail latency, output quality and energy.
 Count predictor
and recovery overhead in end-to-end time.

The official description reports that a 256-token cache matches full-KV
accuracy and an average 2.50× end-to-end speedup on long-context decoding.
Those are bounded description claims. The captured source does not identify the models, context
lengths, cache hierarchy, processor, bandwidth or predictor overhead. It also does not identify accuracy tolerance,
concurrency, transfer implementation or averaging weights.
 The evidence supports an adaptive KV-cache/prefetching direction, not
demonstrated accuracy preservation or universal long-context speedup across
models and memory systems.

The decisive follow-up is a held-out request and context-length evaluation with
an independent full-KV reference. Include demand shifts that defeat static
prediction, late-transfer cases, cache-pressure sweeps and concurrent requests.
Publish per-request quality and latency distributions,
not only averages. Show whether the predictor/recovery work repays the bytes and waiting time it adds.


<span id="explanation-dac-2026-research2268"></span>

## TierANNS: CXL tiering helps graph search only if placement follows the search dependency

Approximate nearest-neighbor (ANNS) search returns vectors close to a query without examining every vector. A graph-based index stores links between candidate vectors. Search follows those links, evaluates distances, and maintains a priority queue of candidates to visit or return. The graph makes search selective, but it also creates irregular, query-dependent memory accesses. A large index may therefore exceed local memory even when the arithmetic for each distance calculation is modest.

TierANNS, also described as COGA, targets that capacity and movement problem with CXL-extended memory. The proposed CXL-tailored priority queue is intended to keep useful candidate work moving. It is also intended to tolerate the higher latency of the extended tier. Queue hints then guide tiered placement and speculative access to graph-index data. This changes the location and timing of index reads. It does not make a remote read local. It also does not guarantee that a prefetched graph node will be useful for the eventual query.

The search semantics remain the first gate. The implementation must preserve the graph construction, distance function, candidate ordering, visited-set behavior, termination rule, and returned top-k result. A queue policy that favors requests that fill CXL bandwidth can still hurt recall if it delays a high-value candidate. Speculation can hide latency when its prediction is useful. However, it can also consume bandwidth, cache space, and queue capacity on data that the traversal never needs. Report recall@k and result agreement against the same graph-search reference, not only link utilization.

Tier placement is a workload-distribution hypothesis. Nodes that are frequently visited across a query population may belong in the fast tier. Less likely nodes can use expanded memory. But graph locality can vary by query region, time, tenant, and index update. A static hot/cold classification can become wrong, and moving or duplicating index pages has construction, migration, metadata, and capacity costs. The evaluation should measure local and CXL traffic, speculative-hit and wasted-read rates, queue occupancy, page migrations and index-build overhead. It should also measure the effect of changing query distributions.

The decisive comparison is against conventional graph ANNS in local memory, a naive CXL memory extension, and static tiering. Use the same graph, vectors, query set, recall target, software search parameters, memory capacity, and termination rule. Report QPS, mean and tail latency, recall@k, CXL bytes and requests, capacity scale, energy, and end-to-end cost. Include queue-management, hint-generation, page-placement, warmup, migration, and result-transfer time; proposal time alone is not search time.

The official description establishes the CXL-oriented priority queue, queue-hint-driven tiered placement, and speculative access direction. It supplies no numeric throughput, latency, recall, capacity, CXL bandwidth, or queue-overhead result. It also leaves the CXL generation, device latency, CPU platform, dataset, graph construction, query rate, and memory split unspecified. The evidence supports a promising CXL-aware graph-ANNS mechanism, not demonstrated scalable or high-speed ANNS performance under reproducible conditions.

<span id="explanation-dac-2026-research343"></span>

## SpecANNS: speculative in-storage search must preserve recall while reducing random I/O

Disk-based approximate nearest-neighbor (ANNS) search stores a graph index on flash or another storage medium. A query visits a candidate node, reads its neighbors or associated vectors, ranks them, and chooses the next candidates. Because the next hop depends on the current distances, graph traversal creates random page requests. If random I/O dominates the search, reducing arithmetic time alone leaves the critical path unchanged.

SpecANNS is described as an in-storage-computing design using an FPGA inside a computational-storage device (CSD) for distance computation. It also predicts pages likely to be needed in later graph-search hops. It uses NAND parallelism to issue or service accesses together. The simple CSD interface may reduce host involvement. However, it does not remove the dependency between a distance result and the next graph decision. A speculative page that arrives early is useful only if it is needed soon enough. An incorrect prediction consumes flash bandwidth, buffering, energy, and potentially endurance without advancing the query.

The first correctness gate is search equivalence. Hold the graph, vector representation, distance function, candidate queue, visited set, termination rule, and top-k output fixed. Compare recall@k and result agreement against a reference disk-based search, including queries whose traversals defeat the predictor. Suppose the system changes the search order, prunes candidates, or accepts approximate distance results to gain speed. That is an algorithmic tradeoff. It must be measured separately from the storage optimization.

The second gate is page-prediction usefulness. Classify each predicted read into one of five groups. These are useful and timely, useful but late, unused, duplicated, or harmful because it evicted or delayed a demanded page. Measure prediction precision and recall at the page/request level, extra reads, queue occupancy and page reuse. Also measure flash-channel utilization, read amplification, host/device traffic, and tail latency. A high NAND utilization number can coexist with worse query latency. This happens if the device is busy serving speculative work while a critical page waits.

In-storage distance computation also has a complete-path cost. The FPGA needs the query and vector data in a supported representation. It performs arithmetic at a stated precision. It returns distances or candidate decisions through a device controller. Include query transfer, command setup, flash read, flash-to-FPGA movement, FPGA execution and result return. Also include host scheduling, queueing, device reset, and CSD firmware work. Report FPGA resource use, clock, arithmetic precision, storage bandwidth, parallel channels, and energy per query. Also report whether preprocessing or index construction is included.

The appropriate baselines include state-of-the-art disk-based ANNS on the same CSD or host. They also include a conventional storage path without in-storage distance computation. They include a non-speculative in-storage design, and a predictor ablation with the same flash device. Hold dataset, graph construction, vector dimension, query distribution, recall target and search parameters constant. Hold page layout, cache state, queue depth, concurrency, warmup, flash geometry, firmware, host, and measurement boundary constant too. The official description reports that random-node I/O exceeds 90% of search time. It qualitatively claims lower query latency and better energy efficiency on real CSD hardware. It provides no numeric latency, energy, recall, dataset, flash, FPGA, prediction, or wear result. The evidence supports speculative in-storage ANNS as a testable direction, not demonstrated end-to-end search improvement or recall preservation.

<span id="explanation-dac-2026-research2550"></span>

## MemFlow: a detailed contention model is useful only when its path and timing are validated

Disaggregated memory lets processors access memory that is pooled outside the processor package or local socket. The programming model may look like ordinary loads and stores. However, a request can pass through a load-store queue, translation and cache hierarchy, and coherence or ordering logic. It can also pass through a network interface, a scale-up fabric, a remote memory controller, and the return path. Several processors can compete for each queue, link, bank, controller, or buffer. The observed latency is therefore a property of the whole path, not just the remote DRAM access time.

MemFlow is described as a flow-centric simulator with modular, fine-grained abstractions for that path. A flow represents the progress and resource occupancy of a request as it moves through the system. This can expose interference that a model treating a remote access as one fixed delay would hide. Examples are queue buildup, cache misses, link arbitration, memory-bank conflicts, backpressure, and overlap between independent requests. The model can then support design-space exploration for changes intended to reduce contention.

The abstraction boundary must be explicit. A simulator can model an idealized protocol, a trace-driven implementation, or a cycle-level approximation of a particular hardware platform. “Complete path” does not establish that protocol ordering, coherence, retries, packetization, virtual channels, address mapping, cache replacement, prefetching, translation, interrupts, or software service time are represented. Each omitted mechanism can either create or remove contention. The simulator should expose which event consumes which resource and what causes a request to wait. It should also expose whether timing is deterministic, sampled, or calibrated from a trace.

Validation has at least three separate targets. First, component checks should compare queue, cache, link, controller, and arbitration behavior with analytical expectations or controlled microbenchmarks. Second, path checks should compare request latency, throughput, occupancy, and traffic distributions against a trace or measured platform. This should be done under isolated and contended accesses. Third, workload checks should test whether the model reproduces application-level slowdown and interference. They should do so across changing processor counts, locality, read/write mix, concurrency, and memory placement. Agreement on one average latency is not validation of a full contention model.

Design-space exploration adds another potential error source. An optimizer may favor a mitigation that improves the simulator's objective while exploiting an unmodeled cost. Examples are extra buffering, control traffic, fairness loss, coherence work, or tail latency. Every candidate must be evaluated with the same workload traces, warmup, cache state, topology, capacity, and timing boundary. Report simulation time and model complexity separately from predicted system performance. Include sensitivity to link bandwidth, remote-memory latency, queue depth, address interleaving, traffic burstiness, and arbitration policy.

The appropriate baselines include existing disaggregated-memory simulators with simplified access paths. They also include a reduced MemFlow model with each added component ablated. Where possible, they include hardware or trace references. Report validation error, rank correlation for design choices, and p50/p95/p99 latency. Also report throughput, queue occupancy, link utilization, memory-controller utilization, fairness, slowdown and energy assumptions. The official description reports fine-grained characterization and automatic mitigation exploration qualitatively. It reports no validation error, simulation speed, workload suite, contention result, mitigation gain, protocol detail, or hardware trace. The evidence supports a modeling direction, not demonstrated simulator fidelity or a hardware design improvement.

<span id="explanation-dac-2026-research701"></span>

## RAGNMP: near-memory elimination trees help only when retrieval recall and RAG evidence remain intact

Retrieval-augmented generation has two linked stages. A query is encoded and used to search a knowledge corpus; the selected passages then condition a language model. Vector search can be memory-bound. The system moves large embeddings and index structures before returning only a small candidate set. A retrieval accelerator therefore has to preserve which evidence is returned, not merely reduce the number of memory operations.

RAGNMP is described as a general-purpose near-memory processing accelerator for RAG. Its enhanced, quantified elimination tree jointly explores data placement, task parallelism and pipelining. A flexible processing unit supports diverse memory-bound RAG operations and adapts to changes in RAG algorithms. These mechanisms change index traversal and where work executes. The captured description does not specify the tree construction, pruning/elimination bound, distance metric or top-k behavior. It also does not specify placement, synchronization, index updates or NMP technology.

The first gate is retrieval fidelity. Define embedding representation and precision, distance, tree construction, pruning threshold, tie behavior, top-k and recall target. Compare returned IDs, scores, recall/precision and tail queries against an exact or trusted ANN reference. Then measure reranked evidence and downstream answer correctness/factuality. A faster candidate filter can remove the passage needed to answer correctly even when average search latency improves.

The second gate is the complete movement path. Include query encoding, index lookup, tree traversal, memory reads and near-memory computation. Also include bank/processing-unit contention, interconnect, synchronization, candidate transfer, reranking, result formatting and generator input. Measure bytes, bandwidth, utilization, queueing, memory footprint, p50/p95/p99 retrieval latency and energy. Retrieval speed is not end-to-end RAG speed if reranking, transfers or LLM generation dominate.

Dynamic corpora need an update contract. Test insertions, deletions, rebalancing, placement changes, index freshness and concurrent queries/updates. Also test corpus growth, distribution shift, hot/cold keys, failures and changing RAG algorithms. Include rebuild and update cost, stale-index behavior and consistency. Compare CPU/GPU vector search and memory-centric ANN accelerators. Use the same corpus, query set, recall/top-k, reranker/generator, hardware, batch, index freshness and retrieval-to-generation boundary.

The official description states that RAGNMP outperforms state-of-the-art RAG systems and accelerators. It reports no recall/precision, retrieval latency, throughput, energy, memory traffic or index-update cost. It also reports no answer quality, factuality, absolute comparison or per-workload result. The evidence supports general-purpose near-memory RAG retrieval and elimination-tree exploration, not demonstrated ANN recall, dynamic-corpus robustness or end-to-end RAG improvement.

<span id="explanation-dac-2026-research1596"></span>

## PIMGRAG moves graph retrieval toward the data

Graph-based retrieval-augmented generation uses a knowledge graph and vector representations to find information before an LLM generates an answer. Retrieval may traverse graph relationships, compare vectors, rank candidates, gather associated text, and pass the selected context to later generation. These steps often perform relatively little arithmetic per byte moved. The system repeatedly fetches irregular graph links, vector elements, metadata, and candidate results.

PIMGRAG is described as a heterogeneous hardware/software design for this retrieval stage. Its PIM architecture executes bandwidth-intensive operations near memory to reduce off-chip transfers. Its software scheduler orchestrates PIM and GPU stages to reduce idle time. [Recorded evidence](../observed-subthemes/data-movement-and-locality.md#paper-dac-2026-research1596)

## Why graph retrieval is different from dense neural computation

Dense matrix operations can reuse regular blocks of data and keep arithmetic units busy. Graph retrieval often follows data-dependent neighbors and accesses vectors or metadata at locations that are not adjacent. The processor may spend time waiting for memory rather than multiplying values. Moving computation into memory can reduce the distance traveled by data. It does not remove the need to read the graph, select neighbors, maintain intermediate candidates, or return the result.

The PIM operation must therefore match the retrieval algorithm. Suppose it filters neighbors, computes partial similarity, or ranks candidates. The design must then preserve the same graph traversal and ranking semantics as the baseline. A reduction in off-chip bytes is not automatically a reduction in retrieval latency. This holds if the PIM array has lower internal bandwidth, limited parallelism, or extra setup and result-transfer work.

## Why the heterogeneous schedule matters

PIM and GPU resources have different strengths. PIM can process data near memory, while the GPU may perform dense vector operations, aggregation, or later stages more efficiently. A scheduler decides which stage runs where and when its outputs become available. It must account for graph partitions, data dependencies, memory-bank contention, PIM/GPU transfer, queueing, synchronization, and the capacity of intermediate buffers.

Reducing GPU idle time is meaningful only if the PIM stage can supply work at the needed rate. Suppose the GPU waits for candidate data. Or suppose PIM waits for a graph update or a result buffer. In either case the stages are not effectively overlapped. The schedule also needs a policy for skew. High-degree graph nodes can produce more work and create a straggler even when average bandwidth looks sufficient.

## Retrieval quality is separate from generation quality

Graph-RAG motivation often mentions factual consistency or interpretability. A retrieval architecture can preserve or accelerate a retrieval algorithm without proving three things. It does not prove that it retrieves the right evidence. It does not prove that it improves answer factuality. It does not prove that it reduces hallucination. Those properties need separate measures. These are recall or ranking quality at the retrieval stage, context relevance, answer accuracy, citation correctness, and end-to-end generation latency.

Approximate filtering or partial ranking can reduce movement but change which context reaches the LLM. The evaluation must compare the retrieved nodes, vectors, and final answers against a reference system. It must use the same graph, embedding model, query set, and generation settings.

## What the available source establishes and leaves open

The official DAC description establishes the problem of large vector and graph-data movement in graph-based RAG. It also establishes the proposed division of labor. PIM performs bandwidth-intensive retrieval near memory. A lightweight software scheduler coordinates PIM and GPU stages. It reports qualitative improvements in throughput, latency, and energy efficiency over CPU/GPU and existing PIM-based baselines.

It does not provide graph or model identities, graph scale, retrieval algorithm, PIM technology, GPU, or memory capacity/bandwidth. It also does not provide partition policy, schedule, numeric throughput/latency/energy, retrieval quality, answer quality, or hardware implementation status. The evidence supports a precise question. Can near-memory graph retrieval and heterogeneous scheduling reduce data movement? Can they do so without changing retrieval semantics or shifting the bottleneck to PIM/GPU coordination? It does not support a quantitative system-wide or factuality claim.

## What connects the cases

My synthesis is that resource ownership and timing matter alongside the quantity of data. COSM tries to share resources without harmful overlap. DisDP moves responsibilities to different resources so computation and communication can proceed together. Neither implies that data movement disappears. Both require identifying which activity waits, why it waits, and what changes that wait.

This interpretation is a comparison of mechanisms. It is not a comparison of their headline speedups: the workloads, machines, baselines, and measurements differ.

## The experiment needed for a broader conclusion

Measure complete job time and energy while varying data size, available memory, and competing work. Record bytes moved on each relevant path and time spent waiting for each resource. Include initial loading, format conversion, communication control, and collection of results.

Then remove the proposed change while holding the other conditions fixed. If the gain disappears, that supports the proposed causal explanation. If it persists because one system has more capacity or a different comparison configuration, the improvement needs a narrower explanation. This is the distinction the paper records below help investigate.

The source sections above were inspected for this editorial update on 7 September 2026. The older captured records below are retained as research history; these added source checks qualify their abstract-only descriptions.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2026-research1331"></span>

### Marlin: I/O-Efficient Prefix KV Cache Retrieval for Long-Prefix LLM Serving

DAC 2026 · Record: `dac-2026-research1331`

[Read the step-by-step explanation](#explanation-dac-2026-research1331)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the Marlin card with the captured official source; separates KV-cache capacity pressure from I/O latency, query-agnostic token selection from quality preservation, head policy classification from free retrieval, and overlap scheduling from guaranteed TTFT reduction.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Long-prefix LLM KV caches can exceed GPU memory; host or storage offload reduces capacity pressure but introduces I/O stalls that increase time to first token.

**Mechanism / artifact:**

Marlin combines a dispersion-based selector that precomputes a compact query-agnostic subset of important prefix tokens, a sensitivity-guided classifier that assigns different KV retrieval policies to prefix-sensitive and query-sensitive attention heads, and an overlap-optimized pipeline that overlaps head-specific KV transfers with attention computation.

**Workload — the work tested:**

Long-prefix LLM inference; model identities, prefix/context lengths, request distribution, concurrency, cache reuse, task-quality metric and accuracy protocol are unspecified.

**Hardware and manufacturing assumptions:**

GPU with host-memory or storage KV-cache offload; storage device, link, memory capacities, transfer granularity, queueing, buffer sizes, attention implementation and measurement modality are unspecified.

**Baseline — the comparison method:**

State-of-the-art long-prefix KV-cache/offload methods

Baseline identities, cache policies and resource parity are unspecified

**Reported measurements:**

The official description claims significantly reduced TTFT relative to state-of-the-art methods and comparable model accuracy, but supplies no numeric TTFT, transfer-volume, throughput, energy or accuracy value.

**Limits on the conclusion:**

A query-agnostic compact token subset can reduce I/O while omitting information needed by a particular query; dispersion is a selection signal, not a correctness guarantee.

Head sensitivity and retrieval policy can vary with model, prefix, context length and request. Classifier and selector costs, buffer capacity, cache misses and fallback behavior must be included.

Overlapping transfer with attention helps only when resources and ready work permit concurrency; shared buses, storage queues, dependent heads and late data can serialize the path.

The official description supports mechanism comprehension and a bounded research question, not a universal TTFT reduction, quality guarantee, energy result or independent reproduction.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, serving execution or independent ttft/quality validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1331&sess=sess145)

DAC 2026 official description and data/review-packets/dac-2026-research1331.json: long-prefix KV capacity problem; dispersion-based query-agnostic token selector; sensitivity-guided prefix/query-sensitive head policies; overlap-optimized KV transfer/attention pipeline; qualitative TTFT and accuracy claims.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art prefix-KV offload/retrieval methods

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1331&sess=sess145

**Hardware or process assumptions:** GPU memory with host-memory or storage KV offload and overlapped data transfers; interconnect, storage device, and memory capacity are unspecified.

**Limits:** No TTFT values, prefix lengths, model suite, accuracy delta, I/O bandwidth, or storage conditions are supplied.

Token subset quality and head-classification overhead are unresolved.

Official description only; performance and quality claims require paper-level verification.

**Method or artifact:** Dispersion-based token selection, sensitivity-guided head classification, and overlap-optimized KV-transfer/attention pipeline.

**Metrics:** Reduced TTFT relative to state of the art

Comparable model accuracy claimed qualitatively

**Problem:** Long-prefix KV caches exceed GPU memory, and host/storage offload creates I/O stalls that increase time to first token.

**Workload or benchmark:** Long-prefix LLM inference; models, prefix lengths, storage tier, accuracy metrics, and baseline systems are unspecified.

</details>

<span id="paper-dac-2026-research1596"></span>

### PIMGRAG: A Heterogeneous PIM Architecture for Graph-Based Retrieval-Augmented Generation

DAC 2026 · Record: `dac-2026-research1596`

[Read the step-by-step explanation](#explanation-dac-2026-research1596)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the PIMGRAG card with the captured official source; separates graph-RAG retrieval movement from generation quality, PIM locality from total retrieval latency, and PIM/GPU stage scheduling from a quantitative throughput or energy result.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Graph-based RAG retrieval moves large vector and graph data between memory and processors, producing low arithmetic intensity and heavy memory-bandwidth pressure.

**Mechanism / artifact:**

PIMGRAG is described as a heterogeneous hardware/software co-design: a PIM architecture executes bandwidth-intensive retrieval operations near memory to reduce off-chip transfer, while a lightweight scheduler orchestrates PIM and GPU stages to reduce idle time.

**Workload — the work tested:**

Graph-based RAG retrieval; graph scale, graph structure, embedding model, LLM identity, query set, retrieval algorithm, generation settings, quality metrics and concurrency are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous PIM/GPU architecture; PIM technology, GPU, memory capacity/bandwidth, partitioning, interconnect, buffer sizes, implementation status and evaluation modality are unspecified.

**Baseline — the comparison method:**

CPU-GPU baseline

Existing PIM-based baselines

Baseline identities, resource parity and retrieval-semantic equivalence are unspecified

**Reported measurements:**

The official description claims improvements in throughput, latency and energy efficiency over CPU-GPU and existing PIM-based baselines, but supplies no numeric value or measurement boundary.

**Limits on the conclusion:**

Near-memory execution can reduce off-chip transfer without proving lower total latency; PIM setup, internal bandwidth, result movement, graph skew, synchronization and GPU waiting must be measured.

PIM/GPU scheduling must preserve graph traversal, candidate ranking and intermediate-result semantics; reduced data movement is not automatically equal retrieval quality.

Graph-RAG motivation about factual consistency or interpretability does not establish retrieval recall, context relevance, answer factuality or end-to-end generation quality.

The official description supplies no graph/model identities, hardware parameters, numeric results, quality metrics or independent execution; no quantitative system-wide claim follows.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, PIM/gpu execution or independent retrieval/generation quality validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1596&sess=sess119)

DAC 2026 official description and data/review-packets/dac-2026-research1596.json: graph-RAG data movement and bandwidth problem; PIM near-memory retrieval; PIM/GPU stage scheduling; qualitative throughput, latency and energy-efficiency comparisons.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** CPU–GPU execution

existing PIM-based baselines

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1596&sess=sess119

**Hardware or process assumptions:** PIM memory plus GPU execution pipeline with coordinated stages; memory technology, bandwidth, capacity, and GPU platform are unspecified.

**Limits:** No numeric gains, graph/query conditions, memory technology, or energy boundary are supplied.

PIM/GPU scheduling overhead and retrieval-quality effects are unspecified.

Official description only; comparative claims require paper-level verification.

**Method or artifact:** Heterogeneous PIM retrieval architecture with hardware/software co-design and lightweight PIM/GPU stage scheduling.

**Metrics:** Throughput, latency, and energy-efficiency improvements reported qualitatively

**Problem:** Graph-based RAG retrieval moves large vector and graph data between memory and processors, creating low arithmetic intensity and bandwidth pressure.

**Workload or benchmark:** Graph-based retrieval-augmented generation; graph size, embedding model, retrieval algorithm, and query workload are unspecified.

</details>

<span id="paper-dac-2026-research1441"></span>

### An Adaptive Prediction of Tokens Fluctuation for Decoupled Prefetching to Accelerate Long-Context LLM Decoding

DAC 2026 · Record: `dac-2026-research1441`

[Read the step-by-step explanation](#explanation-dac-2026-research1441)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the Adaptive Prediction/Decoupled Prefetching treatment into a first-principles reading; separates adaptive prediction, reuse-based recovery and transfer overlap, defines the 256-token cache and full-KV accuracy boundary, preserves the 2.50x claim, and makes model, context, concurrency and predictor-overhead conditions explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Long-context LLM decoding can saturate memory bandwidth with KV-cache accesses; static token predictors can irreversibly evict useful entries while synchronous scoring can stall attention on the critical path.

**Mechanism / artifact:**

Adaptive token-fluctuation prediction, reuse-based recovery for evicted KV entries, and a decoupled prefetching architecture that overlaps KV transfer with attention; predictor features, cache granularity, recovery store and transfer path are unspecified.

**Workload — the work tested:**

Long-context autoregressive LLM decoding; models, context lengths, prompt/request distribution, decoding parameters, batch/concurrency, cache hierarchy and accuracy task/tolerance are unspecified.

**Hardware and manufacturing assumptions:**

A constrained 256-token resident KV cache with overlapped data movement and attention; processor, memory technology, bandwidth, interconnect, transfer engine, precision, cache capacity accounting and implementation status are unspecified.

**Baseline — the comparison method:**

Full KV-cache execution

Static token/KV predictors

On-the-fly scoring or synchronous prefetching

Same model, context, prompt distribution, precision, cache budget, transfer path, batch/concurrency, predictor cost and end-to-end measurement boundary are unspecified

**Reported measurements:**

The source claims full-KV accuracy matching with 256 resident tokens and 2.50x average end-to-end speedup; it does not define the accuracy quantity/tolerance, model suite, context lengths, averaging weights, predictor overhead, bytes transferred, tail latency or energy boundary.

**Limits on the conclusion:**

A 256-token cache is not interpretable without its scope, precision, eviction unit and treatment of keys, values, metadata and temporary buffers. ‘Matches full-KV accuracy’ needs an independent full-KV reference, task metric, tolerance and per-request quality distribution.

Decoupled prefetching hides transfer only when data arrives before the dependent attention work and when predictor, recovery, queueing, memory contention and synchronization costs are charged. Measure exposed transfer time and late/unused prefetches, not only link utilization.

The official description omits models, contexts, hardware, bandwidth, predictor overhead, concurrency and averaging conditions. The evidence supports an adaptive KV-cache/prefetching direction, not demonstrated accuracy preservation or universal long-context speedup.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, cache quality reproduction, predictor ablation or independent end to end validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1441&sess=sess109)

DAC 2026 official description; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, predictor traces or executed artifact.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** full KV-cache execution

static KV predictors

on-the-fly scoring/prefetching

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1441&sess=sess109

**Hardware or process assumptions:** KV cache with a constrained 256-token resident cache and overlapped data movement; processor, memory bandwidth, and interconnect are unspecified.

**Limits:** The description omits model suite, context lengths, predictor overhead, bandwidth, cache policy, and accuracy tolerance.

Speedup and accuracy depend on token fluctuation distributions and hardware transfer overlap.

Official description only; cache-quality and latency claims require paper-level verification.

**Method or artifact:** Adaptive token-fluctuation prediction, reuse-based recovery, and a decoupled prefetching architecture that hides data-transfer latency.

**Metrics:** Full-KV accuracy matched with 256 resident tokens

2.50x average end-to-end speedup

**Problem:** Long-context LLM decoding saturates memory bandwidth with KV accesses; static prediction can permanently evict useful tokens and synchronous scoring stalls the pipeline.

**Workload or benchmark:** Long-context LLM decoding; models, context lengths, cache hierarchy, and accuracy metric are unspecified.

</details>

<span id="paper-dac-2026-research2268"></span>

### TierANNS: Scalable Graph-Based ANNS with CXL-Enabled Tiered Data Placement

DAC 2026 · Record: `dac-2026-research2268`

[Read the step-by-step explanation](#explanation-dac-2026-research2268)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing TierANNS/COGA treatment into a paper-level reading; separates CXL tier placement from graph-search correctness, defines queue hints and speculative access, and makes recall, tail latency, traffic, capacity and hardware-condition boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Graph-based approximate nearest-neighbor search follows irregular links and requires large memory capacity, making single-tier deployments difficult to scale.

**Mechanism / artifact:**

CXL-aware priority queue intended to bridge extended-memory latency and improve bandwidth utilization, plus queue-hint-driven tiered graph-index placement and speculative access; queue semantics, hint generation, placement policy and repair behavior are unspecified.

**Workload — the work tested:**

Large-scale graph-based ANNS; dataset, vector dimension, graph construction, recall target, query rate, concurrency, index updates and memory split are unspecified.

**Hardware and manufacturing assumptions:**

CXL-extended memory with local/fast and expanded tiers in a graph-search pipeline; CXL generation, link bandwidth, device latency, CPU, memory controllers, software stack and energy boundary are unspecified.

**Baseline — the comparison method:**

Conventional graph ANNS on single-tier memory

Naive CXL memory extension

Static tiered placement

Same graph, vector data, query set, recall target, search parameters, memory capacity, warmup, migration policy and end-to-end timing boundary are unspecified

**Reported measurements:**

The source qualitatively claims scalable, high-speed ANNS; it supplies no numeric throughput, mean/tail latency, recall@k, CXL traffic, capacity scale, speculative-hit rate, queue overhead or energy result.

**Limits on the conclusion:**

The search must preserve graph construction, distance function, candidate ordering, visited-set behavior, termination and top-k results. A bandwidth-friendly queue or speculative read does not establish recall or result equivalence.

Tier placement depends on query-distribution locality. Report speculative hits and wasted reads, CXL bytes, queue occupancy, migrations, index-build overhead and behavior under shifted queries; proposal time alone is not end-to-end search time.

The official description omits numeric results, dataset and graph conditions, CXL generation/device latency, CPU platform and memory split. The evidence supports a CXL-aware graph-ANNS direction, not demonstrated scalable or high-speed ANNS performance under reproducible conditions.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level tieranns discussion; no full paper extraction, numeric cxl trace, recall validation or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2268&sess=sess169)

DAC 2026 official description; existing observed TierANNS card; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or implementation trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional graph-based ANNS on single-tier memory

CXL memory without queue-aware placement

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2268&sess=sess169

**Hardware or process assumptions:** CXL-extended memory with host/fast tiers and a graph-search pipeline; CXL generation, link bandwidth, device latency, and CPU platform are unspecified.

**Limits:** No numeric performance, recall, memory-capacity, CXL bandwidth, or queue-overhead conditions are supplied.

Speculative placement may trade memory footprint and recall/latency under changing query distributions.

Official description only; system comparison requires paper-level verification.

**Method or artifact:** CXL-aware priority queue, tiered graph-index data layout, and queue-hint-guided speculative access placement.

**Metrics:** Scalable/high-speed ANNS claimed qualitatively; numeric throughput, latency, recall, and capacity are not supplied

**Problem:** Graph-based approximate nearest-neighbor search requires random access and large memory capacity, making single-tier memory deployments difficult to scale.

**Workload or benchmark:** Large-scale graph-based approximate nearest-neighbor search; dataset, graph construction, recall target, query rate, and memory capacity are unspecified.

</details>

<span id="paper-dac-2026-research2550"></span>

### Memflow: Characterizing Memory Traffic Contention in Disaggregated Architectures

DAC 2026 · Record: `dac-2026-research2550`

[Read the step-by-step explanation](#explanation-dac-2026-research2550)

**Updated source-backed reading card**

Reviewed 2026-09-08. Adds a paper-level MemFlow reading that separates simulator path fidelity from hardware conclusions, defines component/path/workload validation, preserves the qualitative contention and design-space claims, and makes protocol, trace, workload, simulation-cost and mitigation boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Pooled disaggregated processors and memories create any-processor-to-any-memory traffic that contends across queues, caches, links, memory controllers and buffers; simplified simulators may hide those interactions.

**Mechanism / artifact:**

Flow-centric simulator with modular, fine-grained abstractions tracing load/store requests from queues through cache hierarchies and memory controllers, plus automated design-space exploration for contention mitigation; timing, protocol, coherence and calibration semantics are unspecified.

**Workload — the work tested:**

Disaggregated processor/memory and scale-up-network traffic; processor count, traces, read/write mix, locality, concurrency, topology, address mapping, cache state, warmup, memory placement and validation targets are unspecified.

**Hardware and manufacturing assumptions:**

Pooled remote memory connected through a scale-up network with load-store queues, cache hierarchies, interconnect arbitration and memory controllers; protocol, link bandwidth, virtual channels, packetization, controller, software service time and hardware platform are unspecified.

**Baseline — the comparison method:**

Existing disaggregated-memory simulators with simplified paths

Reduced MemFlow models with path components ablated

Hardware or measured-trace reference where available

Same topology, capacities, traffic traces, warmup, cache state, timing boundary, arbitration and workload mix are unspecified

**Reported measurements:**

The source qualitatively claims fine-grained contention characterization and automated mitigation design-space exploration; it reports no validation error, simulation speed, p50/p95/p99 latency, throughput, utilization, fairness, slowdown, energy assumption or mitigation gain.

**Limits on the conclusion:**

A complete path claim must identify which queues, caches, translations, coherence/order rules, links, retries, packetization, arbitration, banks and software work are modeled. A fixed remote-access delay cannot establish the behavior of a disaggregated system.

Validate component behavior, isolated and contended path timing, and application-level slowdown separately. Agreement on one average latency or a synthetic trace does not establish fidelity across processor counts, locality, burstiness, concurrency and memory placement.

Design-space search can optimize an artifact of the model. Count simulation and mitigation overhead, test sensitivity to bandwidth, remote latency, queue depth and arbitration, and compare predictions with hardware or measured traces. Official-description evidence supports a modeling direction, not demonstrated simulator fidelity or hardware improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level conceptual discussion; no full paper extraction, validation matrix, simulator implementation audit or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2550&sess=sess175)

DAC 2026 official description; existing chapter-level data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, simulator artifact or hardware trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** existing disaggregated-memory simulators with simplified paths

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2550&sess=sess175

**Hardware or process assumptions:** Pooled disaggregated memory connected through a scale-up network, with load-store queues, cache hierarchies, and memory controllers; link and protocol details are unspecified.

**Limits:** No validation error, simulation speed, workload suite, contention metrics, or mitigation results are supplied.

Detailed modeling may trade simulation cost against fidelity and may depend on unavailable proprietary network parameters.

Official description only; simulator implementation and validation require paper-level verification.

**Method or artifact:** Flow-centric simulator with detailed memory-path abstractions and automated exploration of contention-mitigation designs.

**Metrics:** Fine-grained contention characterization and design-space exploration claimed qualitatively

**Problem:** Any-processor-to-any-memory traffic in scale-up disaggregated systems creates contention across microarchitectural components that simplified simulators fail to represent.

**Workload or benchmark:** Disaggregated processor/memory traffic and scale-up network workloads; traces, processor count, memory topology, validation targets, and simulator baselines are unspecified.

</details>

<span id="paper-dac-2026-research343"></span>

### SpecANNS: Accelerating Graph-Based Approximate Nearest Neighbor Search with Speculative In-Storage Computing

DAC 2026 · Record: `dac-2026-research343`

[Read the step-by-step explanation](#explanation-dac-2026-research343)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing SpecANNS treatment into a paper-level reading; separates in-storage FPGA distance computation, speculative page prediction, and NAND parallelism from ANN recall and complete CSD query cost, preserves the over-90% I/O and qualitative latency/energy claims, and makes storage, prediction, wear and host-path boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Disk-based graph ANNS follows random node accesses whose I/O latency can dominate search, limiting query speed and energy efficiency.

**Mechanism / artifact:**

Computational-storage device with in-storage FPGA distance computation, speculative prediction of later graph-search pages, and NAND-parallel page access through a CSD interface; predictor, graph traversal, FPGA precision and host/device protocol are unspecified.

**Workload — the work tested:**

Disk-based graph ANNS; datasets, graph construction, vector dimension, query distribution, recall target, page layout, query rate, concurrency, cache state and search parameters are unspecified.

**Hardware and manufacturing assumptions:**

Real CSD with NAND flash, flash channels/controller, in-storage FPGA and host interface; flash geometry, page/read granularity, bandwidth, FPGA resources/clock, arithmetic precision, firmware, host, energy and endurance accounting are unspecified.

**Baseline — the comparison method:**

State-of-the-art disk-based ANNS

Conventional storage path without in-storage distance computation

Non-speculative in-storage design

Same graph, vectors, recall target, query set, page layout, CSD, cache, queue depth, warmup, firmware, host and end-to-end timing boundary are unspecified

**Reported measurements:**

The official description reports random-node I/O as over 90% of search time and qualitatively claims lower query latency and improved energy efficiency on real CSD hardware; it supplies no numeric latency, tail latency, recall, energy/query, prediction precision/recall, read amplification, FPGA use or wear result.

**Limits on the conclusion:**

A speculative page must be evaluated against a fixed graph search and top-k reference. Classify reads as useful/timely, useful/late, unused, duplicated or harmful; prediction and NAND utilization do not establish recall or critical-path progress.

In-storage computation has query transfer, flash read, flash-to-FPGA movement, setup, FPGA execution, result return, host scheduling and queueing costs. Include these in end-to-end latency and energy, and report arithmetic precision and device resource use.

The over-90% I/O statement and qualitative CSD claims lack dataset, graph, recall, flash, FPGA, predictor, concurrency and wear conditions. The evidence supports speculative in-storage ANNS, not demonstrated end-to-end search improvement or recall preservation.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level conceptual discussion; no full paper extraction, reproduced csd run, recall validation, prediction trace or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH343&sess=sess161)

DAC 2026 official description; existing chapter-level SpecANNS discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or CSD trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art disk-based ANNS methods

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH343&sess=sess161

**Hardware or process assumptions:** Real computational-storage device with NAND flash and in-storage FPGA; flash geometry, FPGA resources, interface, and host system are unspecified.

**Limits:** No latency, energy, recall, dataset, flash, or FPGA values are supplied.

Speculative page selection may trade off extra reads, recall, and storage wear.

Official description only; CSD results require hardware and workload verification.

**Method or artifact:** Speculative page prediction, in-storage FPGA distance computation, and NAND-parallel page access through a simple CSD interface.

**Metrics:** Random-node I/O reported as over 90% of search time

Query-latency reduction claimed qualitatively

Energy-efficiency improvement claimed qualitatively

**Problem:** Disk-based graph ANNS is dominated by random-node I/O latency, reported as over 90% of search time.

**Workload or benchmark:** Disk-based graph approximate nearest-neighbor search; datasets, graph index, recall target, query rate, CSD hardware, and baseline systems are unspecified.

</details>

<span id="paper-dac-2026-research1560"></span>

### LOHA: A Latency-Optimized CPU-Storage Hybrid Architecture for Billion-Scale Graph-Based Vector Similarity Search

DAC 2026 · Record: `dac-2026-research1560`

[Read the step-by-step explanation](#explanation-dac-2026-research1560)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing LOHA treatment into a paper-level reading; separates CPU graph traversal, in-storage PQ re-ranking, SSD parallelism and speculative pipelining from recall, search semantics, read amplification and complete query cost, preserves the 9.6x, 6.2x and 4.0x claims, and makes storage/accelerator boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Billion-scale graph ANNS incurs excessive random SSD I/O when traversal and re-ranking remain coupled, creating latency bottlenecks despite product quantization.

**Mechanism / artifact:**

CPU-storage hybrid architecture with CPU graph traversal, in-storage PQ re-ranking, SSD-level parallelism and speculative pipelining; accelerator, speculation, queueing, PQ decode and host/device protocol are unspecified.

**Workload — the work tested:**

Billion-scale product-quantization graph ANNS; dataset, graph construction, vector dimension, codebook, recall target, query distribution, top-k, concurrency, cache state and search parameters are unspecified.

**Hardware and manufacturing assumptions:**

CPU plus SSD/controller and in-storage accelerator with parallel flash access; SSD geometry, channels, interface, accelerator resources, firmware, host, bandwidth, energy, queue depth and timing boundary are unspecified.

**Baseline — the comparison method:**

CPU ANNS architecture

GPU ANNS architecture

Existing in-storage ANNS architecture

Same graph, PQ representation, recall target, query set, cache, concurrency, SSD, host, accelerator, tuning and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 9.6x, 6.2x and 4.0x throughput improvement over CPU, GPU and in-storage architectures; it supplies no recall, result agreement, latency, tail latency, energy, I/O volume, read amplification, speculation accuracy or configuration result.

**Limits on the conclusion:**

Validate the same graph search and top-k result against a reference, including recall@k, result agreement and distance error. If speculation changes pruning or ranking, report that algorithmic quality tradeoff separately from storage execution.

Include CPU traversal, SSD setup/read, controller, accelerator, PQ decode, re-ranking, result transfer, speculation, queueing, synchronization and host scheduling. Classify useful, late, unused and duplicated reads and report read amplification, bytes, buffer occupancy and tail latency.

The 9.6x, 6.2x and 4.0x claims lack dataset, recall, query, SSD, accelerator, I/O, latency, energy, speculation and baseline-tuning conditions. The evidence supports CPU-storage ANNS co-design, not demonstrated recall-preserving end-to-end latency or universal throughput improvement.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, ssd trace, recall suite or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1560&sess=sess119)

DAC 2026 official description; existing chapter-level LOHA discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced query trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** CPU architecture

GPU architecture

existing in-storage architecture

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1560&sess=sess119

**Hardware or process assumptions:** CPU plus SSD/in-storage accelerator with parallel flash access; storage interface, flash geometry, host system, and accelerator resources are unspecified.

**Limits:** The description omits recall, dataset, SSD/accelerator configuration, I/O volume, latency, and baseline tuning.

Speculative re-ranking may trade extra reads, storage wear, and recall against throughput.

Official description only; hardware and workload claims require paper-level verification.

**Method or artifact:** CPU–storage hybrid architecture with CPU traversal, in-storage PQ re-ranking, SSD parallelism, and speculative pipelining.

**Metrics:** Up to 9.6x throughput over CPU

Up to 6.2x over GPU

Up to 4.0x over in-storage architecture

**Problem:** Billion-scale graph ANNS incurs excessive SSD I/O and latency when traversal and re-ranking remain coupled in conventional CPU/GPU/storage systems.

**Workload or benchmark:** Billion-scale product-quantization graph ANNS; dataset, recall target, SSD, FPGA/accelerator, query rate, and baseline configurations are unspecified.

</details>

<span id="paper-dac-2026-research1365"></span>

### Bringing Graphs Closer to Memory: Compiler-Driven Data Transfer Reduction in the PIM Accelerator

DAC 2026 · Record: `dac-2026-research1365`

[Read the step-by-step explanation](#explanation-dac-2026-research1365)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing AiMX compiler treatment into a paper-level reading; separates graph simplification, DMA-assisted layout transforms and operator fusion from kernel coverage, tensor correctness, transfer accounting, compiler overhead and end-to-end LLM behavior, preserves the 50.07%, 78.36%, 2.00–2.73x and 18.50–38.29x claims, and makes CPU/PIM boundaries explicit.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Hybrid PIM systems leave CPU–PIM communication and host-side tensor reordering as dominant costs even when PIM reduces memory-compute movement.

**Mechanism / artifact:**

ONNX Runtime graph compiler for SK hynix AiMX that simplifies graphs to expand PIM-kernel coverage, uses DMA-assisted tensor layout transforms, and fuses operators to reduce transfers; supported operators, fallback, precision and synchronization are unspecified.

**Workload — the work tested:**

LLM prefill and decode on SK hynix AiMX; models, graph versions, sequence lengths, batch sizes, precision/quantization, operator set, kernel coverage, query mix and hand-tuned baseline are unspecified.

**Hardware and manufacturing assumptions:**

CPU host plus SK hynix AiMX PIM accelerator, DMA and ONNX Runtime; AiMX memory organization, bandwidth, interconnect, CPU, accelerator configuration, compiler/runtime version, synchronization and energy/timing boundary are unspecified.

**Baseline — the comparison method:**

Unoptimized ONNX Runtime execution

Hand-tuned AiMX execution

Same model graph, shapes, precision, hardware, operator support, fallback paths, compiler overhead, transfer accounting, warmup and end-to-end timing boundary are unspecified

**Reported measurements:**

Profiling attributes 50.07% of prefill and 78.36% of decode time to CPU–AiMX communication and CPU reordering; the compiler reports 2.00–2.73x prefill and 18.50–38.29x decode speedups comparable to hand-tuned AiMX, without numerical correctness, byte, latency or overhead detail.

**Limits on the conclusion:**

Validate graph simplification, layout transforms and fusion against a reference for shapes, layouts, types, quantization, ordering, dynamic sequence lengths and tolerances. Define kernel coverage by operations, bytes and execution time, and measure unsupported/fallback work.

Include graph compilation/specialization, DMA setup, CPU reorder, CPU–AiMX transfers, PIM execution, synchronization, output conversion, fallback, queueing, cache and model-loading costs. Separate prefill and decode and report transfer bytes and reorder time.

The 50.07%, 78.36%, 2.00–2.73x and 18.50–38.29x claims lack models, sequences, operator coverage, AiMX configuration, transfer, compiler, baseline-tuning and correctness conditions. The evidence supports graph-level PIM data-movement co-optimization, not a general LLM speedup or hardware-independent result.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, operator trace, numerical validation or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1365&sess=sess110)

DAC 2026 official description; existing chapter-level AiMX/compiler discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced AiMX trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** unoptimized ONNX Runtime execution

hand-tuned AiMX execution

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1365&sess=sess110

**Hardware or process assumptions:** SK hynix AiMX PIM accelerator with CPU host, DMA, and ONNX Runtime; memory bandwidth, CPU, interconnect, and kernel coverage are unspecified.

**Limits:** The description omits models, trace conditions, operator coverage, transfer accounting, compiler overhead, and CPU/AiMX configuration.

Large decode gains may depend on host-side baseline inefficiency and sequence length.

Official description only; hardware/compiler results require paper-level verification.

**Method or artifact:** Graph-level compiler for AiMX that expands PIM-kernel coverage, uses DMA-assisted tensor layout transforms, and fuses operators to reduce transfers.

**Metrics:** CPU communication/reordering: 50.07% prefill and 78.36% decode time

2.00–2.73x prefill speedup

18.50–38.29x decode speedup

**Problem:** Hybrid PIM systems leave CPU communication and reordering overhead dominant, limiting the benefit of near-memory execution.

**Workload or benchmark:** LLM prefill and decode on SK hynix AiMX through ONNX Runtime; models, sequence lengths, batch sizes, AiMX configuration, and hand-tuned baseline are unspecified.

</details>

<span id="paper-dac-2026-research1582"></span>

### Slicemoe: Bit-Sliced Expert Caching Under Miss-Rate Constraints for Efficient MoE Inference

DAC 2026 · Record: `dac-2026-research1582`

[Read the step-by-step explanation](#explanation-dac-2026-research1582)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing SliceMoE treatment into a paper-level reading; separates dynamic bit-sliced caching, AMAT quantization and PCW warmup from miss-rate measurement, numerical quality, memory traffic, prefill cost, tail latency and end-to-end energy conclusions, preserves the two-model, energy and latency claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

On-device MoE inference is constrained by a large expert pool and expensive offloading, while prefetching or clustering can increase energy or reduce expert diversity.

**Mechanism / artifact:**

Dynamic Bit-Sliced Caching with on-demand precision, Calibration-Free Asymmetric Matryoshka Quantization for compatible truncated slices, and Predictive Cache Warmup during prefill under miss-rate constraints; cache hierarchy, routing, precision kernels and predictor details are unspecified.

**Workload — the work tested:**

Decode inference for DeepSeek-V2-Lite and Qwen1.5-MoE-A2.7B; prompts, tokenizer, routing, batch, context/sequence lengths, miss-rate target, quality threshold, device and baselines are unspecified.

**Hardware and manufacturing assumptions:**

On-device MoE inference with limited memory and expert offloading; accelerator, memory hierarchy/capacity, host link, bandwidth, storage, precision kernels, compiler, power mode and energy instrumentation are unspecified.

**Baseline — the comparison method:**

High-bit expert caching

Expert prefetching

Expert clustering

Fixed-capacity cache policy

Same model quality, memory budget, routing, batch/sequence workload, device, precision, warmup, eviction, transfer and end-to-end energy boundary are unspecified

**Reported measurements:**

The official description reports up to 2.37x and 2.85x lower decode energy and 1.81x and 1.64x lower decode latency on DeepSeek-V2-Lite and Qwen1.5-MoE-A2.7B, with near-high-bit accuracy claimed; it supplies no absolute quality, miss rates, memory occupancy, traffic, tail latency, prefill overhead or energy boundary.

**Limits on the conclusion:**

Fix tokenizer, prompts, routing, batch, sequence/context, sampling and high-bit reference. Report quality, output agreement, routing stability, miss rate by phase/expert, precision per slice and worst-case degradation across cold starts, long contexts, bursty routing and held-out workloads.

Include metadata, slice assembly, quantization/dequantization, prefill warmup, eviction, transfers, synchronization, idle power and all decode tokens in the latency/energy boundary. Compare high-bit, prefetch, clustering and fixed-capacity policies at matched quality, memory, workload and device; report p50/p95/p99 latency, throughput, traffic, occupancy, energy/token and warmup.

The two-model, energy and latency claims lack absolute quality, miss-rate, memory, device, bandwidth, sequence, tail, prefill and energy conditions. The evidence supports slice-level MoE caching and precision adaptation, not demonstrated universal end-to-end on-device efficiency or quality preservation.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, cache trace, quality table, device measurement or independent reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1582&sess=sess142)

DAC 2026 official description; existing chapter-level data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced MoE deployment.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** expert prefetching

expert clustering

high-bit expert caching

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1582&sess=sess142

**Hardware or process assumptions:** On-device MoE inference with limited memory and expert offloading; memory hierarchy, accelerator, bandwidth, and energy measurement boundary are unspecified.

**Limits:** The description omits absolute accuracy, miss rates, memory capacity, model quantization, and end-to-end preprocessing costs.

Gains depend on expert popularity, sequence length, and hardware memory hierarchy.

Official description only; systems and quality claims require paper-level benchmark verification.

**Method or artifact:** Slice-level dynamic caching, mixed-precision truncation-compatible quantization, and prefill cache warmup under miss-rate constraints.

**Metrics:** Up to 2.37x and 2.85x lower decode energy

Up to 1.81x and 1.64x lower decode latency

Near-high-bit accuracy claimed

**Problem:** On-device MoE deployment is constrained by large expert parameters and expensive offloading, while prefetching or clustering can increase energy or reduce expert diversity.

**Workload or benchmark:** DeepSeek-V2-Lite and Qwen1.5-MoE-A2.7B decode inference; device, sequence/batch settings, accuracy thresholds, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1938"></span>

### Phantom Walk: Reducing the Post-Migration Translation Path via Proactive Translation Dissemination in Multi-GPU Systems

DAC 2026 · Record: `dac-2026-research1938`

[Read the step-by-step explanation](#explanation-dac-2026-research1938)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing Phantom Walk treatment into a paper-level reading; separates proactive post-migration translation dissemination from migration reduction, translation correctness, metadata traffic, invalidation/coherence work, contention and end-to-end performance conclusions, preserves the 44.37% claim, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Unified multi-GPU virtual-memory page migrations invalidate remote translation state and create migration-induced misses that add GPU-local faults and page-table walks.

**Mechanism / artifact:**

Proactive dissemination of translations after migration to shorten post-migration GPU-local fault and page-table-walk paths; PTE selection, timing, ownership/permission state, invalidation ordering and coherence protocol are unspecified.

**Workload — the work tested:**

Multi-GPU unified-virtual-memory workloads; applications, GPU count/models, page size, migration policy, access patterns, concurrency, warmup and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

Multi-GPU system with unified virtual memory; TLB/page-table hierarchy, interconnect, driver/runtime, memory capacity, page migration mechanism, coherence, queueing and energy measurement are unspecified.

**Baseline — the comparison method:**

Advanced page-migration policies without Phantom Walk

Same GPU configuration, address mappings, page size, migration policy, workload, warmup, concurrency, driver/runtime, interconnect and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports 44.37% average overall performance improvement; it supplies no M-miss rate, translation-hit rate, page-walk breakdown, dissemination traffic, stale/duplicate messages, migration traffic, memory overhead, tail latency, application variance or energy.

**Limits on the conclusion:**

Define PTE/translation dissemination, page ownership and permissions, invalidation ordering, concurrent faults, retries, prefetch races and process isolation. Verify served translations against current physical mappings and measure M-miss components, hits, stale/duplicate messages and migration data traffic.

State GPU count/models, TLB/page-table hierarchy, interconnect, driver, page policy, page size, memory and workload. Include messages, invalidations, synchronization, queueing, contention, data movement and energy; report average/tail latency and throughput under matched warmup and concurrency.

The 44.37% claim lacks GPU, workload, M-miss, traffic, metadata, stale-state, tail-latency and energy conditions. The evidence supports proactive post-migration translation dissemination, not demonstrated universal multi-GPU improvement or bounded coherence cost.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, translation trace, coherence validation or independent platform reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1938&sess=sess175)

DAC 2026 official description; existing chapter-level data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced multi-GPU trace.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** advanced page-migration policies without Phantom Walk

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1938&sess=sess175

**Hardware or process assumptions:** Multi-GPU system with unified virtual memory and page migration; interconnect, TLB hierarchy, driver, and coherence assumptions are unspecified.

**Limits:** The description omits translation-miss breakdown, memory overhead, migration traffic, application variance, and GPU configurations.

Proactive dissemination may increase metadata traffic or stale-state management cost.

Official description only; systems gains require trace and platform verification.

**Method or artifact:** Proactive dissemination of translations to reduce post-migration GPU-local faults and page-table walks.

**Metrics:** 44.37% average overall performance improvement

**Problem:** Unified virtual memory page migrations invalidate GPU page-table entries and create migration-induced translation misses that degrade multi-GPU performance.

**Workload or benchmark:** Multi-GPU unified-virtual-memory workloads; GPU model/count, migration policies, page sizes, application suite, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1322"></span>

### Keeping PIM Busy: Eliminating Execution Overheads for Full Throughput

DAC 2026 · Record: `dac-2026-research1322`

[Read the step-by-step explanation](#explanation-dac-2026-research1322)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing Keeping PIM Busy treatment into a paper-level reading; separates CL, PDMA and integrated multi-batch PIM execution from request correctness, utilization accounting, emulator fidelity, component interaction and hardware-level throughput/energy conclusions, preserves the 6.55%, component, 145.8x and CPU/GPU claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

PCIe-based PIM systems underuse memory bandwidth because host communication, request generation and bank execution serialize work, leaving PIM cores active for little of execution.

**Mechanism / artifact:**

Co-designed Channel-Level Burst operand generation, PIM-oriented DMA scheduling with PDMA and integrated PIM-core multi-batch execution; programming model, address mapping, queueing, synchronization and implementation details are unspecified.

**Workload — the work tested:**

GEMM microbenchmarks and four LLMs on a multi-channel PIM emulation platform; model identities, tensor shapes, batch/sequence, precision, channels/banks, baseline and emulator validation are unspecified.

**Hardware and manufacturing assumptions:**

PCIe-connected multi-channel PIM with per-bank execution and host DMA; memory technology, bandwidth, interconnect, PIM frequency, host CPU, buffers, compiler/runtime, power and emulator fidelity are unspecified.

**Baseline — the comparison method:**

Baseline multi-channel PIM system

Conventional DMA with serialized bank execution

CPU and GPU throughput references

Same shapes, precision, memory capacity, software, host, channels/banks, thermal/power, setup, traffic and energy boundary are unspecified

**Reported measurements:**

The official description reports 6.55% baseline PIM-core activity, 9.10x, 29.6x and 102.4x component speedups, and 145.8x combined improvement across GEMM and four LLMs; it supplies no absolute throughput, traffic, energy, utilization breakdown, emulator validation, component interaction or per-workload variance.

**Limits on the conclusion:**

Define PIM tiling, operands, address mapping, bank/channel conflicts, batch dependencies, ordering, precision and completion. Break time into host preparation, communication, request generation, queueing, bank service, PIM arithmetic, synchronization and result transfer; component gains sharing a path are not automatically multiplicative.

State memory, channels, banks, bandwidth, PCIe/interconnect, PIM frequency, host, emulator and energy instrumentation. Compare PIM, DMA, CPU and GPU under matched shapes, batch/sequence, precision, capacity, software, power and thermal conditions, including setup, movement, idle power, synchronization, runtime and contention; validate emulator timing.

The 6.55%, component, 145.8x and CPU/GPU claims lack absolute throughput, traffic, energy, shapes, configuration, emulator validation and interaction conditions. The evidence supports PIM request-generation and execution-overlap, not demonstrated hardware-level full throughput or GPU-comparable efficiency.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, request trace, emulator calibration or hardware reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1322&sess=sess116)

DAC 2026 official description; existing chapter-level data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced PIM/emulator campaign.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** baseline multi-channel PIM system

conventional DMA and serialized bank execution

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1322&sess=sess116

**Hardware or process assumptions:** PCIe-connected multi-channel PIM with per-bank execution and host DMA; memory technology, bandwidth, and emulator fidelity are unspecified.

**Limits:** The description omits absolute throughput, energy, emulator validation, communication traffic, and component interaction effects.

Multiplicative component gains may not compose under full workloads or hardware constraints.

Official description only; PIM claims require paper-level and hardware verification.

**Method or artifact:** Co-designed channel operand generation, PIM-oriented DMA scheduling, and multi-batch PIM core execution.

**Metrics:** 6.55% PIM-core activity baseline

9.10x component speedup

29.6x component speedup

102.4x component speedup

145.8x combined improvement

**Problem:** PCIe-based PIM systems underutilize memory bandwidth because host communication, request generation, and bank execution serialize work.

**Workload or benchmark:** GEMM microbenchmarks and four LLMs on a multi-channel PIM emulation platform; models, channels, baseline, and measurement boundaries are unspecified.

</details>

<span id="paper-dac-2026-research1909"></span>

### Pimony: A DRAM-PIM Design for Harmonizing PIM and Memory Accesses with Minimal Interference

DAC 2026 · Record: `dac-2026-research1909`

[Read the step-by-step explanation](#explanation-dac-2026-research1909)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing PIMony treatment into a paper-level reading; separates interruptible PIM and DPSA dual-row access from memory correctness, interference/tail accounting, circuit feasibility, reliability, timing closure and deployment claims, preserves the qualitative co-execution/stable-latency claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Edge-side LLM inference contends for DRAM between PIM operations and host memory requests, causing bank conflicts and global stalls.

**Mechanism / artifact:**

Asynchronous interruptible PIM execution with preemptible MACs and Dual-Path Subarray Access using dual-row activation for concurrent PIM and conventional memory access; preemption state, timing, hazards, controller policy and circuit details are unspecified.

**Workload — the work tested:**

Edge LLM inference with concurrent PIM and host memory traffic; models, decode workload, batch/sequence, address mapping, DRAM organization, conflict patterns and baselines are unspecified.

**Hardware and manufacturing assumptions:**

DRAM-PIM architecture supporting dual-row activation and interruptible MACs; DRAM standard, timing, rows/banks/channels, PIM frequency, controller, host, interconnect, ECC, reliability, area and implementation status are unspecified.

**Baseline — the comparison method:**

Conventional blocking DRAM-PIM

Host-only memory access

Conventional overlap/interleaving mechanism

Same memory traffic, address mapping, model, batch/sequence, power mode, controller, correctness reference and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description claims higher co-execution efficiency and stable LLM decoding latency under concurrent PIM/host accesses; it supplies no numerical throughput, latency distribution, energy, area, timing closure, interference, queueing, utilization, reliability or silicon/simulation result.

**Limits on the conclusion:**

Define address mapping, row/bank ownership, ordering, atomicity, coherence, refresh, ECC, hazards and PIM result visibility. Test conflicts, preemption, interrupts, resets and dependent loads against a CPU/non-PIM reference, and report stale/lost/duplicated operations, retries and ECC events.

State DRAM organization/timing, channels/banks, PIM/host/interconnect, controller, model and decode. Measure PIM/host throughput, token tails, queues, conflicts, preemptions, utilization, bandwidth, energy, area and timing; compare blocking PIM, host-only and overlap baselines at matched traffic, batch/sequence and power.

The qualitative co-execution and stable-latency claims lack throughput, tails, energy, area, timing, interference, DRAM, reliability and implementation conditions. The evidence supports concurrent DRAM-PIM access, not demonstrated minimal interference or deployable hardware benefit.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, timing model, circuit validation, reliability analysis or independent reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1909&sess=sess138)

DAC 2026 official description; existing chapter-level data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced DRAM-PIM evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** conventional DRAM-PIM with blocking execution

host-only memory access

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1909&sess=sess138

**Hardware or process assumptions:** DRAM-PIM architecture supporting dual-row activation and preemptible MACs; timing, circuit feasibility, bank count, and memory standard are unspecified.

**Limits:** The description omits numerical throughput, latency, energy, area, timing closure, and interference measurements.

Dual-row activation and interruptible PIM may impose circuit/control overheads or reliability constraints.

Official description only; architecture claims require paper-level simulation or silicon evidence.

**Method or artifact:** Asynchronous interruptible PIM execution and dual-path subarray access for concurrent PIM/host operations.

**Metrics:** Higher co-execution efficiency claimed

Stable LLM decoding latency claimed qualitatively

**Problem:** On edge devices, DRAM-PIM operations contend with host memory requests, creating bank conflicts and global stalls during LLM inference.

**Workload or benchmark:** Edge-side LLM inference with concurrent PIM and memory traffic; DRAM organization, models, latency, throughput, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1632"></span>

### Ecprefix: Erasure-Coded Prefix KV Cache for Optimizing Load Balancing in Large Language Model Serving

DAC 2026 · Record: `dac-2026-research1632`

[Read the step-by-step explanation](#explanation-dac-2026-research1632)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the ECPrefix treatment into a paper-level reading; separates erasure-coded cache placement, adaptive striping and pipelined reads from cache reconstruction correctness, coding/storage overhead, failure recovery, cluster load balance and complete serving latency, while preserving the reported up-to-52.3% TTFT reduction.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Replicated hot prefix KV caches can leave the few nodes holding replicas overloaded even after extra storage is used, increasing load imbalance and time-to-first-token in distributed LLM serving.

**Mechanism / artifact:**

Erasure-coded distribution of hot prefix KV-cache blocks organized as profile-guided objects across nodes, with adaptive striping and pipelined reads; coding parameters, object formation, placement policy, reconstruction path and consistency semantics are unspecified.

**Workload — the work tested:**

Distributed large-language-model serving with hot prefix caches; models, prompt/prefix distributions, context lengths, request concurrency, cache hit rates, node count, coding parameters, baseline systems and workload traces are unspecified.

**Hardware and manufacturing assumptions:**

Networked serving nodes with storage or memory used for distributed KV caches; node memory, network bandwidth/topology, storage medium, CPU/GPU resources, queueing, failure model, replication/coding overhead and software stack are unspecified.

**Baseline — the comparison method:**

Replicated prefix KV-cache systems

Existing LLM serving systems

Same model, prompts, concurrency, cache state, node count, network/storage hardware, coding/replication capacity, scheduler and TTFT boundary are unspecified

**Reported measurements:**

The official description reports up to 52.3% lower time-to-first-token than existing systems; it supplies no absolute or tail TTFT, throughput, decode latency, cache hit rate, load distribution, coding/storage overhead, recovery time, energy or model-output correctness result.

**Limits on the conclusion:**

Erasure coding changes both storage and read semantics. Define block size, code rate, stripe width, placement, reconstruction threshold, consistency/versioning and behavior on missing or stale blocks; verify that reconstructed KV tensors match the intended cache and preserve model outputs within a declared tolerance.

A lower TTFT is not automatically balanced or efficient serving. Measure per-node load, network/storage bytes, encoding and decoding CPU/GPU work, memory, queue depth, throughput, p50/p95/p99 TTFT, inter-token latency and failure-recovery behavior under varying hot-prefix skew, concurrency and cache hit rates.

The up-to-52.3% TTFT claim lacks workload traces, cluster conditions, coding parameters, absolute/tail latency, overhead and failure results. The evidence supports erasure-coded prefix-cache load balancing, not demonstrated robust end-to-end LLM serving improvement across clusters or failures.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, serving trace, coding overhead accounting or independent cluster validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1632&sess=sess140)

DAC 2026 official description; existing chapter-level data-movement-and-locality discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced cluster/failure evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** replicated prefix KV-cache systems

existing LLM serving systems

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1632&sess=sess140

**Hardware or process assumptions:** Distributed serving nodes with storage/networked KV caches; bandwidth, failure model, memory, and compute architecture are unspecified.

**Limits:** The description omits throughput, tail latency, coding/storage overhead, failure recovery, and workload variance.

Erasure coding trades replication cost for encoding/decoding and read amplification.

Official description only; serving claims require trace and cluster verification.

**Method or artifact:** Erasure-coded prefix KV-cache distribution with adaptive striping and pipelined retrieval.

**Metrics:** Up to 52.3% lower time-to-first-token

**Problem:** Prefix-cache replication leaves a few nodes overloaded despite added storage, limiting load balance in distributed LLM serving.

**Workload or benchmark:** Large-language-model serving with hot prefix caches; models, node count, workload distribution, coding parameters, and baseline systems are unspecified.

</details>

<span id="paper-dac-2026-research2313"></span>

### Weaver: Stratified Expert Scheduling for Memory-Constrained MoE Inference

DAC 2026 · Record: `dac-2026-research2313`

[Read the step-by-step explanation](#explanation-dac-2026-research2313)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the Weaver treatment into a paper-level reading; separates score-stratified expert scheduling and CPU/GPU overlap from approximation error, routing stability, memory/bandwidth constraints, tail latency and model-quality validation, while preserving the reported 1.47–3.58x speedup and three-model claim.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

MoE expert parameters can exceed device memory and require CPU offloading, while CPU resources may sit idle during GPU attention and the resulting transfers increase inference latency.

**Mechanism / artifact:**

Score-stratified expert scheduling that executes low-score experts on CPU during GPU attention using prior-layer inputs, retains high-score experts for accuracy, proactively prefetches experts and reactively balances remaining work; score definition, approximation operator and scheduler/runtime details are unspecified.

**Workload — the work tested:**

Memory-constrained MoE inference on three models; model sizes, expert count, top-k routing, prompt/context distribution, batch/concurrency, sequence length, CPU/GPU hardware, bandwidth and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous CPU-GPU inference with limited accelerator memory, expert offloading and overlapped attention/prefetch; interconnect, CPU cores, GPU, memory capacity, bandwidth, NUMA placement, kernel support, power mode and runtime are unspecified.

**Baseline — the comparison method:**

State-of-the-art CPU-offloading systems

GPU-only MoE execution

Unstratified CPU offloading

Expert prefetching without score stratification

Same models, quality target, device memory, CPU/GPU hardware, interconnect, concurrency, scheduler, precision and complete latency boundary are unspecified

**Reported measurements:**

The official description reports 1.47–3.58x speedup over state-of-the-art offloading systems on three MoE models while maintaining model quality; it supplies no absolute or tail latency, throughput, CPU utilization, bandwidth, approximation error, memory footprint, energy or quality metric.

**Limits on the conclusion:**

A low routing score is not a proof that approximating an expert is harmless. Define the approximation and compare its outputs, routing decisions, perplexity and task quality with exact execution across prompts, contexts, routing distributions, long sequences and distribution shifts; report worst-case degradation and recovery behavior.

Overlap is valid only when CPU execution, GPU attention, prefetch, memory copies and interconnect traffic have independent capacity. Measure CPU/GPU utilization, bytes transferred, queueing, synchronization, memory pressure, expert miss/prefetch accuracy, p50/p95/p99 latency, throughput and energy at fixed concurrency and quality.

The 1.47–3.58x and three-model claims lack model details, absolute/tail latency, approximation definition, quality metric, hardware, bandwidth, memory and serving conditions. The evidence supports stratified MoE offload scheduling, not demonstrated robust quality-preserving speedup across workloads or devices.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, quality/approximation matrix, serving trace or independent cpu gpu reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2313&sess=sess126)

DAC 2026 official description; existing chapter-level data-movement-and-locality discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced heterogeneous-serving evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** GPU-only MoE execution

unstratified CPU offloading

expert prefetching

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2313&sess=sess126

**Hardware or process assumptions:** Heterogeneous CPU-GPU inference with expert offloading and limited device memory; interconnect, bandwidth, and scheduling runtime are unspecified.

**Limits:** The description omits throughput, tail latency, accuracy, CPU utilization, bandwidth, and model details.

Approximating low-score experts may fail under distribution shift or adversarial routing.

Official description only; serving claims require workload and quality verification.

**Method or artifact:** Score-stratified expert scheduling, approximate low-importance experts, and predictive prefetch overlap.

**Metrics:** Improved memory-constrained inference claimed qualitatively

**Problem:** MoE parameters exceed device capacity, while CPU offloading leaves CPU cycles idle during GPU attention and increases latency.

**Workload or benchmark:** Memory-constrained MoE inference; model suite, CPU/GPU hardware, approximation error, latency, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1449"></span>

### Maple: Efficient Data-Transfer-Aware Mapping Exploration for NDP-Enabled Edge LLM Inference

DAC 2026 · Record: `dac-2026-research1449`

[Read the step-by-step explanation](#explanation-dac-2026-research1449)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the Maple treatment into a paper-level reading; separates address-mapping search and joint resource/transfer binding from NDP hardware realization, bandwidth/contention behavior, mapping legality, model-quality preservation and end-to-end edge inference cost, while preserving the reported up-to-3.34x performance and 1.49x energy improvements.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Near-DRAM processing can help memory-bound edge LLM operators, but xPU-NDP systems may be bottlenecked by data transfers even when compute placement is optimized.

**Mechanism / artifact:**

Address-mapping-based mapping exploration that jointly searches resource grouping, tensor partitioning and transfer binding for a specified workload and NDP architecture; search algorithm, address semantics, legality checks, objective model and runtime are unspecified.

**Workload — the work tested:**

Edge LLM inference layers and models mapped to NDP-enabled heterogeneous xPU-NDP systems; operators, tensor shapes, precision, sequence/batch conditions, NDP organization, mapping space, search budget and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

Near-DRAM processing hierarchy with xPU compute, NDP resources, memory capacity and bandwidth constraints; DRAM/NDP device, bank organization, interconnect, controller, coherence, DMA, frequency, power model and measurement hardware are unspecified.

**Baseline — the comparison method:**

Compute-centric NDP mapping

Conventional edge-accelerator mapping

Same workload, model, precision, memory capacity, NDP architecture, bandwidth, resource limits, compiler/runtime, search budget and latency/energy boundary are unspecified

**Reported measurements:**

The official description reports up to 3.34x performance improvement and 1.49x energy improvement over existing approaches on mainstream NDP architectures; it supplies no absolute latency or energy, bandwidth utilization, traffic volume, throughput, model-quality result, search cost or per-workload distribution.

**Limits on the conclusion:**

An address mapping must be legal and executable: validate tensor partition ownership, bank/resource capacity, alignment, synchronization, ordering, DMA/coherence semantics, NDP kernel support and reconstruction of the original operator. A transfer estimate is not proof that the hardware can sustain the schedule without queueing or contention.

Measure the complete edge-inference path with compute and transfer separated: bytes and reuse, bank/interconnect utilization, contention, stall time, memory energy, NDP/xPU utilization, preprocessing, kernel launch, compilation/search and tail latency. Preserve model outputs and task quality under the mapped precision and operator implementation.

The up-to-3.34x performance and 1.49x energy claims lack model/operator details, NDP organization, bandwidth, absolute values, mapping/search cost, traffic accounting, quality conditions and per-workload results. The evidence supports data-transfer-aware NDP mapping exploration, not demonstrated portable end-to-end edge-LLM improvement across NDP architectures.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, hardware calibrated transfer trace, operator quality validation or independent ndp reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1449&sess=sess116)

DAC 2026 official description; existing chapter-level data-movement-and-locality discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced NDP mapping/serving evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** compute-centric NDP mapping

conventional edge accelerator mapping

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1449&sess=sess116

**Hardware or process assumptions:** NDP memory-compute hierarchy with bandwidth and capacity constraints; device, interconnect, and precision assumptions are unspecified.

**Limits:** The description omits latency, energy, bandwidth utilization, search cost, and model coverage.

Transfer-aware optimization may trade compute utilization or mapping complexity.

Official description only; NDP claims require hardware-calibrated evaluation.

**Method or artifact:** Mapping exploration that explicitly models data-transfer cost for NDP-enabled edge LLM execution.

**Metrics:** Data-transfer efficiency and edge inference performance are claimed qualitatively

**Problem:** Edge LLM inference is constrained by data transfers across memory and compute resources in NDP systems.

**Workload or benchmark:** Edge LLM inference layers and models; NDP organization, search algorithm, baselines, and metrics are unspecified.

</details>

<span id="paper-dac-2026-research282"></span>

### Hiband: A Hierarchical Bandwidth-Aware HB-DRAM Accelerator with Array-Level Co-Execution and Reconfigurable NoC for LLM Inference

DAC 2026 · Record: `dac-2026-research282`

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the HiBand treatment into a paper-level reading; separates HB-DRAM array-level co-execution and reconfigurable NoC scheduling from bandwidth measurement, routing/contention behavior, model correctness, area/energy overhead and hardware realization, while preserving the 4.28x and 1.67x speedup claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Hybrid-bonding 3D DRAM provides high in-situ bandwidth but shifts LLM accelerator bottlenecks to decentralized bank-local bandwidth and NoC coordination across arrays.

**Mechanism / artifact:**

Bandwidth-aware HB-DRAM accelerator co-designing grouped tensor parallelism, cross-head array-level co-execution and a four-mode reconfigurable NoC, with overlap of bandwidth-bound attention and compute-bound feed-forward layers; mapping, routing, buffer and control details are unspecified.

**Workload — the work tested:**

LLM inference mapped to a 32-array HB-DRAM accelerator; models, parameter/precision, sequence lengths, batch/concurrency, attention/KV behavior, tensor parallelism, array organization and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

Hybrid-bonding 3D DRAM arrays with bank-local compute/bandwidth, four-mode reconfigurable NoC and accelerator control; DRAM process, capacity, links, signaling, frequency, buffers, area/power model, thermal conditions and implementation status are unspecified.

**Baseline — the comparison method:**

HBM3 GPU-style accelerator

State-of-the-art HB-DRAM-based NMP design

Fixed or bandwidth-oblivious interconnect

Same LLM models, precision, 32-array capacity, sequence/batch workload, compiler/runtime, memory technology, NoC resources, frequency and complete latency/energy boundary are unspecified

**Reported measurements:**

The official description reports up to 4.28x speedup over an HBM3 GPU-style accelerator and 1.67x speedup over a state-of-the-art HB-DRAM-based NMP design on a 32-array HB-DRAM accelerator; it supplies no absolute latency/throughput, energy, area, bandwidth utilization, NoC overhead, model-quality result or per-workload distribution.

**Limits on the conclusion:**

Bandwidth-aware execution must be checked against the actual bank, array and NoC resources. Report offered and achieved bandwidth, link utilization, queueing, conflicts, buffer occupancy, stalls, multicast/reduction traffic and control/reconfiguration overhead for attention and FFN phases; an abstract bandwidth model is not proof of sustained delivery.

Array-level co-execution and overlap must preserve LLM semantics. Compare outputs, perplexity and task quality with a trusted digital reference across precision, sequence length, KV-cache growth and batch/concurrency, and account for synchronization, tensor-parallel reductions, NoC routing and fallback behavior.

The 4.28x and 1.67x claims lack absolute results, model/precision conditions, bandwidth utilization, NoC/area/energy overhead, process details and hardware validation. The evidence supports bandwidth-aware HB-DRAM/NoC co-design, not demonstrated portable end-to-end LLM acceleration or physical 3D-DRAM efficiency.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, bandwidth trace, physical 3d dram implementation or independent LLM quality reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH282&sess=sess142)

DAC 2026 official description; existing chapter-level data-movement-and-locality discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced HB-DRAM/NoC evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** fixed-interconnect DRAM accelerator

bandwidth-oblivious LLM accelerator

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH282&sess=sess142

**Hardware or process assumptions:** HB-DRAM arrays with configurable NoC and hierarchical bandwidth management; process, capacity, and signaling assumptions are unspecified.

**Limits:** The description omits throughput, latency, energy, area, bandwidth utilization, and model coverage.

Reconfigurable NoC control may add area and scheduling complexity.

Official description only; memory-system claims require hardware-calibrated evidence.

**Method or artifact:** HB-DRAM accelerator with bandwidth-aware hierarchy, array co-execution, and reconfigurable NoC.

**Metrics:** Bandwidth efficiency and LLM inference performance are claimed qualitatively

**Problem:** LLM inference is limited by bandwidth contention and mismatched data movement across memory arrays and interconnects.

**Workload or benchmark:** LLM inference workloads; models, sequence lengths, memory organization, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2199"></span>

### Expertflow: Efficient Mixture-of-Experts Inference via Predictive Expert Caching and Token Scheduling

DAC 2026 · Record: `dac-2026-research2199`

[Read the step-by-step explanation](#explanation-dac-2026-research2199)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Expertflow treatment into a paper-level reading; separates routing prediction, expert caching and token scheduling from routing correctness, cache-state validity, quality, tail latency, bandwidth, memory accounting and full serving cost, while preserving the reported 93.72% GPU-memory reduction and up-to-10x throughput claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Sparse MoE inference reduces active computation but stores a large expert pool; CPU offloading makes single-GPU deployment possible while adding expert movement, cache misses and scheduling contention.

**Mechanism / artifact:**

Predictive expert caching with a routing-path predictor and routing-aware token scheduler; the system forecasts expert use, loads likely-needed experts and orders tokens to overlap loading and execution, while predictor features, cache policy, scheduler, synchronization and fallback behavior are unspecified.

**Workload — the work tested:**

MoE LLM serving on a single GPU; models, parameter size, number/top-k of experts, routing traces, prompt/prefill and decode lengths, batch/concurrency, request distribution, cache capacity, precision and baseline runtime are unspecified.

**Hardware and manufacturing assumptions:**

GPU with CPU-resident inactive experts and an interconnect for expert movement; GPU/CPU model, memory capacities, link bandwidth, storage, DMA, runtime, kernel implementation, clocks, power mode and instrumentation are unspecified.

**Baseline — the comparison method:**

Uncached MoE serving

Reactive token scheduling

Static expert caching

CPU-offloaded MoE baseline

Same model, top-k/capacity policy, precision, request trace, cache capacity, hardware/software, warm-up, quality target and end-to-end latency/energy boundary are unspecified

**Reported measurements:**

The official description reports 93.72% lower GPU memory use and up to 10× higher throughput on a single GPU; it reports no cache-hit rate, predictor precision/recall, bandwidth, latency distribution, energy, model quality, workload diversity, scheduler overhead or baseline accounting.

**Limits on the conclusion:**

The predictor and scheduler must preserve MoE routing semantics. State top-k routing, capacity factor, token dropping/fallback, precision and cache hierarchy; compare selected experts, logits, perplexity or task quality with exact uncached execution under changing prompts, sequence lengths, batch/concurrency, expert skew and distribution shift. Report predictor errors, stale loads, evictions, dropped tokens and fallback work.

Throughput must include the complete critical path: routing, prediction, metadata, cache lookup, eviction, CPU/GPU transfer, DMA, synchronization, kernel execution, prefill, decode and first-token/slow-token behavior. Report cache hit rate, bytes moved, queueing, prefetch lead time, p50/p95/p99 latency, throughput, energy and predictor/training overhead for cold and warm starts.

The official description claims 93.72% lower GPU memory and up to 10× throughput, but omits model/trace conditions, quality, cache behavior, bandwidth, latency distribution, energy, predictor cost and baseline boundary. The evidence supports predictive expert caching with routing-aware scheduling, not demonstrated quality-preserving end-to-end MoE serving or universal throughput benefit.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement discussion; no full paper extraction, workload diversity matrix, cache/scheduler trace or independent serving validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2199&sess=sess140)

DAC 2026 official description; existing data-movement-and-locality chapter discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, routing trace, cache-hit report or reproduced single-GPU serving evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** uncached MoE serving

reactive token scheduling

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2199

**Hardware or process assumptions:** GPU or distributed MoE serving system with expert memory and interconnect; deployment assumptions are unspecified.

**Limits:** No throughput, hit rate, latency, bandwidth, energy, or workload-diversity results are reported.

Prediction errors can increase misses or stale expert state.

Official description only; trace and load-shift validation is required.

**Method or artifact:** Predictive expert caching with token scheduling.

**Metrics:** MoE serving efficiency is claimed qualitatively

**Problem:** MoE inference suffers from expert-load imbalance and costly expert movement.

**Workload or benchmark:** MoE LLM serving; routing traces, cache hierarchy, models, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2345"></span>

### Scoutattention: Efficient KV Cache Offloading via Layer-Ahead CPU Pre-Computation for LLM Inference

DAC 2026 · Record: `dac-2026-research2345`

[Read the step-by-step explanation](#explanation-dac-2026-research2345)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Scoutattention treatment into a paper-level reading; separates block-wise sparse GPU--CPU attention and layer-ahead pre-computation from KV correctness, recall freshness, overlap feasibility, long-context quality, tail latency and complete transfer/CPU cost, while preserving the within-2.4% accuracy and 2.1x speedup claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Long-context LLM inference grows the KV cache beyond GPU capacity; naive CPU/DRAM offloading adds transfers and CPU computation that can leave the GPU waiting and reduce decode throughput.

**Mechanism / artifact:**

ScoutAttention combines GPU--CPU collaborative block-wise sparse attention, a layer-ahead CPU pre-computation algorithm that starts attention one layer early, and asynchronous periodic recall to limit CPU computation while offloading KV state; block selection, recall schedule, freshness/versioning, dependency protocol, sparse kernel and synchronization are unspecified.

**Workload — the work tested:**

Long-context LLM inference with KV-cache offloading; models, context/prompt and generated lengths, batch/concurrency, attention sparsity, layer count, recall period, CPU/GPU system, memory capacity, transfer trace and baseline offloading methods are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous CPU/GPU system with DRAM or host memory for KV state and an interconnect; CPU/GPU models, memory bandwidth/capacity, PCIe/NVLink or equivalent link, DMA, synchronization, kernels, clocks, power mode, thermal state and instrumentation are unspecified.

**Baseline — the comparison method:**

GPU-resident KV cache

Naive KV offloading

Existing CPU/DRAM KV-offloading methods

Same model, precision, context/generation length, batch/concurrency, quality target, host/GPU hardware, link, memory capacity, recall/freshness policy and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports accuracy within 2.4% of baseline and 2.1× speedup over existing offloading methods; it reports no absolute latency, throughput, memory reduction, transfer volume, CPU utilization, energy, tail latency, long-context workload, accuracy metric or prefill/decode accounting.

**Limits on the conclusion:**

Layer-ahead CPU attention must consume the correct KV and intermediate state for the corresponding layer and token. Define block sparsity, dependency ordering, version/freshness checks, periodic recall, missed/late blocks, fallback and numerical precision; compare logits and task quality with exact GPU-resident attention across context lengths, generation lengths, positions and distributions. An aggregate accuracy difference does not prove attention equivalence or absence of rare catastrophic errors.

Overlap is feasible only when CPU, GPU, memory and link resources have independent capacity and enough ready work. Measure transferred bytes, link occupancy, CPU sparse-attention time, GPU idle time, synchronization, queueing, precompute lead time, recall stalls, first-token and per-token p50/p95/p99 latency, throughput, energy and peak memory for cold and warm cache states.

The official description reports accuracy within 2.4% and 2.1× speedup over existing offloading methods, but omits model/context conditions, accuracy definition, memory reduction, transfer trace, CPU/GPU/link settings, tail latency, energy and complete prefill/decode cost. The evidence supports collaborative KV offloading with layer-ahead CPU pre-computation, not demonstrated quality-preserving long-context serving or universal speedup.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement discussion; no full paper extraction, long context condition matrix, cpu/gpu overlap trace or independent serving validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2345&sess=sess176)

DAC 2026 official description; existing data-movement-and-locality chapter discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, KV trace, recall/freshness audit or reproduced long-context serving evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** GPU-resident KV cache

naive KV offloading

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2345

**Hardware or process assumptions:** Heterogeneous CPU/GPU system with host memory and interconnect; bandwidth and synchronization assumptions are unspecified.

**Limits:** No latency, throughput, memory reduction, energy, quality, or transfer results are reported.

CPU pre-computation may increase synchronization and tail latency.

Official description only; long-context workload validation is required.

**Method or artifact:** Layer-ahead CPU pre-computation combined with KV-cache offloading.

**Metrics:** KV-memory efficiency and inference latency are claimed qualitatively

**Problem:** KV-cache capacity and movement constrain long-context LLM inference.

**Workload or benchmark:** Long-context LLM inference; sequence lengths, CPU/GPU system, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1976"></span>

### Cacheparallel: Comprehensively Exploring Multi-Level Acceleration for Diffusion Models

DAC 2026 · Record: `dac-2026-research1976`

[Read the step-by-step explanation](#explanation-dac-2026-research1976)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the CacheParallel treatment into a paper-level reading; separates fusion-node abstraction, intra-step CPS caching, inter-step parallelism and linear-correlation error correction from diffusion trajectory fidelity, sampler/model transfer, cache traffic, cold-start cost and end-to-end quality, while preserving the training-free and peak-over-100% improvement claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Diffusion inference repeatedly evaluates complex networks across denoising steps; existing cache methods can depend on one network structure, reduce computational density, and accumulate approximation error when combined with other acceleration methods.

**Mechanism / artifact:**

CacheParallel: a training-free multi-level scheme with a fusion node that abstracts pre-fusion and post-fusion streams, CPS-based intra-step caching for the pre-fusion stream, inter-step output-correlation parallelism for the post-fusion stream, and an error-correction mechanism based on observed linear model correlations; cache validity, parallel dependency semantics, correction coefficients, precision, scheduling and fallback conditions are unspecified.

**Workload — the work tested:**

Diffusion-model inference across various models and sampling schedules; model architectures, samplers/solvers, timestep count, prompts/conditions, resolution, batch/concurrency, cache capacity, cached tensors, quality metrics, hardware and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous accelerator and memory hierarchy for diffusion inference with multi-level cache and parallel execution; device, memory levels/capacity/bandwidth, interconnect, precision, kernel/runtime, synchronization, power mode and instrumentation are unspecified.

**Baseline — the comparison method:**

Uncached diffusion inference

Single-level cache optimization

Existing structure-specific caching methods

Same diffusion model, sampler, timestep schedule, prompt distribution, resolution, batch, quality target, cache/memory budget, hardware, warm-up and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports comparative performance improvements across various diffusion models, with peak improvement exceeding 100%, and describes the method as training-free; it reports no absolute latency, throughput, cache hit/reuse rate, memory traffic, energy, image-quality metric, sampler-specific error, timestep count or per-model result.

**Limits on the conclusion:**

Caching and inter-step parallelism must preserve the diffusion trajectory under the chosen sampler. Define which activations/outputs are reused, timestep dependencies, noise/randomness, solver state, parallel ordering and error-correction rule; compare generated images or samples with an uncached reference using FID/quality/task metrics, reconstruction or score error, seed-controlled output agreement and failure cases. A faster denoising loop with changed samples is not equivalent inference.

Cache benefit depends on model architecture, sampler, prompt distribution, resolution, batch and cache capacity. Report reuse/hit rate, stale or invalid entries, bytes moved, cache occupancy, recomputation, synchronization, parallel utilization, memory bandwidth, correction overhead, cold-start/warm-up cost and p50/p95/p99 latency. Test unseen models, samplers, timesteps and prompts rather than one favorable correlation trace.

The official description claims a training-free scheme and peak improvement above 100% but omits absolute results, quality, sampler conditions, cache/hardware configuration, memory/energy accounting, correction error and end-to-end boundaries. The evidence supports multi-level diffusion caching and parallelism, not demonstrated quality-preserving universal diffusion acceleration.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement discussion; no full paper extraction, trajectory fidelity check, cache/hardware matrix or independent end to end diffusion validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1976&sess=sess127)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, sample-quality comparison, cache trace or reproduced sampler-diverse evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** uncached diffusion inference

single-level cache optimization

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1976

**Hardware or process assumptions:** Heterogeneous accelerator/memory hierarchy for diffusion; precision and cache-capacity assumptions are unspecified.

**Limits:** No latency, throughput, memory, energy, image quality, or model results are reported.

Cache reuse may depend on sampler and prompt distribution.

Official description only; sampler-diverse validation is required.

**Method or artifact:** Multi-level acceleration and cache exploration for diffusion inference.

**Metrics:** Diffusion efficiency is claimed qualitatively

**Problem:** Diffusion inference repeats denoising work and stresses compute, memory, and intermediate activations.

**Workload or benchmark:** Diffusion models and sampling schedules; caches, hardware, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2235"></span>

### CoX-MoE: Coalesced Expert Execution for High-Throughput MoE Inference with AMX-Enabled CPU-GPU Co-Execution

DAC 2026 · Record: `dac-2026-research2235`

[Read the step-by-step explanation](#explanation-dac-2026-research2235)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the CoX-MoE treatment into a paper-level reading; separates ordinary-batch expert coalescing, selective attention offload and static expert stratification from routing correctness, CPU/AMX/GPU synchronization, PCIe traffic, decode tails, model quality and workload transfer, while preserving the AMX, FlexGen/MoE-Lightning and 7.1x/2.4x claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Sparse MoE inference can leave heterogeneous CPU/GPU resources underused: micro-batching fragments expert work and lowers operational intensity, while CPU offload pays PCIe transfer cost and may not cover decode attention; GPU memory pressure and intermediate data further constrain throughput.

**Mechanism / artifact:**

CoX-MoE: AMX-enabled CPU-GPU collaborative inference with coalescing-aware orchestration that uses ordinary batches for expert computation, selectively offloads attention, and statically stratifies frequently activated experts onto the GPU while balancing remaining work across CPU and GPU; routing trace, expert assignment/update policy, AMX kernels, transfer schedule, synchronization, memory ownership and fallback behavior are unspecified.

**Workload — the work tested:**

MoE LLM inference across prompt/prefill and autoregressive decode; model families, expert count/top-k, token routing skew, batch/concurrency, sequence/context length, precision, memory capacity, CPU/GPU/AMX configuration, PCIe/interconnect, attention-offload policy and quality target are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous CPU-GPU system with Advanced Matrix Extensions (AMX), GPU expert execution, CPU offload and PCIe/shared memory; CPU model/AMX generation, GPU model, DRAM/cache hierarchy, link bandwidth/latency, NUMA placement, clocks, power mode, runtime/compiler and instrumentation are unspecified.

**Baseline — the comparison method:**

FlexGen

MoE-Lightning

GPU-only MoE serving

Uncoupled CPU/GPU offload

Same model/routing, precision, batch, prompt/decode workload, memory capacity, CPU/GPU/link, kernels, quality target, warm-up and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 7.1x higher throughput than FlexGen and 2.4x higher throughput than MoE-Lightning for CoX-MoE; it reports no absolute tokens/s, latency or tail latency, TTFT, energy, CPU/GPU/AMX utilization, PCIe bytes, expert load balance, model quality, planning cost or scaling result.

**Limits on the conclusion:**

Coalescing tokens into an ordinary batch must preserve MoE routing, capacity limits, token order, expert outputs and attention dependencies. Define top-k routing, dropped/overflow tokens, padding, dispatch/combination, precision and synchronization; compare logits/perplexity/task quality with a GPU-only reference across routing skew, sequence lengths and batch sizes. Higher arithmetic intensity is not equivalent inference if tokens or expert assignments change.

Static expert stratification assumes expert popularity is stable enough to justify GPU residency. Measure routing distribution, expert load balance, GPU capacity pressure, CPU AMX utilization, PCIe bytes, queueing, synchronization, transfer overlap, cache/weight movement and p50/p95/p99 latency under phase changes, prompt distributions and concurrent requests. Include attention offload, ordinary-batch padding, staging, scheduling and fallback overhead.

The official description claims AMX CPU-GPU collaboration and up to 7.1x/2.4x throughput over FlexGen/MoE-Lightning, but omits absolute conditions, model/precision, routing, utilization, bandwidth, latency tails, energy, quality, scaling and baseline tuning. The evidence supports coalesced heterogeneous MoE execution, not demonstrated quality-preserving universal throughput improvement or portable CPU-GPU co-execution.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored moe data movement discussion; no full paper extraction, reproduced amx/pcie measurements, load diverse serving evaluation or independent quality validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2235&sess=sess140)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, routing trace, utilization profile, quality check or independent heterogeneous benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** GPU-only MoE serving

uncoupled CPU/GPU offload

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2235

**Hardware or process assumptions:** Heterogeneous CPU-GPU system with AMX and shared/interconnect memory; topology and bandwidth are unspecified.

**Limits:** No throughput, latency, utilization, bandwidth, energy, or scaling results are reported.

Co-execution may increase synchronization and tail latency.

Official description only; load-diverse serving evaluation is required.

**Method or artifact:** Coalesced expert execution with CPU AMX and GPU co-execution.

**Metrics:** MoE throughput and utilization are claimed qualitatively

**Problem:** MoE serving underutilizes heterogeneous CPU/GPU resources because expert work is fragmented and communication-heavy.

**Workload or benchmark:** MoE LLM serving; models, expert routing, batching, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2432"></span>

### Hybrid PIM-Oriented Architecture-Dataflow Co-Design for Heterogeneous LLM Inference

DAC 2026 · Record: `dac-2026-research2432`

[Read the step-by-step explanation](#explanation-dac-2026-research2432)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the hybrid PIM architecture/dataflow treatment into a paper-level reading; separates DRAM-PIM/SOT-MRAM placement and NSGA-II exploration from operator correctness, data movement, contention, model quality and full-system efficiency, while preserving the 8.72x, 11.74x, 6.24x and 7.76x claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

LLM inference on edge devices can leave conventional NPUs and DRAM-PIM limited by memory traffic, constrained near-memory compute and fixed dataflows; a heterogeneous system must decide which operations and tensors use DRAM-PIM, SOT-MRAM-PIM or conventional NPU resources without making transfers and synchronization dominate.

**Mechanism / artifact:**

Hybrid PIM-oriented architecture/dataflow co-design that combines SOT-MRAM-based PIM with DRAM capacity and existing NPU-PIM resources, then uses adaptive compute scheduling and NSGA-II-based multi-objective dataflow-space exploration to select Pareto-optimal hardware allocations and mappings for deployment objectives; operator coverage, tensor placement, precision, synchronization, objective normalization, repair and implementation path are unspecified.

**Workload — the work tested:**

Heterogeneous LLM inference on edge-oriented NPU, DRAM-PIM and SOT-MRAM-PIM systems; model families, layers/operators, tensor shapes, prompt/decode phase, sequence length, batch/concurrency, precision, deployment objectives, dataflow candidates and search budget are unspecified.

**Hardware and manufacturing assumptions:**

Hybrid memory-compute hierarchy with DRAM for capacity, SOT-MRAM for higher compute capability/bandwidth as described, and conventional NPU-PIM resources; memory organization, process and density, NPU, PIM instruction/circuit model, channels/banks, interconnect, controller, clocks, thermal/power mode, simulator and area accounting are unspecified.

**Baseline — the comparison method:**

Compute-centric NPU

NPU-PIM baseline

Fixed-dataflow DRAM-PIM

Same LLM, precision, quality target, memory capacity, bandwidth, hardware budget, deployment objective, search time and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 8.72x lower inference latency and 11.74x lower power consumption than NPUs, and 6.24x lower latency and 7.76x higher power efficiency than NPU-PIM baselines; it does not report absolute latency, throughput, energy, model quality, traffic, area, Pareto-front conditions, search cost, model/device configuration or per-workload results.

**Limits on the conclusion:**

Assigning an operator to DRAM-PIM, SOT-MRAM-PIM or an NPU must preserve tensor shapes, numerical precision, accumulation, ordering, synchronization and model outputs. Define supported operators, fallback path, partition/reduction semantics, data placement and coherence/visibility; compare logits, perplexity or task quality with a conventional reference across prefill and decode, sequence lengths, batch sizes and model sizes. A legal-looking dataflow or lower modeled traffic does not establish numerical equivalence.

The hybrid hierarchy trades capacity, compute capability, bandwidth, density, endurance and control overhead. Account for every weight/activation/KV-cache transfer, staging buffer, bank/channel conflict, queue, launch, synchronization, data conversion, NPU-PIM and memory-PIM utilization, idle/leakage power and thermal constraint. Report p50/p95/p99 latency, throughput, energy/token and power under the same memory capacity, precision, frequency, quality target and end-to-end boundary; component speedups cannot be multiplied when they share a bottleneck.

NSGA-II results depend on the representation of the dataflow space, feasible hardware budget, population, generations, mutation/crossover, objective scaling, constraint penalties, simulator fidelity and stopping/search cost. Report Pareto fronts and per-workload winners, validate selected points against detailed timing/energy models or hardware, and compare against tuned fixed-dataflow and exhaustive/search baselines under equal search budgets. The reported 2.0-nm/7.0-nm or process-transfer boundary, if used, must be explicit rather than inferred from a generic hybrid architecture.

The official description reports 8.72x/11.74x gains over NPU and 6.24x/7.76x gains over NPU-PIM, but omits model and layer conditions, absolute values, quality, traffic, area, memory organization, search budget, simulator calibration and silicon evidence. The evidence supports hybrid PIM architecture/dataflow exploration, not demonstrated quality-preserving, hardware-validated end-to-end LLM efficiency or universal superiority over NPU-PIM.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement/PIM discussion; no full paper extraction, reproduced nsga ii search, detailed traffic/quality matrix or silicon validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2432)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, reproduced mapping search, numerical-equivalence trace or hardware-calibrated energy/latency validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** compute-centric LLM accelerator

PIM-only mapping

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2432

**Hardware or process assumptions:** PIM-enabled memory hierarchy with conventional accelerators; bandwidth, precision, and process assumptions are unspecified.

**Limits:** No latency, energy, bandwidth, area, model, or mapping-search results are reported.

PIM placement may increase control and coherence complexity.

Official description only; hardware-calibrated evaluation is required.

**Method or artifact:** PIM-oriented architecture-dataflow co-design for heterogeneous LLM inference.

**Metrics:** Heterogeneous LLM efficiency is claimed qualitatively

**Problem:** Heterogeneous LLM systems need dataflows that decide which operations belong near memory versus conventional compute.

**Workload or benchmark:** LLM layers and heterogeneous PIM/compute systems; models, hierarchy, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2489"></span>

### Nash: A Neighbor-Aware Shared Memory Design on GPU for Accelerating AI Workloads

DAC 2026 · Record: `dac-2026-research2489`

[Read the step-by-step explanation](#explanation-dac-2026-research2489)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Nash treatment into a paper-level reading; separates Source Location Table provenance tracking and neighbor-aware shared-memory redirection from GPU memory-model correctness, bank conflicts, metadata overhead, occupancy, kernel diversity and cross-GPU portability, while preserving the 60.2%, 18.3%, 9.8% and 25.3% claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

AI kernels repeatedly request values through GPU shared memory, but a default layout can reload data already present in the same or a neighboring streaming multiprocessor (SM), increasing global-memory traffic and bandwidth pressure; exploiting redundancy must not violate shared-memory scope, synchronization or access ordering.

**Mechanism / artifact:**

Nash, a lightweight neighbor-aware shared-memory mechanism using a Source Location Table (SLT) to track data provenance and detect/redirect redundant requests within or across neighboring SMs; SLT organization, lookup/update timing, ownership, address mapping, coherence/synchronization, replacement and fallback behavior are unspecified.

**Workload — the work tested:**

GPU AI workloads and kernels with shared-memory reuse; model/operator set, tensor shapes, access traces, thread-block/grid configuration, batch/sequence conditions, GPU generation, baseline layout and kernel tuning are unspecified.

**Hardware and manufacturing assumptions:**

GPU streaming multiprocessors with shared-memory banks, global memory and neighbor communication or access path; SM count, bank width/ports, cache hierarchy, interconnect, memory model, clock/power mode, SLT storage, area/timing cost, simulator and supported GPU architectures are unspecified.

**Baseline — the comparison method:**

Default shared-memory layout

Global-memory AI kernels

Shared-memory caching/layout policy without neighbor redirection

Same kernels, tensor shapes, launch configuration, occupancy/resource budget, GPU, compiler, synchronization and end-to-end timing/energy boundary are unspecified

**Reported measurements:**

The official description observes that up to 60.2% of subsequent memory requests reaccess data already loaded into shared memory and reports cycle-accurate simulation results of up to 18.3% performance improvement, 9.8% energy savings and 25.3% lower global-memory traffic; it does not report absolute latency, bandwidth, occupancy, SLT overhead, kernel diversity, correctness checks, GPU configuration or per-workload distributions.

**Limits on the conclusion:**

A redirected request must refer to the correct value at the correct synchronization point. Define address/provenance identity, lifetime, writer/reader ordering, barriers, atomics, races, visibility across neighboring SMs, invalidation and behavior on a missing or stale SLT entry. Compare outputs with an unmodified kernel and test divergent control flow, partial tiles, writes, reductions, dynamic shapes and synchronization-heavy kernels; traffic reduction is not correctness evidence.

The SLT and neighbor path consume storage, lookup energy, bandwidth and possibly timing/area, and can interact with bank conflicts, occupancy, register/shared-memory allocation and scheduling. Report SLT hit/redirection rate, false hits, metadata traffic, lookup latency, extra synchronization, bank utilization, occupancy, global/shared bytes, cache effects, energy boundary and p50/p95/p99 kernel latency. Include initialization, updates, invalidations and fallback work in the end-to-end result.

The benefit depends on spatial/temporal reuse and on whether neighboring SMs share a useful access path. Evaluate convolution, attention, GEMM, reduction and irregular kernels across shapes, batch/sequence lengths, block sizes, reuse distances, contention and distributions not used to tune the policy. Compare default layout, optimized shared-memory tiling and global-memory execution under the same compiler, launch resources and correctness target; a peak kernel gain does not establish application-level acceleration.

Cycle-accurate simulation can estimate a modeled architecture but does not establish timing, energy or portability on a real GPU. Report simulator configuration and validation, supported GPU generations, architectural assumptions and sensitivity to bank/interconnect design. The evidence supports neighbor-aware shared-memory redirection, not demonstrated cross-GPU, kernel-general or end-to-end AI acceleration.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement discussion; no full paper extraction, reproduced cycle accurate simulation, cross gpu evaluation or silicon validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2489&sess=sess161)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, simulator configuration, kernel trace or hardware validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** default shared-memory layout

global-memory AI kernels

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2489

**Hardware or process assumptions:** GPU shared-memory banks and thread blocks; generation and cache assumptions are unspecified.

**Limits:** No bandwidth, occupancy, latency, energy, or kernel-diversity results are reported.

Neighbor-aware layouts may be architecture-specific.

Official description only; cross-GPU validation is required.

**Method or artifact:** Neighbor-aware shared-memory layout/design for GPU AI workloads.

**Metrics:** GPU memory efficiency is claimed qualitatively

**Problem:** GPU AI kernels lose efficiency when shared-memory placement ignores neighboring access and bank behavior.

**Workload or benchmark:** GPU AI kernels; architectures, access patterns, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research368"></span>

### Trimoe: Augmenting GPU with AMX-Enabled CPU and DIMM-NDP for High-Throughput MoE Inference via Offloading

DAC 2026 · Record: `dac-2026-research368`

[Read the step-by-step explanation](#explanation-dac-2026-research368)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the TriMoE treatment into a paper-level reading; separates hot/warm/cold expert placement across GPU, AMX CPU and DIMM-NDP, bottleneck-aware scheduling and prediction-driven relayout/rebalancing from MoE routing fidelity, transfer/coherence overhead, NDP saturation, decode tails, model quality and scale, while preserving the 2.83x claim.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

MoE inference activates only a subset of experts, but GPU-only execution can underuse compute while CPU offload is constrained by host-memory bandwidth. Non-hot experts are heterogeneous: some warm experts suffer GPU I/O latency yet can saturate NDP compute, so one offload destination or static placement can leave a bottleneck elsewhere.

**Mechanism / artifact:**

TriMoE, a GPU–AMX-enabled CPU–DIMM-NDP architecture that maps hot, warm and cold experts to selected compute units, with bottleneck-aware expert scheduling and prediction-driven dynamic relayout/rebalancing; routing trace, temperature thresholds, placement granularity, prediction features/horizon, migration protocol, tensor ownership, coherence, synchronization, NDP kernels and fallback are unspecified.

**Workload — the work tested:**

MoE LLM inference with hot/warm/cold expert popularity and GPU/CPU/NDP offload; models, expert count/top-k, routing skew, prompt/prefill/decode phases, sequence lengths, batch/concurrency, precision, memory capacity, workload distribution, hardware topology and baseline tuning are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous GPU, AMX-enabled CPU and DIMM-NDP system connected through memory and I/O paths; GPU/CPU/NDP models, DRAM channels, host link/PCIe, NDP compute bandwidth, cache/NUMA placement, coherence model, clocks, power/thermal mode, runtime, compiler and instrumentation are unspecified.

**Baseline — the comparison method:**

GPU-only MoE inference

CPU/GPU offload without NDP

GPU-NDP offload without AMX CPU

Static hot/warm/cold placement without prediction-driven relayout

Same model/routing, precision, batch, prompt/decode workload, memory capacity, hardware/link, quality target, warm-up, migration budget and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 2.83x speedup over state-of-the-art solutions; it does not report absolute tokens/s, latency or tails, model quality, expert placement/hit rates, GPU/AMX/NDP utilization, traffic, migration/re-layout cost, energy, scale or per-workload results.

**Limits on the conclusion:**

Hot/warm/cold labels must preserve MoE routing, expert capacity, token order, dispatch/combination, precision and attention/KV dependencies. Compare logits, perplexity or task quality with an exact GPU reference across routing skew, distribution shifts, sequence lengths and prefill/decode; report dropped/overflow tokens, fallback and migration-induced errors. A faster expert path is not equivalent inference if placement changes the computation or tokens are lost.

The three resources have different bottlenecks: GPU I/O, CPU/AMX throughput, DIMM-NDP compute, DRAM bandwidth, link bandwidth and synchronization. Measure expert bytes, transfers, queueing, bank/channel/NDP utilization, CPU/GPU/NDP occupancy, relayout/rebalance frequency, migration bytes, metadata, coherence and p50/p95/p99 TTFT/inter-token latency. Include placement prediction, relayout, warm-up, model loading and fallback; moving a warm expert can trade I/O stalls for NDP saturation.

Prediction-driven rebalancing needs a held-out routing trace and a defined adaptation horizon, misprediction cost and stability policy. Test phase changes, bursty requests, concurrent tenants, memory pressure, link contention and cold starts; report prediction precision/recall, stale placement, oscillation, migration budget and per-expert tail behavior. Compare static placement and two-way offload under equal tuning and hardware boundaries, not only a best-case speedup.

The official description reports up to 2.83x speedup but omits model/precision, routing, absolute latency, utilization, bandwidth, energy, migration cost, quality, scale and topology. The evidence supports tri-level heterogeneous MoE offload and adaptive placement, not demonstrated quality-preserving universal throughput improvement or portable GPU–CPU–NDP deployment efficiency.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored heterogeneous moe/data movement discussion; no full paper extraction, reproduced routing adaptation experiment or independent quality/latency validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH368&sess=sess116)

DAC 2026 official description; existing data-movement-and-locality chapter framing and related AMX/GPU MoE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, routing trace, topology table or reproduced three-way offload run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** GPU-only MoE inference

CPU/GPU offload without NDP

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH368

**Hardware or process assumptions:** Heterogeneous GPU, AMX CPU, and DIMM-NDP system; bandwidth and coherence assumptions are unspecified.

**Limits:** No throughput, latency, bandwidth, energy, utilization, or scale results are reported.

Three-way offload may increase synchronization and tail latency.

Official description only; load-diverse evaluation is required.

**Method or artifact:** Tri-level GPU/AMX CPU/DIMM-NDP offloading architecture for MoE inference.

**Metrics:** MoE throughput and resource utilization are claimed qualitatively

**Problem:** MoE expert execution can leave GPU resources underutilized while memory bandwidth is limiting.

**Workload or benchmark:** MoE LLM inference; routing, hardware topology, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research375"></span>

### Crystal-KV: Efficient KV Cache Management for Chain-of-Thought LLMs via Answer-First Principle

DAC 2026 · Record: `dac-2026-research375`

[Read the step-by-step explanation](#explanation-dac-2026-research375)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Crystal-KV treatment into a paper-level reading; separates answer-first attention analysis, SlipKV/CrystalKV retention, attention-based least-recently-frequently-used eviction and adaptive layer/head budget allocation from chain-of-thought faithfulness, answer quality, cache correctness, recomputation/transfer cost and workload generalization.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Chain-of-thought generation stores long think-stage sequences in the KV cache, consuming memory and increasing movement, while intermediate tokens may contribute differently to the final answer; generic uniform compression can remove context still needed for later reasoning.

**Mechanism / artifact:**

Crystal-KV applies an answer-first principle that maps answer preferences into think-stage attention maps, distinguishes SlipKV entries that mainly preserve reasoning flow from CrystalKV entries that contribute to final-answer correctness, uses an attention-based Least Recently Frequently Used policy to evict SlipKV when utility expires, and adaptively allocates cache budgets by layer/head based on dynamic CrystalKV proportions; attention extraction, utility threshold, recency/frequency state, eviction/recompute/offload behavior, budget constraints and precision are unspecified.

**Workload — the work tested:**

Long-form chain-of-thought LLM inference; model families, reasoning tasks, answer/verifier definition, think length, prompt distribution, decoding/sampling, batch/concurrency, context length, cache capacity/precision, offload hardware and quality metrics are unspecified.

**Hardware and manufacturing assumptions:**

GPU/CPU memory hierarchy for autoregressive generation with KV-cache management; accelerator, HBM/DRAM capacity and bandwidth, interconnect, cache layout, attention kernel, compression/eviction implementation, clocks, power, runtime and recomputation/offload path are unspecified.

**Baseline — the comparison method:**

Full chain-of-thought KV retention

Naive KV eviction

Uniform KV compression

Existing importance-aware KV compression/offload

Same model, tokenizer, reasoning prompt, decoding, answer-quality criterion, cache budget, precision, hardware, warm-up and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description claims state-of-the-art KV-cache compression, improved throughput and faster response time while maintaining or improving answer accuracy for CoT reasoning; it does not report cache-memory reduction, bytes moved, recomputation, latency, throughput, answer/reasoning quality, eviction error, layer/head budget, task/model conditions or tail behavior.

**Limits on the conclusion:**

An attention preference for the final answer does not prove that a token can be evicted during the think stage: later reasoning may revisit evidence, and attention weights are not a complete causal-importance or faithfulness measure. Define SlipKV/CrystalKV labels, answer extraction/verifier, utility expiration, token order, eviction/recompute behavior and compare logits, final answers, reasoning/task metrics and failure cases with full-cache generation under fixed seeds or decoding conditions. Report errors by think length and reasoning step, not only final exact match.

The cache policy must preserve layer/head indexing, sequence positions, rotary/position semantics, attention dependencies, precision and synchronization. Measure evictions, hits, stale entries, recomputation, offload/prefetch bytes, metadata, budget reallocations, queueing, memory occupancy, GPU utilization, p50/p95/p99 time to first/inter-token response, throughput and energy. A smaller cache can increase recompute or transfer enough to erase the latency benefit.

Adaptive budgets can overfit model/task/token distributions and may oscillate under changing reasoning patterns. Test long/short thinking, answer position changes, self-correction, branching or tool-use traces, diverse tasks, model families, batch/concurrency and cold starts. Compare full retention, naive and importance-aware policies at equal cache capacity, answer-quality tolerance, hardware and total time; include policy-analysis overhead and any calibration/training cost.

The official description claims state-of-the-art compression, throughput and response-time gains while maintaining or improving CoT answer accuracy, but omits absolute memory/latency, answer and reasoning metrics, eviction error, recomputation/traffic, model/task conditions, cache budget, hardware and tails. The evidence supports answer-aware CoT KV management, not demonstrated reasoning-faithful, universally efficient or quality-preserving KV compression.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored kv cache discussion; no full paper extraction, reproduced cache trace, answer verifier validation or independent model/task comparison. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH375&sess=sess145)

DAC 2026 official description; existing data-movement-and-locality KV-cache framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, token-level eviction trace or independent reasoning-quality evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** full chain-of-thought KV retention

naive KV eviction

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH375

**Hardware or process assumptions:** GPU/CPU memory hierarchy for long-form generation; cache precision and offload assumptions are unspecified.

**Limits:** No memory reduction, latency, answer accuracy, reasoning fidelity, or workload results are reported.

Eviction may remove evidence needed for later reasoning.

Official description only; reasoning-quality validation is required.

**Method or artifact:** Answer-first KV-cache management and retention policy.

**Metrics:** KV memory and inference efficiency are claimed qualitatively

**Problem:** Chain-of-thought generation creates large KV caches and intermediate tokens with uneven value for final answers.

**Workload or benchmark:** Chain-of-thought LLM inference; models, retention rule, quality metric, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1357"></span>

### 3D-DuRA: Accelerating Next-Resolution Generation via 3D Near/in-Memory Architecture with Dual-Ring Sparse Attention

DAC 2026 · Record: `dac-2026-research1357`

[Read the step-by-step explanation](#explanation-dac-2026-research1357)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the 3D-DuRA treatment into a paper-level reading; separates next-resolution visual-autoregressive attention growth, dual-ring sparse interaction and hybrid 3D near/in-memory dataflow from sparse-attention quality, ring scheduling, memory/thermal/fabrication cost and end-to-end generation conditions, while preserving the Infinity2B/VAR-d36 speedup, energy and area claims with their missing boundaries.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Visual autoregressive generation repeatedly predicts higher-resolution token maps; the token map grows at each resolution, so attention causes increasing memory reads and sparse interactions whose movement can dominate arithmetic and energy.

**Mechanism / artifact:**

3D-DuRA is described as an algorithm–architecture co-design using a hybrid 3D near-memory and in-memory computing stack with dual-ring sparse attention for next-resolution generation; ring topology, sparsity rule, token mapping, data placement, reduction/synchronization, precision, memory technology, thermal control and compiler/runtime are unspecified.

**Workload — the work tested:**

Visual autoregressive image generation evaluated on Infinity2B and VAR-d36; image resolution/token-map growth, model layers and precision, attention sparsity and recall/quality criterion, batch/concurrency, sequence length, generation steps, workloads, simulator and baseline tuning are unspecified.

**Hardware and manufacturing assumptions:**

Hybrid 3D near-memory/in-memory accelerator with dual-ring attention dataflow; stack layers, process/bonding, memory technology, array organization, bandwidth, frequency, thermal limits, cooling, ADC/DAC or analog assumptions, area boundary, compiler, simulator and fabrication/measurement status are unspecified.

**Baseline — the comparison method:**

RTX 6000 Ada GPU

Dense in-memory attention

Same Infinity2B and VAR-d36 model, precision, image resolution, quality target, sparsity/attention semantics, batch, memory capacity, frequency, thermal/power boundary and software/runtime costs are unspecified

**Reported measurements:**

The official description reports 4.1x area-efficiency improvement versus an RTX 6000 Ada GPU, 3.5x and 9.1x speedups and 10.1x and 13.1x energy-efficiency improvements on Infinity2B and VAR-d36 respectively; it does not report absolute latency/energy, image quality, sparsity/recall, area definition, thermal conditions, utilization, memory traffic or per-component cost.

**Limits on the conclusion:**

Sparse attention must preserve the visual generation computation, not only reduce operations. Define which token interactions are removed, the selection/threshold rule, ring communication and synchronization, and compare attention outputs, logits, image quality, diversity and failure cases with dense reference generation at matched seeds/decoding. A speedup with lost long-range or high-resolution interactions is not equivalent generation.

A dual-ring dataflow has a real critical path: token placement, reads, broadcasts, partial reductions, ring hops, barriers, writes and resolution changes compete for bandwidth and buffers. Measure bytes, hop count, bank/array utilization, queueing, synchronization, idle time, mapping overhead and p50/p95/p99 generation latency by resolution. Include sparse-index metadata, control, precision conversion and output movement.

3D near/in-memory efficiency must include memory arrays, near-memory logic, in-memory compute, interconnect/bonding, buffers, controllers, sensing/ADC/DAC, cooling and thermal throttling. State whether area and energy are modeled, post-layout, measured or fabricated; test sustained generation and hotspots. The evidence supports a hybrid 3D sparse-attention architecture direction, not demonstrated quality-preserving, thermally sustainable or portable end-to-end generation efficiency.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored memory/dataflow discussion; no full paper extraction, reproduced visual generation run, hardware calibrated energy/area accounting or 3d thermal/fabrication validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1357)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, attention-sparsity/quality table, traffic trace, thermal model or fabricated-stack validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** GPU attention

dense in-memory attention

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1357

**Hardware or process assumptions:** 3D near/in-memory stack with sparse attention dataflow; process, bandwidth, and thermal assumptions are unspecified.

**Limits:** No image quality, latency, energy, area, thermal, or sparsity results are reported.

3D thermal and fabrication overheads are unspecified.

Official description only; hardware-calibrated validation is required.

**Method or artifact:** 3D near/in-memory architecture with dual-ring sparse attention.

**Metrics:** Generation efficiency is claimed qualitatively

**Problem:** High-resolution generation is dominated by attention memory movement and repeated sparse interactions.

**Workload or benchmark:** Next-resolution generative models; model, sparsity, memory technology, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research484"></span>

### Smartswap: Swap-Based Memory Optimization for LLM Training Under Varying Operator Sequences

DAC 2026 · Record: `dac-2026-research484`

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the SmartSwap treatment into a paper-level reading; separates Eager-Mode operator-sequence profiling, limited-information swap-policy generation and policy execution from training correctness/convergence, transfer overlap, memory capacity, tail latency and long-run system cost, while preserving the 84.25%, 4x and 38.94% claims with their missing conditions.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

LLM training activation and temporary-buffer peaks can exceed GPU HBM, while Eager Mode changes operator sequences across iterations so a static swap plan becomes stale; swapping tensors to host or storage can fit larger models but competes with training computation for bandwidth and synchronization.

**Mechanism / artifact:**

SmartSwap redesigns end-to-end swap optimization for varying Eager-Mode operator sequences with a lightweight online profiler, swap-policy generation from limited operator information and an optimized policy-execution module for accurate application; tensor lifetime model, policy representation, profiler sampling, prefetch/eviction rules, overlap scheduler, correctness barriers and storage tier are unspecified.

**Workload — the work tested:**

LLM training with varying operator sequences in Eager Mode; model architecture/size, batch and sequence length, optimizer/precision, activation and parameter memory, operator variability, iteration phases, host/storage device, checkpointing/recomputation settings and convergence criteria are unspecified.

**Hardware and manufacturing assumptions:**

GPU HBM plus host memory or storage swap path with profiler, policy runtime and transfer engine; GPU/CPU/interconnect/storage bandwidth, latency, capacity, DMA/pinning, synchronization, software framework/version, filesystem, power and wear assumptions are unspecified.

**Baseline — the comparison method:**

Static activation checkpointing

Naive tensor swapping

Recomputation

Higher-degree data/model parallelism

Same model, optimizer, precision, batch, memory capacity, operator sequence, convergence target, interconnect/storage, warm-up, profiler and end-to-end training boundary are unspecified

**Reported measurements:**

The official description reports 84.25% lower profiling overhead, training models up to 4x larger than hardware memory and up to 38.94% performance improvement over recomputation or high-degree parallelism while adapting to operator-sequence changes; it does not report absolute throughput, memory occupancy, transfer volume, policy overhead, convergence, accuracy, energy, tail latency or long-run storage cost.

**Limits on the conclusion:**

A swap policy must preserve training semantics. Define tensor versions, autograd/lifetime dependencies, optimizer state, recomputation/checkpoint interactions, precision, synchronization and eviction/prefetch barriers; compare loss curves, gradients, checkpoints and final model quality with a no-swap reference under changing operator sequences. A model fitting in HBM-plus-swap is not correct if a stale or partially transferred tensor enters backpropagation.

Overlap is a critical-path claim. Measure profiling, policy generation, CPU/GPU scheduling, pinned-memory/DMA setup, HBM eviction/fetch, host/storage transfers, synchronization, stalls, queueing and p50/p95/p99 iteration time. Include cold start, phase changes, failed transfers, policy misses, fallback, cache residency and model loading; a lower profiler cost does not imply lower end-to-end training time.

The 4x capacity and 38.94% performance claims require matched model, batch, precision, convergence target, hardware, memory, interconnect and baseline tuning. Test operator-sequence shifts, irregular control flow, long runs, memory pressure and concurrent workloads; if storage is written, measure write amplification, endurance and energy. The evidence supports adaptive Eager-Mode training swap management, not demonstrated accuracy-preserving, universally faster or durable out-of-HBM training.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored memory management discussion; no full paper extraction, independent training convergence validation, policy trace or complete hbm/host/storage timing and endurance accounting. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH484)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, memory/transfer trace, loss comparison or reproduced long-run training benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** static activation checkpointing

naive tensor swapping

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH484

**Hardware or process assumptions:** GPU/CPU memory hierarchy with host or storage swap; bandwidth and synchronization assumptions are unspecified.

**Limits:** No memory reduction, training throughput, convergence, transfer, energy, or model results are reported.

Swapping may increase tail latency and wear.

Official description only; long-run training validation is required.

**Method or artifact:** Swap-based memory optimizer aware of varying operator sequences.

**Metrics:** Training memory and efficiency are claimed qualitatively

**Problem:** LLM training memory peaks vary across operator sequences and exceed device capacity.

**Workload or benchmark:** LLM training graphs; models, storage, transfer, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research701"></span>

### RAGNMP: Leveraging Elimination Tree to Accelerate RAG with Near-Memory Processing

DAC 2026 · Record: `dac-2026-research701`

[Read the step-by-step explanation](#explanation-dac-2026-research701)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the RAGNMP treatment into a paper-level reading; separates quantified elimination-tree placement/parallelism/pipelining and flexible near-memory operations from ANN recall, corpus/update behavior, memory-system accounting and downstream RAG factuality, while preserving the qualitative outperformance claim without inventing numbers.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

RAG retrieval is memory-bound: embedding and vector search move large databases before generation, and evolving retrieval algorithms make data placement, parallelism and pipeline scheduling difficult to specialize in a fixed accelerator.

**Mechanism / artifact:**

RAGNMP is described as a general-purpose near-memory RAG accelerator with an enhanced and quantified elimination-tree variant that jointly explores data placement, task parallelism and pipelining, plus a flexible processing unit for diverse memory-bound RAG operations and adaptation to algorithm changes; tree construction/search semantics, pruning threshold, update protocol, mapping, synchronization and NMP technology are unspecified.

**Workload — the work tested:**

Retrieval-augmented generation over vector/knowledge databases and changing RAG algorithms; embedding dimension/precision, corpus size and distribution, query workload, ANN recall target, index build/update rate, top-k, reranking/generation model, batch/concurrency and dynamic-update conditions are unspecified.

**Hardware and manufacturing assumptions:**

Near-memory processing accelerator for RAG with memory-side flexible processing units; memory technology, capacity/bandwidth, NMP compute, interconnect, host/LLM link, precision, thermal/power, index storage, controller and software/runtime assumptions are unspecified.

**Baseline — the comparison method:**

CPU/GPU vector search

Memory-centric ANN accelerator

State-of-the-art RAG system and accelerator

Same embedding model, corpus, query set, top-k/recall, reranker/generator, index freshness, memory capacity, hardware, batching, software and end-to-end retrieval-to-generation boundary are unspecified

**Reported measurements:**

The official description states that RAGNMP outperforms state-of-the-art RAG systems and accelerators, but reports no recall/precision, retrieval latency, throughput, energy, memory traffic, index-build/update cost, answer quality, factuality, absolute comparison or per-workload result.

**Limits on the conclusion:**

An elimination tree reduces candidate work only if pruning preserves the retrieval contract. Define tree construction, placement, elimination bound, top-k/tie behavior, distance metric, approximate-recall target and reranking; compare returned IDs, scores, recall/precision and tail queries against an exact reference. A faster candidate filter can lower RAG answer quality by removing evidence before the language model sees it.

Near-memory execution must account for the whole retrieval path: query encoding, index lookup, tree traversal, memory reads, NMP compute, interconnect, synchronization, candidate transfer, reranking, result formatting and generator input. Measure bytes, bandwidth, bank/processing-unit utilization, queueing, p50/p95/p99 retrieval latency, energy and memory footprint; retrieval speed is not end-to-end RAG speed if generation or transfers dominate.

Dynamic RAG corpora require index insertion/deletion, rebalancing, placement updates and consistency during queries. Test corpus growth, distribution shift, hot/cold keys, concurrent updates, algorithm changes, unseen query classes and failures; include rebuild and update cost. Report retrieved-evidence quality and downstream answer correctness/factuality separately. The evidence supports general-purpose near-memory RAG retrieval and elimination-tree exploration, not demonstrated ANN recall, dynamic-corpus robustness or end-to-end RAG improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored near memory/rag discussion; no full paper extraction, independent recall/factuality validation, dynamic corpus evaluation or complete retrieval to generation accounting. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH701)

DAC 2026 official description; existing data-movement-and-locality/PIM-RAG chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, retrieval-quality table, traffic trace, dynamic-update test or reproduced NMP benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** CPU/GPU vector search

memory-centric ANN accelerator

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH701

**Hardware or process assumptions:** Near-memory vector-search hardware; storage technology and precision assumptions are unspecified.

**Limits:** No recall, latency, throughput, energy, memory, or generation-quality results are reported.

Tree structures may degrade under dynamic corpus updates.

Official description only; corpus-diverse validation is required.

**Method or artifact:** Elimination-tree near-memory retrieval accelerator for RAG.

**Metrics:** RAG retrieval efficiency is claimed qualitatively

**Problem:** RAG retrieval requires large-vector search and data movement before generation.

**Workload or benchmark:** Vector databases and RAG queries; embeddings, corpus, memory, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1629"></span>

### AQR-HNSW: Accelerating Approximate Nearest Neighbor Search via Density-Aware Quantization and Multi-Stage Re-Ranking

DAC 2026 · Record: `dac-2026-research1629`

[Read the step-by-step explanation](#explanation-dac-2026-research1629)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the AQR-HNSW treatment into a paper-level reading; separates density-aware adaptive quantization, multi-state re-ranking and SIMD implementation from recall semantics, quantization error, graph/update cost, memory accounting, dataset transfer and end-to-end ANN latency, while preserving the 4x, 35%, 16–64, 2.5–3.3x, 98%+, 75% and 5x claims as source-reported.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

HNSW search at billion-vector scale is constrained by graph memory, distance computation and heterogeneous data density; compression and pruning can improve capacity and latency only if nearest-neighbor recall remains controlled.

**Mechanism / artifact:**

AQR-HNSW combines density-aware adaptive quantization intended to preserve distance relationships, multi-state re-ranking to avoid unnecessary distance computations, and quantization-optimized SIMD implementations with 16–64 operations per cycle across architectures; density estimator, codebook/bit allocation, rerank states, candidate bounds, update protocol and SIMD hardware are unspecified.

**Workload — the work tested:**

HNSW approximate nearest-neighbor search on standard benchmarks and vector databases at billion-scale motivation; dataset identities, dimension, metric, vector distribution, query count/rate, top-k, efConstruction/efSearch, graph degree, insertion/update/delete mix, recall denominator and hardware workload are unspecified.

**Hardware and manufacturing assumptions:**

CPU/GPU or memory-centric ANN implementation with quantized vector storage and SIMD distance/re-ranking; processor/vector ISA, cache/memory capacity and bandwidth, NUMA, precision, threading, storage, index persistence and software version are unspecified.

**Baseline — the comparison method:**

Standard HNSW implementation

Product quantization

State-of-the-art HNSW systems

Same vectors, metric, top-k, recall target, ef parameters, graph construction, memory budget, CPU/ISA/threading, query batch, update policy and end-to-end timing boundary are unspecified

**Reported measurements:**

The official description reports 4x quantization compression, 35% fewer unnecessary computations from multi-state re-ranking, 16–64 operations per cycle, 2.5–3.3x higher QPS than state-of-the-art HNSW, 98%+ recall, 75% index-graph memory reduction and 5x faster index construction; it does not expose absolute latency/tails, recall definition/distribution, distance error, update cost, energy, hardware, dataset conditions or per-workload results.

**Limits on the conclusion:**

A quantized distance can preserve average relationships while changing the nearest-neighbor boundary. Define exact versus approximate recall, top-k/tie handling, metric, quantization codebooks/bit allocation and reranking candidate set; compare returned IDs and scores with exact search and report recall/precision tails by density, distance, dimension and query difficulty. '98%+ recall' needs a denominator and an independent reference.

Multi-stage re-ranking trades distance work for candidate generation, metadata, codebook access and exact/refined distances. Measure graph traversal, quantized reads, SIMD work, rerank states, candidate count, cache misses, memory bytes, synchronization and p50/p95/p99 latency; include index construction, compression, allocation, warm-up and updates. A 35% computation reduction is not necessarily a 35% query-speed gain.

Density-aware choices may overfit one vector distribution. Hold out datasets, dimensions, density mixtures, query classes, graph sizes, top-k and update phases; test inserts/deletes, rebuilds, skew, adversarial queries and memory pressure. Compare standard HNSW and product quantization with equal recall, memory, ef settings, hardware and tuning. The evidence supports adaptive quantized HNSW, not demonstrated recall-preserving universal QPS, durable update efficiency or complete system superiority.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored ann/data movement discussion; no full paper extraction, independent recall reproduction, update/rebuild evaluation or complete memory/latency accounting. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1629&sess=sess127)

DAC 2026 official description; existing data-movement-and-locality chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, recall table, dataset/ef matrix, update trace or reproduced ANN benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** standard HNSW

product quantization

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1629

**Hardware or process assumptions:** CPU, GPU, or memory-centric vector-search system; hardware and precision assumptions are unspecified.

**Limits:** No recall, latency, memory, update cost, or throughput results are reported.

Density adaptation may depend on the dataset distribution.

Official description only; workload-diverse validation is required.

**Method or artifact:** Density-aware quantization with multi-stage HNSW reranking.

**Metrics:** ANN search efficiency is claimed qualitatively

**Problem:** Approximate nearest-neighbor search must balance recall, memory, and latency at scale.

**Workload or benchmark:** Vector search datasets; dimensions, query loads, and index baselines are unspecified.

</details>

<span id="paper-dac-2026-research1256"></span>

### DAP: A Software/hardware Co-Design for Accelerating Multi-Chip-Based Distributed Sparse-Dense Matrix Multiplication

DAC 2026 · Record: `dac-2026-research1256`

[Read the step-by-step explanation](#explanation-dac-2026-research1256)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the DAP treatment into a paper-level reading; separates two-level partitioning, CSC communication, reduced replication and reservation-buffer hazard handling from sparse numerical correctness, communication accounting, chip scaling and fair GPU normalization, while preserving the 1.43x, 0.067x and 2.69x source claims with their simulation conditions.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Distributed sparse-dense multiplication on a multi-chip array can suffer irregular nonzero load imbalance, redundant COO metadata traffic, replicated-storage pressure and software preprocessing for floating-point RAW hazards.

**Mechanism / artifact:**

DAP combines a two-level partitioning framework for a 2-D multi-chip array with an SPU that uses CSC rather than COO, reduces redundant data replication, and resolves floating-point RAW dependencies with a reservation buffer. Partition objective, CSC layout, routing/arbitration, replication policy, buffer sizing, dependency semantics, precision and chip/interconnect microarchitecture are unspecified.

**Workload — the work tested:**

Sparse-dense matrix multiplication for deep-learning and scientific-computing workloads; matrix dimensions, sparsity distributions and formats, dense operand reuse, chip/node count, array shape, batch size, precision, memory traffic, simulation model and competing accelerator suite are unspecified.

**Hardware and manufacturing assumptions:**

Dedicated SPUs in a 2-D multi-chip accelerator array evaluated in simulation at 500 MHz against an NVIDIA A100 reference; chip-to-chip links, memory capacity/bandwidth, on-chip storage, interconnect topology, clock assumptions, area, power, process, thermal conditions and implementation status are unspecified.

**Baseline — the comparison method:**

COO-format distributed sparse-dense accelerators

NVIDIA A100 GPU

Same matrices, sparsity, precision, batch, total memory, chip count, clock, interconnect, software preprocessing, kernel tuning, data-transfer boundary and throughput definition are unspecified

**Reported measurements:**

The source reports 1.43x performance improvement from the two-level load-balancing partitioner, a 0.067x performance penalty attributed to memory-access conflicts, and 2.69x geometric-mean throughput relative to an NVIDIA A100 at 500 MHz; it does not expose absolute throughput, communication bytes, utilization, memory bandwidth, numerical error, area, power, energy or per-matrix results.

**Limits on the conclusion:**

A partition can balance nonzero counts while leaving communication, dense-operand reuse, memory-bank conflicts or critical-path dependencies imbalanced. Report per-node work, bytes, messages, link utilization, queueing, replication, memory occupancy and partition/preprocessing time across sparsity patterns and matrix shapes; define the denominator of the 1.43x result.

CSC conversion and reduced replication change layout and access order, while a reservation buffer changes RAW scheduling. Validate sparse-dense outputs against a high-precision reference, including duplicate indices, accumulation order, cancellation, precision/rounding, empty rows/columns, arbitrary sparsity and buffer overflow/backpressure; report conflict stalls and reservation-buffer storage/control cost.

The 0.067x penalty is ambiguous without its baseline and whether it is a relative penalty or remaining fraction. The 2.69x geometric-mean A100 comparison is simulation-only and does not establish ASIC performance, energy, area, scalability or fair end-to-end advantage. Hold total resources and transfer boundaries constant, include format conversion, preprocessing and communication, and report per-workload outcomes. The evidence supports multi-chip sparse-matrix communication co-design, not demonstrated portable end-to-end SpMM superiority.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement and locality discussion; no full paper extraction, reproduced simulation, fabricated hardware result or complete a100 normalization. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1256)

DAC 2026 official description; existing data-movement-and-locality editorial explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, matrix suite, communication trace, numerical validation, chip implementation or independent reproduction.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** COO-format sparse-dense accelerators

NVIDIA A100 GPU

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1256&sess=sess130

**Hardware or process assumptions:** Multi-chip accelerator array with dedicated SPUs evaluated in simulation at 500 MHz against an NVIDIA A100 reference; interconnect, memory capacity, and area/power conditions are unspecified.

**Limits:** Simulation assumptions, matrix suite, sparsity distributions, chip count, and A100 normalization are not supplied.

The meaning and denominator of the 0.067x penalty require clarification.

Official description only; reported comparisons require paper-level verification.

**Method or artifact:** Two-level partitioning for a 2-D multi-chip array, CSC-based communication-friendly SPU, reduced replication, and reservation-buffer hazard resolution.

**Metrics:** 1.43x performance improvement from partition balancing

0.067x performance penalty attributed to memory-access conflicts

2.69x geometric-mean throughput relative to NVIDIA A100 at 500 MHz

**Problem:** Distributed sparse-dense matrix multiplication suffers workload imbalance, COO metadata traffic, replicated storage pressure, and software preprocessing for floating-point RAW hazards.

**Workload or benchmark:** Sparse-dense matrix multiplication for deep learning and scientific computing; sparsity distributions, matrix sizes, chip count, and simulation model are unspecified.

</details>

<span id="paper-dac-2026-research2294"></span>

### PIMA-SecDB: Processing-in-Memory Acceleration for Fully Homomorphic Encryption Databases

DAC 2026 · Record: `dac-2026-research2294`

[Read the step-by-step explanation](#explanation-dac-2026-research2294)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the PIMA-SecDB treatment into a paper-level reading; separates multi-level/multi-channel PIM, bootstrapping-reduced FHE SQL and parameter selection from query semantics, cryptographic correctness/security, noise budget and complete memory/energy cost, while preserving the 1.98x–7.93x speedup claim as a bounded comparison.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Fully homomorphic encryption protects outsourced database data but makes structured queries slow when encrypted entries must be scanned and expensive ciphertext operations are performed.

**Mechanism / artifact:**

PIMA-SecDB co-designs a multi-level, multi-channel high-bandwidth processing-in-memory architecture with FHE database algorithms, removes costly circuit bootstrapping from the described structured-query path, and quantitatively selects encryption parameters that fit PIM capabilities and load. The FHE scheme, query circuit, parameter constraints, correctness proof, noise management, memory technology and PIM operation semantics are unspecified.

**Workload — the work tested:**

FHE database operations and structured/SQL-like queries over encrypted entries; dataset/schema scale, predicates, joins/aggregations, selectivity, query mix, ciphertext packing, security level, modulus/levels, bootstrapping boundary, concurrency and result materialization are unspecified.

**Hardware and manufacturing assumptions:**

Multi-level, multi-channel PIM architecture for encrypted database scans with parallel processing and high bandwidth; memory technology, process, frequency, channel count, capacity, bandwidth, host/controller path, area, power, thermal conditions and implementation status are unspecified.

**Baseline — the comparison method:**

Existing FHE accelerators

Same FHE scheme/security level, query semantics, dataset, ciphertext parameters, correctness/noise margin, memory capacity, host transfers, preprocessing, result handling and timing/energy boundary are unspecified

**Reported measurements:**

The source reports 1.98x–7.93x speedup over existing FHE accelerators, but does not identify per-query results, absolute latency/throughput, communication or memory traffic, bootstrapping count, ciphertext expansion, accuracy/correctness, noise margin, security parameters, energy, area or PIM implementation status.

**Limits on the conclusion:**

Removing circuit bootstrapping is valid only for a query circuit and parameter set whose ciphertext noise, multiplicative depth, rotations, key switching and decryption correctness remain within the stated security and correctness contract. Compare decrypted query results with a plaintext/database reference, report failure/noise margins and establish that omitted refresh work is not merely deferred outside the measured boundary.

A PIM speedup depends on query selectivity, layout, channel utilization, predicate/aggregation semantics, host transfers, key management and output materialization. Report encrypted bytes moved, PIM operations, memory bandwidth/utilization, queueing, preprocessing, encryption/decryption, bootstrapping where retained, control and energy; test workload and dataset scale rather than one scan shape.

The 1.98x–7.93x range may mix queries or parameter settings and does not establish privacy preservation, equivalent SQL semantics, FHE security, universal throughput or deployable PIM efficiency. The evidence supports FHE/PIM database co-design, not demonstrated end-to-end secure query acceleration across workloads.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored data movement and locality discussion; no full paper extraction, reproduced fhe validation, memory level implementation result or complete end to end accounting. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2294)

DAC 2026 official description; existing data-movement-and-locality editorial explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, cryptographic parameter table, query correctness/noise trace, PIM layout or independent reproduction.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** existing FHE accelerators

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2294&sess=sess108

**Hardware or process assumptions:** Processing-in-memory architecture for encrypted database scans with parallel channels; memory technology, process, frequency, and power boundary are unspecified.

**Limits:** Security parameters, bootstrapping semantics, query workload, dataset scale, and baseline implementations are not supplied.

Speedup range may reflect different query or parameter settings; no energy/area/accuracy-equivalent cost is given.

Official description only; FHE correctness and performance claims require paper-level verification.

**Method or artifact:** High-bandwidth multi-level/multi-channel PIM architecture, bootstrapping-reduced FHE SQL, and quantitative parameter selection for PIM suitability.

**Metrics:** 1.98x–7.93x speedup over existing FHE accelerators

**Problem:** Fully homomorphic encryption protects outsourced database data but makes encrypted full-scan queries slow.

**Workload or benchmark:** FHE database operations and structured queries; dataset, query mix, encryption scheme, security level, and accelerator configurations are unspecified.

</details>

<span id="paper-dac-2026-research1113"></span>

### Achieving Intra- and Inter-Operator Communication Lower Bounds in Near-Memory Processing

DAC 2026 · Record: `dac-2026-research1113`

[Read the step-by-step explanation](#explanation-dac-2026-research1113)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the RAF near-memory-processing treatment into a paper-level reading; separates tensor rotation and communication-lower-bound construction from the formal lower-bound assumptions, numerical/model fidelity, hardware cost and end-to-end LLM efficiency, while preserving the source's energy-reduction and speedup claims with their baseline mapping unresolved.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Distributed vault/channel organization makes near-memory dataflow optimization difficult and creates remote communication within and between LLM operators.

**Mechanism / artifact:**

Remote-Access-Free (RAF) tensor-rotation dataflow with analytical minimization of intra-operator local access, data partitioning to remove inter-operator remote access, and operator fusion to reduce inter-operator local access; tensor layout, partition constraints, fusion legality and lower-bound proof conditions are unspecified.

**Workload — the work tested:**

LLM near-memory-processing dataflows; model graphs, operators, tensor shapes, batch/sequence lengths, sparsity, precision, memory capacity, vault/channel counts, mapping corpus and accuracy checks are unspecified.

**Hardware and manufacturing assumptions:**

Distributed near-memory processing organized into memory vaults/channels with local and remote access; memory technology, compute placement, interconnect, bandwidth, bank conflicts, frequency, area, power model, thermal limits, compiler/runtime and fabricated or measured hardware status are unspecified.

**Baseline — the comparison method:**

IANUS

H2LLM

OptiPIM

Same models, precision, batch/sequence lengths, memory capacity, vault/channel organization, compiler/runtime, frequency, simulator or hardware boundary and accuracy target are unspecified

**Reported measurements:**

The source reports energy reductions of 50.4%, 39.0% and 37.8% and speedups of 3.98x, 1.72x and 1.57x over IANUS, H2LLM and OptiPIM respectively, but does not identify the workload associated with each pair or report absolute latency/energy, communication bytes, remote/local accesses, utilization, capacity pressure, accuracy, area, thermal behavior or implementation status.

**Limits on the conclusion:**

A communication lower bound is conditional on the allowed data layout, operator graph, tensor dimensions, replication, memory capacity, vault/channel topology and definition of local versus remote access. Prove that the stated bound applies to the same feasible design space, and report bytes, messages, hops, synchronization, local-bank conflicts and metadata; eliminating remote accesses can increase local traffic, storage or imbalance.

Tensor rotation, partitioning and operator fusion must preserve tensor shapes, indexing, reduction order, precision and model semantics. Validate outputs against a trusted unfused/reference implementation across operators, sequence lengths, batch sizes, sparsity and numerical tolerances; a lower communication count is not an accuracy result, and fusion can change peak live storage and scheduling constraints.

The official description supports RAF as a constrained NMP dataflow direction and reports the 50.4%/39.0%/37.8% energy and 3.98x/1.72x/1.57x speedup claims, but it does not establish universal LLM/NMP efficiency or communication optimality. The metric-to-workload mapping, memory technology, capacity, hardware boundary, accuracy and end-to-end compiler/runtime costs remain unresolved.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored raf explanation; no full paper extraction, reproduced dataflow analysis, compiler/runtime trace or measured hardware result. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1113)

DAC 2026 official description, first and final paragraphs; existing RAF/data-movement discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no full manuscript, bound derivation, workload table, traffic trace or hardware validation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** high_official_description

**Baselines:** IANUS

H2LLM

OptiPIM

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1113

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** The description does not map each metric pair to a workload, specify memory technology, or expose accuracy and capacity constraints.

**Method or artifact:** Remote-Access-Free tensor-rotation dataflow with analytical local-access optimization, partitioning, and operator fusion.

**Metrics:** 50.4%, 39.0%, and 37.8% energy reductions

3.98X, 1.72X, and 1.57X speedups

**Problem:** Distributed vault/channel organization makes near-memory dataflow optimization difficult and creates remote communication overhead within and between operators.

**Workload or benchmark:** LLM near-memory processing dataflows.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/raf-primary-recovery-v1.json)

[Assessed source](https://63dac.conference-program.com/presentation/?id=RESEARCH1113&sess=sess116)

**Extraction scope**

Official description identity, mechanism and baseline mapping; no full-paper proof or artifact recovered

**Interpretation limits**

Remote-access-free is not zero local traffic or zero host traffic.

Communication optimality under a model is not universal latency or energy optimality.

The official description states bounds are reached but provides no proof to verify that claim.

Preserve baseline pairing but do not infer per-model performance or combine energy and speedup into an undocumented metric.

Bounded source non-recovery is not proof of inaccessibility.

**Headline metric status**

withheld_pending_fullpaper_conditions

**Independent review status**

pending

<span id="paper-dac-2026-research108"></span>

### CANNON: A CXL-Based Near-Memory Processing Architecture for Approximate Nearest Neighbor Search on Real Hardware

DAC 2026 · Record: `dac-2026-research108`

[Read the step-by-step explanation](#explanation-dac-2026-research108)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the CANNON treatment into a paper-level reading; separates real-CXL-hardware implementation, fully offloaded pipelining, asynchronous hashing and speculation from ANN recall semantics, CXL configuration, index/capacity conditions, full query-path accounting and RAG benefit, while preserving the up-to-two-orders claim.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

CPU/GPU ANN systems face local-memory scaling limits, while SSD-backed tiers impose coarse-grained I/O latency on fine-grained vector accesses.

**Mechanism / artifact:**

CXL-based near-memory processing architecture with fully offloaded, deeply pipelined ANN search, asynchronous hashing and speculative execution on real CXL hardware; index structure, distance path, hash policy, host/device partition and speculation recovery are unspecified.

**Workload — the work tested:**

ANN search on large-scale vector datasets for AI/RAG-like retrieval; dataset identities, vector dimensions/distribution, distance metric, query load, top-k, recall target, index algorithm, batch/concurrency and update workload are unspecified.

**Hardware and manufacturing assumptions:**

Real CXL near-memory hardware with an offloaded ANN pipeline; CXL generation/protocol, link width/speed, host CPU, device memory/capacity, NMP compute, storage format, controller, power/thermal setup, software stack and measurement boundary are unspecified.

**Baseline — the comparison method:**

State-of-the-art CPU ANN systems

State-of-the-art GPU ANN systems

SSD-backed multi-tier architectures

Same dataset, index, metric, top-k/recall target, batch, concurrency, capacity, software, warm-up, power boundary and end-to-end retrieval path are unspecified

**Reported measurements:**

The source reports up to two orders of magnitude performance improvement over CPU and GPU baselines on large-scale vector datasets, but does not report absolute throughput/latency, recall or accuracy tradeoffs, dataset-level results, QPS, p50/p95/p99 tails, memory footprint, bandwidth, power/energy, index-build/update cost or CXL configuration.

**Limits on the conclusion:**

Asynchronous hashing and speculative execution must preserve the ANN retrieval contract. Compare returned IDs and distances with an exact or trusted reference; report recall@k, precision, ties, distance error, false omissions, candidate counts, discarded speculative work and tail-query behavior. Pipeline throughput without recall conditions is not an end-to-end retrieval result.

Real hardware does not make the configuration self-describing. Identify the CXL protocol, link, host/device memory, index placement, batching, concurrency, software and power/thermal boundary; measure query encoding, traversal, hashing, filtering, distance computation, synchronization, result transfer and reranking under matched CPU/GPU baselines.

The official description supports a real-CXL-hardware CXL/NMP ANN architecture and an up-to-two-orders performance claim, not demonstrated recall-preserving end-to-end ANN/RAG acceleration across workloads. Dataset identities, absolute latency/throughput, recall tradeoffs, capacity, updates and complete query-path accounting remain unresolved.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored cxl/ann explanation; real hardware claim is source reported, but no full paper extraction, reproduced query benchmark, recall validation or complete power/accounting trace. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH108)

DAC 2026 official description, first and final paragraphs; existing CXL/ANN data-movement explanation; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no full manuscript, dataset table, recall trace, CXL configuration or independent reproduction.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art CPU ANN systems

state-of-the-art GPU ANN systems

SSD-backed multi-tier architectures

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH108&sess=sess156

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** The description does not provide recall/accuracy tradeoffs, CXL configuration, dataset identities, or absolute throughput/latency.

**Method or artifact:** CXL-based near-memory processing with fully offloaded pipelined ANN search, asynchronous hashing, and speculative execution.

**Metrics:** up to two orders of magnitude performance improvement

**Problem:** CPU/GPU ANN systems are constrained by local memory, while SSD-backed tiers impose coarse-grained I/O latency on fine-grained vector access.

**Workload or benchmark:** Approximate nearest-neighbor search on large-scale vector datasets for AI/RAG-like retrieval.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/cannon-primary-recovery-v1.json)

[Assessed source](https://63dac.conference-program.com/presentation/?id=RESEARCH108&sess=sess119)

**Extraction scope**

Official description, author-lab publication entry and institutional announcement; no full paper recovered

**Interpretation limits**

A memory-capacity benefit must not be attributed solely to faster arithmetic or generalized to memory-resident baselines.

No matched UPVSS comparison is established; the temporal pair remains qualitative, not a performance ranking or replacement trend.

A real-hardware claim in a description does not establish deployment, independent replication or end-to-end RAG speedup.

Bounded non-recovery is not proof that the full paper is inaccessible.

**Headline metric status**

withheld_pending_source_reconciliation

**Independent review status**

pending

<span id="paper-isca-2026-program-003"></span>

### COSM: A Cooperative Scheduling Framework for Concurrent PIM and CPU Execution on Mobile Devices

ISCA 2026 · Record: `isca-2026-program-003`

**Problem:**

Mobile on-device LLM and application workloads can benefit from processing in memory, but CPU/PIM concurrency in shared memory is vulnerable to bank conflicts, bus congestion, and interference with CPU accesses.

**Mechanism / artifact:**

A low-interference PIM control interface and idleness-aware cooperative scheduler that places PIM commands into idle windows in the CPU access sequence, hiding PIM latency while overlapping PIM work with data transfer.

**Workload — the work tested:**

Concurrent LLM workloads, mobile applications, and compute kernels evaluated with CPU and PIM execution on a shared-memory mobile-device setting.

**Hardware and manufacturing assumptions:**

Mobile CPU/PIM systems sharing DRAM banks and buses; exact memory technology, PIM substrate, platform configuration, and energy model require full-paper verification.

**Baseline — the comparison method:**

baseline CPU/PIM scheduling approaches

CPU-only execution for the evaluated concurrent workloads

**Reported measurements:**

up to 2.8x PIM throughput

less than 2.0% CPU performance loss

concurrent LLM, mobile-app, and compute-kernel evaluation

**Limits on the conclusion:**

The evidence is an author preprint abstract; exact platform details, PIM command costs, scheduler overhead, energy impact, workload mix, and comparisons against all relevant PIM schedulers require full-paper verification.

**Source and location**

Evidence tier: High primary preprint. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/abs/2606.30553)

An exact page, section, or table location has not been recorded. Page-level verification remains open.

<span id="paper-isca-2026-program-155"></span>

### DisDP: Disaggregating Compute, Network, and Storage for Model-Sharded Data-Parallel Training

ISCA 2026 · Record: `isca-2026-program-155`

**Problem:**

Model-sharded data-parallel training reduces GPU memory requirements but adds AllGather and ReduceScatter overhead and interference among compute, communication, and optimizer-state storage.

**Mechanism / artifact:**

Fully disaggregated compute/network/storage architecture, SmartNIC and SmartSwitch collective offload, and a SmartSwitch-enhanced parameter server for optimizer-state storage.

**Workload — the work tested:**

Model-sharded LLM training, including a reported 175B model on eight distributed GPUs; the abstract references Llama and DeepSeek-style pretraining workloads.

**Hardware and manufacturing assumptions:**

Multi-GPU distributed training with programmable SmartNIC/SmartSwitch infrastructure and parameter-server storage; topology and failure assumptions require full-paper verification.

**Baseline — the comparison method:**

state-of-the-art distributed training systems

model-sharded data parallelism with conventional GPU-managed collectives

**Reported measurements:**

3.98x improvement on eight GPUs for a 175B model

collective execution time increase of 41% under aggregated compute/network/storage interference

fewer than 10% of GPU SMs occupied by collectives in the motivating analysis

**Limits on the conclusion:**

The evidence is an author preprint abstract; exact baseline systems, network topology, storage cost, parameter-server scaling, failure behavior, and reproduction beyond eight GPUs remain to be verified.

**Source and location**

Evidence tier: High primary preprint. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/abs/2409.00918)

An exact page, section, or table location has not been recorded. Page-level verification remains open.

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
