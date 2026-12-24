# Learned design space exploration

This subject has 21 records in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [AI assisted EDA](../themes/ai-assisted-eda.md)

## What is being searched

A design space is a set of possible implementations. A processor design can vary buffer sizes, execution units, and scheduling choices. A circuit design can vary component dimensions or layout choices. A model intended for particular hardware can vary its structure. Each combination is a candidate whose correctness and cost must be evaluated.

The number of combinations can grow rapidly even when each individual choice has only a few options. Exhaustive evaluation becomes impractical if a detailed simulation takes minutes or hours. The search must decide which candidate deserves the next evaluation.

## What learning adds

A learned predictor estimates a candidate's behavior using examples that have already been evaluated. It may estimate latency, energy, temperature, or another quantity needed for a decision. An optimizer uses those estimates to decide where to spend the remaining evaluation budget.

There are two distinct errors. The prediction can be numerically inaccurate, and it can lead to a poor decision. A small error is consequential when it causes the search to reject the best candidate. It is also consequential when it causes the search to accept one that violates a hard limit. Conversely, a model can tolerate some numerical error if it consistently identifies valid useful candidates.

## How the selected papers divide the problem

Xsearch addresses the choice between simulators with different costs and accuracy. Its official description names Bayesian optimization and cross-evaluation between simulation levels. Bayesian optimization uses an estimate of both outcome and uncertainty when choosing the next evaluation. The available description establishes this method but does not provide enough quantitative conditions to conclude that it outperforms other searches. [Xsearch official description](https://63dac.conference-program.com/presentation/?id=RESEARCH1186&sess=sess167)

Other records in this group predict different quantities. The captured FUSE-TCAD description concerns physical fields inside a device. G-Power concerns power estimates across GPU designs. Compilation Tells Energy uses information produced during compilation to estimate accelerator energy. TACo ranks candidate neural-network structures using a score intended to avoid training each candidate. Their complete captured records appear below.

Those targets must remain distinct. A method predicting a spatial field must preserve relevant physical behavior. A power predictor must be calibrated against the measurement boundary used for energy or power. A score that ranks model structures must predict the final trained model's quality sufficiently well to guide selection. The common subject is choosing with incomplete information, but each method needs a different reference measurement.

## Why cheaper evaluation can make the answer worse

A search tends to select candidates with favorable predicted scores. If some candidates receive systematically optimistic errors, the search can concentrate on precisely those errors. Repeating the search then does not correct the problem; it can make the problem more pronounced.

Independent final evaluation matters for this reason. Test the selected candidate using an evaluator that was not merely reused to optimize its predicted score. Also inspect some rejected candidates to determine whether the search missed better choices. A successful final check establishes validity for that candidate; broader transfer requires new designs or conditions.

## How to compare the complete process

Give each method the same design tasks and total computing or elapsed-time budget. Include training, collection of labels, failed runs, calibration, and final evaluation. Report the valid result obtained at the end, not just the number of inexpensive predictions made.

The method may reuse a trained model across many future designs. If so, state how much reuse is needed to repay the training cost. If a new technology or workload requires retraining, include that cost in the transfer comparison. A long-term research question is whether these models can provide reliable decisions across changing designs with less total evaluation effort. The current selected descriptions establish candidate approaches, while the records below identify which experimental details remain unverified.

<span id="explanation-dac-2026-research883"></span>

## RTL-Sequencer: a sequence encoding is useful only when timing-critical structure survives it

RTL timing prediction estimates implementation timing before a complete synthesis-and-static-timing flow is available. The estimate can guide early architectural or RTL changes. However, timing is not a property of source text alone. Synthesis, cell choices, constraints, fanout, reconvergent paths, wiring and operating corners all contribute. A model that is numerically close on average can still miss the endpoint that controls timing closure.

RTL-Sequencer is described as linearizing RTL logic cones with breadth-first traversal and applying modern sequence models. It adds sequence shuffling, bidirectional modeling, differentiable modeling and a hybrid graph-sequence architecture. These choices change how long structural context is represented and learned. They do not guarantee that signal direction, reconvergence, fanout or technology-dependent timing behavior remains recoverable. The captured description does not specify tokenization, cone truncation, direction encoding, model objective, synthesis coupling or timing-label generation.

The first gate is timing-label fidelity. Define the reference quantity—endpoint delay, path delay, arrival time, required time or slack. Also identify synthesis, cell library, clock constraints, parasitic/wire assumptions, operating corner and STA tool. Compare absolute and signed error, rank correlation, critical-path recall and slack tails. Also compare false-feasible/false-violation decisions and per-design results against an independent post-synthesis STA reference. A model can improve mean error while missing the path that determines whether the design closes timing.

The second gate is structural and transfer validity. Test reconvergent cones, long paths, high fanout, sequential boundaries, resets, multiple clocks and modules outside the training distribution. Hold out complete designs, RTL families, module sizes, constraints, libraries and technology conditions; distinguish interpolation from design transfer and retraining. Compare a graph model, a sequence model, the hybrid model and ablations of shuffling, bidirectionality and differentiable modeling. Use identical labels and compute. “Sequence-based” does not establish process portability or structural equivalence.

If the predictor drives early timing optimization, include RTL parsing, breadth-first traversal, sequence construction and training/inference in the timing boundary. Also include candidate generation, failed synthesis, calibration and final STA. Report whether selected RTL actually improves independently measured slack, timing-closure rate, area, power and synthesis cost. Prediction speed alone is not an end-to-end optimization result if every candidate still requires the same expensive flow. It is also not one if the surrogate changes which candidate is chosen.

The official description claims significant improvement over state-of-the-art baselines and scalable early-stage RTL timing prediction. It reports no timing error, rank or endpoint results, runtime or model size. It also reports no RTL scale, transfer result, convergence or final optimization outcome. The evidence supports a sequence-based RTL timing-prediction direction. It does not demonstrate scalable timing accuracy, robust design transfer, timing closure or end-to-end optimization benefit.

<span id="explanation-dac-2026-research739"></span>

## Stochastic Diffusion Prior: a learned expert prior is useful only when sizing decisions survive circuit validation

Analog transistor sizing chooses device dimensions and bias-related values. The aim is for a circuit to meet objectives such as gain, bandwidth, noise, linearity, power and area. Each candidate may require a DC, AC or transient simulation, and the search can waste its budget in infeasible regions. Expert knowledge can make the initial search more efficient. However, a prior is a bias over candidates. It is not a device model, a circuit proof or a guarantee that a selected design remains valid across corners.

Stochastic Diffusion Prior (SDP) is described as eliciting domain expertise through an interface based on the gm/ID methodology. It encodes that knowledge as a diffusion prior. It then refines it with new simulation data through a mutual-information-guided diffusion process. It can be integrated with an optimizer such as Vanilla Bayesian Optimization. The mechanism changes proposal and exploration behavior; it does not remove the need for trusted circuit simulation. The captured description does not specify the prior parameterization, observed variables, diffusion schedule or information objective. It also does not specify optimizer coupling, constraints or stopping rule.

The first gate is sizing validity. Define the circuit specification and every objective/constraint. Then verify each selected design with a trusted simulator. Cover DC, AC and transient behavior as applicable, process/voltage/temperature corners, mismatch and stability. Also cover the relevant gain, bandwidth, noise, linearity, power and area measures. Record infeasible proposals, repairs, rejected candidates and constraint violations. An optimizer can improve a proxy or converge quickly. It may still select a design that fails a hard specification after parasitics or a corner is included.

The second gate is prior adaptation. State what expert inputs the gm/ID interface captures and how they become a probability distribution. Also state what simulation observations update it and how uncertainty and noisy evaluations are handled. Finally, state how mutual information chooses the next evidence. Deliberately corrupt or weaken the prior. Compare static-prior, no-prior and adaptive-prior flows with the same initial samples, optimizer, seeds and simulation budget. The test is whether adaptation improves valid design decisions, not merely whether it changes the generated samples.

Speed must include knowledge elicitation, prior construction, diffusion adaptation and optimizer overhead. It must also include all SPICE simulations, failed/infeasible candidates, parallelism and final independent verification. Compare Vanilla BO with and without SDP, manual gm/ID sizing, other AI sizing methods and a static prior. Use identical circuits, PDK, corners, objectives, constraints, initial designs and end-to-end timing boundary. The prior may be reused across circuits or nodes. If so, report the break-even number of designs and the cost of retraining or calibration.

The official description reports up to 92.3× speedup and 27.9× average speedup when SDP is integrated with Vanilla BO. It reports up to 2.0× improvement in key performance metrics and 1.5× on average. It also reports robustness to imperfect prior knowledge and knowledge transfer between technology nodes. It does not define the performance metrics, absolute simulation counts or times, feasibility rate or convergence. It also does not define PPA distribution, circuit count, transfer split or independent validation. The evidence supports an adaptive expert-prior direction for analog sizing. It does not demonstrate universal sample efficiency, calibrated prior accuracy, PPA improvement or transferable end-to-end optimization.

<span id="explanation-dac-2026-research1186"></span>

## Xsearch: multi-fidelity exploration is useful only when cheap simulation preserves the decision

Microarchitecture design-space exploration chooses among processor configurations. These include cache sizes, issue width, queue capacities, pipeline choices and other architectural parameters. Each candidate must be evaluated on workloads, usually with a simulator that estimates performance, energy or another objective. A detailed simulator can be expensive. A coarse simulator can evaluate more candidates but may distort the ranking, constraints or tradeoffs that matter.

Xsearch is described as multi-fidelity Bayesian optimization across simulators with different cost and accuracy. Bayesian optimization maintains a model of the objective and its uncertainty, then selects the next candidate or fidelity to evaluate. Xsearch adds cross-evaluation: information from high-fidelity simulation calibrates or corrects the cheaper exploration signal. This changes where simulation budget is spent. It does not make the low-fidelity simulator ground truth. It also does not remove the need to confirm the selected design with an independent high-fidelity evaluation.

The first gate is decision fidelity. Define the high-fidelity reference quantity, simulator error and calibration target. Compare predicted and high-fidelity performance, energy and constraint values across the design space, including infeasible candidates and Pareto boundaries. Report absolute error, rank correlation, calibration residuals and uncertainty coverage. Also report false-feasible/false-infeasible decisions and whether the method selects the same useful candidates as a high-fidelity search. A low average error can still select a poor processor if the error is concentrated near a hard constraint.

The second gate is a reproducible search contract. State the XiangShan revision, parameter ranges, workloads, warm-up and sampling, objectives and constraints. Also state the initial design, Bayesian surrogate and acquisition function, and fidelity-selection rule. Finally, state calibration data, stopping rule, seeds and parallelism. Count low- and high-fidelity simulations, surrogate training, failed simulations, calibration and final confirmation in the same compute or elapsed-time budget. More low-fidelity points are not an efficiency result unless the final high-fidelity design quality and validity improve under matched conditions.

Transfer requires more than applying the method to one open-source core. Hold out workloads, parameter regions and processor revisions, test repeated seeds and inspect convergence and rejected candidates. Compare low-fidelity-only, high-fidelity-only and single-fidelity search with the same objective, constraints, simulator access, budget and final evaluator. Include the cost of rebuilding calibration when the workload, simulator, architecture or technology changes.

The official description establishes multi-fidelity Bayesian optimization, cross-evaluation and application to the open-source XiangShan high-performance processor core. It reports no numeric improvement, simulator identities, error distribution, convergence, final design quality, feasibility rate, evaluation count or wall-clock boundary. The evidence supports a multi-fidelity microarchitecture-search direction, not demonstrated quantitative superiority, simulator-grounded accuracy or improved processor design quality.

<span id="explanation-dac-2026-research1156"></span>

## FUSE-TCAD: a fast multi-field surrogate is useful only when the fields remain physically coupled

TCAD solves coupled partial differential equations (PDEs) over a device mesh. It obtains spatial fields such as potentials, carrier quantities and currents under geometry, material and bias conditions. Those fields are useful because they explain device behavior and support derived quantities. A scalar prediction can be numerically accurate for one metric. It can still lose the local information needed to diagnose a junction, interface or design change.

FUSE-TCAD is described as a conditional diffusion surrogate. It generates a joint distribution of physical fields while accepting continuous geometry and bias controls. A physics-aware Sobolev-edge regularization term encourages gradient consistency near junctions, and transfer learning uses 20% target-domain data. These mechanisms target field structure and conditioning. However, the captured description does not specify the PDEs, field channels, mesh, boundary conditions or diffusion schedule. It also does not specify number of samples, regularization weight, reference solver, uncertainty handling or target-domain adaptation procedure.

The first gate is physical fidelity. Define each field, unit, resolution, interface condition and reference numerical solve. Compare field values and gradients, PDE residuals, flux/charge/current conservation, boundary error, cross-field identities and derived device metrics. Test junctions, interfaces, sharp gradients, bias corners and rare conditions. A low average relative error can hide a physically invalid field where the device decision is made. A visually plausible sample can do so too.

The second gate is generative and conditioning cost. State the number of denoising samples/steps, stochastic variability, uncertainty calibration, geometry/bias encoding, preprocessing, postprocessing and failure behavior. Evaluate continuous controls between training points and extrapolation outside the training domain. Also report candidate-ranking agreement when the surrogate is used inside an optimization loop. A fast sample is not an optimization gain if it changes which device is selected. It is also not a gain if it requires repeated rejection by TCAD.

The 20% target-domain-data claim also needs a precise transfer boundary. This covers source and target process/device, held-out split, adaptation labels, retraining parameters and comparison surrogate. Include label generation, training, adaptation, diffusion inference, calibration, fallback and final TCAD validation in the time budget. Compare commercial TCAD, scalar regression and field-surrogate alternatives at the same mesh/resolution, error target, target labels and physical conditions.

The official description reports more than 30× speedup over commercial TCAD and relative error within 0.8%. It also reports robust transfer with 20% target-domain data and high-fidelity/cross-field-consistent fields on SOI-FET datasets. It does not expose PDE/error definitions, field resolution, solver or hardware conditions, or uncertainty. It also does not expose transfer baseline, extrapolation, sampling cost or downstream device-design validation. The evidence supports conditional diffusion multi-field TCAD surrogates, not demonstrated PDE-faithful, process-transferable or design-validated near-real-time TCAD.

<span id="explanation-dac-2026-research906"></span>

## LEAP: fast toggle prediction is useful only when activity fidelity and power calibration survive transfer

Dynamic or switching power depends on which signals change and when they change. It also depends on how those changes propagate through a synthesized and laid-out circuit. Per-cycle toggle propagation supplies that activity information but can be expensive when every vector is simulated through the netlist. A learned shortcut can reduce this cost, yet two different errors matter. The model may predict the wrong toggle. Or it may predict a plausible activity pattern that causes the downstream power model to make the wrong design decision.

LEAP is described as a linear-complexity graph transformer with self-supervised pre-training tasks intended to capture circuit structure and functionality. It predicts per-cycle toggle propagation. LEAP-Power integrates this predictor with other machine-learning power models and estimates per-cycle layout power directly from post-synthesis netlists. The mechanism changes how activity labels are produced and consumed. It does not specify the graph representation, clock/reset semantics, sequence window or target event. It also does not specify layout/parasitic features, power boundary, calibration, or fallback to the EDA flow.

The first gate is activity fidelity. Define whether the target is a binary node value, a transition event, a thresholded toggle or another quantity. Also specify cycle alignment, clock domains, resets, unknowns, sequential state and input vectors. Report value error, temporal alignment, precision/recall by event rarity, false negatives on high-power transitions, calibration and per-design/per-vector results. A PR-AUC can be near perfect while many rare high-impact transitions are missed, especially when most cycles are inactive.

The second gate is power-model calibration. State whether power means switching, internal, dynamic, total or energy over a window, and how MAPE handles near-zero values. Compare LEAP-Power with a trusted EDA or measured reference. Cover designs, layouts, voltage, frequency, temperature, corners, activity distributions and technology conditions. Report absolute error, bias, tail error and ranking of candidate designs. Also report whether the model preserves the decision made by the full flow. An average percentage error is not automatically signoff-quality accuracy.

“Transferable” requires a held-out boundary. Test unseen netlist structures, cell libraries, technologies, clock domains, input distributions and rare behaviors without structural or label leakage. Include self-supervised pre-training, graph/feature extraction, label generation, model inference, calibration, fallback and final power validation in the elapsed-time comparison. A speedup that excludes training and labels may be useful for repeated reuse. However, the break-even number of designs must be stated. Bypassing toggle propagation is not necessarily a full EDA-flow speedup.

The official description reports 7.6× speedup over the EDA tool for toggle propagation and PR-AUC of 0.99. It also reports LEAP-Power MAPE of 4.55% for per-cycle layout-power prediction, and 5.3× runtime improvement over a model without LEAP. It does not expose absolute conditions, toggle-value error, power boundary, design/technology split, calibration, rare-event behavior, training/label cost or signoff/silicon validation. The evidence supports learned toggle and early layout-power estimation, not demonstrated transferable signoff-quality power analysis or complete EDA-flow acceleration.

<span id="explanation-dac-2026-research3154"></span>

## Automated datapath gating: a predicted power win is useful only after ODC and post-route checks agree

Datapath gating suppresses computation or data movement when the result cannot affect an observable output. The opportunity depends on an observability don't-care (ODC). For a particular state, input constraint and time window, some internal value may be irrelevant to the output. Adding an enable condition can reduce switching. However, the condition itself adds logic and can alter timing, sequential behavior or reset semantics. A useful flow must therefore prove that the gated datapath is equivalent. It must also prove that the saved switching exceeds the new cost.

The described methodology combines a SAT-based technique for computing valid ODC conditions. It pairs this with a machine-learning power model that predicts the improvement from a gating opportunity. The SAT result proposes when an enable is logically safe. The learned model helps decide whether the opportunity is profitable early in synthesis. The two components answer different questions. Satisfiability does not predict physical power. A power prediction does not prove functional equivalence. The captured description does not specify the SAT constraints, temporal model, ML features/training data, transformation, fallback or checking flow.

The first gate is functional validity. Define outputs, state, input/environment constraints, latency, reset, clock domains, X/unknown semantics and the observation window used by the ODC proof. Prove RTL-to-gated equivalence under those assumptions and test corner cases, illegal inputs, stalls, sequential state and control races. An enable condition can be logically valid for a combinational cone. It can still be invalid after pipelining, retiming, clock gating or incomplete environment assumptions.

The second gate is power calibration. State whether the target is switching, internal, dynamic or total power. Identify the activity source, vector coverage, voltage/frequency, library, parasitics and reference tool. Report signed and absolute prediction error, tail error, post-synthesis versus post-place-and-route error, gating coverage, timing slack and area. The reported “-1%” needs a reference and sign convention. A small average change can be modeling noise. A rare high-activity datapath can dominate the decision.

Automation must include SAT solving, feature extraction, ML training/inference, candidate ranking and gating insertion. It must also include synthesis, placement, routing, timing closure, power analysis, rejected candidates, repair and human review. Compare ungated and manual gating with identical RTL, technology/library, constraints, activity traces, tool versions, seeds, signoff checks and elapsed-time boundary. Measure whether the selected gates remain beneficial after routing, not merely whether the early predictor ranked them correctly.

The official description reports industrial-flow integration, high-accuracy power prediction and fully automated data gating. It also reports an average -1% post-place-and-route dynamic-power result and negligible area/runtime overhead. It does not expose prediction error, absolute power, timing, area, gating coverage, SAT cost, per-design variance or signoff conditions. The evidence supports ODC-aware ML-guided datapath-gating automation, not demonstrated signoff-power accuracy, universal power reduction or negligible cost across designs.

<span id="explanation-dac-2026-research1431"></span>

## G-Power: cross-GPU knowledge can reduce power-model data needs only if transfer is held out and calibrated

Architecture-level GPU power modeling estimates power from a representation of a GPU's structure and activity. It does so without running a full physical power analysis for every design or workload. Such a model is useful when its prediction is accurate enough to guide architecture choices, power limits or design-space exploration. The reference boundary matters. Instantaneous chip power, averaged device power, package power, board power and energy per workload are different quantities.

G-Power is described as a three-phase flow. The first phase is pre-training on additional known GPU chips. The second is attention-inspired aggregation of knowledge across those chips. The third is fine-tuning on a target GPU. The transfer mechanism can expose common relationships between architecture features, activity and power. It can potentially reduce the number of expensive labels needed on the target. It does not by itself establish that the representation captures the target GPU's power behavior. It also does not establish that the model is calibrated under a new voltage, frequency, temperature or workload.

The first gate is measurement validity. State whether the target is instantaneous or average power, chip/package/board power or energy. Also identify the sensor or simulator, sampling interval, voltage/frequency state, temperature and idle/background subtraction. Report signed and absolute error, MAPE definition, tail error, bias and correlation by GPU, workload and operating condition. A good average can hide systematic error on high-power kernels or an offset that makes an architecture decision wrong.

The second gate is transfer validity. Hold out complete GPU designs or generations. Keep near-duplicate workloads out of train and test. Separate three cases: training only on source GPUs, zero-shot prediction on the target, and fine-tuning with a declared target-label budget. Compare against AccelWattch, microbenchmark-only training and other models with the same counters, features, workloads, calibration, sampling and hardware boundary. Report pre-training, aggregation, fine-tuning and inference cost, along with uncertainty and failed or out-of-range predictions.

The official description reports average MAPE of 14% and correlation coefficient R of 0.88 on four modern NVIDIA GPUs. These are described as 22% lower MAPE and 0.36 higher R than AccelWattch. The captured evidence does not identify the GPUs, workload distribution, split, labels or measurement boundary. It also does not identify per-GPU errors, calibration conditions or resulting energy/design decisions. It supports a knowledge-aggregated GPU power-modeling direction, not demonstrated cross-GPU generalization or reliable energy-guided architecture improvement.

<span id="explanation-dac-2026-research1474"></span>

## Compilation Tells Energy: compiler features can predict accelerator power only after physical calibration

An RTL generator produces an accelerator implementation from hardware and workload choices. Before synthesis, the compiler intermediate representation (IR) already exposes information about operators, tensor shapes, tiling, fusion and scheduling. That information can help predict power because software mapping and hardware structure jointly determine switching and data movement. It remains a proxy. The IR does not directly contain library cells, wire capacitance, clock-tree behavior, memory implementation or voltage-dependent physical activity.

Compilation Tells Energy is described as extracting compiler-IR features. It applies multi-task learning to estimate accelerator power early in an RTL-generator workflow. The push-button flow changes the feature and prediction path, potentially making feedback cheaper for designers. It does not establish that the predicted quantity matches measured power or that the model ranks design choices correctly. It also does not establish that a new generator or compiler exposes the same semantics.

The first gate is reference calibration. Define dynamic versus total power, peak versus average, accelerator versus system boundary and power versus energy per inference. Name the simulator, synthesis flow or sensor, and fix technology, clock, voltage, activity assumptions, memory conditions, sampling and thermal state. Report absolute and relative error, bias, tail error and rank correlation. Then check whether model errors change the selected design or violate a power limit.

The second gate is transfer and leakage control. Split by networks, operators, shapes, generator configurations and accelerator architectures rather than randomly splitting near-identical compiler traces. Test held-out Gemmini and hls4ml cases, new workloads, new generator/compiler versions and unfamiliar mappings. Compare architecture-level simulators, generic ML predictors and manual analysis with the same IR, reference evaluator, hardware conditions and total budget. Include IR extraction, training, inference, label collection, retraining, failed cases and final synthesis or hardware confirmation.

The official description claims practical accuracy and push-button power-aware agile design, validated on Gemmini and hls4ml. The captured evidence does not expose numerical error, synthesis correlation, model scope or technology. It also does not expose clock/voltage conditions, label cost or end-to-end energy accounting. It supports compiler-informed early power modeling, not demonstrated calibrated silicon power prediction or universally power-aware accelerator design.

<span id="explanation-dac-2026-research2048"></span>

## Multi-die FPGA floorplanning: a congestion predictor must survive the real placement-and-route flow

HLS chooses an accelerator structure and schedule. A multi-die FPGA implementation must also assign logic and memories to physical slots and route connections across dies. Cross-die links can add delay, while local concentration of resources or pins can make a candidate unroutable. A floorplan-quality predictor is therefore a search surrogate. It can reduce the number of expensive Vitis implementations. Its output is not itself a legal placed or routed design.

The described method uses a slot-level graph neural network to predict floorplan quality and congestion. It then integrates that predictor into HLS design-space exploration. The graph should expose slot capacity, resource types, connectivity, die boundaries and the accelerator's placement demand. The captured description does not specify that graph, the labels, the prediction-to-parameter policy or the constraints enforced before Vitis. A high classification score can still miss a narrow routing bottleneck or a cross-die timing failure.

The first gate is implementation validity. Check legal resource capacities, die assignments, clock and pin rules, placement and routing completion. Also check congestion maps, cross-die crossings and post-route timing with the actual Vitis flow. Report false positives, false negatives, unroutable candidates, repairs and HLS functional equivalence. Frequency should be identified as post-route closure or an estimate; the two are not interchangeable.

The second gate is total search cost and hardware tradeoff. Include feature construction, GNN inference, candidate generation, Vitis compilation, placement, routing, failed iterations and any repair. Hold FPGA family, die/interposer topology, speed grade, Vitis version, clock target, resource limits, routing settings, seeds and benchmark set fixed. Report LUT/FF/BRAM/DSP use, power, cross-die traffic, worst-case timing and per-design results, not only average frequency or predictor accuracy.

The official description reports 84.13% congestion-prediction accuracy, 0.86 F1-score and 0.58ms average inference latency. It reports an unroutable and 318.2MHz case improved to 329.2MHz and 330.3MHz. It also reports average frequency improvement of 11.2% with a 23.8% maximum, and 30.9% lower benchmark execution time. The captured evidence does not expose design splits, device/tool versions, routing status, PPA, per-design outcomes or complete timing boundaries. It supports GNN-guided multi-die FPGA floorplan exploration, not demonstrated portable routed-timing improvement across FPGA flows.

<span id="explanation-dac-2026-research1878"></span>

## Hardware-aware BEV NAS: real-time detection is a joint accuracy, sensor and deployment claim

Bird's-eye-view (BEV) 3D detection converts camera and LiDAR observations into a shared spatial representation, then predicts object classes and locations. The representation, sensor preprocessing, feature fusion, detection head and runtime implementation jointly determine accuracy and latency. A neural architecture search (NAS) method changes which model is selected. It does not make the selected model real-time under every sensor rate, resolution, power mode or deployment pipeline.

The described framework constrains the NAS space using hardware considerations. It adds a lightweight depth-estimation network plus LiDAR-camera cross-attention in the BEV conversion path. The depth estimator can improve geometric alignment, while cross-attention lets one modality use information from the other. Those additions must be evaluated together with preprocessing, voxelization or projection, feature encoding, detection, postprocessing and memory movement. A lower network FLOP count is not enough if irregular fusion or memory traffic dominates Jetson execution.

The first gate is detection validity. Fix the nuScenes split, class set, range, coordinate convention, sensor synchronization, point sampling, camera resolution and evaluation code. Report mAP by class and distance, precision/recall, missed and duplicate objects, calibration and robustness to missing or delayed modalities. Hold the training recipe and augmentation budget constant against the baseline. Separate the contribution of hardware-aware search, the depth estimator and cross-attention with ablations.

The second gate is end-to-end deployment measurement. State Jetson AGX Orin software, TensorRT or compiler versions, precision, clocks, power mode, batch size, memory use and thermal state. Measure sensor-to-decision latency, throughput and tail latency, including capture, preprocessing, transfers, inference and postprocessing. Also report power and energy per frame. Search cost, retraining, compilation, engine building and failed candidates belong in the total design cost. This holds even if they are not part of steady-state FPS.

The official description reports 70.1% mAP on nuScenes, a 2.3 percentage-point improvement over baseline. It also reports 35.6 FPS on Nvidia Jetson AGX Orin. It does not expose model configuration, input resolution, class/distance breakdown, latency distribution or power. It also does not expose memory, thermal conditions, preprocessing boundary, search cost or baseline hardware settings. The evidence supports hardware-aware multimodal BEV architecture search, not demonstrated universal real-time autonomous-driving suitability or a complete accuracy-throughput-energy improvement.

<span id="explanation-dac-2026-research2083"></span>

## CHiRM-DSE: a fast HLS evaluator helps only if it preserves the ranking that matters

HLS maps a program into hardware through choices such as loop unrolling, pipelining, tiling, array partitioning and interface directives. The pragma space can be enormous. Each candidate may require synthesis or downstream implementation to measure resource use and performance. A DSE method therefore has two linked responsibilities. It must select promising candidates. It must also estimate their quality without spending the full evaluation cost on every point.

CHiRM-DSE is described as hierarchical design-space decomposition, rule mining to guide search, and a CodeLLM evaluator for design points. Decomposition and rules prune or prioritize candidates; the CodeLLM surrogate predicts QoR faster than direct HLS. These mechanisms alter search and evaluation cost. A plausible code-level prediction is not itself a synthesized circuit, timing result or resource-feasible implementation.

The first gate is evaluator ranking. Define the HLS tool, FPGA family, clock constraint, directives, compiler, resource limits and QoR objective. Split benchmarks and pragma families so that test candidates are not near-duplicates of training examples. Report prediction error and rank correlation for latency, initiation interval, LUT/FF/BRAM/DSP use and power, plus invalid or failed synthesis cases. A surrogate can have good average error while misordering the few candidates on the Pareto frontier.

The second gate is search fairness. Hold the four benchmarks, initial observations, random seeds and total wall-clock budget constant. Also hold parallelism, tool cache, synthesis timeout and final HLS/implementation evaluator constant. Compare exhaustive search, tuned and untuned metaheuristics, prior GNN evaluators and state-of-the-art DSE methods. Include rule-mining, decomposition, CodeLLM inference, prompt/model training, candidate repair and final re-evaluation costs. Check whether public code reproduces the same tool/version behavior and whether CodeLLM training or benchmark leakage changes the result.

The official description reports better QoR than the state of the art under equal time budgets on four HLS benchmarks. It claims a CodeLLM evaluator faster than direct HLS and more accurate than prior GNN evaluators. Demo code is released. It supplies no numeric QoR, evaluator error, search time, benchmark names, FPGA/tool conditions, frontier coverage or artifact reproduction. The evidence supports rule-guided hierarchical HLS exploration with a learned evaluator. It does not demonstrate portable QoR superiority or implementation-quality prediction across FPGA flows.

<span id="explanation-dac-2026-research1971"></span>

## ATPG-free test-point insertion: learned controllability is not measured fault coverage

Test-point insertion adds control or observation access to a circuit. Scan patterns can then sensitize and observe faults more easily. The optimization is difficult because adding a point can improve one region. It can also increase area, timing, routing, scan complexity or power. Controllability describes how readily a signal can be driven to a value. Observability describes whether its effect can reach an observation point. Neither proxy is itself fault coverage or a valid production test result.

The described pipeline trains an autoencoder on bit sequences to form functional embeddings. It propagates those embeddings through reconvergent regions and infers controllability from the embeddings. It uses saliency maps to estimate observability. It aims to avoid ATPG labels and reinforcement-learning search overhead. The central question is whether those self-supervised signals rank useful insertion sites. This must hold when reconvergent logic, sequential state, scan constraints and the actual fault model are present.

The first gate is test-quality validation. Specify stuck-at, transition, bridging, delay or other fault models, and scan architecture. Also specify clock/reset assumptions, sequential depth, pattern constraints and the ATPG reference. After inserting points, run an independent ATPG flow. Report pattern count, detected faults, fault coverage, untestable faults, aliasing, pattern-generation failures and diagnosis quality. Evaluate clean and unseen circuit structures, not only bit sequences or graph regions used to train the embedding.

The second gate is implementation cost. Constrain legal insertion locations and report point count, area, timing, power, routing, scan-chain length, test-data volume and tester time. Compare traditional testability metrics, supervised learning with ATPG labels and reinforcement learning. Match the circuit suite, fault model, point budget, implementation library and computational budget. Include self-supervised training, embedding propagation, saliency computation, candidate selection, ATPG verification and any manual repair in the end-to-end cost.

The official description claims effective TPI without ATPG dependency or RL overhead. It supplies no pattern-count reduction, fault coverage, circuit suite or area/timing cost. It also supplies no training time, fault model, scan conditions or generalization result. The evidence supports an ATPG-free learned testability-ranking direction. It does not demonstrate production test improvement. It also does not demonstrate equivalence between embedding-derived controllability/observability and measured fault coverage.

<span id="explanation-dac-2026-research1440"></span>

## TACo: a zero-cost score must predict trained accuracy and real hardware, not just rank untrained networks

Vision Transformer architecture search chooses among candidate patch embeddings, depths, widths, attention structures and MLP configurations. A candidate that looks promising before training can become poor after optimization. A candidate with low operation count can be slow or energy-hungry on the target device. Multi-objective search must therefore preserve the distinction between a cheap proxy, a trained model's quality and a measured deployment result.

TACo is described as a training-free hardware-aware search using a Hypervolume-based Unified Zero-Cost Score. Its zero-cost accuracy score combines layer-wise gradient stability, weight-gradient coupling and gradient-modulated activation stability. The HV-score combines that accuracy proxy with latency, energy and activation memory. It does so through Pareto and hypervolume selection. These components can reduce candidate-training cost. They do not establish that the proxy is calibrated after training. They also do not establish that hardware estimates include the complete inference path.

The first gate is ranking validity. Define the ViT search space, initialization, batch/input resolution, data split, zero-cost calculation, training recipe and final accuracy measurement. Compare proxy rankings with fully trained accuracy on held-out architectures. Report rank correlation, top-k regret, Pareto-frontier recall and variance across seeds. Guard against weight sharing, data leakage and search-set overfitting. A score can appear strong on CIFAR-10 or ImageNet-1K while failing under a changed task or architecture family.

The second gate is hardware validity and objective accounting. Measure latency, energy and activation memory on named devices. Fix the compiler, precision, batch size, clocks, thermal state and input pipeline. Include preprocessing, transfers, operator kernels, memory allocation, synchronization and postprocessing. Report how hypervolume reference points, normalization and constraints affect selections. Compare trained multi-objective NAS, single-objective zero-cost search and random or evolutionary baselines. Use the same candidate, training and wall-clock budgets.

The official description reports CIFAR-10 and ImageNet-1K experiments that reduce search from GPU-days to GPU-hours. They also identify a balanced ViT architecture. It does not provide absolute accuracy, candidate counts, search space or proxy error. It also does not provide hardware calibration, energy boundary, reference points or final deployment measurements. The evidence supports a training-free multi-objective ViT-ranking direction, not demonstrated accuracy-preserving hardware transfer or general search superiority.

<span id="explanation-dac-2026-research2177"></span>

## GTX: fast parasitic prediction is useful only when the electrical decision survives extraction error

Parasitic extraction converts a layout's geometry, materials and connectivity into resistance, capacitance and coupling values used by post-layout simulation. In analog circuits, small errors near a pole, matching constraint, settling limit or stability boundary can change the design decision. This can happen even when an average parasitic error appears small. A predicted-parasitics netlist is therefore a surrogate for an electrical model, not merely a faster file format.

GTX is described as a customized parasitic representation combined with hierarchical graph neural networks and global attention. Local device interactions can capture nearby geometry and connectivity, while global attention can represent long interconnect dependencies. The method must still define which layout features, nets, coupling terms and process assumptions are represented. It must also define how the predicted netlist preserves units, reciprocity, sparsity, boundary conditions and simulator semantics.

The first gate is extraction fidelity. Split circuits and layouts by topology, geometry family and design, not only by randomly sampled nets. Evaluate resistance, capacitance and coupling distributions, worst-case net error and failed predictions. Also evaluate correlation of extracted-versus-predicted values across process, voltage, temperature and geometry corners. Then run an independent commercial or trusted extractor. Compare gain, bandwidth, delay, phase margin, noise, settling and other design quantities. Close waveform agreement on selected circuits does not establish signoff-grade fidelity.

The second gate is speed and deployment accounting. Separate model training, layout feature construction, graph inference, netlist writing, simulator setup, convergence failures and post-processing from commercial PEX runtime. State PDK, node, layout size, extractor settings, hardware and parallelism. Compare prior ML predictors and commercial PEX on identical layouts. Also report whether the predicted netlist changes optimization choices or only reproduces already selected designs. Include out-of-distribution layouts, new process nodes and coupling-dense cases.

The official description reports higher accuracy than prior ML-based methods and predicted-netlist simulation agreement with commercial extracted netlists. It also reports 232.7× faster parasitic inference and up to 8.4× faster simulation. It does not provide absolute error, failed circuits, PDK/process diversity, corner coverage, training cost, hardware boundary or downstream analog metrics. The evidence supports a graph-based parasitic surrogate for design iteration, not demonstrated signoff-grade extraction or universal analog-design acceleration.

<span id="explanation-dac-2026-research2884"></span>

## Voyager: configurable accelerator generation is not the same as a valid tapeout-ready design space

An end-to-end DNN accelerator flow has to connect four contracts. They are the architecture parameters, generated RTL/HLS implementation, the compiler's tensor and quantization mapping, and the measured hardware behavior. A design point is useful only if it synthesizes and meets its timing and resource constraints. It must also compute the intended model within its numerical tolerance. It must be evaluable with a comparable PPA boundary. Broad parameterization expands the search space. It does not prove that every point is legal or that the compiler and RTL agree.

Voyager is described as an HLS-based generator with configurable processing elements, on-chip buffers, external-memory bandwidth, technology nodes and clock frequencies. It supports built-in and custom datatypes, arbitrary-length floating point, posit and integer formats, and per-tensor scaling and microscaling. It also supports a PyTorch-based compiler with quantization, operation fusion and tiling. The central artifact is the connection among these layers. Datatype encoding, accumulation, saturation/rounding, tiling, buffer capacity, memory traffic and generated control must have one consistent semantics.

The first gate is functional and numerical correctness. Compare compiled accelerator outputs with a high-precision software reference. Cover models, layers, shapes, sparsity, quantization formats, overflow/rounding, fused operations and edge cases. Report unsupported operators, compiler fallbacks, failed HLS/synthesis, resource violations, deadlocks and accuracy by model and datatype. Full-dataset accuracy evaluation is meaningful only when the generated design actually executes the same model. The evaluation must also include all conversion and unsupported-operation handling.

The second gate is implementation and DSE validity. State PDK/technology node, HLS tool, clock constraint, memory interface, PE/buffer parameters and bandwidth. Also state place-and-route/signoff boundary and whether area/latency are estimated or measured. Compare prior generators, manual DSE and hand-crafted accelerators under matched models, datatypes, compiler optimization, process, clocks, workloads and resource limits. Include compiler generation, HLS, synthesis, implementation, failed candidates and search time. Report utilization, latency, throughput, area, power, energy, memory traffic and timing closure rather than only a favorable design point.

The official description claims up to 99.8% utilization. It also claims up to 61% lower latency and 56% lower area than prior generators. It also claims comparable performance to hand-crafted accelerators, broad datatype/quantization support and tapeout-oriented generation. It does not provide absolute PPA, synthesis/signoff evidence, compiler coverage, technology-node conditions, search cost or numerical failure cases. The evidence supports a configurable HLS/compiler co-design framework, not demonstrated tapeout readiness or universal accelerator superiority across design points.

<span id="explanation-dac-2026-research2385"></span>

## UNCHARTED: a transient surrogate must remain faithful when it becomes a design optimizer

Analog transient simulation solves how node voltages and currents evolve. It does so under device models, circuit topology, input waveforms, initial conditions and process parameters. A surrogate can be much faster than SPICE by learning that trajectory. However, the relevant error is not only pointwise waveform similarity. A small error near a threshold, settling time, oscillation, stability boundary or specification limit can change a sizing decision.

UNCHARTED is described as a hierarchical auto-regressive spatio-temporal graph neural network with exogenous driving inputs. Circuit components and their connections form a graph. Temporal state is advanced step by step. Low-rank adaptation represents changes in component sizing. Back-propagation then supports inverse design. These mechanisms change how simulation outputs are approximated and how gradients are obtained. They do not ensure that generated sizes are legal, stable, manufacturable or correct under the original circuit equations.

The first gate is surrogate fidelity across the intended domain. Define topology families, device models, input waveforms, time steps, initial conditions, process/voltage/temperature corners and observables. Partition training, validation and test circuits by topology and design family, not only by waveform samples. Report absolute and relative waveform error, timing/settling error and extrema. Also report failed or unstable rollouts, long-horizon drift and worst-case error near design constraints. A similarity score above 95% on a subset of circuits cannot establish robust corner or out-of-distribution behavior.

The second gate is inverse-design validity. Constrain sizes to legal ranges and quantization. Re-simulate every proposed circuit with an independent SPICE configuration. Compare delay, gain, bandwidth, power, stability, noise and area under the same specifications. Include the cost of surrogate training, adaptation, gradient iterations, rejected candidates and final SPICE verification. A fast inverse-design loop can optimize surrogate artifacts if the final evaluator is not independent.

The official description claims up to 241.9× simulation acceleration. It also claims over 95% similarity to SPICE in more than 70% of tested circuits. It also claims delay-chain and amplifier optimization examples. It does not provide circuit counts, topology split, process corners or similarity definition. It also does not provide error distribution, training cost, solver settings, design constraints or final-quality results. The evidence supports a learned analog-transient modeling and inverse-design direction, not demonstrated universal SPICE fidelity or circuit-design improvement.

<span id="explanation-dac-2026-research1519"></span>

## AgenticDSE: multi-agent search is useful only when the search space and evaluator are trustworthy

A chiplet accelerator is assembled from multiple dies or functional blocks whose
compute, memory, communication and packaging choices interact. A design-space
exploration (DSE) system proposes a candidate, evaluates its objectives, and
uses the result to choose the next candidate. The expensive step is usually
not writing down a configuration. It is obtaining a credible latency, energy,
area, bandwidth, thermal or correctness result for that configuration.

AgenticDSE is described as three cooperating large language model agents: an
exploration orchestrator, an architecture analyst and an optimization engineer.
The analyst is intended to expose domain structure. The orchestrator coordinates
the search. The engineer applies the resulting optimization process. The
description also names analysis-driven search-space refinement, phase-wise
Bayesian optimization and ensemble surrogate modeling. These components change
how candidates are represented and selected. They do not make a candidate
legal, manufacturable or correctly evaluated by themselves.

The first boundary is the design-space contract. A reproducible system must
state the chiplet templates, die count, compute and memory options, topology,
and link widths and rates. It must also state buffer sizes, placement/package constraints, process and
technology assumptions, and which combinations are forbidden. Refining the
space can remove obviously poor candidates. However, an LLM-generated constraint can
also remove the best design or admit an infeasible one. Record every refinement
and the reason for it. Record the candidate count before and after it. Also record whether a
trusted checker independently accepted the remaining candidates.

Bayesian optimization uses observations from evaluated candidates to select new
ones, often balancing predicted objective value against uncertainty. An
ensemble surrogate can represent disagreement between predictors, but the
disagreement is not automatically calibrated uncertainty. Phase-wise search
also needs a defined phase transition. It must say which observations
trigger it and which variables are still allowed to change. It must also say how surrogate state is transferred, and
whether previous candidates remain eligible. Otherwise “multi-phase” describes
an implementation label rather than a reproducible search policy.

The Pareto front is the set of candidates with a specific property. For each, no other candidate is at
least as good on every declared objective and strictly better on one. A distance
to a “real Pareto front” depends on how that front was constructed and
which objectives are normalized. It also depends on whether all candidates were exhaustively or
approximately evaluated. Diversity similarly depends on the coordinate or
objective-space definition and the sampled region. A search can move closer to
one reference front while missing an entire family of feasible designs. Report
the reference-front construction, objective units, feasibility filtering,
normalization, hyperparameters, seeds, failed evaluations and per-run results.

Token consumption is a resource of the agent interface, not a hardware-quality
metric. Fewer input or output tokens can mean shorter prompts, fewer reasoning
steps, or a different amount of domain information. They do not establish lower
simulation time, lower energy, better PPA, or lower human effort. Charge for
prompt construction, model calls, tool calls, surrogate training, candidate
evaluation, retries, invalid proposals and human review. Compare against the
same model family, context, tool access, stopping rule and total wall-clock or
compute budget.

The captured description reports up to 36.9% lower average distance to the real
Pareto front and 66% higher explored-front diversity. It also reports 46×/18× lower input and
output token consumption than prior LLM-based solutions. These are bounded
source claims, not a demonstrated universal chiplet-accelerator improvement.
The description does not identify the accelerator templates, chiplet process or
package, objective definitions or surrogate features. It also does not identify exploration budget, number
of seeds, evaluator, baseline implementation, PPA values, feasibility rate or
transfer split. Thus the evidence supports a proposed multi-agent DSE workflow,
not independently reproducible PPA or manufacturing conclusions.

A convincing follow-up would hold the candidate space, evaluator, initial
designs, total evaluations, random seeds and stopping criterion constant. It would do so across
black-box Bayesian optimization, prior LLM-DSE, single-agent analysis and
AgenticDSE. It would report valid-candidate rate, search overhead, best-so-far
PPA, hypervolume, Pareto distance and diversity per seed. It would then re-evaluate
selected designs with an independent architectural and physical flow. Test a
held-out chiplet template or technology and include the cost of correcting an
invalid or misleading agent proposal. Until those conditions are exposed, the
claim remains a promising search-orchestration direction. Evidence about transfer
and end-to-end design value remains open.

<span id="explanation-dac-2026-research577"></span>

## Hyb-HANAS: a calibrated quantum-cost proxy must survive actual device execution

Quantum machine-learning architecture search chooses a quantum circuit and a classical network together. The quantum portion is not characterized by gate count alone. Native-gate duration, two-qubit routing, repeated shots, decoherence and device noise matter too. They can make two circuits with similar abstract size have very different execution cost and output quality. A cost model therefore influences which architectures are searched, but it is not itself a quantum execution result.

The source proposes Hyb-HANAS, a multi-objective NAS procedure using NSGA-II to optimize accuracy, execution time and parameter count. Its quantum cost model uses real-device calibration data and includes gate durations, routing overhead and noise-induced inefficiency. A classical model converts FLOPs into equivalent units. The two sides can then be combined into one hybrid cost metric. This changes the search objective and candidate ranking. It does not establish that the analytical estimate remains accurate after compilation or on a new calibration snapshot. It also does not establish this for a circuit that is actually executed on hardware.

The first gate is cost-model validity. Define the native gate set, device topology, compiler/transpiler, routing policy and gate-duration table. Also define error and coherence assumptions, number of shots, queue/compilation boundary and calibration age. Compare predicted cost with independently measured wall-clock time, routed operations, fidelity or success probability and energy where relevant. Use held-out circuits, workloads and calibration conditions. A model calibrated on the same circuits it ranks can reward its own errors.

The second gate is search validity. State the hybrid architecture space, quantum embedding and ansatz, qubit count, and depth and two-qubit-gate limits. Also state datasets, train/test split, optimizer, seeds, NSGA-II population and evaluation budget. Report convergence, Pareto-front construction, candidate failures, quantum and classical training cost, shots and retraining. Compare accuracy-only NAS, hand-designed circuits and simpler gate-count/depth costs under the same compiler, device, noise, training and final-evaluation boundary. Ablate the calibration, routing, noise and classical-FLOP terms to show which term changes the selected architectures.

The official description establishes a hardware-aware hybrid quantum-NAS proposal. It provides no numerical accuracy, circuit depth or calibrated-versus-measured cost error. It also provides no hardware execution time, noise/fidelity result, Pareto quality, search overhead or held-out-device validation. Device calibration may be specific to one processor and become stale as operating conditions change. The evidence supports calibrated-cost-guided QML architecture search, not demonstrated quantum advantage, calibrated execution-cost accuracy or transferable hardware benefit.

<span id="explanation-dac-2026-research1859"></span>

## iPCL-M: a fast layout metric is useful only if the optimized result remains physically legal

ASIC physical design turns a gate-level netlist into placement, routed wires and eventually a GDS-II layout. Routing metrics such as wirelength, delay, slew, resistance and capacitance are coupled. Changing one path can alter congestion, parasitics, timing and the legality of neighboring connections. A learned metric evaluator can make search cheaper, but its prediction is not itself a routed or signoff-checked layout.

iPCL-M is described as a pre-trained chip-layout model inside a Generate--Evaluate--Optimize--Generate (GEOG) loop. A pre-routing generation model predicts routing metrics. Post-processing enforces connectivity. An evaluation model estimates the candidate. Optimization feeds the result back into generation. The claimed mechanism changes how candidates are proposed and scored. It does not establish that the layout representation transfers across netlists or process conditions. It does not establish that zero post-processing error means physical validity. It also does not establish that the selected candidate survives extraction and timing signoff.

The first gate is metric calibration. Define the movement unit, relative-error denominator, and net and cell weighting. Also define timing and slew definitions, resistance/capacitance extraction, clock treatment and congestion boundary. Report absolute error, bias, tail error and per-design results on held-out layouts, netlists, design families, technologies and routing conditions. Compare the learned evaluator with iSTA and task-specific predictors using the same input data, reference flow, constraints and hardware. A 336× evaluator speedup must state whether preprocessing, model inference, reference labels and failed cases are included.

The second gate is physical validity and optimization cost. A post-processing step that makes a predicted metric numerically exact may only reconstruct a target value. It does not prove legal geometry or correct parasitics. Run connectivity, design-rule, antenna, density, extraction, static-timing and signal-integrity checks with named PDK/tools. Report unrouted nets, repairs, violations, timing closure, area, power, wirelength and total GEOG time across every iteration. Compare against handcrafted features, task-specific learned models and commercial routers under identical netlists, placement, constraints, technology and signoff boundary. “Superior to commercial tools” needs per-design results and a defined key-metric set, not only a favorable aggregate.

The official description reports 1% mean relative error and below-one-movement-unit mean absolute error for pre-routing generation. It reports zero MRE/MAE after post-processing with connectivity. It reports evaluation comparable to iSTA with a 336× speedup. It also reports improvements of 10.49% wirelength, 13.03% delay, 14.85% slew, 10.51% resistance and 6.46% capacitance. It also claims routing results superior to commercial tools on key metrics. The captured evidence omits design splits, metric units, PDK/node/tool conditions, error tails, search cost, PPA, routing failures and signoff evidence. It supports a learned closed-loop layout-metric optimization direction, not demonstrated transferable or signoff-quality physical-design improvement.

<span id="explanation-dac-2026-research365"></span>

## Practice-informed macro placement: a useful RL action mask still needs routed timing closure

Macro placement assigns large memories, IP blocks and other fixed-shape objects before standard-cell placement and routing. Their positions determine wirelength, congestion, pin access, whitespace and power-domain legality. They also determine the timing of the routes that will later connect them. A generic RL agent can spend many actions on invalid or impractical layouts. Design practices can constrain the search. However, a constrained proposal is not automatically legal or signoff-quality.

The described framework embeds practice through an action mask. The mask covers peripheral placement, dead-space avoidance and proximal placement of macros that share design hierarchy and physical footprint. It forms macro clusters from hierarchy and footprint and uses clusters as placement units. It jointly explores cluster location and tiling pattern with a compaction method intended to reduce grid waste. These mechanisms change the action space and search granularity. They do not specify mask semantics, cluster thresholds, reward terms, legality repair, pin/keepout handling, congestion model or detailed-flow integration.

The first gate is physical validity. Check macro overlap and orientation, halos, blockages, power domains, density, pin access and high-fanout nets. Also check clock structure, routing completion, extraction and static timing after detailed placement and route. Record invalid proposals, repairs, unroutable designs, design-rule violations, timing failures and post-route WNS/TNS. An action mask can exclude known bad moves while still creating a legal-looking placement that blocks routing or worsens parasitics.

The second gate is search and cost accounting. Expose cluster formation, compaction/grid rules, action masking, and reward terms and normalization. Also expose exploration, seeds, training data, model inference, failed flow runs and stopping criterion. Count placement steps together with mask computation, clustering, compaction, repair, placement, routing, extraction, timing and human review. Compare expert heuristics, standard RL and commercial placers. Use the same netlists, floorplan, macro rules, PDK/tools, timing constraints, seeds, repair budget and post-route boundary.

Practice priors need a transfer test. Hold out complete industrial designs, hierarchy patterns, macro mixes, process/node and constraint regimes. Vary aspect ratios, blockages, high-fanout structure and congestion. Report per-design results, timing-closure/routability rate, wirelength, congestion, area, power, absolute WNS/TNS, runtime and tails rather than only an average improvement. A policy trained on one organization's floorplanning style may reproduce that style without learning a portable physical objective.

The official description claims expert-level placement quality and consistent improvement over three commercial macro placers on industrial designs. It also claims reduced turnaround time. It also claims up to 25.37% WNS and 39.51% TNS improvement over five SOTA placers on public benchmarks. It does not expose absolute WNS/TNS, wirelength, congestion, area, power, runtime, routability, timing-closure rate, design split or post-route conditions. The evidence supports practice-informed RL macro placement, not demonstrated portable expert parity, routability, timing closure or full-flow turnaround improvement.

<span id="explanation-dac-2026-research2560"></span>

## Expert-level RL placement: learning an expert endpoint is not the same as learning a transferable physical objective

Placement assigns cells and macros to physical locations before routing. A good placement must balance wirelength, density, congestion, pin access, timing, power and later routing feasibility. These objectives interact. A placement with short estimated connections can create a local congestion hotspot or a timing failure after parasitic extraction. An RL reward therefore determines which physical compromises the agent learns. However, reward quality is not the same as implementation quality.

The source proposes learning the latent reward behind expert layouts rather than hand-formalizing an intricate placement process. Starting from final expert layouts, it reconstructs step-by-step expert trajectories and trains from demonstrations or preferences. The resulting reward guides an RL placement policy. This changes the supervision and reward-design mechanism. It does not establish whether the inferred reward identifies causal constraints. It does not establish whether a single expert design is enough to cover other netlists. It also does not establish whether the policy's placements survive the downstream physical-design flow.

The first gate is reward and data validity. State the placement state and action space, trajectory extraction, and demonstration versus preference labels. Also state reward model, normalization, uncertainty, policy algorithm, initialization and repair. Compare against wirelength-only RL, handcrafted multi-objective rewards, expert heuristics and direct imitation. Use the same expert data, seeds and evaluation budget. Test whether reward rankings predict independently measured placement quality. Also ablate the expert-reward, preference and trajectory components rather than attributing every gain to RL.

The second gate is physical validity and transfer. Check legal cell and macro locations, overlaps, density, blockages, pin access, congestion and clock structure. Also check routing completion, extracted parasitics, static timing, slew, area and power with a named PDK and tool flow. Include failed placements, repairs, routing, timing closure and signoff in total cost. Hold out complete designs, netlist families, macro mixes, constraints and technology conditions. “Unseen cases” must be defined. A one-design result must report how much expert data and retraining it consumes.

The official description claims expert-quality layouts, efficient learning from even a single design and good generalization to unseen cases. It provides no design count, held-out split, reward details, wirelength, congestion, timing, PPA, runtime, routability or post-route result. The evidence supports expert-demonstration-guided RL placement, not demonstrated expert parity, transferable placement quality or post-route physical improvement.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2026-research1519"></span>

### Agenticdse: A Multi-Agent Design Space Exploration Framework with Multi-Phase Bayesian Optimization for Chiplet Accelerators

DAC 2026 · Record: `dac-2026-research1519`

[Read the step-by-step explanation](#explanation-dac-2026-research1519)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the AgenticDSE description into a first-principles reading; separates search-space refinement, multi-phase Bayesian optimization, ensemble uncertainty, Pareto-front metrics and token accounting from actual chiplet feasibility and PPA validation.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Chiplet accelerator DSE must search interacting compute, memory, communication and packaging choices, while black-box Bayesian optimization may lack domain structure and LLM-based exploration may consume substantial context and output tokens.

**Mechanism / artifact:**

Three cooperating LLM agents—exploration orchestrator, architecture analyst and optimization engineer—perform analysis-driven search-space refinement, phase-wise Bayesian optimization and ensemble surrogate modeling; prompts, agent handoffs, phase transitions, surrogate features, constraints and evaluator are unspecified.

**Workload — the work tested:**

Chiplet accelerators for LLM inference with a multi-objective design space; chiplet templates, die count, topology, memory/link choices, objective definitions, candidate budget, seeds, feasibility rules, reference-front construction and held-out transfer split are unspecified.

**Hardware and manufacturing assumptions:**

Chiplet-based accelerator architecture and packaging/PPA/interconnect exploration; process, die/package technology, architectural simulator, physical evaluator, thermal model, manufacturing constraints and compute/tool versions are unspecified.

**Baseline — the comparison method:**

Black-box Bayesian-optimization DSE

Prior LLM-based DSE solutions

Same candidate space, initial designs, evaluator, model/tool access, total evaluations, seeds, stopping rule, invalid-candidate handling and wall-clock/compute budget are unspecified

**Reported measurements:**

The official description reports up to 36.9% lower average distance to the real Pareto front, 66% greater explored-front diversity, and 46x/18x lower input/output token consumption; it reports no objective units, hypervolume, valid-candidate rate, PPA values, runtime, seeds or per-run distribution.

**Limits on the conclusion:**

Pareto distance and diversity are conditional on the reference-front construction, objective normalization, feasibility filter and sampled region. Reproduce the front definition, report per-seed results and independently evaluate selected designs rather than treating a surrogate-ranked candidate as physically valid.

Token reduction is an agent-interface metric, not proof of lower simulation time, energy, PPA or human effort. Include prompt construction, model calls, tool calls, surrogate training, retries, failed evaluations, repair and review in the end-to-end cost boundary.

The description omits agents' prompts and handoffs, chiplet templates, design objectives, budgets, evaluator and transfer conditions. The evidence supports a proposed multi-agent DSE workflow, not independently reproducible chiplet PPA improvement or manufacturing transfer.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, agent trace audit, reproduced pareto front construction or independent chiplet/ppa validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1519&sess=sess113)

DAC 2026 official description; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, agent traces or executed DSE artifact.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** black-box Bayesian optimization DSE

prior LLM-based DSE solutions

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1519&sess=sess113

**Hardware or process assumptions:** Chiplet-based accelerator architectures with a multi-objective PPA/interconnect design space; chiplet technology, packaging, and evaluation tools are unspecified.

**Limits:** The description omits agent prompts, surrogate features, design objectives, exploration budgets, and accelerator/tool identities.

Pareto distance and diversity depend on the sampled design space and reference front; transfer beyond the tested chiplet templates is unknown.

Official description only; agent outputs and DSE reproducibility require paper-level verification.

**Method or artifact:** Three cooperating LLM agents, analysis-driven search-space refinement, phase-wise Bayesian optimization, and ensemble surrogate modeling.

**Metrics:** 36.9% reduction in average distance to real Pareto front

66% increase in explored Pareto-front diversity

46x lower input-token consumption

18x lower output-token consumption

**Problem:** Chiplet accelerator design-space exploration is complex, and black-box Bayesian optimization lacks domain knowledge while LLM-based exploration can consume excessive tokens.

**Workload or benchmark:** Chiplet accelerators for LLM inference; design objectives, accelerator templates, exploration budget, and Pareto objective definitions are unspecified.

</details>

<span id="paper-dac-2026-research2385"></span>

### UNCHARTED: A Universal Circuit Design Hierarchical Model Based on Auto-Regressive Spatio-Temporal Graph Neural Network with Exogenous Driving Inputs

DAC 2026 · Record: `dac-2026-research2385`

[Read the step-by-step explanation](#explanation-dac-2026-research2385)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing UNCHARTED treatment into a paper-level reading; separates autoregressive graph-surrogate simulation, low-rank sizing adaptation and back-propagation inverse design from transient fidelity, process corners, legal sizing, independent SPICE validation and optimization cost, preserves the 241.9x, >95% and >70% claims, and defines generalization boundaries.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Analog circuit design and transient simulation are expensive and depend on expert iteration, motivating a learned surrogate and inverse-design loop.

**Mechanism / artifact:**

Hierarchical autoregressive spatio-temporal graph-neural surrogate for transient behavior with exogenous inputs, low-rank adaptation for sizing and back-propagation-based inverse design; graph representation, state update, loss, constraints and simulator coupling are unspecified.

**Workload — the work tested:**

Analog transient circuits including delay chains and amplifiers compared with SPICE; topology families, device models, circuit count, time steps, waveforms, initial conditions, process/voltage/temperature corners, training/test split and design specifications are unspecified.

**Hardware and manufacturing assumptions:**

SPICE-like analog simulation and ML inference/training; process/PDK, device models, solver tolerances, inference hardware, numerical precision, sizing ranges, quantization, parasitics and final verification flow are unspecified.

**Baseline — the comparison method:**

SPICE transient simulation

Independent SPICE re-simulation of inverse-designed circuits

Same circuits, topology split, waveforms, corners, solver tolerances, hardware, accuracy target and complete training/inference/final-validation budget are unspecified

**Reported measurements:**

The official description reports up to 241.9x simulation acceleration, greater than 95% similarity to SPICE in more than 70% of tested circuits, and delay-chain/amplifier inverse-design examples; it supplies no similarity definition, waveform error distribution, corner result, training cost, solver setting or final PPA/specification result.

**Limits on the conclusion:**

Validate waveform and derived quantities on topology- and design-held-out circuits across waveforms, initial states and PVT corners. Report absolute/relative waveform, threshold, settling, extrema, stability, long-horizon drift and worst-case errors; similarity on a subset is not universal surrogate fidelity.

Constrain sizes to legal ranges and re-simulate every proposal with an independent SPICE configuration. Compare delay, gain, bandwidth, power, stability, noise and area, including training, adaptation, gradient, rejected-candidate and final-verification cost.

The 241.9x, >95% and >70% claims lack circuit, topology, process, corner, similarity, solver, training, constraint and final-quality conditions. The evidence supports learned analog-transient modeling and inverse design, not demonstrated universal SPICE fidelity or circuit-design improvement.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, held out corner table, independent spice trace or independent review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2385&sess=sess117)

DAC 2026 official description; existing chapter-level UNCHARTED discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced transient/inverse-design run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** SPICE transient simulation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2385&sess=sess117

**Hardware or process assumptions:** Analog circuit component graphs and SPICE-like transient behavior; process technology, model cards, solver settings, and hardware used for inference are unspecified.

**Limits:** The description omits circuit dataset scale, process corners, accuracy distribution, failed cases, training cost, and solver/inference hardware.

Similarity above 95% for a subset does not establish robust yield, corner, or out-of-distribution behavior.

Official description only; surrogate fidelity and design-quality claims require paper-level verification.

**Method or artifact:** Hierarchical graph-neural surrogate for transient simulation with low-rank sizing adaptation and back-propagation-based inverse design.

**Metrics:** Up to 241.9x simulation acceleration

More than 95% similarity to SPICE in over 70% of tested circuits

Inverse-design demonstrations for a delay chain and an amplifier

**Problem:** Analog circuit design and transient simulation are time-consuming and depend heavily on expert designers.

**Workload or benchmark:** Analog transient circuits including delay chains and amplifiers, compared with SPICE; circuit count, topology distribution, simulation settings, and training/test split are unspecified.

</details>

<span id="paper-dac-2026-research1878"></span>

### Hardware-Aware Neural Architecture Search for Real-Time BEV-Based 3D Object Detection

DAC 2026 · Record: `dac-2026-research1878`

[Read the step-by-step explanation](#explanation-dac-2026-research1878)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing hardware-aware BEV NAS treatment into a paper-level reading; separates constrained architecture search, lightweight depth estimation and LiDAR-camera cross-attention from detection validity, deployment boundary, search cost and real-time generalization, preserves the nuScenes, 70.1%, 2.3-point and 35.6-FPS claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

High-accuracy BEV multimodal 3D detectors often run below real-time rates on practical edge platforms, requiring a joint accuracy and deployment-efficiency search.

**Mechanism / artifact:**

Hardware-aware neural architecture search with a lightweight depth-estimation network and LiDAR-camera cross-attention in BEV conversion; search constraints, model configuration, ablations and deployment compiler path are unspecified.

**Workload — the work tested:**

nuScenes multimodal LiDAR/camera 3D object detection on Nvidia Jetson AGX Orin; split, classes, range, sensor synchronization, input resolution, point sampling, baseline model and evaluation boundary are unspecified.

**Hardware and manufacturing assumptions:**

Resource-limited edge inference on Jetson AGX Orin; software stack, TensorRT/compiler, precision, clocks, power mode, batch size, memory, thermal state, sensor capture and preprocessing hardware are unspecified.

**Baseline — the comparison method:**

Baseline BEV detector

NAS without hardware constraints

Same nuScenes split, training/augmentation, sensor inputs, compiler, precision, clocks, power mode, preprocessing/postprocessing and measurement boundary are unspecified

**Reported measurements:**

The official description reports 70.1% mAP on nuScenes, a 2.3 percentage-point improvement over baseline and 35.6 FPS on Nvidia Jetson AGX Orin; it supplies no class/distance breakdown, latency distribution, power, energy, memory, thermal, search-cost or end-to-end pipeline result.

**Limits on the conclusion:**

Fix the data split, class/range conventions, sensor synchronization, resolution, point sampling and evaluation code. Report per-class and distance mAP, precision/recall, misses, duplicates, calibration and missing/delayed-modality robustness; ablate hardware-aware search, depth estimation and cross-attention.

Measure capture-to-decision latency, throughput and tails including preprocessing, transfers, inference and postprocessing. State compiler, precision, clocks, power, batch, memory and thermal conditions, and include search, retraining, compilation and failed-candidate costs in design-cost comparisons.

The nuScenes, 70.1%, 2.3-point and 35.6-FPS claims lack model, input, baseline, latency, power, thermal, preprocessing and search-cost conditions. The evidence supports hardware-aware multimodal BEV architecture search, not demonstrated universal real-time autonomous-driving suitability or complete accuracy-throughput-energy improvement.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level learned dse discussion; no full paper extraction, deployment trace, energy measurement or independent reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1878&sess=sess176)

DAC 2026 official description; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced Jetson deployment.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** baseline BEV detector

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1878&sess=sess176

**Hardware or process assumptions:** Resource-limited edge inference on Jetson AGX Orin with LiDAR-camera fusion; software stack, memory use, power, and thermal conditions are unspecified.

**Limits:** The description omits latency distribution, energy, accuracy breakdown, search cost, and baseline model/hardware settings.

Real-time suitability depends on sensor rate, input resolution, power mode, and end-to-end preprocessing/postprocessing.

Official description only; deployment claims require reproducible benchmark conditions.

**Method or artifact:** Hardware-aware neural architecture search with a lightweight depth network and LiDAR-camera cross-attention in BEV conversion.

**Metrics:** 70.1% mAP on nuScenes

2.3 percentage-point mAP improvement over baseline

35.6 FPS on Nvidia Jetson AGX Orin

**Problem:** High-accuracy BEV 3D detection models often run below real-time rates on practical edge platforms.

**Workload or benchmark:** nuScenes multimodal LiDAR/camera 3D object detection on Nvidia Jetson AGX Orin; model suite, input resolution, power mode, and baseline configuration are unspecified.

</details>

<span id="paper-dac-2026-research2083"></span>

### CHiRM-DSE: CodeLLM-Based Hierarchical and Rule-Mining Guided DSE for FPGA Accelerators

DAC 2026 · Record: `dac-2026-research2083`

[Read the step-by-step explanation](#explanation-dac-2026-research2083)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing CHiRM-DSE treatment into a paper-level reading; separates hierarchical decomposition, rule mining and CodeLLM surrogate evaluation from evaluator ranking, HLS validity, search fairness, leakage and portability, preserves the four-benchmark, equal-time, better-QoR and public-code claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

HLS pragma spaces are large and expensive to evaluate, while exhaustive, hyperparameter-sensitive or poorly portable search strategies make FPGA accelerator DSE costly.

**Mechanism / artifact:**

Hierarchical design-space decomposition, rule-mining-guided search and CodeLLM-based design-point QoR evaluation for HLS accelerator DSE; rules, representation, model training, prompts and synthesis linkage are unspecified.

**Workload — the work tested:**

Four widely used HLS benchmarks and FPGA accelerator pragma spaces; benchmark names, kernels, directives, time budgets, QoR objectives, FPGA targets, train/test split and state-of-the-art baselines are unspecified.

**Hardware and manufacturing assumptions:**

HLS-to-FPGA accelerator flow with synthesis directives and QoR evaluation; FPGA family, HLS/compiler/tool versions, clock constraint, resource limits, downstream implementation, cache, parallelism and hardware are unspecified.

**Baseline — the comparison method:**

Exhaustive search

Hyperparameter-sensitive metaheuristics

Prior GNN-based evaluator

State-of-the-art DSE methods

Same benchmarks, seeds, initial observations, wall-clock budget, synthesis timeout, tool cache, parallelism and final evaluator are unspecified

**Reported measurements:**

The official description claims better QoR than state of the art under equal time budgets on four HLS benchmarks, and a CodeLLM evaluator faster than direct HLS and more accurate than prior GNN evaluators; it supplies no numeric QoR, prediction error, rank correlation, search time, frontier coverage or reproduction result.

**Limits on the conclusion:**

Define HLS tools, FPGA, clock, directives, compiler, resource limits and QoR. Report latency/II, LUT/FF/BRAM/DSP and power prediction error and rank correlation, invalid synthesis cases and Pareto-frontier misses; average surrogate error can hide wrong selection of the best feasible design.

Hold benchmarks, seeds, initial samples, wall-clock budget, parallelism, cache, timeout and final evaluator constant. Include decomposition, rule mining, CodeLLM inference/training, prompt, repair and final re-evaluation costs; test public code against exact tool/version conventions and check benchmark leakage.

The four-benchmark, equal-time, better-QoR and public-code claims lack numeric QoR, evaluator, tool, hardware, frontier and artifact-reproduction conditions. The evidence supports rule-guided hierarchical HLS exploration, not demonstrated portable QoR superiority or implementation-quality prediction across FPGA flows.

**Source and location**

Evidence tier: Primary captured DAC official description plus linked public repository locator; no full paper extraction, executed HLS artifact, numeric qor table or independent reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2083&sess=sess173)

DAC 2026 official description and linked CHiRM-DSE demo repository; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or executed artifact.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** exhaustive search

metaheuristic search

prior GNN-based evaluator

state-of-the-art DSE methods

**Evidence locators:** DAC 2026 official description

https://github.com/ScopeHLS/CHiRM-DSE

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2083&sess=sess173

**Hardware or process assumptions:** HLS-to-FPGA accelerator flow with synthesis directives and QoR evaluation; FPGA family, tool version, synthesis settings, and implementation conditions are unspecified.

**Limits:** The description omits numeric QoR, search-time, evaluator-accuracy, hardware, and reproducibility details.

CodeLLM surrogate quality may depend on benchmark similarity, prompt/training leakage, and tool/version conventions.

Official description only; DSE superiority and artifact claims require paper-level and artifact verification.

**Method or artifact:** Hierarchical design-space decomposition, rule-mining-guided search, and CodeLLM-based design-point evaluation for HLS accelerator DSE.

**Metrics:** Better QoR under the same time budget claimed qualitatively

CodeLLM evaluator faster than direct HLS and more accurate than prior GNN evaluator claimed qualitatively

Four HLS benchmarks

Public demo code released

**Problem:** HLS pragma spaces are large and expensive to evaluate, while exhaustive, hyperparameter-sensitive, or poorly portable search strategies limit FPGA accelerator DSE.

**Workload or benchmark:** Four widely used HLS benchmarks and FPGA accelerator pragma spaces; benchmark names, time budgets, QoR metrics, HLS tools, and state-of-the-art baselines are unspecified.

</details>

<span id="paper-dac-2026-research1971"></span>

### Test Point Insertion with ATPG-Free Self-Supervised Learning

DAC 2026 · Record: `dac-2026-research1971`

[Read the step-by-step explanation](#explanation-dac-2026-research1971)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing ATPG-free TPI treatment into a paper-level reading; separates self-supervised embeddings, propagation and saliency from measured fault coverage, fault-model validity, insertion legality, implementation cost and production-test conclusions, preserves the ATPG-free and RL-overhead claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Test-point insertion is difficult in large reconvergent circuits, while traditional testability metrics can fail and supervised or reinforcement-learning approaches require costly labels or unstable search.

**Mechanism / artifact:**

Self-supervised autoencoder on bit sequences, embedding propagation through reconvergent regions, embedding-derived controllability and saliency-based observability estimation for ATPG-free test-point insertion; circuit representation, point policy and training details are unspecified.

**Workload — the work tested:**

Digital test-point insertion circuits with reconvergent fanout; circuit suite, sequential/scan structure, fault models, point budgets, pattern constraints, splits and ATPG reference are unspecified.

**Hardware and manufacturing assumptions:**

RTL/gate-level DFT and scan-test flow; synthesis/library, clock/reset, scan architecture, ATPG tool, fault simulator, insertion legality, area/timing/power and tester assumptions are unspecified.

**Baseline — the comparison method:**

Traditional testability metrics

Supervised-learning TPI requiring ATPG labels

Reinforcement-learning TPI

Same circuits, fault model, point budget, scan constraints, implementation library, ATPG flow and computational budget are unspecified

**Reported measurements:**

The official description claims ATPG dependency and RL overhead are avoided and that insertion is effective; it supplies no pattern-count reduction, fault coverage, untestable-fault rate, ATPG runtime, area, timing, power, point count, training cost or generalization result.

**Limits on the conclusion:**

Specify stuck-at, transition, bridging, delay or other faults, scan architecture, sequential depth, clock/reset and pattern rules. Run an independent ATPG flow after insertion and report patterns, detected/untestable faults, coverage, failures, aliasing and diagnosis quality on unseen circuit structures.

Constrain legal insertion sites and measure point count, area, timing, power, routing, scan-chain length, test-data volume and tester time. Include self-supervised training, propagation, saliency, selection, ATPG verification and manual repair in end-to-end cost comparisons.

The ATPG-free and RL-overhead claims lack fault model, scan conditions, pattern-count, coverage, implementation and training measurements. The evidence supports learned testability ranking, not demonstrated production-test improvement or equivalence between embedding proxies and measured fault coverage.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, atpg trace, inserted netlist implementation or independent test quality validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1971&sess=sess160)

DAC 2026 official description; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced ATPG/DFT flow.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** traditional testability metrics

supervised-learning TPI requiring ATPG labels

reinforcement-learning TPI

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1971&sess=sess160

**Hardware or process assumptions:** RTL/gate-level testability and scan-test flow; ATPG tool, fault model, technology library, and insertion constraints are unspecified.

**Limits:** The description omits pattern-count, fault-coverage, area/timing, training cost, and generalization results.

Embedding-derived testability may fail on unseen circuit structures or fault distributions.

Official description only; DFT claims require paper-level fault and implementation verification.

**Method or artifact:** Self-supervised autoencoder and propagation model for embedding-based controllability and saliency-based observability estimation.

**Metrics:** ATPG dependency eliminated

RL overhead claimed avoided

Effective TPI claimed qualitatively

**Problem:** Test-point insertion is NP-hard, conventional testability metrics fail on reconvergent fanout, and supervised or RL approaches require costly labels or unstable runtime.

**Workload or benchmark:** Digital test-point insertion circuits with reconvergent fanout; pattern-count reduction, circuit suite, area/timing overhead, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1440"></span>

### TACo: Training-Free, Hardware-Aware ViT Architecture Search with a Hypervolume-Based Unified Zero-Cost Score

DAC 2026 · Record: `dac-2026-research1440`

[Read the step-by-step explanation](#explanation-dac-2026-research1440)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing TACo treatment into a paper-level reading; separates zero-cost accuracy scoring and hypervolume selection from trained-model ranking, hardware calibration, objective accounting, leakage and transfer claims, preserves the CIFAR-10/ImageNet-1K and GPU-days-to-GPU-hours claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Training each candidate makes hardware-aware ViT architecture search too expensive when accuracy, latency, energy and activation memory must be optimized together.

**Mechanism / artifact:**

Training-free zero-cost accuracy score using gradient/weight/activation stability and Hypervolume-based Unified Zero-Cost Score for Pareto selection over accuracy, latency, energy and activation memory; search space, calibration and normalization are unspecified.

**Workload — the work tested:**

ViT architecture search on CIFAR-10 and ImageNet-1K; candidate space, architectures, input resolution, data split, training recipe, candidate count, search budget and final evaluation are unspecified.

**Hardware and manufacturing assumptions:**

Hardware-aware ViT deployment with latency, energy and activation-memory estimates; target devices, compiler, precision, batch, clocks, thermal state, input pipeline, measurement tools and energy boundary are unspecified.

**Baseline — the comparison method:**

Training-based architecture search

Single-objective zero-cost search

Random/evolutionary search

Same candidate space, initialization, training recipe, seeds, device, compiler, constraints, hypervolume reference points and wall-clock budget are unspecified

**Reported measurements:**

The official description claims search reduction from GPU-days to GPU-hours on CIFAR-10 and ImageNet-1K while finding a balanced accuracy/cost ViT; it supplies no absolute accuracy, proxy rank correlation, top-k regret, Pareto recall, latency, energy, memory, candidate count or final deployment measurement.

**Limits on the conclusion:**

Define search space, initialization, inputs, splits, zero-cost calculation, training recipe and final accuracy. Compare proxy rankings with trained held-out architectures using rank correlation, top-k regret, Pareto-frontier recall and seed variance; control weight sharing, data leakage and search-set overfitting.

Measure latency, energy and activation memory on named devices with fixed compiler, precision, batch, clocks and thermal state, including preprocessing, transfers, kernels, allocation, synchronization and postprocessing. Report hypervolume reference points, normalization and constraint sensitivity.

The CIFAR-10/ImageNet-1K and GPU-days-to-GPU-hours claims lack accuracy, candidate, proxy, hardware, energy and selection conditions. The evidence supports training-free multi-objective ViT ranking, not demonstrated accuracy-preserving hardware transfer or general search superiority.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, trained candidate ranking table, hardware calibration or independent reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1440&sess=sess176)

DAC 2026 official description; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced NAS/deployment search.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** training-based architecture search

single-objective zero-cost search

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1440&sess=sess176

**Hardware or process assumptions:** Hardware-aware ViT deployment with latency, energy, and activation-memory estimates; target devices and measurement methodology are unspecified.

**Limits:** The description omits absolute accuracy, search space, hardware calibration, energy boundary, and candidate count.

Training-free scores may mis-rank architectures under distribution or hardware changes.

Official description only; NAS claims require paper-level and deployment verification.

**Method or artifact:** Training-free zero-cost score and Pareto/hypervolume selection over accuracy, latency, energy, and activation memory.

**Metrics:** GPU-days to GPU-hours search reduction claimed

Balanced accuracy/computational-cost architecture identified

**Problem:** Training each candidate makes hardware-aware ViT architecture search too expensive for multi-objective accuracy and deployment constraints.

**Workload or benchmark:** CIFAR-10 and ImageNet-1K ViT architecture search; candidate space, hardware measurements, accuracy baselines, and search budgets are unspecified.

</details>

<span id="paper-dac-2026-research2177"></span>

### GTX: Graph Transformer for Parasitic Extraction on Analog Circuits

DAC 2026 · Record: `dac-2026-research2177`

[Read the step-by-step explanation](#explanation-dac-2026-research2177)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing GTX treatment into a paper-level reading; separates graph-transformer parasitic modeling and attention from extraction fidelity, process/corner generalization, downstream analog metrics, runtime boundaries and signoff conclusions, preserves the 232.7x and 8.4x claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Commercial parasitic extraction and post-layout simulation are expensive, slowing layout-aware analog design iteration.

**Mechanism / artifact:**

Graph-transformer parasitic surrogate combining a customized parasitic representation, hierarchical graph neural networks and global attention for local device and long-range interconnect dependencies; represented features, coupling semantics and process assumptions are unspecified.

**Workload — the work tested:**

Analog circuits and layouts evaluated against commercial parasitic extraction; circuit/topology suite, layout scale, nets/coupling, PDK/node, corners, train/test split and downstream design tasks are unspecified.

**Hardware and manufacturing assumptions:**

Layout-aware analog EDA with parasitic netlists and commercial extraction/simulation; PDK, geometry scale, extractor settings, simulator, inference hardware, parallelism and convergence conditions are unspecified.

**Baseline — the comparison method:**

Commercial parasitic extraction

Prior ML-based parasitic prediction

Same layouts, PDK, extractor settings, corners, simulator, hardware, parallelism, training budget and end-to-end timing boundary are unspecified

**Reported measurements:**

The official description claims higher prediction accuracy than prior ML methods, close post-layout simulation agreement, 232.7x faster parasitic inference than commercial PEX and up to 8.4x faster simulation using predicted netlists; it supplies no absolute error, failed circuits, corner results, training cost, hardware boundary or downstream analog metric.

**Limits on the conclusion:**

Split by circuit, topology and geometry family, and evaluate resistance, capacitance, coupling, worst-case net error and failed predictions across process/voltage/temperature and geometry corners. Re-extract with an independent trusted tool and compare gain, bandwidth, delay, phase margin, noise and settling; selected waveform agreement is not signoff fidelity.

Separate training, feature construction, graph inference, netlist writing, simulator setup, convergence failures and post-processing from commercial PEX. State PDK, node, layout size, extractor, hardware and parallelism; test OOD layouts, new nodes and coupling-dense cases.

The 232.7x and 8.4x claims lack absolute error, failed circuits, PDK/process diversity, corner coverage, training cost, hardware and downstream analog conditions. The evidence supports a graph-based parasitic surrogate for design iteration, not demonstrated signoff-grade extraction or universal analog-design acceleration.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, parasitic error tables, corner validation or independent analog signoff review. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2177&sess=sess117)

DAC 2026 official description; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced PEX/simulation campaign.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** commercial parasitic extraction

prior ML-based parasitic prediction

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2177&sess=sess117

**Hardware or process assumptions:** Analog layout-aware design with parasitic netlists and commercial extraction/simulation; PDK, geometry scale, and inference hardware are unspecified.

**Limits:** The description omits absolute prediction error, failed circuits, PDK/process diversity, training cost, and hardware boundary.

Simulation agreement for selected circuits does not establish signoff-grade parasitic fidelity.

Official description only; analog EDA claims require paper-level and corner verification.

**Method or artifact:** Graph-transformer parasitic surrogate capturing local device interactions and long-range interconnect dependencies.

**Metrics:** 232.7x faster parasitic inference than commercial PEX

Up to 8.4x faster simulation using predicted netlists

Close post-layout simulation agreement claimed

**Problem:** Commercial parasitic extraction and post-layout simulation are expensive, slowing layout-aware analog design iteration.

**Workload or benchmark:** Analog circuits and post-layout parasitic extraction compared with commercial PEX; process nodes, circuit suite, error metrics, and extraction configurations are unspecified.

</details>

<span id="paper-dac-2026-research2884"></span>

### Voyager: An End-to-End Framework for Design-Space Exploration and Generation of DNN Accelerators

DAC 2026 · Record: `dac-2026-research2884`

[Read the step-by-step explanation](#explanation-dac-2026-research2884)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing Voyager treatment into a paper-level reading; separates configurable HLS generation, datatype/quantization support and PyTorch compilation from functional/numerical correctness, PPA/signoff measurement, compiler coverage, search cost and tapeout claims, preserves the 99.8%, 61% and 56% claims, and defines the evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

DNN accelerator design is labor-intensive across architecture points, datatypes and quantization schemes, while prior generators have limited configurability and lack integrated compiler support.

**Mechanism / artifact:**

Configurable HLS accelerator generator and DSE with tunable PEs, buffers, bandwidth, technology/clock parameters, broad datatypes and quantization, plus a PyTorch compiler for quantization, fusion and tiling; compiler/RTL semantic contract and implementation flow are unspecified.

**Workload — the work tested:**

Vision and language DNN models across technology nodes, clocks, scales, datatypes and quantization schemes; model/operator coverage, shapes, accuracy criteria, design points, PPA conditions and baseline configurations are unspecified.

**Hardware and manufacturing assumptions:**

HLS-to-accelerator flow with configurable PEs, on-chip buffers, external bandwidth, clocks and technologies; HLS/synthesis/P&R tools, PDK, memory interface, timing constraints, signoff and measurement hardware are unspecified.

**Baseline — the comparison method:**

Prior DNN accelerator generators

Manual accelerator design-space exploration

Hand-crafted accelerators

Same models, compiler optimization, datatypes, process/node, clocks, workloads, resource limits, implementation/signoff and search-cost boundary are unspecified

**Reported measurements:**

The official description reports up to 99.8% utilization, 61% lower latency and 56% lower area versus prior generators, comparable performance to hand-crafted accelerators, and broad datatype/quantization/compiler support; it supplies no absolute PPA, timing closure, power/energy, compiler coverage, failed designs, search cost or numerical failure data.

**Limits on the conclusion:**

Check compiled outputs against high-precision references across models, operators, shapes, quantization, overflow/rounding, fusion and edge cases. Report unsupported/fallback operators, HLS/synthesis failures, resource violations, deadlocks and per-model/datatype accuracy; full-dataset accuracy is meaningful only with complete model execution.

State PDK/node, HLS tool, clock, memory, PE/buffer/bandwidth, P&R/signoff boundary and estimated versus measured PPA. Compare generators, manual DSE and hand-crafted designs with matched models, compiler, process, clocks, workloads and limits; include generation, HLS, synthesis, implementation, failures and search time.

The 99.8%, 61% and 56% claims lack absolute PPA, signoff, compiler, technology, search-cost and numerical-failure conditions. The evidence supports configurable HLS/compiler co-design, not demonstrated tapeout readiness or universal accelerator superiority across design points.

**Source and location**

Evidence tier: Primary captured DAC official description plus existing chapter level conceptual discussion; no full paper extraction, generated RTL corpus, synthesis/signoff trace or independent compiler reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2884&sess=sess143)

DAC 2026 official description; existing chapter-level learned-DSE discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced HLS/compiler implementation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** prior DNN accelerator generators

manual accelerator design-space exploration

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2884&sess=sess143

**Hardware or process assumptions:** HLS-to-accelerator flow with configurable PEs, buffers, bandwidth, clocks, technologies, and datatypes; synthesis tools and implementation constraints are unspecified.

**Limits:** The description omits PPA numbers, synthesis validity, compiler correctness, search cost, and technology-node evidence.

Configurability does not establish quality or tapeout readiness across design points.

Official description only; accelerator-generation claims require artifact and implementation verification.

**Method or artifact:** Configurable HLS accelerator generator, multi-parameter design-space exploration, and integrated software compiler.

**Metrics:** Broader parameterization and datatype support claimed

Tapeout-ready generation claimed qualitatively

Integrated compiler support claimed

**Problem:** Existing DNN accelerator generators have limited parameterization, weak datatype/quantization support, and lack an integrated compiler for end-to-end design exploration.

**Workload or benchmark:** DNN accelerator workloads across technology nodes and quantization schemes; model suite, generated-design quality, PPA, compiler coverage, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1431"></span>

### G-Power: Architecture-Level GPU Power Modeling with Aggregated Knowledge Foundations from Known GPUs

DAC 2026 · Record: `dac-2026-research1431`

[Read the step-by-step explanation](#explanation-dac-2026-research1431)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the G-Power treatment into a paper-level reading; separates knowledge transfer and architecture-level power prediction from measurement calibration, unseen-GPU generalization, workload coverage and energy-model validity, and preserves the reported 14% MAPE, 0.88 correlation, 22% lower MAPE and 0.36 higher R claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Architecture-level GPU power models trained mainly on simple microbenchmarks can be inaccurate for complex workloads, while collecting measured power labels is expensive.

**Mechanism / artifact:**

Knowledge-aggregated architecture-level GPU power modeling with pre-training on additional known GPU chips, attention-inspired aggregation of cross-chip knowledge and fine-tuning on a target GPU; counters, features, model architecture and label-transfer protocol are unspecified.

**Workload — the work tested:**

Power modeling evaluated on four modern NVIDIA GPUs using architecture-level workloads; GPU identities, generations, microbenchmark/application mix, workload count, train/validation/test split and target-chip holdout boundary are unspecified.

**Hardware and manufacturing assumptions:**

Modern NVIDIA GPU architecture and power measurement or simulation flow; performance counters, microarchitectural inputs, voltage/frequency states, board or chip power sensors, sampling interval, temperature and power-accounting boundary are unspecified.

**Baseline — the comparison method:**

AccelWattch

Existing architecture-level GPU power models

Microbenchmark-only training

Same GPU chips, workloads, counters/features, power sensor or simulator, train/test split, calibration, sampling and measurement boundary are unspecified

**Reported measurements:**

The official description reports average MAPE of 14% and correlation coefficient R of 0.88 on four modern NVIDIA GPUs, described as 22% lower MAPE and 0.36 higher R than AccelWattch; it supplies no absolute power error distribution, per-GPU result, workload coverage, label cost, calibration condition or energy/design decision result.

**Limits on the conclusion:**

A power predictor must be calibrated against a defined reference: instantaneous versus average power, chip/package/board boundary, sensor or simulator, sampling interval, voltage/frequency state and temperature. Report absolute and relative error, bias, tail error and correlation by workload and operating condition rather than only an average.

Knowledge aggregation can leak architecture or workload identity and may fail on an unseen GPU. Hold out complete GPU designs or generations, prevent near-duplicate workloads across splits, compare zero-shot transfer with target-chip fine-tuning, and report label count, fine-tuning cost, uncertainty and failure cases.

The 14% MAPE, 0.88 R, 22% and 0.36 claims lack GPU identities, workload distributions, split, measurement boundary, label cost and reproducibility conditions. The evidence supports knowledge-aggregated GPU power modeling, not demonstrated cross-GPU generalization or reliable energy-guided design decisions.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, sensor conditions, held out gpu matrix or independent power model reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1431&sess=sess115)

DAC 2026 official description; existing chapter-level learned-design-space-exploration discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced cross-GPU power evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** AccelWattch and existing architecture-level GPU power models

microbenchmark-only training

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1431&sess=sess115

**Hardware or process assumptions:** Modern GPU architecture-level power estimation; counters, microarchitecture parameters, and measurement boundary are unspecified.

**Limits:** The description omits error metrics, GPU holdouts, label cost, workload diversity, and transfer conditions.

Knowledge aggregation may leak architecture-specific information or fail on unseen designs.

Official description only; power-model claims require cross-GPU validation.

**Method or artifact:** Knowledge-aggregated architecture-level GPU power model intended to transfer across known GPU designs.

**Metrics:** Improved power-model accuracy claimed qualitatively

**Problem:** GPU power models trained mostly on simple microbenchmarks lack accuracy for complex architectures because collecting power labels is expensive.

**Workload or benchmark:** GPU architecture and power workloads; GPU generations, labels, features, transfer protocol, and baseline accuracy are unspecified.

</details>

<span id="paper-dac-2026-research1474"></span>

### Compilation Tells Energy: Rethinking Power Modeling for DNN Accelerator Agile Design

DAC 2026 · Record: `dac-2026-research1474`

[Read the step-by-step explanation](#explanation-dac-2026-research1474)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the Compilation Tells Energy treatment into a paper-level reading; separates compiler-IR feature extraction and multi-task prediction from power-label calibration, synthesis correlation, toolchain transfer and end-to-end accelerator energy, while preserving the Gemmini and hls4ml applicability claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

RTL-generator workflows lack early power feedback, while simulator-based architecture modeling is too slow or expertise-intensive for agile DNN-accelerator iteration and generic ML may miss software-hardware coupling.

**Mechanism / artifact:**

Compiler-IR feature extraction with multi-task learning for early DNN-accelerator energy/power prediction before synthesis; IR schema, task definitions, model architecture, label source, calibration and generator/compiler integration are unspecified.

**Workload — the work tested:**

RTL-generated DNN accelerators and compiler IRs evaluated with Gemmini and hls4ml; networks, operators, tensor shapes, accelerator configurations, compiler versions, design-space splits and workload coverage are unspecified.

**Hardware and manufacturing assumptions:**

DNN accelerator RTL-generation and compilation flows with a downstream synthesis or power reference; technology, clock, voltage, PDK, synthesis tools, activity assumptions, power boundary and measurement hardware are unspecified.

**Baseline — the comparison method:**

Architecture-level simulator-based power models

Generic ML power predictors

Manual expert-guided power analysis

Same generators, compiler IR, workloads, technology, clock/voltage, synthesis or sensor reference, feature extraction, training/test split and total workflow boundary are unspecified

**Reported measurements:**

The official description claims practical accuracy and push-button power-aware agile design on Gemmini and hls4ml, but supplies no numerical prediction error, correlation, synthesis agreement, label cost, runtime, energy error, design-decision accuracy or hardware validation.

**Limits on the conclusion:**

Compiler IR features are a proxy for physical energy. Define the reference quantity and boundary—dynamic or total power, accelerator or system power, average or peak, energy per inference—and calibrate against a named simulator, synthesis flow or measured hardware under fixed technology, clock, voltage, activity and memory conditions.

Prevent leakage from compiler templates, repeated kernels, generator configurations and workload families. Test held-out networks, operators, shapes, accelerator architectures, generator versions and toolchains; report prediction error, rank correlation, tail error, failed/unsupported cases, label count and the cost of retraining or feature extraction.

The Gemmini and hls4ml applicability claim lacks numerical error, synthesis correlation, model scope, hardware conditions, label cost and end-to-end energy accounting. The evidence supports compiler-informed early power modeling, not demonstrated calibrated silicon power prediction or universally power-aware accelerator design.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, calibrated synthesis matrix, silicon measurement or independent end to end energy reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1474&sess=sess112)

DAC 2026 official description; existing chapter-level learned-design-space-exploration discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced compiler/synthesis power evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** architecture-level simulator power models

generic ML power predictors

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1474&sess=sess112

**Hardware or process assumptions:** RTL-generated DNN accelerators with compiler and synthesis flow; technology, clock, voltage, and power boundary are unspecified.

**Limits:** The description omits prediction error, label cost, synthesis correlation, model scope, and hardware details.

Compiler features may be toolchain-specific and fail under new generators or workloads.

Official description only; power claims require calibrated silicon/synthesis validation.

**Method or artifact:** Compiler-IR feature extraction and multi-task learning for early DNN accelerator energy prediction.

**Metrics:** Practical push-button power prediction claimed qualitatively

**Problem:** Early RTL-generator workflows lack fast power feedback, while simulator-based modeling is too laborious and generic ML misses software-hardware coupling.

**Workload or benchmark:** DNN accelerator RTL-generator designs and compiler IRs; power labels, synthesis baselines, accuracy, and design space are unspecified.

</details>

<span id="paper-dac-2026-research2048"></span>

### Efficient HLS Accelerator Floorplan on Multi-Die FPGA Aided by Graph Neural Networks

DAC 2026 · Record: `dac-2026-research2048`

[Read the step-by-step explanation](#explanation-dac-2026-research2048)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the multi-die FPGA floorplanning treatment into a paper-level reading; separates GNN congestion prediction and parameter-search speed from placement legality, routed timing closure, device/tool transfer and HLS implementation quality, while preserving the 84.13%, 0.86, 0.58ms, 11.2%, 23.8% and 30.9% claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Cross-die boundary delays and local congestion make multi-die FPGA HLS floorplanning expensive to tune through repeated Vitis implementation runs.

**Mechanism / artifact:**

Slot-level graph neural network predictor for floorplan quality and congestion integrated into HLS design-space exploration; slot graph features, labels, placement parameterization, prediction-to-action policy and implementation constraints are unspecified.

**Workload — the work tested:**

HLS accelerator floorplans on multi-die FPGAs evaluated through Vitis implementation iterations; accelerator designs, kernels, slot topology, train/test split, clock targets, timing constraints and benchmark count are unspecified.

**Hardware and manufacturing assumptions:**

Multi-die FPGA with cross-die boundary delays and local congestion, HLS generation and Vitis implementation; FPGA family, die/interposer topology, resource types, Vitis version, placement/routing settings, device speed grade and measurement hardware are unspecified.

**Baseline — the comparison method:**

Iterative Vitis implementation-based tuning

Coarse-grained floorplanning and pipelining

Same HLS designs, slot constraints, clock targets, Vitis version, implementation effort, seeds, routing settings and timing boundary are unspecified

**Reported measurements:**

The official description reports 84.13% congestion-prediction accuracy, 0.86 F1-score and 0.58ms average inference latency; it also reports improvements from an unroutable and 318.2MHz case to 329.2MHz and 330.3MHz, average frequency improvement of 11.2% with maximum 23.8%, and 30.9% lower benchmark execution time, but no per-design distribution, routing status, area, power or implementation conditions are exposed.

**Limits on the conclusion:**

A congestion label or slot-level prediction is not a legal routed floorplan. Validate placement constraints, resource capacity, die crossings, pin/clock rules, routing completion, congestion maps, timing closure and HLS functional equivalence with the actual Vitis implementation flow. Report false positives, false negatives, unroutable outputs and repair effort.

Frequency and runtime must use a complete boundary. State whether frequency is post-route or an estimate, include placement, routing, compilation, predictor inference, candidate generation and failed iterations, and report area, LUT/FF/BRAM/DSP use, power, wire/cross-die traffic and worst-case timing under the same clock and device conditions.

The 84.13%, 0.86, 0.58ms, 11.2%, 23.8%, 30.9% and 318.2-to-329.2/330.3MHz claims lack design splits, device/tool versions, per-design outcomes, routing status, PPA and total-cost conditions. The evidence supports GNN-guided multi-die FPGA floorplan exploration, not demonstrated portable routed-timing improvement across FPGA flows.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored chapter level explanation; no full paper extraction, held out design evaluation, routing trace or independent FPGA implementation reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2048&sess=sess173)

DAC 2026 official description; existing chapter-level learned-design-space-exploration discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or reproduced Vitis implementation matrix.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** iterative Vitis implementation-based tuning

coarse-grained floorplanning and pipelining

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2048&sess=sess173

**Hardware or process assumptions:** Multi-die FPGA with cross-die delays and congestion; device family, Vitis version, clock targets, and implementation flow are unspecified.

**Limits:** The description omits prediction calibration, PPA/timing outcomes, inference speed, design diversity, and false-positive cost.

Predictor quality may be device- and tool-version-specific.

Official description only; FPGA floorplanning claims require implementation reproducibility.

**Method or artifact:** Graph neural network floorplan-quality and congestion predictor for slot-level multi-die FPGA placement.

**Metrics:** 84.13% congestion-prediction accuracy

0.86 congestion-prediction F1-score

Reduced implementation iterations claimed

**Problem:** Cross-die boundary delays and local congestion make multi-die FPGA HLS floorplanning expensive to tune through repeated implementation runs.

**Workload or benchmark:** HLS accelerator floorplans on multi-die FPGAs and Vitis implementation iterations; designs, slot topology, timing, and baseline runtime are unspecified.

</details>

<span id="paper-dac-2026-research577"></span>

### Closing the Loop: Hybrid NAS Guided by Analytical and Hardware-Calibrated Quantum Cost Modeling

DAC 2026 · Record: `dac-2026-research577`

[Read the step-by-step explanation](#explanation-dac-2026-research577)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Hyb-HANAS treatment into a paper-level reading; separates analytical and device-calibrated quantum cost proxies from actual quantum execution, noise behavior, model accuracy, search efficiency and hardware transfer, while preserving the stated hardware-aware hybrid NAS contribution and its official-description evidence boundary.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Hybrid quantum--classical model search can optimize abstract accuracy while overlooking repeated circuit evaluations, device noise, decoherence and routing delays that determine the execution cost on real quantum hardware.

**Mechanism / artifact:**

Hyb-HANAS: multi-objective NAS with NSGA-II guided by an analytical quantum cost model using real-device calibration data, gate durations, routing overhead and noise-induced inefficiency, combined with a classical FLOP-to-equivalent-cost model; calibration scope, cost equations, device mapping, noise model, Pareto procedure and candidate repair are unspecified.

**Workload — the work tested:**

Hybrid quantum--classical QML architectures and datasets; quantum ansatz, qubit count, circuit depth, gates, embedding, classical network, dataset, train/test split, shots, devices, calibration snapshot and search budget are unspecified.

**Hardware and manufacturing assumptions:**

Noisy gate-based quantum hardware with device-specific calibration, routing and repeated circuit execution, coupled to classical QML training and NAS; processor topology, native gate set, compiler/transpiler, error rates, coherence times, queue/runtime boundary, simulator, classical hardware and measurement conditions are unspecified.

**Baseline — the comparison method:**

Accuracy-only quantum NAS

Hand-designed quantum circuits

NAS with gate-count or depth cost

Same QML task, ansatz/search space, dataset split, shots, compiler, device calibration, noise model, NSGA-II budget, seeds, training budget and final hardware evaluator are unspecified

**Reported measurements:**

The source claims a unified hardware-aware hybrid cost metric and joint optimization of accuracy, execution time and parameter count; it reports no accuracy, circuit depth, gate/routing counts, calibrated-versus-measured cost error, hardware execution time, noise/fidelity result, Pareto quality, search overhead or device validation.

**Limits on the conclusion:**

A hardware-calibrated cost estimate is still a proxy until it predicts an independently measured execution boundary. Define native gates, durations, routing, repetitions/shots, queue and compilation overhead, noise/decoherence assumptions and calibration age; compare predicted and measured wall time, fidelity, success probability and energy on held-out circuits and calibration conditions.

The NAS objective can trade model accuracy against a cost model that is wrong for a different device, workload or operating point. Report quantum and classical training cost, parameter count, circuit depth, two-qubit gates, routed operations, shots, optimizer convergence, Pareto-front construction and baseline search budget, with ablations for calibration, routing and noise terms.

The official description establishes a hardware-aware hybrid quantum-NAS proposal but provides no numerical accuracy, hardware calibration, search-cost, noise, device-execution or held-out validation result. The evidence supports calibrated-cost-guided QML architecture search, not demonstrated quantum advantage, calibrated execution-cost accuracy or transferable hardware benefit.

**Source and location**

Evidence tier: Primary captured official DAC description; no full paper extraction, device calibration matrix, measured cost comparison, pareto/search trace or independent hardware validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH577)

DAC 2026 official description; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, reproduced NSGA-II search, calibration table or held-out device execution.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** accuracy-only quantum NAS

hand-designed quantum circuits

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH577

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** No accuracy, circuit depth, hardware calibration, search cost, or noise results are reported.

Calibration may be device-specific and stale.

Official description only; held-out hardware validation is required.

**Method or artifact:** Hybrid NAS guided by analytical and hardware-calibrated quantum cost estimates.

**Metrics:** Quantum model quality-cost tradeoff is claimed qualitatively

**Problem:** Quantum model design must account for hardware cost and noise rather than optimize abstract accuracy alone.

**Workload or benchmark:** Quantum machine-learning architectures; devices, datasets, cost model, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1859"></span>

### iPCL-M: Pre-Training of Chip Layout for Metrics Evaluation and Optimization

DAC 2026 · Record: `dac-2026-research1859`

[Read the step-by-step explanation](#explanation-dac-2026-research1859)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the iPCL-M treatment into a paper-level reading; separates pre-trained layout representation and GEOG metric prediction from routing legality, metric calibration, post-route timing, held-out design transfer and commercial-flow comparability, while preserving the official MRE/MAE, 336x and optimization claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

ASIC physical-design optimization repeatedly evaluates routing and layout metrics, so the search needs a fast evaluator that can transfer across layouts without mistaking a proxy score for a legal, signoff-quality implementation.

**Mechanism / artifact:**

iPCL-M pre-trains a chip-layout model and uses a Generate--Evaluate--Optimize--Generate (GEOG) loop: a pre-routing generation model predicts routing metrics, post-processing enforces connectivity, an evaluation model estimates metrics, and optimization feeds improved candidates back into generation; layout representation, pretraining objective, metric equations, post-processing algorithm and optimization constraints are unspecified.

**Workload — the work tested:**

Gate-level ASIC layouts and routing optimization using wirelength, delay, slew, resistance and capacitance metrics; netlists, cell libraries, node, design count, layout scale, congestion, routing constraints, train/test split, seeds and reference-flow settings are unspecified.

**Hardware and manufacturing assumptions:**

ASIC physical-design flow converting a synthesized gate-level netlist to GDS-II, with process-dependent routing and timing metrics; PDK, technology node, synthesis/placement/router/iSTA versions, parasitics, design rules, extraction, clock constraints, compute hardware and commercial-tool configuration are unspecified.

**Baseline — the comparison method:**

Handcrafted layout features

Task-specific learned predictors

iSTA for metric evaluation

Commercial routing tools

Same netlists, PDK, placement, routing constraints, metric definitions, post-processing, hardware, time budget and signoff/extraction boundary are unspecified

**Reported measurements:**

The official description reports 1% mean relative error and below-one-movement-unit mean absolute error for pre-routing generation, zero MRE/MAE after post-processing with connectivity, evaluation comparable to iSTA with a 336x speedup, and optimization improvements of 10.49% wirelength, 13.03% delay, 14.85% slew, 10.51% resistance and 6.46% capacitance; it also claims routing results superior to commercial tools on key metrics but gives no design count, error distribution, absolute units, runtime boundary, PPA or signoff result.

**Limits on the conclusion:**

A predicted routing metric is useful only if its definition and reference boundary are stable. Define movement unit, relative-error denominator, net/cell weighting, timing and slew constraints, resistance/capacitance extraction, congestion and clock treatment; report per-design and tail error on held-out layouts, netlists, technologies and routing conditions rather than only aggregate MRE/MAE.

Post-processing that drives prediction error to zero can be an algebraic correction or a constrained reconstruction, not evidence that the resulting layout is physically valid. Run design-rule checking, connectivity, antenna and density checks, extraction, static timing, signal-integrity checks and detailed routing with named tools, and report unrouted nets, repairs, violations, timing closure, PPA and runtime including every GEOG iteration.

The source reports 1% MRE, sub-movement-unit MAE, zero post-processed error, 336x evaluation speedup and 10.49%/13.03%/14.85%/10.51%/6.46% improvements, but omits design splits, metric definitions, node/PDK/tool conditions, error tails, search cost, signoff evidence and the conditions behind commercial-tool superiority. The evidence supports a learned closed-loop layout-metric optimization direction, not demonstrated transferable or signoff-quality physical-design improvement.

**Source and location**

Evidence tier: Primary captured official DAC description; no full paper extraction, pdk/tool condition matrix, reproduced metric predictions, routing trace or independent signoff validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1859&sess=sess155)

DAC 2026 official description; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, reproduced GEOG loop, held-out layout matrix or post-route/signoff report.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** handcrafted layout features

task-specific learned predictors

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1859

**Hardware or process assumptions:** ASIC physical-design layouts with process-dependent metrics; node and tool flow are unspecified.

**Limits:** No prediction error, PPA gain, transfer, data scale, or runtime results are reported.

Pretraining may encode tool- or node-specific bias.

Official description only; held-out design validation is required.

**Method or artifact:** Pre-trained chip-layout model for predicting and optimizing physical-design metrics.

**Metrics:** Layout-metric prediction and optimization are claimed qualitatively

**Problem:** Physical-design optimization needs expensive metric evaluations and models that transfer across layouts.

**Workload or benchmark:** Chip layouts and PPA/congestion metrics; pretraining corpus, targets, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research2560"></span>

### How Can Reinforcement Learning Achieve Expert-Level Placement?

DAC 2026 · Record: `dac-2026-research2560`

[Read the step-by-step explanation](#explanation-dac-2026-research2560)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the expert-level RL placement treatment into a paper-level reading; separates reward learning from expert demonstrations/preferences and placement search from legal geometry, routing, post-route timing, PPA, data cost and held-out-design transfer, while preserving the official single-design and unseen-case claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Chip placement has coupled geometric and electrical constraints, while reinforcement-learning placement often optimizes a narrow wirelength reward and fails to match expert-quality layouts.

**Mechanism / artifact:**

Reinforcement-learning placement framework that reconstructs step-by-step expert trajectories from final expert layouts and learns a latent reward model from demonstrations or preferences, rather than hand-formalizing the full expert process; state/action representation, reward model, preference construction, policy algorithm, constraints and repair flow are unspecified.

**Workload — the work tested:**

Chip placement tasks with expert layouts and unseen test cases; netlists, cell/macro mix, die/core geometry, blockages, pin constraints, congestion, design count, one-design training split, trajectory extraction, seeds and evaluation flow are unspecified.

**Hardware and manufacturing assumptions:**

ASIC physical-design placement followed by routing and timing analysis; technology node, PDK, cell library, placement/router/STA tools, parasitics, clock constraints, design rules, compute hardware and implementation boundary are unspecified.

**Baseline — the comparison method:**

Expert placement heuristics or layouts

Standard wirelength-reward RL placement

Handcrafted multi-objective placement reward

Same netlists, expert data, PDK, constraints, initialization, search/evaluation budget, seeds, placement/routing/STA flow and repair allowance are unspecified

**Reported measurements:**

The official description claims expert-quality layouts, efficient learning from even a single design and good generalization to unseen cases; it reports no wirelength, congestion, timing, slew, area, power, routability, runtime, reward-prediction, design-count or post-route result.

**Limits on the conclusion:**

A reward inferred from an expert endpoint or preference may encode the sampled design's structure without identifying the constraints that made it good. Expose trajectory extraction, state/action representation, demonstrations versus preferences, reward terms, normalization, uncertainty and ablations against wirelength-only and handcrafted rewards; check whether reward rankings agree with independently evaluated placement outcomes.

A placement is not a finished implementation. Verify legal cell and macro locations, overlaps, density, blockages, pin access, congestion, clock structure, routing completion, extracted parasitics, static timing, slew, area and power with a named PDK/tool flow. Include repair, failed candidates, routing and signoff checks in the comparison budget.

The official description claims expert-level quality, learning from a single design and generalization to unseen cases, but provides no design count, held-out split, reward details, PPA, runtime, routing or signoff evidence. The evidence supports expert-demonstration-guided RL placement, not demonstrated expert parity, transferable placement quality or post-route physical improvement.

**Source and location**

Evidence tier: Primary captured official DAC description; no full paper extraction, reward/trajectory audit, pdk/tool condition matrix or independent post route validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2560&sess=sess177)

DAC 2026 official description; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, expert-trajectory trace, held-out design matrix or reproduced placement/routing flow.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** expert placement heuristics

standard RL placement

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2560

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** No PPA, runtime, generalization, reward, or design-count results are reported.

Expert-level claims require held-out designs and full-flow signoff.

Official description only; independent replication is required.

**Method or artifact:** Analysis and/or training strategy for expert-level reinforcement-learning placement.

**Metrics:** Placement quality and expert parity are claimed qualitatively

**Problem:** RL placement agents often fail to match expert heuristics under complex design constraints.

**Workload or benchmark:** Chip placement tasks; reward, expert data, designs, and comparison flow are unspecified.

</details>

<span id="paper-dac-2026-research906"></span>

### LEAP: A Self-Supervised Per-Cycle Toggle Propagation Model Supports Fast, Transferable, and Early Analysis of Layout Power

DAC 2026 · Record: `dac-2026-research906`

[Read the step-by-step explanation](#explanation-dac-2026-research906)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the LEAP treatment into a paper-level reading; separates linear graph-transformer toggle propagation and self-supervised circuit pre-training from per-cycle activity fidelity, rare-event coverage, post-synthesis/layout transfer, power-model calibration and complete EDA runtime, while preserving the 7.6x, 0.99 PR-AUC, 4.55% MAPE and 5.3x claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Per-cycle toggle propagation through a synthesized netlist can be expensive but supplies activity information needed for power analysis; early design-space exploration needs a cheaper activity and layout-power estimate without losing the switching behavior that controls the power decision.

**Mechanism / artifact:**

LEAP uses a linear-complexity graph transformer to predict per-cycle toggle propagation from circuit structure/functionality with self-supervised pre-training; LEAP-Power integrates the predictor with other ML power models to estimate per-cycle layout power directly from post-synthesis netlists. Graph representation, self-supervised tasks/labels, sequence length, clock/reset semantics, layout features, power-model interface, calibration and technology transfer procedure are unspecified.

**Workload — the work tested:**

RTL/synthesized netlist designs with activity traces and layout-dependent power analysis; design families, netlist scale, clock domains, input vectors, rare-event frequency, synthesis/layout flow, technology nodes, power tool, train/validation/test split, cross-design transfer boundary and operating conditions are unspecified.

**Hardware and manufacturing assumptions:**

ASIC post-synthesis/layout power-analysis flow and graph-learning inference; cell library, process/voltage/temperature, clock frequency, parasitics, switching/internal power model, EDA tool/version, compute hardware, memory and label-generation cost are unspecified.

**Baseline — the comparison method:**

EDA-tool per-cycle toggle propagation

Power model without LEAP

Vectorless power estimation

Simulation-based toggle extraction

Same netlists, vectors, synthesis/layout/parasitic data, power definition, precision, hardware, training data, calibration and end-to-end measurement boundary are unspecified

**Reported measurements:**

The official description reports 7.6x speedup over the EDA tool for toggle propagation, PR-AUC of 0.99 for prediction results, LEAP-Power MAPE of 4.55% for per-cycle layout-power prediction from post-synthesis netlists, and 5.3x runtime improvement over a model without LEAP; it does not report toggle-value error, calibration, absolute power/energy, rare-event recall, design-scale distribution, cross-technology transfer, label/training cost or signoff comparison.

**Limits on the conclusion:**

PR-AUC measures ranking of a selected prediction target and can remain high under class imbalance; it does not establish per-cycle toggle-value accuracy, timing alignment or power fidelity. Define the target (node/value/event), threshold, sequence window, clock/reset behavior, class distribution and calibration, then report precision/recall by event rarity, false negatives on high-power transitions, temporal misalignment and held-out vector/design performance. A missed rare toggle can matter more than many correctly predicted idle cycles.

LEAP-Power inherits the activity model and any other ML power-model error. Define whether MAPE is for total, dynamic, internal or switching power, the aggregation window, low-power denominator handling, layout/parasitic inputs and calibration set. Compare predicted versus trusted EDA or measured power across voltage, frequency, temperature, corners and designs, reporting absolute error, bias, tail error and ranking quality; a low average MAPE does not prove signoff-level power accuracy.

Transferability requires a held-out design, library, process, layout, clock or workload boundary and an explicit adaptation cost. Test unseen netlist structures, cell libraries, technology nodes, clock domains, input distributions and rare behaviors without leaking structurally similar designs or labels. Include self-supervised pre-training, label generation, feature extraction, model inference, calibration, fallback and final power validation in total time; bypassing toggle propagation is not automatically a full-flow speedup.

The official description reports 7.6x toggle-propagation speedup, 0.99 PR-AUC, 4.55% MAPE and 5.3x speedup over a model without LEAP, but omits absolute conditions, toggle error, power boundary, design/technology split, calibration, rare-event behavior, training/label cost and signoff or silicon validation. The evidence supports learned toggle and early layout-power estimation, not demonstrated transferable signoff-quality power analysis or complete EDA-flow acceleration.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned power model discussion; no full paper extraction, reproduced transfer study, measured power validation or signoff flow reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH906&sess=sess112)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, toggle trace, power calibration matrix or independent signoff comparison.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** vectorless power estimation

simulation-based toggle extraction

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH906

**Hardware or process assumptions:** ASIC power-analysis flow with layout-dependent activity; technology and clock assumptions are unspecified.

**Limits:** No toggle error, power error, speedup, transfer, or design-scale results are reported.

Self-supervision may miss rare activity patterns.

Official description only; signoff-power calibration is required.

**Method or artifact:** Self-supervised per-cycle toggle-propagation model for transferable layout-power analysis.

**Metrics:** Early power-analysis speed and transferability are claimed qualitatively

**Problem:** Early power analysis lacks accurate activity information before full simulation and layout signoff.

**Workload or benchmark:** RTL/netlist designs and activity traces; power tool, layouts, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research1156"></span>

### FUSE-TCAD: A Diffusion-Based Multi-Field Surrogate for High-Fidelity TCAD Device Simulation

DAC 2026 · Record: `dac-2026-research1156`

[Read the step-by-step explanation](#explanation-dac-2026-research1156)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the FUSE-TCAD treatment into a paper-level reading; separates conditional diffusion generation, joint-field modeling, geometry/bias injection, Sobolev-edge regularization and target-domain transfer from PDE residual fidelity, cross-field physical consistency, rare-region error, extrapolation, transfer cost and device-design validity, while preserving the >30x, 0.8% and 20% claims as description-backed.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

TCAD solves coupled PDEs to produce spatial physical fields for device analysis, but repeated numerical solves make simulation-optimization loops expensive; scalar ML surrogates can be fast while discarding field structure needed to understand or optimize the device.

**Mechanism / artifact:**

FUSE-TCAD is described as a conditional diffusion surrogate that generates a joint distribution of physical fields with continuous geometry and bias injection, uses physics-aware Sobolev-edge regularization to encourage gradient consistency near junctions, and transfers to a target domain with 20% target-domain data; PDE system, field channels, conditioning representation, diffusion schedule, sampling count, regularization weight, boundary conditions, solver reference, calibration and transfer protocol are unspecified.

**Workload — the work tested:**

SOI-FET device datasets across geometry and bias conditions, with multi-field prediction and target-domain transfer learning; device dimensions/process, field resolution, operating range, train/validation/test split, target-domain shift, extrapolation cases, sampling budget, simulator settings and design-optimization workload are unspecified.

**Hardware and manufacturing assumptions:**

TCAD device-simulation workflow compared with commercial TCAD tools; process/device models, material parameters, mesh, PDE solver/tolerances, field resolution, CPU/GPU hardware, diffusion inference hardware, memory, parallelism, commercial-tool version and power/time instrumentation are unspecified.

**Baseline — the comparison method:**

Traditional commercial TCAD tools

Scalar-regression ML surrogates

Field-regression or non-diffusion surrogate

Same SOI-FET geometries, biases, PDE/model parameters, mesh/resolution, error metric, target-domain data budget, sampling quality target and end-to-end timing boundary are unspecified

**Reported measurements:**

The official description reports more than 30x speedup over commercial TCAD, relative error within 0.8%, robust transfer using 20% target-domain data and high-fidelity/cross-field-consistent field prediction; it does not report field-by-field error distributions, PDE residuals, gradient/boundary error, uncertainty/calibration, sample count, absolute runtime, mesh/solver conditions, transfer baseline or downstream device-design results.

**Limits on the conclusion:**

A visually plausible multi-field sample is not a solution to the coupled PDEs. Define every predicted field, units, mesh/resolution, boundary/interface conditions and reference solver, then report absolute/relative field error, PDE residual, flux/charge/current conservation, boundary error, gradient/Sobolev error and cross-field identities. Test junctions, interfaces, sharp gradients and rare operating conditions; average relative error can hide the physically decisive region.

Diffusion sampling produces a distribution and may require multiple denoising steps. Report sample count, stochastic variability, uncertainty/calibration, conditioning sensitivity, failure/out-of-support behavior and the cost of geometry/bias preprocessing and sampling. Validate continuous control between training points and extrapolation outside the training domain rather than interpreting interpolation accuracy as general device transfer.

The 20% target-domain-data claim needs a defined source/target process or device shift, split, adaptation procedure and label budget. Compare with scalar and field surrogates using the same target labels and report transfer error by field/condition, data efficiency, retraining cost and worst-case behavior. A surrogate speedup over commercial TCAD is not an optimization-loop gain if candidate ranking or inferred device metrics change.

The official description claims >30x speedup, relative error within 0.8% and 20% target-domain transfer on SOI-FET datasets, but omits PDE/error definitions, field resolution, solver/hardware conditions, uncertainty, transfer baseline, extrapolation, sampling cost and downstream device-design validation. The evidence supports conditional diffusion multi-field TCAD surrogates, not demonstrated PDE-faithful, process-transferable or design-validated near-real-time TCAD.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned surrogate discussion; no full paper extraction, field level reproduction, pde residual validation or independent soi fet transfer evaluation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1156&sess=sess117)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages or source table/figure locators, PDE residual matrix or reproduced transfer study.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** traditional commercial TCAD tools

scalar-regression machine-learning surrogates (contextual)

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1156&sess=sess117

**Hardware or process assumptions:** TCAD device simulation and SOI-FET process conditions; commercial TCAD comparison, solver configuration, field resolution, and target-domain shift are not exposed in the description.

**Limits:** The description does not provide field-by-field error distributions, PDE residual definitions, resolution, solver hardware, transfer baselines, or commercial-tool measurement conditions; the speedup and error claims require paper-level verification.

**Method or artifact:** Conditional diffusion surrogate for joint physical-field distributions, with geometry/bias injection, physics-aware Sobolev-edge regularization, and target-domain transfer learning.

**Metrics:** >30x speedup over commercial TCAD

relative error within 0.8%

20% target-domain data for transfer learning

cross-field consistency and high-fidelity field prediction

**Problem:** Traditional TCAD solves coupled PDEs at high cost, while scalar ML surrogates discard field-level physical information needed for device analysis and optimization.

**Workload or benchmark:** SOI-FET device datasets across geometry and bias conditions; field prediction and transfer-learning evaluation.

</details>

<span id="paper-dac-2026-research1186"></span>

### Xsearch: Exploring Microarchitecture Design Space Through Bayesian Optimization and Cross Evaluation on Multi-Fidelity Simulators

DAC 2026 · Record: `dac-2026-research1186`

[Read the step-by-step explanation](#explanation-dac-2026-research1186)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Xsearch treatment into a paper-level reading; separates multi-fidelity Bayesian acquisition and high-fidelity cross-evaluation from simulator calibration error, ranking validity, feasibility, search budget and processor-design conclusions, while preserving the XiangShan application without inventing quantitative superiority.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Microarchitecture design-space exploration must choose among expensive accurate simulations and cheaper coarse simulations; a low-fidelity shortcut can spend more evaluations while changing the ranking of viable processor configurations.

**Mechanism / artifact:**

Xsearch is described as multi-fidelity Bayesian optimization that cross-evaluates designs across simulators with different fidelity and uses high-fidelity simulation data for calibration; acquisition function, surrogate outputs and uncertainty, fidelity-selection rule, calibration model, simulator coupling and stopping criterion are unspecified.

**Workload — the work tested:**

Microarchitecture-parameter exploration for the open-source XiangShan high-performance processor core; core revision, parameter dimensions/ranges, workloads, warm-up and sampling protocol, objectives, constraints, design-space size, train/validation split and held-out final evaluation are unspecified.

**Hardware and manufacturing assumptions:**

Processor design flow using coarse- and fine-grained simulators with different cost and accuracy; simulator identities/versions, target implementation, architectural model, compute hardware, parallelism, licensing and timing boundary are unspecified.

**Baseline — the comparison method:**

Low-fidelity-only Bayesian or search-based exploration

High-fidelity-only exploration

Random or conventional Bayesian optimization with one simulator

Same XiangShan configuration space, workloads, objective/constraints, seed, evaluation budget, calibration data, simulator versions and end-to-end timing boundary are unspecified

**Reported measurements:**

The source claims an efficiency–accuracy tradeoff, broader low-fidelity exploration and high-fidelity calibration/cross-evaluation on XiangShan, but reports no numerical improvement, simulator error, convergence, final design quality, feasibility rate, evaluation count, wall-clock cost or high-fidelity held-out result.

**Limits on the conclusion:**

Low-fidelity agreement is not automatically a useful design signal. Measure prediction error and rank agreement against high-fidelity simulation across the full parameter space, especially near constraints and Pareto boundaries; a calibrated average can still select an infeasible or inferior processor configuration. Report uncertainty, calibration residuals, false feasible/false infeasible decisions and the cost of each high-fidelity check.

Bayesian optimization needs an explicit objective, constraints, acquisition function, initial design, fidelity-selection policy, noise model, stopping rule and total budget. Count low- and high-fidelity simulations, surrogate training, failed simulations, calibration, parallelism and final confirmation under the same elapsed-time or compute boundary. More explored points is not evidence of a better design without matched-budget final evaluation.

XiangShan application does not establish transfer to another core, workload, simulator pair or implementation target. Hold out workloads, parameter regions and processor revisions; inspect repeated seeds, convergence and rejected candidates, and compare low-fidelity-only, high-fidelity-only and single-fidelity search at equal objectives and budgets. The official description supports a multi-fidelity exploration direction, not demonstrated quantitative superiority, simulator-grounded accuracy or improved processor design quality.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned dse discussion; no full paper extraction, numerical result, simulator condition matrix or independent high fidelity validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1186&sess=sess167)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, simulator table, search trace or reproduced XiangShan evaluation.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** low-fidelity-only exploration

high-fidelity-only exploration (implied comparison)

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1186&sess=sess167

**Hardware or process assumptions:** Open-source high-performance processor and multiple simulators with differing fidelity; parameter space, simulator identities, calibration model, and hardware targets are not reported.

**Limits:** The description does not report search budgets, objective functions, simulator errors, convergence, baseline results, or processor configurations; it establishes the method and application but not quantitative superiority.

**Method or artifact:** Multi-fidelity Bayesian optimization with cross-evaluation across simulators of different fidelity and calibration using high-fidelity data.

**Metrics:** exploration efficiency and evaluation accuracy (numeric results not reported in the description)

**Problem:** Microarchitecture design-space exploration must balance expensive accurate simulation against fast but less accurate coarse simulation.

**Workload or benchmark:** Microarchitecture parameter exploration for the open-source XiangShan high-performance processor core.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/xsearch-primary-recovery-v1.json)

[Assessed source](https://63dac.conference-program.com/presentation/?id=RESEARCH1186&sess=sess167)

**Extraction scope**

Official description and bounded source search; no full paper, numerical evaluation or artifact recovered

**Interpretation limits**

High-fidelity simulator output is not necessarily silicon ground truth.

More design points explored is not sufficient evidence of better feasible designs.

Application to an open-source core does not establish release of the search implementation.

No numerical result reported is not a zero improvement.

Related-author papers cannot supply missing XSearch experimental conditions.

**Headline metric status**

no_quantitative_result_in_source

**Independent review status**

pending

<span id="paper-dac-2026-research3154"></span>

### Unlocking Automated Datapath Gating via Machine Learning Power Prediction

DAC 2026 · Record: `dac-2026-research3154`

[Read the step-by-step explanation](#explanation-dac-2026-research3154)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the automated datapath-gating treatment into a paper-level reading; separates SAT-derived observability-don't-care conditions and ML power-improvement prediction from gating correctness, prediction calibration, post-layout power, timing/area overhead and signoff validity, while preserving the reported -1% post-place-and-route dynamic-power and negligible-overhead claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Data gating can reduce unnecessary switching, but synthesis needs to know when a datapath result is unobservable and whether the added enable logic saves enough dynamic power to justify its timing, area and control cost.

**Mechanism / artifact:**

An automated synthesis-flow methodology that uses a SAT-based technique to compute valid observability-don't-care conditions for enable logic and a machine-learning power model to predict power improvements, then applies datapath gating; SAT formulation, feature set, training data, gating transformation, model error, fallback and equivalence-checking flow are unspecified.

**Workload — the work tested:**

RTL datapaths and activity traces evaluated through an industrial synthesis flow and post-place-and-route analysis; designs, workloads, switching distributions, clock/reset behavior, gating opportunities, technology/library, constraints, train/test split and power-analysis settings are unspecified.

**Hardware and manufacturing assumptions:**

ASIC RTL-to-synthesis/place-and-route flow with data-gating cells and dynamic-power analysis; process node, standard-cell library, voltage/frequency, clock tree, parasitics, activity annotation, place-and-route tool/version, timing constraints and signoff instrument are unspecified.

**Baseline — the comparison method:**

Ungated synthesis flow

Manual datapath gating

Simulation-only or non-ML power estimation

Same RTL, ODC/equivalence rules, technology/library, clocks, activity traces, timing constraints, placement/routing, power tool and runtime boundary are unspecified

**Reported measurements:**

The official description claims high-accuracy ML prediction, fully automated data gating, an average -1% post-place-and-route dynamic-power result and negligible area/runtime overhead; it does not report prediction error, absolute power, timing slack, area, gating coverage, per-design variance, SAT cost or signoff conditions.

**Limits on the conclusion:**

An observability don't-care is conditional on the specified outputs, state, input constraints and temporal window. Prove RTL-to-gated functional equivalence under reset, X/unknown behavior, sequential state, latency, clock-domain and control assumptions; a SAT-derived enable condition can be invalid if the environment constraints are incomplete or the gating changes timing/state observability.

Power prediction must be calibrated to the final measurement boundary. Report dynamic versus total power, activity source, vector coverage, post-synthesis versus post-route error, signed/absolute error, tail error and whether the predictor preserves the decision to gate. A small average power change can be within modeling noise, and a negative percentage must have a defined reference and sign convention.

Include SAT solving, feature extraction, ML training/inference, gating insertion, synthesis, placement, routing, timing closure, power analysis, repair/rejection and human review in the automation boundary. Compare ungated and manual flows at the same technology, constraints, seeds, activity, tool versions and signoff checks. The evidence supports ODC-aware ML-guided datapath-gating automation, not demonstrated signoff-power accuracy, universal power reduction or negligible cost across designs.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned power/dse discussion; no full paper extraction, independent equivalence validation, power calibration matrix or signoff reproduction. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH3154)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, ODC proof trace, predictor error table or reproduced post-route power run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** manual datapath gating

simulation-only power estimation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH3154

**Hardware or process assumptions:** ASIC/RTL power-analysis and clock/data-gating flow; process and workload assumptions are unspecified.

**Limits:** No power, timing, area, prediction error, overhead, or design results are reported.

Incorrect gating decisions can cause timing or functional risk.

Official description only; signoff-power validation is required.

**Method or artifact:** Machine-learning power predictor coupled to automated datapath-gating decisions.

**Metrics:** Power reduction and gating automation are claimed qualitatively

**Problem:** Datapath gating needs accurate early power estimates to decide when gating is profitable.

**Workload or benchmark:** RTL datapaths and activity traces; technology, gating library, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research365"></span>

### Advancing Macro Placement: Integrating Proven Design Practices with Reinforcement Learning

DAC 2026 · Record: `dac-2026-research365`

[Read the step-by-step explanation](#explanation-dac-2026-research365)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the practice-informed macro-placement treatment into a paper-level reading; separates design-practice action masks, hierarchy/footprint macro clustering, compaction and joint tiling/location search from legality, routability, timing closure, reward bias, generalization and full-flow cost, while preserving the 25.37% WNS and 39.51% TNS claims with their missing conditions.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Macro placement must balance geometry, hierarchy, whitespace, wirelength, congestion and timing before detailed placement and routing; generic RL actions can ignore practical constraints and spend many steps exploring invalid or poorly routable layouts.

**Mechanism / artifact:**

A practice-informed reinforcement-learning macro-placement framework using action masks for peripheral placement, dead-space avoidance and proximal placement of macros sharing hierarchy and physical footprint; macro clusters formed from design hierarchy/footprint are placement units, and a compaction method jointly explores cluster location and tiling pattern to reduce grid waste and placement steps. Reward, mask semantics, cluster construction, legality repair, compaction algorithm and downstream flow are unspecified.

**Workload — the work tested:**

Industrial ASIC macro-placement designs plus public benchmarks; design count, netlist/macro/cluster distributions, hierarchy quality, floorplan dimensions, blockages, pin constraints, timing targets, process/node, held-out split, seeds and placement/routing settings are unspecified.

**Hardware and manufacturing assumptions:**

Standard-cell and macro physical-design flow with RL placement and commercial placers; PDK/node, macro abstracts, cell libraries, routing/congestion/timing tools, parasitics, clocks, multi-voltage domains, compute hardware and repair/signoff assumptions are unspecified.

**Baseline — the comparison method:**

Expert macro-placement heuristics

Standard RL placement

Three leading commercial macro placers

Five state-of-the-art placers on public benchmarks

Same netlists, floorplan, macro orientations, blockages, pin/keepout rules, timing constraints, PDK/tools, seeds, repair budget and post-route measurement boundary are unspecified

**Reported measurements:**

The official description claims expert-level placement quality, consistently better results than three commercial macro placers on industrial designs, reduced turnaround time, and up to 25.37% WNS and 39.51% TNS improvements over five SOTA placers on public benchmarks; it does not report wirelength, congestion, area, power, absolute WNS/TNS, runtime, routability, timing-closure rate, per-design variance or post-route conditions.

**Limits on the conclusion:**

An action mask can prevent some invalid moves but cannot guarantee a legal, routable or timing-closed floorplan. Check macro overlap/orientation, halos, blockages, power domains, pin access, density, congestion, clock structure, routing completion, extraction and timing after detailed placement and route. Report invalid proposals, repairs, unroutable designs and timing failures; a masked placement reward is not signoff quality.

Hierarchy and footprint clusters reduce RL steps only if the clustering preserves critical nets, pin access and legal tiling. Expose cluster thresholds, compaction/grid rules, reward terms, action masking, normalization, exploration, seeds and training/evaluation cost. Compare step count with total wall-clock including cluster formation, mask computation, compaction, model inference, failed flow runs, repair and final validation.

Practice priors may encode one organization's floorplanning style, technology or benchmark distribution. Hold out complete industrial designs, hierarchy patterns, macro mixes, process/node and constraint regimes; test aspect ratios, blockages, high-fanout nets and congestion shifts. The evidence supports practice-informed RL macro placement, not demonstrated portable expert parity, routability, timing closure or full-flow turnaround improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored placement discussion; no full paper extraction, independent post route validation, pdk/tool condition matrix or reproduced wns/tns study. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH365)

DAC 2026 official description; existing learned-design-space-exploration placement framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, placement/routing table, reward trace or reproduced industrial benchmark.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** expert macro-placement heuristics

standard RL placement

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH365

**Hardware or process assumptions:** Standard-cell/macro physical-design flow; node and routing assumptions are unspecified.

**Limits:** No wirelength, congestion, timing, runtime, or held-out-design results are reported.

Heuristic priors may encode one flow's bias.

Official description only; full-flow validation is required.

**Method or artifact:** Practice-informed reinforcement-learning macro placement.

**Metrics:** Placement quality and search efficiency are claimed qualitatively

**Problem:** RL macro placement can ignore practical heuristics and produce poor routability or convergence.

**Workload or benchmark:** ASIC macro-placement instances; designs, rewards, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research739"></span>

### Stochastic Diffusion Prior: Knowledge Elicitation and Local Adaptation for Transistor Sizing

DAC 2026 · Record: `dac-2026-research739`

[Read the step-by-step explanation](#explanation-dac-2026-research739)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the Stochastic Diffusion Prior treatment into a paper-level reading; separates gm/ID knowledge elicitation, mutual-information-guided diffusion adaptation and optimizer integration from prior calibration, SPICE validity, sizing feasibility, technology-node transfer and end-to-end search cost, while preserving the 92.3x, 27.9x, 2.0x and 1.5x claims.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Analog transistor sizing repeatedly evaluates expensive circuit simulations while needing expert knowledge about device operating regions and a prior that can adapt when new simulation evidence contradicts it.

**Mechanism / artifact:**

Stochastic Diffusion Prior (SDP) elicits domain knowledge through a gm/ID-based interface, represents it as a diffusion prior, and uses a mutual-information-guided diffusion process to refine the prior with new simulation data before or during an optimizer such as Vanilla Bayesian Optimization; prior parameterization, acquisition coupling, simulator feedback, constraints and stopping rule are unspecified.

**Workload — the work tested:**

Practical analog and mixed-signal transistor-sizing problems across circuit families and technology nodes; circuit schematics, transistor/device models, PDK, parasitics, objectives, constraints, simulation count, train/test split, prior-quality perturbation, transfer direction and held-out validation are unspecified.

**Hardware and manufacturing assumptions:**

Analog IC sizing through SPICE-like circuit simulation and an optimization loop; process node, device models, corners, temperature, supply, mismatch/Monte Carlo, simulator/version, compute hardware, parallelism, licensing and human knowledge-entry cost are unspecified.

**Baseline — the comparison method:**

Vanilla Bayesian Optimization without SDP

State-of-the-art AI sizing or reinforcement-learning optimizer

Manual expert gm/ID sizing

Static prior without mutual-information-guided adaptation

Same circuit set, PDK, simulator, corners, objective/constraints, initial samples, seed, simulation budget, transfer data and end-to-end timing boundary are unspecified

**Reported measurements:**

The official description reports up to 92.3x speedup and 27.9x average speedup when SDP is integrated with Vanilla BO, up to 2.0x improvement in key performance metrics and 1.5x on average, robustness to imperfect prior knowledge and knowledge transfer between technology nodes; it does not define the metrics, absolute simulation count/time, feasibility, convergence, PPA distribution, circuit count or independent transfer result.

**Limits on the conclusion:**

A diffusion prior is a proposal or search bias, not a transistor model or circuit-validity proof. Check every selected sizing with the trusted simulator across DC/AC/transient behavior, operating corners, mismatch where relevant, stability, gain, bandwidth, noise, linearity, power, area and hard constraints. Report infeasible proposals, repair/rejection, constraint violations and whether prior adaptation changes the selected design rather than merely improving a surrogate score.

The mutual-information-guided update needs a reproducible information boundary: state what variables are observed, how simulation data changes the prior, uncertainty/noise treatment, diffusion schedule, sample count, optimizer coupling, acquisition function, stopping rule and fallback when the prior is wrong. Test deliberately corrupted expert priors and compare static-prior, no-prior and adaptive-prior flows at the same initial samples and simulation budget.

Speed must include knowledge elicitation, prior construction, training/adaptation, optimizer overhead, all circuit simulations, failed or infeasible candidates, parallelism and final independent verification. Hold out circuit topologies, specifications, device sizes, corners and technology nodes; distinguish interpolation, extrapolation and retraining. The source supports an adaptive expert-prior approach for analog sizing, not demonstrated universal sample efficiency, PPA improvement, calibrated prior accuracy or transferable end-to-end optimization.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned dse discussion; no full paper extraction, independent sizing reproduction, prior calibration trace or technology node validation matrix. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH739&sess=sess118)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, circuit table, SPICE condition matrix or reproduced transfer campaign.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** manual sizing

generic Bayesian or reinforcement optimization

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH739

**Hardware or process assumptions:** Analog IC sizing and SPICE optimization flow; process and parasitic assumptions are unspecified.

**Limits:** No gain, power, area, convergence, simulation count, or transfer results are reported.

Priors may encode circuit-family bias.

Official description only; PDK and circuit-diverse validation is required.

**Method or artifact:** Diffusion prior with knowledge elicitation and local adaptation for transistor sizing.

**Metrics:** Sizing quality and search efficiency are claimed qualitatively

**Problem:** Transistor sizing has expensive simulation loops and requires transferable priors across circuits.

**Workload or benchmark:** Analog transistor-sizing problems; circuits, PDK, objectives, and baselines are unspecified.

</details>

<span id="paper-dac-2026-research883"></span>

### RTL-Sequencer: Towards Scalable RTL Timing Prediction with the Sequence-Based Paradigm

DAC 2026 · Record: `dac-2026-research883`

[Read the step-by-step explanation](#explanation-dac-2026-research883)

**Updated source-backed reading card**

Reviewed 2026-09-09. Deepens the RTL-Sequencer treatment into a paper-level reading; separates breadth-first logic-cone linearization, sequence modeling, shuffling, bidirectional modeling, differentiable modeling and graph-sequence fusion from timing-label fidelity, structural/fanout preservation, held-out design transfer and synthesis/timing-flow decisions, without inventing numerical results.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

RTL timing prediction can avoid repeated downstream timing analysis only if a model preserves long logic-cone structure, signal direction, fanout and the technology-dependent relationship between RTL and implementation timing.

**Mechanism / artifact:**

RTL-Sequencer linearizes RTL logic cones by breadth-first traversal and applies sequence models, with sequence shuffling, bidirectional modeling, differentiable modeling and a hybrid graph-sequence architecture; tokenization, direction encoding, cone truncation, model objective, synthesis coupling and timing-label generation are unspecified.

**Workload — the work tested:**

RTL modules and timing labels for early-stage timing optimization; design families, RTL scale, clock/reset semantics, synthesis and library, timing paths, workloads, train/validation/test split, held-out designs, operating corners and optimization loop are unspecified.

**Hardware and manufacturing assumptions:**

RTL-to-gate timing-estimation flow using synthesis and static timing or equivalent labels; technology node, cell library, constraints, parasitics, wire-load/placement assumptions, STA tool/version, sequence-model hardware, training/inference compute and runtime boundary are unspecified.

**Baseline — the comparison method:**

Graph-based RTL timing predictor

Sequence model without graph-sequence fusion

Graph model without sequence linearization or proposed sequence techniques

Post-synthesis static timing analysis

Same RTL, synthesis/library, timing constraints, split, labels, model budget, hardware, calibration and final timing-validation boundary are unspecified

**Reported measurements:**

The official description claims significant improvement over state-of-the-art baselines and scalable early-stage timing prediction, but reports no timing error, rank correlation, path/endpoint error, constraint-violation rate, runtime, model size, RTL scale, transfer result, convergence or final timing-optimization outcome.

**Limits on the conclusion:**

A breadth-first sequence is an encoding, not a proof that the model retained structural equivalence, signal direction, reconvergent paths or fanout. Define tokenization and cone boundaries, then compare endpoint/path delay, slack, rank order, critical-path recall, false-feasible/false-violation decisions and error tails against an independent post-synthesis STA reference. A good average error can miss the path that determines timing closure.

Timing labels depend on synthesis, cell library, constraints, wire/parasitic assumptions and operating corner. Hold those fixed for comparison, expose synthesis/STA versions and test unseen RTL structures, module sizes, clock domains, constraints, libraries and technology conditions. Separate interpolation, design transfer and retraining; graph-sequence fusion does not establish process portability.

If the predictor guides early optimization, count RTL parsing, sequence construction, model training/inference, candidate generation, failed synthesis, calibration and final STA in the end-to-end budget. Compare graph, sequence and hybrid ablations at equal labels, model/compute budget and final evaluator. The evidence supports a sequence-based RTL timing-prediction direction, not demonstrated scalable timing accuracy, design-transfer robustness, timing closure or end-to-end optimization benefit.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing authored learned dse discussion; no full paper extraction, independent timing reproduction, endpoint error distribution or held out flow validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH883&sess=sess155)

DAC 2026 official description; existing learned-design-space-exploration chapter framing; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages, timing-error table, design split, synthesis/STA condition matrix or reproduced optimization run.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** graph-based RTL timing predictor

post-synthesis timing analysis

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH883

**Hardware or process assumptions:** RTL-to-timing estimation flow; synthesis, technology, and clock assumptions are unspecified.

**Limits:** No timing error, ranking, runtime, transfer, or RTL-scale results are reported.

Sequence models may miss structural equivalence and fanout.

Official description only; held-out design validation is required.

**Method or artifact:** Sequence-based RTL timing predictor.

**Metrics:** RTL timing prediction scalability is claimed qualitatively

**Problem:** RTL timing prediction is expensive and graph models can struggle with long sequential context.

**Workload or benchmark:** RTL modules and timing labels; architectures, tools, and baselines are unspecified.

</details>

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
