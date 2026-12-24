# Edge AI and deployment

This subject has 15 records in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [Architecture and accelerators](../themes/architecture-and-accelerators.md)
- [Systems applications and workloads](../themes/systems-applications-and-workloads.md)

## Deployment begins with the device's actual limits

An edge application runs near its user or data source. Its device may have limited memory, power, cooling, and network access. The model must meet an output-quality requirement while sharing those resources with the rest of the application.

The useful measurement is therefore the complete application response under the intended conditions. A fast internal operation can coexist with a slow response if loading, preprocessing, transfers, or scheduling dominate. A short benchmark can also miss the effect of sustained temperature and power limits.

## Memory and response time constrain different choices

Model parameters, intermediate values, and stored execution state all consume memory. Reducing one of these can make a model fit, but may add conversion, recomputation, or transfers. The minimum-memory configuration need not provide the fastest response.

Concurrent applications complicate the choice. Memory available during an isolated test may be unavailable during ordinary use. A deployment result should state what else runs on the device. It should also state whether its resource limits remain satisfied as requests or tasks change.

## On-demand sparsity changes which work is performed

The multi-task sparsity record proposes selecting sparse work according to the requested task. Sparsity permits some values or operations to be omitted under the method's rules. Dynamic selection can avoid unnecessary computation, but must identify the required work and distribute it efficiently. [Recorded evidence](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research2030)

The comparison needs task accuracy, memory, latency, energy, and the overhead of changing tasks or sparse patterns. The captured description provides none of those measurements. It identifies a design approach while leaving its practical deployment benefit unresolved.

<span id="explanation-dac-2026-research2030"></span>

## On-demand multi-task sparsity: a smaller differential set must still produce the same useful task result

An edge platform may serve several models or tasks while sharing limited memory, compute and power. Sparsity can omit weights or operations under a defined approximation. Multi-task serving adds a second problem: the next task may need a different sparse structure. The system then pays for identifying the task and finding reusable state. It also pays for loading missing blocks and reconfiguring execution before the first useful output.

The source proposes decomposing weights into reusable block-granular units. It also proposes aligning sparse structures across tasks to maximize overlap. It proposes dynamically loading only the differential blocks required by the next task. This changes the representation and switching policy. It does not by itself establish that each task retains its accuracy. It also does not establish that the sparse blocks map efficiently to the accelerator. Nor does it establish that the reported switch speed includes storage, DMA, metadata, cache and runtime work.

The first gate is task and sparsity correctness. State the models, tasks, data, quality target, pruning/training method, block size, sparsity ratio, overlap, metadata and unsupported patterns. Compare per-task outputs with a dense or trusted reference. Report quality by task and input condition. Measure block reuse, differential-block size, load balance, dropped work and memory capacity. A small differential set can still produce a poor result if alignment forces irregular kernels or removes task-critical weights.

The second gate is complete switching cost. Measure task identification, metadata lookup, eviction, storage read, DMA, and decompression or format conversion. Also measure cache fill, synchronization, kernel reconfiguration and time to first useful output. Separate cold and warm switches, p50/p95/p99 latency, throughput, energy, peak memory and irregular-kernel utilization. Hold task sequences, inter-arrival times, concurrency, hardware, power mode, runtime and warm-up policy fixed. Compare against dense multi-task, static task-specific pruning, monolithic sparsity and existing methods. Include the cost of constructing and storing aligned sparse representations.

The official description reports over 6.6× average task-switch acceleration on a real-world autonomous-driving platform. It provides no task accuracy, model/task set, sparsity or block conditions, latency distribution, or memory traffic. It also provides no energy, hardware/runtime settings or complete cold-start accounting. The evidence supports reusable block-granular multi-task sparsity, not demonstrated quality-preserving end-to-end edge efficiency or universal switching benefit.

## Speculative decoding changes the sequence of work

Speculative decoding proposes candidate model outputs and then checks whether they can be accepted by a validation procedure. Its potential saving depends on how much useful output is accepted relative to the work spent proposing and checking candidates.

SpecMoE's captured record proposes a self-assisted method for mixture-of-experts models. The description does not establish acceptance rate, the verification rule, output quality, batch size, or complete response time. Those conditions are necessary before treating the method as a faster way to produce equivalent useful outputs. [Recorded evidence](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research257)

An input that causes many proposals to be rejected can have a different execution cost. An input whose proposals are accepted can cost less. A deployment experiment should include both the distribution of that behavior and its effect on slow requests.

<span id="explanation-dac-2026-research257"></span>

## SpecMoE: self-assisted speculation is useful only when accepted tokens preserve the target model

Speculative decoding proposes several future tokens with a cheaper draft path, then uses the target model to verify them. Accepted tokens can reduce the number of sequential target steps. Rejected proposals still consume draft and verification work and may require rollback. For an MoE target, expert routing and memory movement are part of both paths. A proposal count is therefore not the same as useful throughput.

SpecMoE is described as a memory-efficient MoE inference system using self-assisted speculative decoding without additional model training. The captured description does not specify whether the draft is a reduced expert path or a previous-layer/self model. It also does not specify whether it is a tree or a different token schedule. It also does not specify how target verification, acceptance, rollback, sampling and MoE routing are implemented. The claimed mechanism changes how candidate tokens are generated and checked. It does not by itself establish exact target-model semantics or quality preservation.

The first gate is acceptance and output fidelity. Define draft construction, target verification, acceptance/rejection, rollback, EOS, temperature/sampling and expert routing. Compare token distributions, logits, perplexity, task quality and rare-token behavior with standard autoregressive MoE decoding. Report proposed, accepted and rejected tokens per step, and target evaluations. Also report acceptance rate by position and workload. State whether the result is exact or an explicitly bounded approximation. A throughput gain with changed sampling semantics is not an equivalent inference result.

The second gate is complete serving cost. Measure draft work, verification, expert loads, cache reuse, and memory/interconnect bytes. Also measure GPU/CPU utilization, synchronization, and batch/concurrency effects. Measure p50/p95/p99 latency, energy, cold/warm behavior and time to first token. Compare standard autoregressive decoding, external draft-model speculation and CPU-offloaded MoE. Use the same model, top-k routing, precision, context/generation lengths, batch, quality target, hardware and memory boundary. Include proposal, rejection, rollback and runtime scheduling overhead even though no additional model training is required.

The official description claims no additional training, up to 4.30× throughput and reduced memory/interconnect bandwidth requirements on memory-constrained systems. It provides no acceptance rate, model/trace conditions, quality definition, batch scaling, latency, energy, token/byte accounting or baseline boundary. The evidence supports self-assisted speculative MoE decoding, not demonstrated exact or quality-preserving end-to-end serving or universal throughput benefit.

## Processor-specific tuning needs an explicit hardware account

Inferweave's captured description concerns an inference stack for the MT-3000 processor. A software stack can arrange operations, memory use, and data movement to suit a particular device. That is a meaningful contribution when the resulting application improvement is measured under known conditions. [Recorded evidence](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research1466)

The present record does not establish model configuration, throughput, response time, energy, memory, or reproducible settings. It cannot yet show whether the benefit comes from the proposed software, a device-specific feature, or a different comparison setup.

<span id="explanation-dac-2026-research1466"></span>

## InferWeave: regulating shared memory traffic can improve HUMA inference only if the model and total serving path remain equivalent

In a heterogeneous unified-memory architecture (HUMA), host and device compute units can access shared DRAM. That removes some explicit-copy boundaries, but it also makes operators compete for the same bandwidth. LLM inference alternates between phases and operators with different compute, tensor sizes and reuse. A static placement can leave one unit idle while another saturates DRAM. The relevant result is therefore not just kernel speed, but tokens produced under a complete memory, synchronization and quality boundary.

InferWeave is described as two coordinated mechanisms. An offline planner jointly chooses operator placement and data staging while treating DRAM bandwidth as a first-class constraint. A runtime bandwidth-aware asynchronous pipeline scheduler enforces the plan by regulating access rates. It also allows host/device work to overlap without blocking. This changes the placement and memory schedule. It does not automatically define how dependencies, tensor ownership, reductions, unsupported operators or plan changes are handled.

The first gate is execution equivalence. Specify supported operators, tensor layouts, precision, host/device ownership, staging lifetime, asynchronous dependencies, reduction order, synchronization and fallback paths. Compare logits, perplexity and task outputs with a trusted reference. Do so across prompt/context lengths, prefill and decode, batch/concurrency, sampling settings and model sizes. A schedule that lowers DRAM contention is not an equivalent inference result if it changes an output. The same holds if it silently falls back to a different kernel.

The second gate is bandwidth and total-cost accounting. Instrument DRAM bytes, channel utilization, queue depth, stalled cycles, and operator placement. Also instrument overlap, host/device transfers, staging memory, planner cost, runtime control, synchronization and throttling. Report tokens/s, time to first token, inter-token latency, p50/p95/p99 latency, energy and peak memory. Report them separately for warm steady state and cold start. Include plan generation, compilation, model loading, warm-up and background contention when claiming deployment benefit. Offline work may be amortized only over a stated number of requests.

The third gate is baseline and transfer validity. Compare FlexGen, llama2.c, GPU-centric static placement and untuned MT-3000 execution. Use the same LLaMA/GPT versions, precision, prompt/generation workload, batch, memory capacity, DRAM/interconnect, libraries, quality target and end-to-end boundary. Test different model sizes, sequence lengths, decode concurrency and DRAM pressure. Then repeat on another HUMA processor, or clearly limit the claim to MT-3000. A processor-specific schedule can be valuable without being portable.

The official description reports LLaMA/GPT evaluation on MT-3000 and up to 2.3× higher throughput than FlexGen and llama2.c. It does not expose absolute tokens/s, model/precision conditions, latency, energy, and DRAM profile. It also does not expose memory footprint, planning cost, model quality or cross-processor transfer. The evidence supports bandwidth-aware HUMA LLM scheduling, not demonstrated universal end-to-end inference improvement.

<span id="explanation-dac-2026-research2271"></span>

## PeFoo-L: reducing optimizer state is not the same as preserving the fine-tuning trajectory

Backpropagation stores activations and computes gradients through the model. Its memory cost therefore grows with model depth, sequence length, batch and the set of trainable parameters. A forward-only optimizer avoids the backward graph by estimating how parameter changes affect the objective through additional forward evaluations. That can fit a tighter memory budget, but it changes the estimator, query count and optimization noise.

PeFoo adds a preconditioning strategy to the forward-only paradigm to address slow or unstable convergence. PeFoo-L then restricts preconditioner storage and weight updates to one layer per iteration, reducing live state and data traffic. The restriction is a systems mechanism as well as an optimization choice. It changes which parameters are current and how often layers are updated. It also changes what state must move between memory and compute. It does not establish that the resulting update is equivalent to backpropagation. It also does not establish that fewer bytes produce the same final task quality.

The first gate is objective and update fidelity. Define the forward-only perturbation/query estimator, preconditioner, randomization, layer-selection schedule, update rule, precision, objective noise and stopping condition. Compare update direction or loss response with backpropagation where measurable. Plot loss/task quality against forward queries, wall time, data passes and energy. Iteration count alone is not a fair budget when one iteration uses several forward evaluations or different amounts of data.

The second gate is layer-state accounting. Report which layers are updated, order and frequency, and parameter and preconditioner residency. Also report stale-state behavior, optimizer/checkpoint state, reload cost, bytes moved and peak memory. Test model sizes, sequence lengths, trainable subsets, batch sizes and tasks with the same quality target and query/data budget. A single-layer update can reduce traffic while starving some layers or producing a slower, less stable trajectory. Measure layer coverage and sensitivity rather than assuming uniform progress.

The third gate is actual edge feasibility. State the processor/accelerator, memory capacity and bandwidth, precision, storage, thermal/power mode, runtime and data placement. Include model loading, forward queries, preconditioner construction, layer swaps, and checkpointing. Also include communication, idle power and recovery in end-to-end adaptation time and energy. Compare backpropagation and an unpreconditioned forward-only optimizer such as MeZO. Also compare PeFoo without the single-layer restriction, and PeFoo-L. Match model initialization, data, quality, hardware and query/update boundary. Evaluate whether the adapted model's downstream quality is acceptable, not only whether it fits in memory.

The official description claims that PeFoo addresses slow/unstable forward-only convergence. It also claims that PeFoo-L reduces preconditioner memory and data traffic. It does so by restricting storage and updates to one layer per iteration. It provides no convergence curves, query count, final task quality, memory footprint, bandwidth, latency, energy or edge-device result. The evidence supports preconditioned forward-only edge fine-tuning as an optimization direction. It does not show gradient-equivalent training, competitive task quality or feasible end-to-end edge adaptation.

<span id="explanation-dac-2026-research3067"></span>

### Scale-Gest: model-space synthesis is a search problem, and runtime selection is a control decision

### What a gesture detector has to decide

Gesture detection maps sensor observations to a gesture label or event. A detector can be made smaller or faster by changing its architecture. A single model may still not be best for every device state, input condition, or resource budget. The deployment problem is therefore not only to train one accurate model. It is to provide a set of models and decide which one should run when.

Model-space synthesis means constructing candidate detector models with different accuracy, memory, compute, or latency properties. The record does not specify whether synthesis changes layers, widths, precision, input resolution, or another model parameter. That missing detail matters. Each choice changes both the measured quality and the hardware work needed to produce an answer.

### What runtime selection changes

Runtime selection adds a policy that chooses among candidate models using current context. Context could include available memory, battery or thermal state, sensor conditions, required response time, or recent classification difficulty. The captured description does not state which signals are used. The policy is part of the deployed system. It consumes time and memory and can change behavior between requests. It must itself be evaluated.

Selecting a smaller model can reduce compute while lowering gesture accuracy. Selecting a larger model can improve quality while increasing response time or energy. A useful selector must satisfy the application's quality constraint, not merely choose the cheapest model. If the device state changes during execution, the measurement must state whether the selected model can be changed safely. It must also state whether switching requires loading weights or rebuilding execution state.

### What the record establishes and what it does not

The official description establishes a proposal combining scalable model-space synthesis with runtime model selection for on-device gesture detection. It does not provide accuracy, latency, energy, memory, switching overhead, or results across devices and gesture conditions. It therefore supports a mechanism-level explanation, not a measured claim that Scale-Gest improves deployment.

The right comparison is a fixed detector under the same model-quality target, input stream, device and thermal condition. Report the candidate set, selector inputs, selection time, and model-loading cost. Also report peak memory, energy per decision, average and tail latency, and gesture accuracy for each operating point. Test changes in gesture speed, background, sensor quality, device load, battery state and temperature. Without those conditions, “scalable” describes the design space and “runtime selection” describes the control mechanism. Neither term establishes robust deployment benefit.

The [Scale-Gest](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research3067) record describes model-space synthesis and runtime selection for on-device gesture detection. The detailed explanation above separates candidate construction from runtime policy. It states the resource/quality tradeoff and identifies switching and selector costs. It preserves the official-description evidence boundary.

<span id="explanation-dac-2026-research293"></span>

### SkiST: memory-efficient SNN fine-tuning must preserve time-dependent state

### Why spiking-network fine-tuning has a different memory problem

A spiking neural network processes an input over time. A neuron does not usually produce its output from only the current input. It maintains a state that changes with incoming spikes. It may emit a spike when the state satisfies a rule. Fine-tuning changes parameters so the network adapts to a task while this temporal behavior remains useful.

Backpropagation-through-time stores or reconstructs information from multiple time steps so that a later loss can influence earlier parameter updates. The memory cost is therefore related to the number of time steps, layers, stored activations and temporal state. It is not related only to the number of parameters. Removing stored state can reduce memory but can also change the gradient calculation or the network's temporal behavior.

### What spatio-temporal adaptation is trying to change

The captured record describes SkiST as a memory-efficient fine-tuning method using spatio-temporal adaptation. “Spatial” concerns the network's units or connections at a given time; “temporal” concerns how state and activity evolve across time. A method with both components is attempting to reduce the information retained or processed during adaptation. It must still preserve the information needed to learn from sequences.

The official description does not specify which state is stored or which state is recomputed. It does not specify whether time steps are skipped or grouped. It does not specify how gradients are approximated, or whether the method changes the forward inference path. Those details decide whether the method reduces peak memory, total memory traffic, or update cost. They also decide whether it reduces only the bookkeeping used by the training algorithm.

### What must remain equal in the comparison

Comparing SkiST with ordinary backpropagation-through-time requires the same SNN architecture, time horizon, input encoding, and task. It also requires the same precision, optimizer budget and target quality. Report peak memory during forward and update phases separately. A method can lower one peak while increasing total traffic or storing another form of state. Also report convergence steps, wall-clock training time, energy, final accuracy and any change in inference latency or spike activity.

The card's phrase “static SNN adaptation” is not enough to establish what baseline was used. A static model may mean fixed parameters, a non-temporal update rule, or a fixed sparse structure; these are different comparisons. The evaluation must define the baseline. It must also show whether the adapted network retains temporal accuracy on sequences that differ from the fine-tuning data.

### What the record establishes and where it stops

The official description establishes a proposal for memory-efficient SNN fine-tuning using spatio-temporal adaptation. It does not report accuracy, memory, energy, convergence, latency or task results. It also does not establish whether reduced training memory transfers to an edge device. It does not establish whether temporal state remains stable. It does not establish whether the method changes the deployed detector.

The [SkiST](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research293) record is therefore evidence of a named method and intended problem, not a measured edge-training result. The detailed explanation above defines the temporal memory source and separates stored state from parameter count. It identifies the missing algorithmic details. It states the conditions required for a fair comparison.

<span id="explanation-dac-2026-research239"></span>

### Edgesc: stochastic arithmetic trades deterministic precision for a statistical representation

### What edge detection computes

An edge detector identifies locations where image intensity changes. A conventional detector represents each pixel and intermediate value with a fixed numerical format. It applies filters or comparisons and produces an edge map. The output is useful only if the detector preserves the boundaries that matter for the image task.

Stochastic computing represents a numerical value through a bitstream. The value is encoded by a property such as the fraction of bits that are one. Arithmetic can then be implemented with simple logic. The result is an estimate whose error depends on bitstream length, correlation and the encoding scheme. A longer stream can reduce random estimation error while increasing time, switching and storage cost.

### What a universal stochastic architecture must cover

Edgesc is described as a universal stochastic-computing architecture for edge detection. “Universal” means the same architecture is intended to support more than one edge-detection situation; it does not by itself establish support for every sensor, image distribution, precision or filter. The architecture must define how pixels become stochastic streams and how streams are combined. It must define how intermediate values are represented. It must also define how the final stream becomes a binary edge decision.

The main design tension is direct. Simple stochastic logic can reduce circuit complexity or make approximate arithmetic easier to implement. The detector then pays for stream generation, stream length, correlation control and statistical variation. If two input streams are correlated, an operation that assumes independence can produce a biased result. If the stream is too short, the edge decision can move because of representation noise rather than an image change.

### What must be measured

Compare the same edge detector and image set at matched output quality. Report precision-recall or another defined edge-quality metric, and false positives and false negatives. Also report bitstream length, input correlation, thresholding rule, latency, area, energy and power. State whether the comparison includes random-number generation, stream conversion, buffering and output decision logic. Test different image noise levels, contrast levels, sensor sources and operating temperatures if the claim concerns edge deployment.

The fixed-point baseline must use the same filter, threshold and quality target. A stochastic design that uses less arithmetic area but needs longer streams can have lower area and higher latency. A design that lowers power per operation can still consume more total energy per image. These quantities cannot be collapsed into a single “efficient” claim without their denominators and measurement boundary.

### What the record establishes and where it stops

The official description establishes a proposed universal stochastic-computing architecture for efficient edge detection. It does not report detection quality, bitstream length, area, power, latency or sensor results. It therefore does not establish that stochastic variability is controlled. It does not establish that the architecture is universal in the strong sense. It does not establish that it improves a complete embedded vision workload.

The [Edgesc](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research239) record is evidence of a named architecture and target application. The detailed explanation above defines stochastic numerical representation and identifies stream length and correlation as correctness conditions. It separates per-operation cost from per-image cost. It preserves the official-description evidence boundary.

<span id="explanation-dac-2026-research124"></span>

### FlashFPS: farthest-point sampling keeps a coverage rule while trying to remove repeated distance work

### What farthest-point sampling does

Given a point cloud and a requested sample count, farthest-point sampling chooses a smaller set of points. The set is intended to cover the geometry. A basic procedure chooses an initial point and computes each unselected point's distance to the selected set. It then repeatedly chooses the point whose distance is largest. After a point is selected, each remaining point only needs one comparison. Its distance to the new point is compared with its previous distance to the selected set. Its maintained value is the minimum distance to any selected point.

The max-min rule matters. A point is preferred when it is far from the points already selected. The sample therefore tends to spread over the cloud rather than follow local density alone. It is not the same objective as random sampling. Random sampling may be useful as a baseline. It does not preserve the same coverage rule and can miss small or sparse regions.

### Where the cost comes from

For (N) input points and (K) selected points, a direct implementation performs distance updates. Each selection updates the distances of many of the (N) points. It also stores coordinates and a current minimum-distance value for each candidate. Large point clouds make both distance arithmetic and memory traffic expensive. This is especially so when the sample is consumed by a later 3D detector or registration stage.

FlashFPS is described as using pruning and caching. Caching can reuse distances or intermediate candidate information rather than recomputing it. Pruning can avoid evaluating candidates that cannot become the farthest point under a bound. Both mechanisms are safe only when their reuse or bound preserves the required selection rule. They are also safe when the method explicitly accepts an approximation. A stale cached distance or an unsafe bound can change which point is selected and therefore change the geometric coverage.

### What an efficiency claim must preserve

The comparison must state the point-cloud size, dimension, sample count, initial-point rule, and distance metric. It must also state the pruning rule, cache size and whether the result is exact or approximate. Report total runtime, distance evaluations, peak memory, bandwidth, energy and the effect of parallel execution. If pruning changes the selected points, report geometric coverage or distance-to-sample error, not only runtime.

Downstream accuracy must be measured with the same sampled points supplied to the same 3D model. The preprocessing and training or inference condition must also be the same. A sampler can run faster while losing a thin object. It can also lose a distant cluster or a low-density region that matters to detection. Conversely, a small sampling error may have no task effect for one workload and a large effect for another. The sampling metric and downstream metric answer different questions.

### What the record establishes and where it stops

The official description establishes a pruning-and-caching proposal for efficient farthest-point sampling on large point clouds. It does not report runtime, memory, distance error or downstream accuracy. It also does not establish whether the method is exact, approximate, or validated across nonuniform clouds.

The [FlashFPS](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research124) record is therefore evidence of a named sampling mechanism, not a measured point-cloud deployment result. The detailed explanation above defines the max-min state and explains where direct cost comes from. It identifies correctness risks in pruning and caching. It separates sampler efficiency from downstream perception quality.

<span id="explanation-dac-2026-research1691"></span>

### Always-on visual wakeup: the detector must spend almost no power before an interaction exists

### What a visual wakeup subsystem does

An always-on interaction system cannot keep the full vision pipeline running at its ordinary power cost. This holds while the system waits for an event. A wakeup subsystem observes a sensor stream and extracts enough information to detect a target event. It activates a larger processor when the event is likely. The subsystem is a gate before the main computation, not the complete visual application.

Its decision has two main error types. A false negative misses a real interaction and leaves the main system asleep. A false positive wakes the larger system when no useful interaction exists, consuming extra energy and possibly interrupting the user. The acceptable balance depends on event frequency, response-time requirement and the energy cost after wakeup.

### Why the sub-milliwatt boundary is not a complete system result

The title reports a sub-mW target for the visual wakeup accelerator. The captured record does not state whether this is sensor power, accelerator power, or average power. It also does not state whether it is active power or total always-on subsystem power. It also does not state the duty cycle, frame rate, sensor interface, memory, clock, or process. It also does not state whether wakeup and downstream processing are included.

Average energy per hour depends on more than the detector's active power. If the detector runs continuously, its power is paid continuously. If it wakes periodically, the sampling interval changes miss probability and latency. If it wakes a larger vision pipeline, the event rate and false-positive rate determine the downstream energy. A low-power front end can therefore increase total energy if it generates too many false wakeups.

### What must be measured for an always-on claim

Report sensor input rate, resolution, detector active and idle power, duty cycle, memory and process. Also report true-positive rate, false-positive rate, false-negative rate and detection latency. Measure energy per unit time at several event rates and scene conditions, including long idle periods. Include the sensor interface, clocking, buffering, wakeup signal and the powered system that runs after a positive decision.

Compare against always-on CPU vision and sensor-triggered wakeup at the same event-detection quality and response-time target. A sensor trigger is not an equivalent baseline if it has less visual information or a different miss rate. Report the operating point rather than only a thresholded accuracy number. Moving the threshold changes both missed interactions and unnecessary wakeups.

### What the record establishes and where it stops

The official description establishes a visual wakeup accelerator subsystem intended for sub-milliwatt smart-glasses operation. It does not establish the measured power boundary, detection quality, latency, duty cycle, scene distribution or end-to-end energy. It therefore supports the design target, not a verified always-on deployment result.

The [Towards Always-on Interaction](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research1691) record is evidence of a named wakeup subsystem and application. The detailed explanation above separates front-end power from complete-system energy. It defines false-wakeup consequences. It states the measurements required to evaluate an always-on claim.

<span id="explanation-dac-2026-research1900"></span>

### KERV: speculative decoding for an embodied controller must preserve action validity, not only token throughput

### What a VLA control loop produces

An embodied vision-language-action model receives observations and instructions and produces actions or an action sequence for a robot. The action output is consumed by a control loop with a timing budget. A result that arrives after the robot has moved can be less useful. The same holds after the observation is stale. This is so even if the model produced the same textual or numerical action.

Speculative decoding uses a faster draft process to propose several next outputs and a target process to verify them. Accepted proposals can reduce the number of expensive target-model steps. Rejected proposals still consume draft work and verification work. The system must preserve the target model's defined output rule if it claims equivalent generation.

### What kinematic rectification can mean

Kinematics describes how a robot's configuration and motion variables constrain feasible movement. A kinematic-rectification method may modify, filter or rank proposed action sequences using those constraints before they are used or verified. The captured description does not state where rectification occurs. It could occur in the draft model, the verifier, a post-processing stage, or the controller.

That location changes the claim. Rectifying a proposal can reject physically inconsistent actions. It can also add computation or alter the proposal distribution. It can cause the accepted action to differ from the target model's unrectified output. A valid evaluation must define the objective. It may be exact model-output preservation, higher task success, lower control latency, or some combination.

### Why language-model acceptance is not enough

Token acceptance rate measures how much draft output the target process accepts under a specified verification rule. It does not by itself measure action quality, control-loop delay, trajectory smoothness, collision avoidance, task completion or energy. A sequence can have high acceptance while arriving too slowly. It can have low acceptance while still completing a task if the rectifier produces useful actions.

Measure observation-to-action latency, action age at execution, and accepted action rate. Also measure target and draft compute, rectification cost, control frequency, task success and failure modes. Test changing scenes, instruction lengths, robot configurations, motion speeds and disturbances. If the robot is physical, report the simulator or robot boundary. Do not treat an offline trajectory score as robot-in-loop validation.

### What the record establishes and where it stops

The official description establishes a kinematic-rectified speculative-decoding proposal for embodied VLA models. It does not report token acceptance, control latency, task success, safety or energy. It also does not define where rectification occurs or how physical constraints are enforced.

The [KERV](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research1900) record is therefore evidence of a named inference approach, not a verified real-time robot result. The detailed explanation above separates draft/target computation, kinematic feasibility, control-loop timing and task outcomes, and preserves the official-description evidence boundary.

<span id="explanation-dac-2026-research1960"></span>

### HyperLiDAR: post-deployment adaptation must identify what changed and what evidence updates the segmenter

### What LiDAR segmentation produces

LiDAR segmentation assigns a class or label to points or regions in a three-dimensional scan. The scan distribution can change after deployment. Causes include weather, lighting interactions with surfaces, sensor calibration, mounting, traffic, geography, object frequency or the operating device. A model that worked on its training distribution can become less accurate. This happens when the relationship between scan features and labels changes.

Post-deployment adaptation is an update made after the system is operating. It may change a classifier, a representation, a threshold or a small set of stored prototypes. The update requires some evidence about the new environment. That evidence can be labeled examples, weak signals, repeated observations, or confidence statistics. It can also be an assumption that the environment has a particular structure. “Adaptive” does not mean that labels, memory or compute are unnecessary.

### What hyperdimensional computing represents

Hyperdimensional computing represents information with high-dimensional vectors and combines those vectors using defined operations. A class can be represented by a prototype built from encoded features. A new point or local pattern can be compared with prototypes. The closest or most compatible prototype determines the label. The exact encoding, dimension, similarity measure, update rule and hardware representation determine the memory, arithmetic and adaptation behavior.

The representation can make some updates simple, such as adding evidence to a prototype. Simple updates do not establish correct adaptation. If new observations are unlabeled, an update needs a rule for deciding which class or prototype they support. If observations are mislabeled or the environment contains a new class, online updates can reinforce an error. They can also erase useful earlier information. Adaptation therefore needs a drift trigger, update scope, protection against forgetting, and a way to measure whether performance improved.

### What the comparison must hold constant

Compare HyperLiDAR with a fixed segmentation model and a conventional online-adaptation method on the same sequence of environmental changes. Report labeled and unlabeled data available after deployment, update frequency, adaptation time, and memory written. Also report energy, point throughput and the time between drift and recovery. Measure segmentation quality before adaptation, during drift, after adaptation and on a held-out environment.

Separate the cost of inference from the cost of updating. A method can use little arithmetic per point while spending substantial energy collecting evidence or rebuilding prototypes. Report class-wise quality and rare-object performance, because an aggregate score can hide degradation on classes that determine safety or utility. State whether the sensor and calibration remain fixed; otherwise sensor change and model adaptation are confounded.

### What the record establishes and where it stops

The official description establishes an adaptive hyperdimensional-computing approach for post-deployment LiDAR segmentation. It does not report segmentation accuracy, adaptation time, energy, memory or drift results. It also does not specify the evidence or labels used for adaptation. It therefore supports a mechanism proposal, not a demonstrated post-deployment improvement.

The [HyperLiDAR](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research1960) record is evidence of a named adaptive segmentation direction. The detailed explanation above defines the deployment-shift problem and states what hyperdimensional representation contributes. It identifies online-update failure modes. It preserves the official-description evidence boundary.

<span id="explanation-dac-2026-research2058"></span>

### SharedKD: dynamic student discovery chooses a detector capacity during training, but the choice must still be validated on the target distribution

### What knowledge distillation changes

A large 3D detector can serve as a teacher and a smaller detector can serve as a student. The student is trained not only against ground-truth labels. It is also trained to reproduce information from the teacher, such as class scores, box predictions or intermediate features. This can transfer useful behavior while reducing the computation or memory needed by the deployed model.

The teacher and student have different roles. A teacher may be expensive but provide a training signal. The student is the model that must meet the deployment budget. A smaller student is not automatically better. Removing capacity can reduce localization or rare-object quality. Keeping extra branches can preserve training cost or inference cost.

### What dynamic student discovery is deciding

SharedKD is described as gradient-guided dynamic student discovery inside a single 3D object detector. The phrase suggests that gradient information is used to choose or adjust a student configuration. It suggests this rather than committing to one fixed student before training. The captured description does not specify whether the choice changes depth, width, resolution, precision, branches, features, or another structural property.

A gradient measures how a selected loss changes locally when a parameter or choice changes. It can identify which direction reduces that loss under the current batch and training state. It does not by itself prove that a discovered student will perform well on future scenes. It also does not prove this for different sensors, rare objects, or a different compute budget. A dynamic choice can also add search, memory and control overhead during training.

### What must be kept separate in the evaluation

Measure student discovery cost separately from the final student's inference cost. Report the candidate space, gradient signal, selection frequency, training memory, and training time. Also report the number of evaluated students and whether discarded candidates require computation. For the deployed student, report parameter and activation memory, latency, energy, throughput and detector quality at matched hardware settings.

Use the same point-cloud preprocessing, sensor configuration, coordinate system, training data and evaluation split. Use them when comparing fixed distillation, dynamic discovery and the full-size detector. Then test held-out sensors, weather, density, range, object sizes and class imbalance. Report class-wise detection and localization quality, because a lower average cost can hide loss on small or rare objects.

### What the record establishes and where it stops

The official description establishes a gradient-guided dynamic student-discovery proposal for 3D detection distillation. It does not report detection accuracy, latency, memory, energy, discovery overhead or the selected-student behavior. It also does not establish whether the discovered student remains effective under sensor or training-distribution changes.

The [SharedKD](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research2058) record is evidence of a named distillation mechanism, not a measured deployment result. The detailed explanation above separates teacher signals from deployed computation. It separates local gradient guidance from generalization. It separates discovery overhead from inference cost, and average detector quality from rare-object behavior.

<span id="explanation-dac-2026-research2372"></span>

### TsetlinWiSARD: on-chip learning changes stored discrete state in response to feedback

### What a weightless neural network stores

A conventional neural network stores numeric weights and updates those weights during training. A weightless or rule-based network can instead store discrete states, Boolean decisions, lookup contents or clause configurations. Its computation may be built from input literals and logical combinations rather than multiply-accumulate operations.

The absence of numeric weights does not mean the model has no state. The state determines which input conditions contribute to a class decision and how strongly or often those conditions are selected. Training changes that state based on examples and feedback. The memory representation, update rate and initialization therefore determine both learning behavior and hardware cost.

### What Tsetlin automata contribute

A Tsetlin automaton is a finite-state decision process. It chooses between actions such as including or excluding a literal in a rule. Feedback moves its state toward one choice or the other. A collection of automata can form clauses, and clauses can vote for classes. This provides a hardware-friendly learning rule using discrete state transitions. The result depends on feedback probabilities, state depth, clause count, input encoding and task structure.

The captured record calls the artifact TsetlinWiSARD and describes on-chip Tsetlin-automata training on an FPGA. It does not specify how the WiSARD and Tsetlin components are combined, or whether updates are supervised. It also does not specify how state is initialized, or how the training schedule maps to FPGA memory and logic. Those details are necessary to understand what is learned and what the FPGA actually executes.

### What “on-chip training” includes

On-chip training means that some learning update occurs using hardware resources on the FPGA while the device is operating. It does not automatically mean that the entire training pipeline is self-contained. Data acquisition, labels, loss or feedback generation, and update storage may still occur outside the chip. So may host transfers, reconfiguration, initialization and checkpointing.

A valid comparison must state what it compares. It may be the same model after offline training, a conventional FPGA training engine, or the complete training-and-deployment workflow. Report accuracy over time, convergence examples, update throughput, and logic and memory use. Also report clock frequency, latency, energy per update, initialization cost and the effect of limited precision or discrete state. Test both stationary and changing data, because a rule system can fit one task while adapting poorly to another.

### What the record establishes and where it stops

The official description establishes an FPGA implementation of on-chip Tsetlin-automata training for a weightless neural network. It does not report accuracy, convergence, FPGA resources, latency, energy or datasets. It also does not define the TsetlinWiSARD state or update path in the captured evidence.

The [TsetlinWiSARD](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research2372) record is therefore evidence of a hardware-learning direction, not a demonstrated on-device training result. The detailed explanation above separates discrete model state from “no weights.” It separates automaton feedback from general learning quality. It separates on-chip updates from a complete self-contained training workflow.

<span id="explanation-dac-2026-research920"></span>

### Adaptive spiking detection: event-driven execution and adaptation are separate sources of behavior

### What a spiking detector processes

A frame-based detector receives an image at a defined frame rate and runs a fixed computation for that frame. A spiking detector receives events or spike trains over time. A neuron accumulates state and emits a spike when its state meets a threshold or another firing rule. Later layers process those spikes. Work and timing therefore depend on event arrivals rather than only on a fixed frame count.

Event-driven execution can avoid work when little changes in the scene. It can also produce more events when motion, sensor noise or illumination changes. Its latency is tied to the information needed for a decision and the time over which events arrive. “Real-time” therefore requires a deadline and an input timing condition; it is not established by saying that the model uses spikes.

### What adaptive means in this detector

Adaptation changes a model or its neuron behavior as scene conditions change. Possible targets include firing thresholds, membrane time constants, synaptic state, routing, precision or a learned classifier. The captured description does not identify the target or the update signal. The update may occur during inference, between sequences, or during a separate training phase. These have different memory, latency and stability costs.

An adaptive threshold can reduce unnecessary spikes under one event rate and miss weak signals under another. An adaptive state can respond to a new scene while retaining stale information from the old scene. The method therefore needs a defined adaptation trigger, update time, protected state, reset behavior and evaluation sequence. Adaptation is not automatically generalization.

### How to compare frame and spike systems fairly

Use the same camera or event-sensor information, target classes, annotation timing and detection quality requirement. Report event rate, frame rate if a frame conversion is used, and observation-to-decision latency. Also report deadline attainment, energy per decision, peak memory, spike count and accelerator utilization. Separate sensor and conversion cost from detector cost.

Compare a static SNN and a frame-based detector at matched quality and response deadline. Test static scenes, fast motion, changing illumination, sensor noise, crowded scenes and event-rate bursts. Report missed and duplicate detections, small-object quality and tail latency. Average latency can hide frames or events that miss the control deadline.

### What the record establishes and where it stops

The official description establishes an adaptive spiking-neural-network direction for real-time multi-object detection. It does not report detection accuracy, latency, energy, event rate or hardware results. It also does not specify the adaptive state or update schedule. It therefore supports a mechanism proposal, not a verified real-time or energy advantage.

The [Adaptive Spiking Neural Networks](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research920) record is evidence of a named detector direction. The detailed explanation above separates event-driven execution from adaptation. It defines the timing and event-rate dependencies. It states the measurements needed to compare it with frame-based and static-spiking baselines.

<span id="explanation-dac-2026-research952"></span>

### DeltaSight: redundancy elimination is safe only when later stages retain the information they need

### What a video AIoT pipeline does

A video AIoT system moves camera data through several stages. A stage may decode or resize frames, detect objects, track them, classify regions, estimate motion, or make a final decision. Each stage consumes data and produces an intermediate representation. The system pays for sensor input, memory movement, communication, computation and storage at each boundary.

Redundancy can appear across time, such as nearly unchanged regions in adjacent frames. It can also appear across stages, such as one stage recomputing information another stage already produced. Removing repeated work can lower bandwidth or energy. This holds only if the information removed is not needed by a later stage. The remaining representation must also preserve the final task's required quality.

### What “cross-stage consistent” has to mean

Independent stage processing lets each stage choose its own input and compression rule. Cross-stage consistency means that a decision to omit, reuse or transform data is coordinated with the stages that consume it. The system must know what representation a later stage receives and how long it remains valid. It must also know what happens when a later stage needs a detail that was omitted earlier.

For example, reusing a previous region can reduce transfer and inference work while an object remains stable. It can also miss a small motion, an occlusion or a new object if the reuse condition is too permissive. A stage-local similarity score is not sufficient. The downstream classifier may be sensitive to a feature that the upstream stage discarded. The elimination rule therefore needs a validity condition, a refresh trigger and a fallback path.

### Why stage-local savings do not establish end-to-end benefit

Report the complete camera-to-decision path. A method can reduce transmitted pixels while increasing metadata, consistency checks, cache storage, refresh traffic or synchronization. It can reduce one model's inference while increasing the next model's input preparation. The energy boundary must include the camera, sensor interface, memory, links, accelerators and control logic that enforce reuse.

Measure task accuracy and missed-event behavior under static scenes, camera motion, object motion, and occlusion. Also measure them under lighting change, scene cuts and bursty activity. Report bandwidth, bytes transferred, stage latency, end-to-end latency, and peak memory. Also report energy per frame or decision, refresh rate and the fraction of data reused. Compare with independent stage processing and full-frame processing under the same quality and deadline target.

### What the record establishes and where it stops

The official description establishes a cross-stage consistent redundancy-elimination architecture for video AIoT systems. It does not report accuracy, bandwidth, latency, energy, memory or deployment results. It also does not specify the validity condition or fallback behavior for discarded data. It therefore supports a systems direction, not a measured end-to-end efficiency claim.

The [DeltaSight](../observed-subthemes/edge-ai-and-deployment.md#paper-dac-2026-research952) record is evidence of a named pipeline-optimization approach. The detailed explanation above defines cross-stage information dependencies and identifies refresh and fallback requirements. It separates stage-local savings from complete-path cost. It preserves the official-description evidence boundary.

## How to measure a deployable improvement

State the device, software versions, input distribution, model, precision, and output-quality target. Measure the complete request from input arrival to usable output. Report model loading and setup separately, then include them when the application must pay them for each run.

Test sustained operation, competing tasks, and changing input sizes. Include peak memory, energy per request, average response time, and unusually slow requests. A method that meets the requirement only under isolated or short-run conditions needs that boundary retained.

The research connection is adaptation to constrained devices. The papers change different parts of the computation. They therefore require separate comparisons. Only then can their results be combined into a deployment recommendation or a long-term claim.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2026-research2030"></span>

### On-Demand Multi-Task Sparsity for Efficient Large-Model Deployment on Edge Devices

DAC 2026 · Record: `dac-2026-research2030`

[Read the step-by-step explanation](#explanation-dac-2026-research2030)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the on-demand multi-task sparsity treatment into a paper-level reading; separates reusable block-granular weight storage and task-switch policy from task quality, sparse-kernel utilization, differential loading, cold-start accounting, memory capacity and real edge-platform validation, while preserving the reported over-6.6x switching claim.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Edge platforms may serve several large-model tasks while facing limited memory, power and compute; independently optimized sparse models can repeat parameter transfers and pay a cold-start cost when the task changes.

**Mechanism / artifact:**

On-demand multi-task sparsity framework that decomposes weights into reusable block-granular units, aligns sparse structures across tasks to maximize overlap, and dynamically loads only the differential blocks required by the next task; block size, sparsity pattern construction, task-switch policy, metadata, cache capacity, loader and sparse-kernel implementation are unspecified.

**Workload — the work tested:**

Multi-task large-model inference on a real-world autonomous-driving platform with changing task requests; models, tasks, input distribution, task sequence/inter-arrival process, accuracy targets, block counts, sparsity ratios, memory capacity, batch/concurrency and baseline software are unspecified.

**Hardware and manufacturing assumptions:**

Edge accelerator supporting dynamic sparse execution and differential block loading; processor, memory hierarchy, storage, interconnect, sparse arithmetic support, DMA/loader, operating system/runtime, clocks, power mode, thermal state and measurement instruments are unspecified.

**Baseline — the comparison method:**

Dense multi-task model

Static task-specific pruning

Monolithic multi-task sparsity

Existing sparsity methods

Same tasks, model quality, task sequence, block size, sparsity budget, memory capacity, loader/runtime, hardware, warm-up and latency/energy boundary are unspecified

**Reported measurements:**

The official description reports that dynamically loading a small differential block set mitigates cold-start latency and accelerates task switching by over 6.6× on average versus existing sparsity methods on a real-world autonomous-driving platform; it reports no task accuracy, sparsity, memory traffic, switch latency distribution, energy, throughput, peak memory or platform conditions.

**Limits on the conclusion:**

Aligned sparse structures must preserve each task's outputs while maximizing reusable blocks. Report per-task accuracy and quality under the same training/data budget, block-level overlap, sparsity ratio, differential-block size, metadata overhead, task interference and unsupported patterns; a smaller differential set is not useful if it forces a quality loss or extra sparse work.

Switching speed must include the full path: task identification, metadata lookup, eviction, storage read, DMA, decompression/format conversion, cache fill, synchronization, kernel reconfiguration and the first useful output. Measure cold and warm switches, task sequences, memory contention, irregular-kernel utilization, p50/p95/p99 latency, energy and peak memory on the named edge platform.

The source reports over 6.6× average task-switch acceleration but omits task quality, model/task set, sparsity and block conditions, latency distribution, memory traffic, energy, hardware/runtime settings and complete cold-start accounting. The evidence supports reusable block-granular multi-task sparsity, not demonstrated quality-preserving end-to-end edge efficiency or universal switching benefit.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored edge deployment discussion; no full paper extraction, sparse block trace, task shift matrix or independent edge platform validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2030&sess=sess176)

DAC 2026 official description; existing edge-ai-and-deployment chapter discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, task-quality matrix, switch trace or reproduced autonomous-driving platform evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** dense multi-task model

static task-specific pruning

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2030

**Hardware or process assumptions:** Edge accelerator supporting dynamic sparse execution; memory and task-switching assumptions are unspecified.

**Limits:** No task accuracy, latency, energy, memory, switching overhead, or sparsity results are reported.

Dynamic sparsity may cause irregular hardware utilization.

Official description only; task-shift evaluation is required.

**Method or artifact:** On-demand sparsity mechanism shared across multiple edge tasks.

**Metrics:** Edge deployment efficiency and task quality are claimed qualitatively

**Problem:** Edge devices serve multiple tasks with changing resource budgets and cannot afford dense large models.

**Workload or benchmark:** Multi-task large-model edge inference; models, sparsity control, hardware, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research257"></span>

### Specmoe: A Fast and Efficient Mixture-of-Experts Inference via Self-Assisted Speculative Decoding

DAC 2026 · Record: `dac-2026-research257`

[Read the step-by-step explanation](#explanation-dac-2026-research257)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the SpecMoE treatment into a paper-level reading; separates self-assisted draft generation and verification from exact token semantics, acceptance/rejection cost, MoE routing, quality, batch scaling and memory/interconnect accounting, while preserving the no-additional-training and up-to-4.30x throughput claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Autoregressive MoE decoding repeatedly invokes expensive expert computation and stores a large parameter set; CPU-offloaded systems can become inefficient as batch size and memory/interconnect traffic grow.

**Mechanism / artifact:**

SpecMoE: memory-efficient MoE inference using self-assisted speculative decoding without additional model training; the draft-generation path, target verification, acceptance rule, token/tree structure, expert routing, rollback and cache/memory schedule are unspecified.

**Workload — the work tested:**

MoE LLM decoding on memory-constrained systems; model size/experts/top-k, context and generation lengths, batch/concurrency, draft length, acceptance rate, token distribution, precision, GPU/CPU system, memory capacity and baselines are unspecified.

**Hardware and manufacturing assumptions:**

GPU or heterogeneous MoE serving system with constrained memory and memory/interconnect bandwidth; device models, CPU/GPU placement, link, memory hierarchy, kernels, batching, clocks, power mode, runtime and instrumentation are unspecified.

**Baseline — the comparison method:**

Standard autoregressive MoE decoding

External draft-model speculative decoding

CPU-offloaded MoE inference

Same MoE model, routing/top-k, precision, context/generation length, batch, quality target, draft/verification budget, hardware, memory capacity and end-to-end latency/energy boundary are unspecified

**Reported measurements:**

The official description claims no additional model training, up to 4.30× inference-throughput improvement and reduced memory/interconnect bandwidth requirements; it reports no acceptance rate, accepted tokens per verification, latency, energy, quality, batch scaling, bytes moved or draft/rejection overhead.

**Limits on the conclusion:**

Speculative decoding is exact only when the verification and correction rule preserves the target model's token distribution or declares an approximation. Define self-assisted draft construction, target verification, acceptance/rejection, rollback, sampling/temperature, EOS and MoE expert routing; compare token distributions, logits, perplexity, task quality and rare-token behavior with standard autoregressive decoding. A throughput gain with fewer accepted tokens or changed sampling semantics is not an equivalent inference result.

The draft is useful only when its generation and verification work are cheaper than the target work it replaces. Report draft tokens proposed, accepted and rejected per step, target evaluations, expert loads, cache reuse, batch/concurrency effects, synchronization, memory/interconnect bytes, GPU/CPU utilization, p50/p95/p99 latency, energy and cold/warm behavior. Include draft construction, rejection, rollback and additional training-free runtime overhead in the total.

The source claims no additional training and up to 4.30× throughput with reduced bandwidth, but omits acceptance rate, model/trace conditions, quality definition, batch scaling, latency, energy, token/byte accounting and baseline boundary. The evidence supports self-assisted speculative MoE decoding, not demonstrated exact or quality-preserving end-to-end serving or universal throughput benefit.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored edge deployment discussion; no full paper extraction, acceptance/rollback trace, workload diversity matrix or independent quality and serving validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH257&sess=sess145)

DAC 2026 official description; existing edge-ai-and-deployment chapter discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, acceptance trace, token-distribution check or reproduced serving evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** standard autoregressive MoE decoding

external draft-model speculation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH257

**Hardware or process assumptions:** GPU or heterogeneous MoE serving system; memory, batching, and interconnect assumptions are unspecified.

**Limits:** No acceptance rate, latency, throughput, energy, quality, or batch results are reported.

Self-assistance may reduce diversity or fail on hard tokens.

Official description only; workload-diverse serving evaluation is required.

**Method or artifact:** Self-assisted speculative decoding for MoE models.

**Metrics:** Decoding throughput and efficiency are claimed qualitatively

**Problem:** Autoregressive MoE decoding is slow because each token requires expensive expert computation.

**Workload or benchmark:** MoE LLM decoding; draft/target models, acceptance policy, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1466"></span>

### Inferweave: Efficient LLM Inference on the MT-3000 Processor

DAC 2026 · Record: `dac-2026-research1466`

[Read the step-by-step explanation](#explanation-dac-2026-research1466)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the InferWeave treatment into a paper-level reading; separates HUMA-aware offline placement/staging and bandwidth-regulated asynchronous scheduling from LLM numerical correctness, DRAM contention, operator coverage, latency/energy accounting and processor transfer, while preserving the MT-3000, LLaMA/GPT and 2.3x claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

LLM inference on heterogeneous unified-memory architectures can suffer shared-DRAM bandwidth contention and poor static operator placement; a processor-specific software stack must coordinate operator location, data staging and runtime memory access without breaking model execution.

**Mechanism / artifact:**

InferWeave: a bandwidth-aware inference framework that co-designs an offline unified optimization of operator placement and data staging with a runtime bandwidth-aware asynchronous pipeline scheduler that regulates memory access rates and enables non-blocking host/device execution; optimization objective, bandwidth model, operator partitioning, queue/control policy, synchronization and fallback behavior are unspecified.

**Workload — the work tested:**

LLaMA and GPT model inference on the MT-3000 processor and HUMA system; model sizes/versions, precision, prompt/context/generation lengths, batch/concurrency, operator coverage, sequence phases, memory capacity, DRAM bandwidth, software stack, quality target and warm/cold conditions are unspecified.

**Hardware and manufacturing assumptions:**

Heterogeneous unified-memory architecture with shared DRAM accessed by host and device, using the MT-3000 processor; processor compute units, memory hierarchy, DRAM channels, interconnect, bandwidth/latency, compiler/runtime, clocks, power mode, host/device synchronization and instrumentation are unspecified.

**Baseline — the comparison method:**

FlexGen

llama2.c

GPU-centric inference with static operator placement

Untuned MT-3000 execution

Same LLM weights, precision, prompt/generation workload, batch, quality target, memory capacity, DRAM/interconnect, kernel/library versions, warm-up and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports up to 2.3x higher throughput than FlexGen and llama2.c for LLaMA/GPT inference on MT-3000; it reports no absolute tokens/s, latency or tail latency, time-to-first-token, energy, DRAM traffic/utilization, memory footprint, model quality, compilation/planning cost or per-model result.

**Limits on the conclusion:**

Bandwidth-aware placement must preserve the LLM computation and synchronization semantics. Define supported operators, tensor layouts, host/device ownership, staging lifetime, asynchronous dependencies, precision, reduction order and fallback paths; compare logits, perplexity and task outputs with a trusted reference across prompt lengths, decoding phases and batch sizes. A schedule that lowers DRAM contention but changes outputs is not equivalent inference.

The planner and runtime can trade memory traffic for planning, staging, throttling, queueing and synchronization overhead. Report DRAM bytes, channel utilization, queue depth, stalled cycles, operator placement, overlap, host/device transfers, planner/runtime cost, p50/p95/p99 latency, throughput, TTFT, energy and memory footprint. Include cold-start, plan generation, compilation, warm-up and background contention in the intended boundary.

The official description reports MT-3000 evaluation on LLaMA/GPT and up to 2.3x throughput over FlexGen and llama2.c, but omits processor/memory conditions, model and precision, absolute results, quality, latency/energy, planning cost and transferability to other HUMA processors. The evidence supports bandwidth-aware HUMA LLM scheduling, not demonstrated universal end-to-end inference improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored processor specific inference discussion; no full paper extraction, reproduced hardware measurements, model quality validation or cross processor transfer study. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1466&sess=sess124)

DAC 2026 official description; existing edge-ai-and-deployment chapter discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, operator-placement trace, bandwidth profile, quality check or independent MT-3000 benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** generic GPU inference

untuned MT-3000 execution

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1466

**Hardware or process assumptions:** MT-3000 processor architecture and software stack; device, compiler, and deployment assumptions are unspecified.

**Limits:** No throughput, latency, energy, memory, model, or reproducibility results are reported.

Processor-specific tuning may not transfer.

Official description only; independent hardware benchmarking is required.

**Method or artifact:** LLM inference optimization stack for the MT-3000 processor.

**Metrics:** Processor LLM efficiency is claimed qualitatively

**Problem:** A specialized processor needs software and mapping strategies that expose its compute and memory resources for LLMs.

**Workload or benchmark:** LLM inference on MT-3000; models, kernels, memory hierarchy, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2271"></span>

### Pefoo-L: A General Framework for Preconditioned Forward-Only Optimizer Enabling LLM Fine-Tuning on the Edge

DAC 2026 · Record: `dac-2026-research2271`

[Read the step-by-step explanation](#explanation-dac-2026-research2271)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Pefoo-L treatment into a paper-level reading; separates forward-only objective estimation, preconditioning and single-layer state/update restriction from gradient/objective fidelity, query complexity, convergence, task quality, memory traffic and actual edge-device feasibility.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Backpropagation for LLM fine-tuning requires large activation, gradient and optimizer-state memory and substantial compute, making adaptation difficult on edge devices; forward-only methods reduce memory but can converge slowly or unstably, while preconditioning can reintroduce storage and traffic overhead.

**Mechanism / artifact:**

PeFoo preconditions a forward-only optimizer, and PeFoo-L limits preconditioner storage and weight updates to one layer per iteration to reduce memory footprint and data traffic; the objective-estimation query scheme, preconditioner form, layer-selection policy, update rule, precision, convergence safeguards and checkpoint/optimizer-state semantics are unspecified.

**Workload — the work tested:**

LLM fine-tuning on resource-constrained edge devices; model sizes/architectures, trainable parameter subset, datasets/tasks, sequence lengths, batch, query budget, target quality, number/order of updated layers, memory budget and baseline settings are unspecified.

**Hardware and manufacturing assumptions:**

Edge device capable of repeated forward-only LLM evaluations and layer updates; processor/accelerator, memory capacity/bandwidth, storage, interconnect, precision, thermal/power mode, runtime, data placement, checkpointing and energy/latency instrumentation are unspecified.

**Baseline — the comparison method:**

Backpropagation fine-tuning

MeZO or another forward-only optimizer without preconditioning

PeFoo without the PeFoo-L single-layer restriction

Same model initialization, trainable parameters, dataset, batch/sequence, quality target, query/update budget, precision, edge hardware and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description claims that PeFoo addresses slow/unstable convergence and PeFoo-L reduces preconditioner memory and data traffic by restricting storage and updates to one layer per iteration; it reports no convergence curves, query count, final task quality, memory footprint, bandwidth, latency, energy, update frequency or edge-device result.

**Limits on the conclusion:**

Forward-only objective estimates can differ from backpropagated gradients and may require multiple function evaluations per update. Define the perturbation/query estimator, preconditioner, layer schedule, update rule, randomization, objective noise and stopping criterion; compare convergence versus forward queries, wall time and data passes, not only iteration count. A lower memory footprint does not imply equivalent optimization behavior.

Updating one layer per iteration can reduce live state and traffic while changing the optimization trajectory and introducing stale or imbalanced layer updates. Report layer coverage/order, update frequency, parameter/optimizer state, loss and task metrics, gradient or update alignment, stability, quality at equal compute/query/data budgets and sensitivity to model size and task. Include checkpoint and reload cost.

The official description provides no convergence, accuracy, memory, energy, latency, query-budget or hardware measurements. The evidence supports preconditioned forward-only edge fine-tuning as an optimization direction, not demonstrated gradient-equivalent training, competitive task quality or feasible end-to-end edge adaptation.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored edge training discussion; no full paper extraction, reproduced optimizer comparison, task diverse evaluation or independent memory/energy validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2271&sess=sess176)

DAC 2026 official description; existing edge-ai-and-deployment chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, convergence trace, query accounting or independent edge-device run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** backpropagation fine-tuning

forward-only optimizer without preconditioning

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2271

**Hardware or process assumptions:** Edge device supporting forward-only training; precision, memory, and compute assumptions are unspecified.

**Limits:** No convergence, accuracy, memory, energy, latency, or task results are reported.

Forward-only updates may require more queries or data.

Official description only; task and model diversity is required.

**Method or artifact:** Preconditioned forward-only optimizer and edge fine-tuning framework.

**Metrics:** Fine-tuning efficiency and quality are claimed qualitatively

**Problem:** Backpropagation memory and compute make LLM fine-tuning difficult on edge devices.

**Workload or benchmark:** LLM fine-tuning tasks; optimizer, datasets, memory budget, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research3067"></span>

### Scale-Gest: Scalable Model-Space Synthesis and Runtime Selection for On-Device Gesture Detection

DAC 2026 · Record: `dac-2026-research3067`

[Read the step-by-step explanation](#explanation-dac-2026-research3067)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the Scale-Gest card with the captured official description; explains model-space synthesis and runtime selection from first principles and separates candidate construction, selector cost, resource/quality tradeoffs, switching, device diversity and deployment evidence.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

On-device gesture detection must meet an accuracy requirement while device memory, compute, latency, energy and operating conditions change; one fixed model may not be suitable for every condition.

**Mechanism / artifact:**

Scale-Gest model-space synthesis plus a runtime model-selection policy for on-device gesture detection; the candidate dimensions and selector inputs are unspecified.

**Workload — the work tested:**

On-device gesture-detection workloads; datasets, gesture conditions, sensor streams, candidate models, selection policy, device load and baseline tuning are unspecified.

**Hardware and manufacturing assumptions:**

Embedded or mobile processor supporting multiple detector models and runtime switching; memory, sensor, energy, thermal, model-loading and device-diversity assumptions are unspecified.

**Baseline — the comparison method:**

Single fixed gesture model

Manual model selection

Accuracy, latency, energy, memory, switching and device-condition parity are unspecified

**Reported measurements:**

The official description claims scalable on-device gesture detection and runtime efficiency qualitatively; no accuracy, latency, energy, memory, switching overhead or device-diversity values are reported.

**Limits on the conclusion:**

Model-space synthesis creates candidates but does not establish that the candidates cover the required accuracy/resource frontier or that their quality is comparable across conditions.

Runtime selection can reduce compute under a suitable context but adds policy execution and may require model loading, state changes or synchronization; these costs are not reported.

A smaller selected model can trade accuracy for latency or energy, so a deployment gain requires an explicit quality constraint and complete-response measurement, not only internal model cost.

The official description supplies no datasets, model configurations, selector signals, operating conditions, absolute results, sustained thermal test or cross-device validation; robust deployment benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, model space reproduction or independent device/thermal/generalization validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH3067)

DAC 2026 official description and data/review-packets/dac-2026-research3067.json: model-space synthesis; runtime model selection; on-device gesture detection; qualitative efficiency/accuracy claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** single fixed gesture model

manual model selection

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH3067

**Hardware or process assumptions:** Embedded/mobile processor with model switching; memory, sensor, and energy assumptions are unspecified.

**Limits:** No accuracy, latency, energy, memory, switching overhead, or device-diversity results are reported.

Runtime selection may create instability or calibration cost.

Official description only; device and gesture diversity is required.

**Method or artifact:** Model-space synthesis plus runtime model selection for gesture detection.

**Metrics:** Gesture accuracy and on-device efficiency are claimed qualitatively

**Problem:** Gesture applications need models that adapt to devices and context under tight latency and memory budgets.

**Workload or benchmark:** On-device gesture datasets; sensors, models, selection policy, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research293"></span>

### SkiST: Memory-Efficient Fine-Tuning of Spiking Neural Networks via Spatio-Temporal Adaptation

DAC 2026 · Record: `dac-2026-research293`

[Read the step-by-step explanation](#explanation-dac-2026-research293)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the SkiST card with the captured official description; explains temporal state, backpropagation-through-time memory and spatio-temporal adaptation from first principles and separates training memory from inference behavior and measured edge deployment.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Spiking neural-network fine-tuning must retain time-dependent state and learning information across a sequence while fitting constrained accelerator memory.

**Mechanism / artifact:**

SkiST spatio-temporal adaptation method for memory-efficient SNN fine-tuning; the stored-state, gradient, recomputation and inference changes are unspecified.

**Workload — the work tested:**

SNN fine-tuning tasks; datasets, sequence horizons, input encoding, network architecture, precision, optimizer budget and baseline definition are unspecified.

**Hardware and manufacturing assumptions:**

Neuromorphic or edge training hardware with temporal state storage; accelerator memory hierarchy, compute, energy, state representation and deployment boundary are unspecified.

**Baseline — the comparison method:**

Backpropagation-through-time SNN training

Static SNN adaptation

Architecture, time horizon, quality, precision, convergence and memory-accounting parity are unspecified

**Reported measurements:**

The official description claims memory-efficient SNN fine-tuning qualitatively; no accuracy, peak memory, energy, convergence, latency or task results are reported.

**Limits on the conclusion:**

Backpropagation-through-time stores or reconstructs information across time steps; reducing that information can change the gradient or temporal state, so lower memory is not automatically equivalent learning.

Spatio-temporal adaptation does not identify which state, activations or gradients are stored, recomputed, skipped or approximated; the source does not establish the mechanism's exact memory or compute reduction.

Training-memory reduction does not establish lower inference memory, latency, energy or spike activity; those are separate measurements unless the forward model is changed.

The official description supplies no task results, convergence protocol, memory breakdown, energy, precision, device or sequence generalization; temporal stability and edge deployment benefit remain unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, snn training reproduction or independent memory/accuracy/temporal stability validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH293)

DAC 2026 official description and data/review-packets/dac-2026-research293.json: memory-efficient SNN fine-tuning; spatio-temporal adaptation; BPTT and static-adaptation comparison labels; qualitative claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** backpropagation-through-time SNN training

static SNN adaptation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH293

**Hardware or process assumptions:** Neuromorphic or edge training hardware with temporal state storage; memory assumptions are unspecified.

**Limits:** No accuracy, memory, energy, convergence, latency, or task results are reported.

Temporal adaptation may reduce plasticity or stability.

Official description only; task-diverse training validation is required.

**Method or artifact:** Spatio-temporal adaptation method for memory-efficient SNN fine-tuning.

**Metrics:** Fine-tuning memory and quality are claimed qualitatively

**Problem:** SNN fine-tuning must retain temporal state while fitting constrained accelerator memory.

**Workload or benchmark:** SNN training tasks; datasets, hardware, precision, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research239"></span>

### Edgesc: Universal Stochastic Computing Architecture for Efficient Edge Detection

DAC 2026 · Record: `dac-2026-research239`

[Read the step-by-step explanation](#explanation-dac-2026-research239)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the Edgesc card with the captured official description; explains stochastic numerical representation, stream length, correlation, edge-quality measurement and complete-image cost from first principles while preserving the universal-architecture evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Embedded edge detection needs low-area and low-power image processing while preserving the image boundaries that determine detection quality across sensors and workloads.

**Mechanism / artifact:**

Edgesc universal stochastic-computing architecture for edge detection; stream encoding, arithmetic, correlation handling and output-decision details are unspecified.

**Workload — the work tested:**

Image edge-detection workloads; image sets, noise and contrast conditions, sensors, edge-quality metric, thresholds and baseline tuning are unspecified.

**Hardware and manufacturing assumptions:**

Embedded stochastic arithmetic hardware; bitstream generation, length, random sources, buffering, process, voltage, temperature, area and power assumptions are unspecified.

**Baseline — the comparison method:**

Fixed-point edge detector

Specialized stochastic edge detector

Filter, threshold, quality, stream-conversion, area, latency and energy-accounting parity are unspecified

**Reported measurements:**

The official description claims efficient edge detection qualitatively; no detection quality, bitstream length, area, power, latency or sensor results are reported.

**Limits on the conclusion:**

A stochastic bitstream represents a value statistically; finite length introduces estimation error and correlation can bias operations that assume independent streams.

Simple stochastic logic can reduce arithmetic complexity while adding stream generation, conversion, buffering and longer execution; per-operation area or power is not complete-image efficiency.

Universal architecture wording does not establish support for every sensor, precision, image distribution or filter; the supported encoding and operating range must be defined.

The official description supplies no edge-quality metric, stream conditions, hardware accounting, absolute measurements or sensor validation; boundary stability and end-to-end edge-device benefit remain unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, stochastic architecture reproduction or independent image quality/hardware validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH239)

DAC 2026 official description and data/review-packets/dac-2026-research239.json: universal stochastic-computing edge-detection architecture; qualitative efficiency claim; fixed-point and specialized-stochastic comparison labels; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** fixed-point edge detector

specialized stochastic edge detector

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH239

**Hardware or process assumptions:** Stochastic arithmetic hardware for embedded vision; bitstream and process assumptions are unspecified.

**Limits:** No detection quality, bitstream length, area, power, latency, or sensor results are reported.

Stochastic variability may alter boundaries.

Official description only; image and hardware validation is required.

**Method or artifact:** Universal stochastic-computing edge-detection architecture.

**Metrics:** Edge-detection efficiency is claimed qualitatively

**Problem:** Edge detection at the edge needs low-area, low-power image processing across varied sensors and workloads.

**Workload or benchmark:** Image edge-detection workloads; sensors, precision, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research124"></span>

### Flashfps: Efficient Farthest Point Sampling for Large-Scale Point Clouds via Pruning and Caching

DAC 2026 · Record: `dac-2026-research124`

[Read the step-by-step explanation](#explanation-dac-2026-research124)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the FlashFPS card with the captured official description; explains farthest-point sampling, maintained minimum distances, pruning/caching correctness and downstream point-cloud evaluation from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Farthest-point sampling for large point clouds performs repeated distance work and consumes memory, but its geometric coverage is important to downstream 3D perception.

**Mechanism / artifact:**

FlashFPS pruning-and-caching method for efficient farthest-point sampling; exact cache state, pruning bounds and approximation boundary are unspecified.

**Workload — the work tested:**

Large-scale point clouds; point count, dimension, requested sample count, density distribution, distance metric, sampling ratio and downstream task are unspecified.

**Hardware and manufacturing assumptions:**

Parallel point-cloud processing hardware; memory hierarchy, parallelism, precision, cache capacity, bandwidth, energy and device conditions are unspecified.

**Baseline — the comparison method:**

Naive farthest-point sampling

Random sampling

Exactness, initial-point rule, distance metric, sample count and downstream preprocessing parity are unspecified

**Reported measurements:**

The official description claims sampling efficiency qualitatively; no runtime, memory, distance error, distance-evaluation count or downstream accuracy results are reported.

**Limits on the conclusion:**

Farthest-point sampling maintains each candidate's minimum distance to the selected set and chooses the maximum; changing that value through unsafe pruning or stale caching can change geometric coverage.

Caching and pruning can reduce repeated distance work but add metadata, bounds and control; lower distance arithmetic does not automatically mean lower end-to-end point-cloud latency or energy.

Random sampling is not an equivalent coverage baseline because it follows a different selection rule; comparisons need a defined geometric error and matched sample count.

The official description supplies no exactness/approximation statement, point-cloud diversity, absolute measurements, memory accounting or downstream evaluation; nonuniform-cloud coverage and perception benefit remain unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, sampler reproduction or independent geometric/downstream/hardware validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH124)

DAC 2026 official description and data/review-packets/dac-2026-research124.json: large-scale point-cloud farthest-point sampling; pruning and caching; naive FPS and random baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** naive farthest-point sampling

random sampling

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH124

**Hardware or process assumptions:** Parallel point-cloud processing hardware; memory and precision assumptions are unspecified.

**Limits:** No runtime, memory, distance error, or downstream accuracy results are reported.

Pruning may alter coverage of nonuniform clouds.

Official description only; task-level validation is required.

**Method or artifact:** Pruning and caching method for efficient farthest-point sampling.

**Metrics:** Sampling efficiency is claimed qualitatively

**Problem:** Farthest-point sampling is costly for large point clouds used in 3D perception.

**Workload or benchmark:** Large-scale point clouds; point counts, sampling ratios, and downstream tasks are unspecified.

</details>

<span id="paper-dac-2026-research1691"></span>

### Towards Always-on Interaction: A Sub-mW Visual Wakeup Acceleration Subsystem for Smart Glasses

DAC 2026 · Record: `dac-2026-research1691`

[Read the step-by-step explanation](#explanation-dac-2026-research1691)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the visual-wakeup card with the captured official description; explains front-end wakeup decisions, false positives/negatives, power boundary, duty cycle and complete-system energy from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Always-on visual interaction must detect relevant events while spending very little power before an interaction is present and while avoiding unnecessary wakeups of the larger vision system.

**Mechanism / artifact:**

Visual wakeup accelerator subsystem targeting sub-mW smart-glasses operation; sensor interface, detector architecture, memory and wakeup boundary are unspecified.

**Workload — the work tested:**

Smart-glasses visual wakeup detection; scenes, event frequency, frame rate, resolution, true/false event definitions and downstream workload are unspecified.

**Hardware and manufacturing assumptions:**

Always-on embedded vision hardware; sensor, process, voltage, duty cycle, idle/active power, buffering, clocking and post-wakeup system assumptions are unspecified.

**Baseline — the comparison method:**

Always-on CPU vision

Sensor-triggered wakeup

Detection-quality, response-time, sensor-information, power-boundary and event-rate parity are unspecified

**Reported measurements:**

The title reports a sub-mW target; the official description does not specify whether this is sensor, accelerator, active, average or complete always-on subsystem power, and reports no accuracy, latency or duty-cycle values.

**Limits on the conclusion:**

A wakeup detector trades false negatives, which miss interactions, against false positives, which activate the larger system; an operating point requires both rates and the event distribution.

Sub-mW front-end power is not complete-system energy unless sensor input, memory, clocking, wakeup signaling and post-wakeup processing are included in the boundary.

Average energy depends on continuous versus duty-cycled sensing, event frequency and false wakeups; low detector power can coexist with high total energy if it wakes the main pipeline often.

The official description supplies no power definition, scene protocol, detection results, latency, duty cycle or end-to-end measurement; always-on deployment benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, wakeup system reproduction or independent power/quality/latency/scene validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1691)

DAC 2026 official description and data/review-packets/dac-2026-research1691.json: visual wakeup accelerator for smart glasses; sub-mW title target; always-on CPU and sensor-triggered baselines; unspecified power, accuracy, latency, duty cycle and workload.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** always-on CPU vision

sensor-triggered wakeup

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1691

**Hardware or process assumptions:** Always-on embedded vision hardware; process, sensor, and duty-cycle assumptions are unspecified.

**Limits:** The sub-mW figure, accuracy, latency, duty cycle, and workload conditions are not specified.

Wakeup quality may trade against false positives.

Official description only; measured deployment validation is required.

**Method or artifact:** Visual wakeup accelerator subsystem targeting sub-mW operation.

**Metrics:** Sub-mW target is reported in the title

**Problem:** Always-on visual interaction requires extremely low power while detecting relevant events.

**Workload or benchmark:** Smart-glasses visual wakeup detection; scenes, frame rate, and false-wakeup target are unspecified.

</details>

<span id="paper-dac-2026-research1900"></span>

### KERV: Kinematic-Rectified Speculative Decoding for Embodied VLA Models

DAC 2026 · Record: `dac-2026-research1900`

[Read the step-by-step explanation](#explanation-dac-2026-research1900)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the KERV card with the captured official description; explains VLA control loops, speculative draft/target decoding, kinematic rectification and action-age evaluation from first principles while preserving the absence of robot-in-loop evidence.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Embodied vision-language-action inference must produce physically usable actions within a control-loop timing budget while reducing generation cost and preserving action quality and consistency.

**Mechanism / artifact:**

Kinematic-rectified speculative decoding for embodied VLA inference; the draft/target models, rectification location, feasibility rule and acceptance protocol are unspecified.

**Workload — the work tested:**

Embodied VLA tasks; robot platform, observations, instructions, trajectories, action representation, control frequency, task success definition and acceptance criteria are unspecified.

**Hardware and manufacturing assumptions:**

Real-time embodied inference hardware connected to sensors and a robot control loop; compute, sensor latency, actuator timing, energy, simulator/robot boundary and safety conditions are unspecified.

**Baseline — the comparison method:**

Standard autoregressive decoding

Generic speculative decoding

Model, action-quality, control-frequency, robot, timing and energy parity are unspecified

**Reported measurements:**

The official description claims decoding efficiency qualitatively; no token acceptance, observation-to-action latency, task success, safety, trajectory quality or energy results are reported.

**Limits on the conclusion:**

Speculative decoding saves target-model work only when draft outputs are accepted enough to offset draft and verification cost; token acceptance is not the same as useful action rate.

Kinematic rectification can filter or change physically inconsistent proposals, but its placement and rule determine whether it adds latency, changes the target output or affects the accepted-action definition.

An action's usefulness depends on its age when executed, control frequency, trajectory and task outcome; offline generation speed or token acceptance does not establish real-time embodied benefit.

The official description supplies no robot-in-loop protocol, action representation, acceptance rule, control latency, safety condition, task results or energy boundary; physical deployment benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, vla/robot reproduction or independent control loop, task, safety and energy validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1900)

DAC 2026 official description and data/review-packets/dac-2026-research1900.json: kinematic-rectified speculative decoding; embodied VLA inference; standard autoregressive and generic speculative baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** standard autoregressive decoding

generic speculative decoding

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1900

**Hardware or process assumptions:** Real-time embodied inference hardware; sensors, control loop, and latency budget are unspecified.

**Limits:** No token acceptance, control latency, task success, safety, or energy results are reported.

Speculation errors may affect physical action.

Official description only; robot-in-loop validation is required.

**Method or artifact:** Kinematic-rectified speculative decoding for embodied VLA inference.

**Metrics:** Decoding efficiency is claimed qualitatively

**Problem:** Embodied VLA models need lower-latency generation while preserving action quality and physical consistency.

**Workload or benchmark:** Embodied vision-language-action tasks; robots, trajectories, models, and acceptance criteria are unspecified.

</details>

<span id="paper-dac-2026-research1960"></span>

### Hyperlidar: Adaptive Post-Deployment LiDAR Segmentation via Hyperdimensional Computing

DAC 2026 · Record: `dac-2026-research1960`

[Read the step-by-step explanation](#explanation-dac-2026-research1960)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the HyperLiDAR card with the captured official description; explains deployment drift, hyperdimensional prototypes, adaptation evidence, online-update risks and separate inference/update costs from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

LiDAR segmentation can lose quality after deployment as scenes, sensors, calibration or operating conditions change, while edge resources constrain adaptation and inference.

**Mechanism / artifact:**

Adaptive hyperdimensional-computing LiDAR segmentation; feature encoding, vector dimension, similarity, update rule and label/evidence requirement are unspecified.

**Workload — the work tested:**

Post-deployment LiDAR point-cloud segmentation; sensor, scenes, drift sequence, class distribution, labeled/unedited adaptation data and evaluation protocol are unspecified.

**Hardware and manufacturing assumptions:**

Low-power edge or neuromorphic hyperdimensional hardware; memory, vector representation, precision, update bandwidth, energy, calibration and deployment conditions are unspecified.

**Baseline — the comparison method:**

Fixed segmentation model

Conventional online adaptation

Data availability, drift sequence, sensor calibration, quality, update cost and hardware parity are unspecified

**Reported measurements:**

The official description claims post-deployment segmentation efficiency qualitatively; no segmentation accuracy, adaptation time, energy, memory, point throughput or drift-recovery results are reported.

**Limits on the conclusion:**

Post-deployment adaptation requires evidence about the new environment; adaptive wording does not establish that labels, memory, compute or a drift trigger are unnecessary.

Hyperdimensional prototypes can support compact similarity and update operations, but encoding, dimension, similarity and update rules determine both quality and cost; the source does not specify them.

Unlabeled or incorrect online updates can reinforce mistakes, forget earlier classes or absorb a new class incorrectly; adaptation needs a defined update boundary and held-out evaluation.

The official description supplies no drift protocol, data labels, accuracy, recovery time, energy, memory or class-wise results; post-deployment benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, hyperlidar reproduction or independent drift, accuracy, adaptation cost and edge hardware validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1960)

DAC 2026 official description and data/review-packets/dac-2026-research1960.json: adaptive post-deployment LiDAR segmentation; hyperdimensional computing; fixed-model and conventional online-adaptation baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** fixed segmentation model

conventional online adaptation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1960

**Hardware or process assumptions:** Low-power edge or neuromorphic hyperdimensional hardware; memory and precision assumptions are unspecified.

**Limits:** No segmentation accuracy, adaptation time, energy, memory, or drift results are reported.

Adaptation may require labels or assumptions not described.

Official description only; deployment validation is required.

**Method or artifact:** Adaptive hyperdimensional-computing LiDAR segmentation.

**Metrics:** Post-deployment segmentation efficiency is claimed qualitatively

**Problem:** LiDAR segmentation must adapt after deployment under changing environments and constrained edge resources.

**Workload or benchmark:** LiDAR point clouds and segmentation tasks; sensor, scenes, and adaptation protocol are unspecified.

</details>

<span id="paper-dac-2026-research2058"></span>

### Sharedkd: Gradient-Guided Dynamic Student Discovery Inside a Single 3D Object Detector

DAC 2026 · Record: `dac-2026-research2058`

[Read the step-by-step explanation](#explanation-dac-2026-research2058)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the SharedKD card with the captured official description; explains teacher/student distillation, gradient-guided dynamic student discovery, selection overhead, deployment cost and sensor/generalization boundaries from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

A fixed student may waste capacity or lose quality when a 3D detector's training signals, sensor conditions or deployment budget change; a full-size detector may exceed the target cost.

**Mechanism / artifact:**

SharedKD gradient-guided dynamic student discovery inside a single 3D object detector; the student dimensions, gradient signal, candidate space and selection schedule are unspecified.

**Workload — the work tested:**

3D object-detection datasets; sensors, point-cloud preprocessing, teacher/student models, classes, object sizes, training distribution and evaluation protocol are unspecified.

**Hardware and manufacturing assumptions:**

Accelerated 3D perception training or inference hardware; memory, precision, parallelism, candidate-evaluation cost, latency, energy and deployment platform are unspecified.

**Baseline — the comparison method:**

Fixed knowledge distillation

Full-size 3D detector

Model-quality, preprocessing, sensor, hardware, training-cost and inference-budget parity are unspecified

**Reported measurements:**

The official description claims detector efficiency qualitatively; no detection accuracy, localization quality, latency, memory, energy, discovery overhead or selected-student results are reported.

**Limits on the conclusion:**

Teacher outputs can guide a smaller student during training, but teacher cost is not student deployment cost and distillation does not guarantee preservation of rare-object or localization quality.

A gradient is a local signal for the selected loss and batch; it does not by itself establish that a discovered student generalizes to future sensors, scenes, classes or compute budgets.

Dynamic discovery can reduce or tailor student capacity while adding candidate evaluation, search, memory and control overhead during training; final inference efficiency must be measured separately.

The official description supplies no candidate space, gradient rule, discovery cost, absolute results, sensor diversity or class-wise evaluation; deployment benefit and robustness remain unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, sharedkd reproduction or independent student selection, detection, hardware and generalization validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2058)

DAC 2026 official description and data/review-packets/dac-2026-research2058.json: gradient-guided dynamic student discovery inside one 3D detector; fixed-distillation and full-detector baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** fixed knowledge distillation

full-size 3D detector

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2058

**Hardware or process assumptions:** Accelerated 3D perception training or inference; memory and precision assumptions are unspecified.

**Limits:** No detection accuracy, latency, memory, energy, or student-selection results are reported.

Dynamic selection may depend on training distribution.

Official description only; sensor and model-diverse validation is required.

**Method or artifact:** Gradient-guided dynamic student discovery for 3D detection distillation.

**Metrics:** Detector efficiency is claimed qualitatively

**Problem:** 3D detectors can waste capacity when a fixed student model does not match changing training signals.

**Workload or benchmark:** 3D object-detection datasets; sensors, models, and deployment platform are unspecified.

</details>

<span id="paper-dac-2026-research2372"></span>

### Tsetlinwisard: On-Chip Training of Weightless Neural Networks Using Tsetlin Automata on FPGAs

DAC 2026 · Record: `dac-2026-research2372`

[Read the step-by-step explanation](#explanation-dac-2026-research2372)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the TsetlinWiSARD card with the captured official description; explains weightless discrete state, Tsetlin-automata feedback, FPGA on-chip training boundaries and required convergence/resource measurements from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

On-device learning needs a training mechanism that fits FPGA resources and can update a model without relying only on an offline host process.

**Mechanism / artifact:**

FPGA implementation of on-chip Tsetlin-automata training for a weightless neural network described as TsetlinWiSARD; state representation, component composition, feedback and update path are unspecified.

**Workload — the work tested:**

Weightless-neural-network classification or learning tasks; datasets, labels, input encoding, task changes, model size and evaluation protocol are unspecified.

**Hardware and manufacturing assumptions:**

FPGA with on-chip training and binary/discrete state; logic, memory, clock, data movement, initialization, host interaction, precision and energy assumptions are unspecified.

**Baseline — the comparison method:**

Offline-trained weightless network

Conventional FPGA neural training

Model, data, quality, convergence, resource, host-transfer and energy-boundary parity are unspecified

**Reported measurements:**

The official description claims on-chip training efficiency qualitatively; no accuracy, convergence, FPGA resource, latency, energy, update-throughput or dataset results are reported.

**Limits on the conclusion:**

A weightless model still stores discrete rule or clause state; no numeric weights does not mean no learned memory or no update cost.

Tsetlin automata move finite state in response to feedback, but task quality depends on input encoding, clause count, state depth, update probabilities and initialization; the source does not specify these conditions.

On-chip training may still depend on external data, labels, feedback, initialization, host transfers or checkpointing; the phrase does not establish a self-contained training workflow.

The official description supplies no model composition, update path, convergence protocol, accuracy, FPGA resource, latency, energy or task-diversity results; hardware-learning benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, tsetlinwisard reproduction or independent learning, convergence, FPGA resource and energy validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2372)

DAC 2026 official description and data/review-packets/dac-2026-research2372.json: on-chip Tsetlin-automata training; weightless neural network; offline-trained and conventional FPGA-training baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** offline-trained weightless network

conventional FPGA neural training

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2372

**Hardware or process assumptions:** FPGA with on-chip training and binary or discrete state; memory and clock assumptions are unspecified.

**Limits:** No accuracy, convergence, resource, latency, energy, or dataset results are reported.

Tsetlin behavior may be task-specific.

Official description only; training and hardware validation is required.

**Method or artifact:** FPGA implementation of on-chip Tsetlin-automata training.

**Metrics:** On-chip training efficiency is claimed qualitatively

**Problem:** On-device learning needs low-resource training mechanisms that fit FPGA constraints.

**Workload or benchmark:** Weightless neural-network classification or learning tasks; datasets and FPGA are unspecified.

</details>

<span id="paper-dac-2026-research920"></span>

### Adaptive Spiking Neural Networks for Real-Time Multi-Object Detection Tasks

DAC 2026 · Record: `dac-2026-research920`

[Read the step-by-step explanation](#explanation-dac-2026-research920)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the adaptive SNN card with the captured official description; explains event-driven execution, neuron state, adaptation targets, timing/deadline conditions and fair frame/static-SNN comparisons from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Real-time multi-object detection must meet latency and energy limits while responding to changing scenes, event rates and sensor conditions.

**Mechanism / artifact:**

Adaptive spiking-neural-network detector; adaptive state, update signal, timing boundary, event representation and accelerator mapping are unspecified.

**Workload — the work tested:**

Multi-object detection streams; sensor type, datasets, annotation timing, event rates, scene changes, object sizes, quality target and hardware are unspecified.

**Hardware and manufacturing assumptions:**

Neuromorphic or event-driven accelerator; memory, event processing, sensor/conversion cost, clocking, utilization, precision, energy and timing assumptions are unspecified.

**Baseline — the comparison method:**

Frame-based detector

Static SNN detector

Input information, quality, deadline, sensor/conversion, event-rate, hardware and energy-boundary parity are unspecified

**Reported measurements:**

The official description claims real-time detection efficiency qualitatively; no detection accuracy, latency, energy, event-rate, spike-count, deadline or hardware results are reported.

**Limits on the conclusion:**

Event-driven execution can reduce work in quiet scenes but event rate rises with motion, noise or illumination change; spike-based computation does not by itself establish a fixed real-time deadline.

Adaptation may change thresholds, time constants, state, routing or classifier behavior, but the source does not specify the target, trigger, update timing, reset or protection against stale state.

A frame-based comparison is fair only when sensor information, quality target and response deadline are matched; sensor conversion and event-rate assumptions can otherwise dominate the result.

The official description supplies no adaptive-state definition, sequence protocol, accuracy, latency, energy, event-rate or hardware measurements; real-time and energy benefit remain unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, adaptive snn reproduction or independent event rate, accuracy, deadline, energy and hardware validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH920)

DAC 2026 official description and data/review-packets/dac-2026-research920.json: adaptive SNN detector; multi-object real-time detection; frame-based and static-SNN baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** frame-based detector

static SNN detector

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH920

**Hardware or process assumptions:** Neuromorphic or event-driven accelerator; timing and memory assumptions are unspecified.

**Limits:** No detection accuracy, latency, energy, event-rate, or hardware results are reported.

Adaptation may depend on scene distribution.

Official description only; sensor and deployment validation is required.

**Method or artifact:** Adaptive spiking neural-network detector.

**Metrics:** Real-time detection efficiency is claimed qualitatively

**Problem:** Real-time multi-object detection needs low latency and energy while adapting to changing scenes.

**Workload or benchmark:** Multi-object detection streams; sensors, datasets, event rates, and hardware are unspecified.

</details>

<span id="paper-dac-2026-research952"></span>

### Deltasight: Architecting Efficient Video AIoT Systems via Cross-Stage Consistent Redundancy Elimination

DAC 2026 · Record: `dac-2026-research952`

[Read the step-by-step explanation](#explanation-dac-2026-research952)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the DeltaSight card with the captured official description; explains video-pipeline stages, cross-stage validity, refresh/fallback behavior and end-to-end resource accounting from first principles.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Video AIoT pipelines repeat data or computation across stages and consume constrained edge bandwidth, memory, energy and latency budget.

**Mechanism / artifact:**

DeltaSight cross-stage consistent redundancy-elimination architecture; validity condition, representation, refresh trigger, metadata and fallback path are unspecified.

**Workload — the work tested:**

Video AIoT perception pipelines; camera, scenes, models, stages, frame rate, motion/occlusion conditions, quality target and hardware are unspecified.

**Hardware and manufacturing assumptions:**

Edge camera and accelerator system; sensor, memory, links, bandwidth, power, thermal, cache, synchronization and complete energy boundary are unspecified.

**Baseline — the comparison method:**

Independent stage processing

Full-frame pipeline

End-to-end quality, deadline, data, metadata, hardware and energy-accounting parity are unspecified

**Reported measurements:**

The official description claims video-AIoT efficiency qualitatively; no accuracy, bandwidth, bytes transferred, latency, energy, memory, reuse rate or deployment results are reported.

**Limits on the conclusion:**

Removing repeated data is safe only when later stages retain the information needed for their task; upstream similarity or reuse does not prove downstream semantic equivalence.

Cross-stage consistency requires a validity condition, refresh trigger and fallback path; omitted details can turn a bandwidth saving into missed motion, occlusion or new-object detections.

Stage-local savings can be offset by metadata, cache, synchronization, refresh traffic or downstream input preparation; complete camera-to-decision accounting is required.

The official description supplies no pipeline topology, reuse rule, scene protocol, absolute results, accuracy, energy or deployment validation; end-to-end benefit remains unestablished.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, deltasight reproduction or independent end to end accuracy, bandwidth, latency, energy and deployment validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH952)

DAC 2026 official description and data/review-packets/dac-2026-research952.json: cross-stage consistent redundancy elimination for video AIoT; independent-stage and full-frame baselines; qualitative efficiency claim; no reported measurements.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** independent stage processing

full-frame pipeline

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH952

**Hardware or process assumptions:** Edge camera and accelerator system; bandwidth, power, and thermal assumptions are unspecified.

**Limits:** No accuracy, bandwidth, latency, energy, memory, or deployment results are reported.

Redundancy removal may discard cross-stage context.

Official description only; end-to-end validation is required.

**Method or artifact:** Cross-stage consistent redundancy elimination architecture.

**Metrics:** Video AIoT efficiency is claimed qualitatively

**Problem:** Video AIoT pipelines repeat information across stages and consume constrained edge energy.

**Workload or benchmark:** Video AIoT perception pipelines; cameras, models, stages, and hardware are unspecified.

</details>

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
