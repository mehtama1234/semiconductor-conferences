# 3d stacking and thermal management

This subject has 7 records in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [Chiplets 3d and packaging](../themes/chiplets-3d-and-packaging.md)

## What stacking changes

Placing active silicon layers above one another changes both communication and heat removal. Nearby layers can exchange data through vertical connections, but their heat must still reach the package's cooling surfaces. Power generated in one layer can raise the temperature of another. A design cannot therefore be evaluated from memory bandwidth alone. The useful question is how much computation it sustains without exceeding its temperature limits.

There are three different tasks in this paper group. Prediction calculates temperatures from a proposed structure and power distribution. Reconstruction estimates temperatures from incomplete observations of a running chip. Control changes where and how fast computation runs. An accurate predictor does not by itself establish a safe controller. A reconstruction result also does not establish that a new package can remove more heat.

## Predicting temperatures: what is being simplified?

A detailed numerical solver divides the package into small regions and solves their heat-transfer relationships. Faster methods reduce the number of quantities solved, reuse earlier calculations, or learn an approximation from examples. Their usefulness depends on which details they preserve when materials, cooling, and power distributions change.

[LegoTherm](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research132) makes reusable reduced-order components. Each retains fewer internal quantities than a detailed model. Each exchanges thermal information at its interfaces. The important question is whether reconnecting those components preserves temperatures near small, strongly coupled structures. The official description reports up to 10.39 times faster analysis than COMSOL and mean relative error below 0.40%. It does not provide the mesh sizes or full error distribution. A small mean error need not bound the error at the hottest location.

<span id="explanation-dac-2026-research132"></span>

### LegoTherm: reduce a stack into reusable thermal modules without losing interface behavior

### Why repeated full simulations are expensive

A detailed finite-element thermal model divides a package into many small elements. It solves for temperatures and heat flows throughout the mesh. It can represent small interconnects and material boundaries. However, a new power distribution, cooling condition or stack arrangement may require another large solve. Chiplet systems make this cost harder because the design contains structures at several scales. These are chiplets, interposers, bonding or micro-interconnects, interface materials and cooling paths.

A compact thermal model reduces this cost by replacing many internal variables with a smaller set of states. The reduction is useful only if the remaining variables still describe how heat enters and leaves each reusable part. Suppose the interface state is too small. Reassembling modules can then produce a plausible average temperature. It can still miss a local hotspot near a dense interconnect or a material boundary.

### What the modular reduction represents

The captured description says LegoTherm first constructs high-fidelity 3D meshes with micro-interconnection detail through modular discretization. It then generates reduced-order modules by aggregating thermally coupled interface ports. A port is an interface quantity through which one module communicates with another. Examples are temperature or heat flow over a boundary. Aggregating ports reduces the number of coupled variables while attempting to preserve the thermal response seen by neighboring modules.

The modules are reusable because the internal solution is summarized at the boundaries. It is not recomputed for every complete package scenario. Reassembly can then change power distributions, cooling conditions or structural combinations by reconnecting the reduced modules. This only works when the module's internal behavior remains valid for the new boundary conditions and power range. A module calibrated for one interface regime may not preserve accuracy. This can happen when a neighboring chiplet, heat spreader or cooling path changes the heat-flow pattern.

The description reports up to 10.39× speedup over COMSOL and mean relative error below 0.40%. It also reports a reduction in thermal design iteration time from weeks to half a day. These measures have different boundaries. Speedup compares solver time; iteration time may also include geometry preparation, module generation, reassembly, inspection and design changes. Mean relative error summarizes an average; it does not establish the maximum error or hotspot error. “Up to” identifies the strongest reported case, not the typical improvement across all scenarios.

### The evaluation that would establish reusable-module validity

Report mesh resolution, module boundaries, port definitions, aggregation rules, calibration cases and the cost of creating each reduced module. Test reassembly on unseen combinations of chiplets, power maps, cooling conditions and stack structures. Give mean, percentile, maximum and hotspot errors, including errors at micro-interconnects and material interfaces. Compare total design-loop time—not only one solve—against COMSOL and compact thermal models with the same geometry-construction and convergence requirements. Measure whether reduced modules remain accurate when power and boundary conditions fall outside the calibration range.

The [LegoTherm](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research132) record describes modular discretization and interface-port aggregation for reusable reduced-order thermal models. The detailed explanation above separates detailed mesh construction from reduced representation. It separates interface preservation from reassembly, solver speed from total design-loop time, and mean error from hotspot accuracy. This card is the compact evidence record.

[COOL](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1846) instead represents package geometry, material, and power as annotated points. It trains a predictor with constraints at material and cooling boundaries. Its reported 2.4% normalized mean absolute error depends on the normalization and test distribution. Neither is specified in the captured description. Testing new cooling structures matters. Interpolation among familiar power maps is a different task from predicting a structurally different package.

<span id="explanation-dac-2026-research1846"></span>

### COOL: thermal prediction must represent both the package and its boundaries

### What the thermal prediction problem contains

A package thermal model maps a physical structure and a power distribution to temperatures. The structure includes regions such as dies, interposers, thermal-interface materials (TIMs), heat spreaders and cooling elements. Each region has geometry and thermal properties. Heat crosses interfaces according to those properties and the boundary conditions imposed by cooling surfaces. A predictor that sees only the power placed in a fixed grid can miss certain effects. These include changing a material boundary, adding a heat spreader or moving the cooling path.

The output is a temperature field, not one universal temperature. A mean error can be small while the hottest point, a die-to-die interface or a thin TIM boundary is wrong. That distinction matters because reliability and frequency control often depend on a maximum or local temperature. NMAE must therefore be read with its normalization, spatial weighting and error distribution. The percentage alone does not state the worst hotspot error.

### What COOL changes in the representation and loss

The captured description represents heterogeneous 3D packages as annotated point clouds. Each point carries geometric, material and power attributes. This representation lets the model describe different package components and their locations rather than assuming one fixed rectangular arrangement. The point representation still needs a rule for resolution. A thin interface or narrow cooling channel can disappear if sampling is too coarse. A finer cloud increases input and preprocessing cost.

COOL uses a cooling-aware point transformer. A transformer combines information across points so the prediction at one location can depend on other parts of the package. The method explicitly encodes geometric boundaries and adds a physics-informed boundary-condition (PI-BC) loss. The loss penalizes predictions that violate the stated thermal behavior at material interfaces and cooling boundaries. This constraint can make the learned output more consistent with the modeled problem. It does not guarantee correct temperatures when material parameters, boundary conditions or cooling structures differ from training data.

The official description reports 2.4% normalized mean absolute error on a constructed benchmark of multi-package thermal designs. It also reports more than 15.7× speedup over commercial finite-element-method solvers. These measurements answer different questions. NMAE describes prediction discrepancy under the benchmark's normalization. Speedup describes elapsed computation under a solver and hardware setup. A surrogate can be faster because it replaces iterative numerical convergence with one learned inference. The comparison must include point-cloud construction, model loading and preprocessing. It must also include any solver setup that is excluded from the reported timing.

### The evaluation that would establish a useful package surrogate

Specify package geometries, point resolution, material properties, power maps, cooling boundaries, train/test split and solver convergence tolerances. Report mean, percentile and maximum temperature errors, especially at hotspots and interfaces, instead of only one global NMAE. Test unseen package topologies, materials, cooling structures and power distributions. Measure total time from design description to temperature field, including preprocessing and model execution. Compare against FEM on the same hardware and accuracy target. Finally, test whether errors change design decisions such as hotspot detection, frequency throttling or cooling selection.

The [COOL](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1846) record describes a cooling-aware point-transformer surrogate with explicit package boundaries and a physics-informed boundary-condition loss. The detailed explanation above separates temperature-field prediction from hotspot safety and point-cloud representation from resolution cost. It also separates physics-informed training from physical validation, and NMAE/speedup from the missing benchmark and timing conditions. This card is the compact evidence record.

<span id="explanation-dac-2026-research553"></span>

### PNO-Therm: transfer a PDE operator before fine-tuning a chip-specific thermal model

### Why thermal data are expensive

A thermal solver maps material structure, power generation and cooling conditions to a temperature field. A separate model trained for each chip needs examples of that mapping for the target geometry and power patterns. Those examples usually come from numerical simulation. Reducing the number of training examples does not remove the cost of generating them. It changes how much of that cost is required for a new design.

Heat conduction and diffusion-type equations share mathematical structure. A quantity spreads through a medium according to local material and boundary relationships. That shared structure motivates pretraining a neural operator on multiple PDE families. A neural operator learns a mapping between fields or functions rather than only memorizing a fixed-size vector-to-vector task. The useful transfer claim is that the pretrained representation already contains features for propagation and boundary-driven change. Thermal fine-tuning therefore needs fewer target-chip examples.

### What PNO-Therm changes

The source describes a foundation neural operator pretrained on diverse PDE families and then targeted fine-tuning for 3D-IC thermal simulation. Fine-tuning adapts the shared model to the target thermal inputs, geometry and output temperature fields. This is different from training a thermal predictor from random initialization for every chip. It is also different from proving that every PDE in pretraining is physically equivalent to a specific 3D-IC package. Transfer depends on the overlap between the pretraining equations and the target materials, boundary conditions, geometry and power distributions.

The reported comparisons keep dataset size equal. They claim 6–10× lower mean absolute error and 3.5× lower GPU memory consumption. They also claim more than 3× faster training than the previous state-of-the-art learned model. The source separately reports use of less than 20% of the prior training data. It also reports approximately 940× speedup relative to FEM. These comparisons must stay separate. Equal-data accuracy compares model quality at one data budget. The less-than-20% result concerns data efficiency. GPU memory and training time are training-resource measures. FEM speedup is an inference or analysis-time comparison whose exact boundary is not stated.

A small target dataset can also hide large preparation cost if each example requires a high-fidelity FEM solve. The relevant end-to-end data-efficiency question is the cost of pretraining, target-data generation, fine-tuning, validation and inference for a new package. A fast model can be useful for design-space exploration. It can still fail on an unseen stack, a new cooling boundary or a power map outside the training distribution.

### The evaluation that would establish transferable thermal modeling

Describe the pretraining PDE families, target thermal equations, input/output fields, and mesh or discretization. Also describe material and boundary distributions and the exact fine-tuning protocol. Separate designs used for pretraining, adaptation and testing. Report absolute and normalized errors, hotspot errors, and error by design. Also report extrapolation to unseen geometries and cooling structures, GPU memory, training time, data-generation time and inference time. Compare from the same target-data budget and from the same end-to-end preparation budget. Compare against FEM at a stated accuracy and convergence target, not only an unspecified solver runtime.

The [PNO-Therm](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research553) record describes PDE foundation-model pretraining followed by thermal fine-tuning. The detailed explanation above separates shared PDE structure from physical transfer and target-data percentage from total preparation cost. It also separates equal-data accuracy from training-resource measures, and learned inference speed from FEM fidelity. This card is the compact evidence record.

The [PNO-Therm](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research553) record describes a PDE foundation operator adapted to 3D-IC thermal prediction. The detailed explanation above separates shared PDE structure from physical transfer and target-data percentage from total preparation cost. It also separates equal-data accuracy from training-resource measures, and learned inference speed from FEM fidelity. This card is the compact evidence record.

[FLASH3D](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1065) uses a layered analytical formulation rather than a learned predictor. Its reported maximum absolute error below 0.5 K is a different metric from COOL's normalized average error. Its steady-state scope concerns the settled temperature field; it does not establish accuracy during a changing workload. These reported errors and speedups should not be ranked as if they came from one benchmark.

<span id="explanation-dac-2026-research1065"></span>

### FLASH3D: an analytical steady-state solver reduces repeated numerical work without becoming a transient model

### What steady-state thermal analysis computes

A steady-state thermal problem asks for the temperature field after the modeled heat generation and boundary conditions have settled. It does not describe how quickly the package reaches that state or how temperature changes when power switches between workloads. A transient problem adds time and heat-storage effects. A method designed for steady state cannot be called a transient simulator without separate evidence.

The input includes the package layers, material properties, cooling boundaries and power distribution. Fine-grained power matters because two designs with the same total power can produce different local hotspots. Curved boundaries and standard-cell-level power maps are harder for simple formulas that assume uniform layers or coarse rectangular sources.

### What the analytical components do

FLASH3D combines three stated components. Spectral modal decomposition represents the spatial temperature field as a combination of basis modes. This can replace a very large set of local unknowns with coefficients for modes that capture the field. The transfer matrix method propagates the relationship between temperature and heat flow across layers. An accelerated power decomposition algorithm breaks a detailed power map into components that can be evaluated and combined efficiently.

These components reduce computation by using the layered structure of the thermal equations. They do not remove the need to specify material interfaces and boundary conditions. The method's advantage depends on how accurately the chosen modes, layer model and power decomposition represent certain features. These are curved edges, thin materials, vertical coupling and fine local sources.

The official description reports more than four orders of magnitude speedup over COMSOL. It reports computation reduced from minutes to milliseconds while keeping maximum absolute error below 0.5 K. Maximum absolute error is the largest pointwise temperature difference under the tested cases. It is stricter than a mean error for that set. It still depends on the reference solver, mesh or discretization, and material parameters. It also depends on boundary conditions and the points included in the comparison. The description does not provide those conditions or matched per-case runtimes.

The source also reports a result within one DeepOHeat inference time. In that time, FLASH3D computes roughly 2,000 slices and reaches approximately 10× lower error. This is a throughput-and-error comparison against a learned method, not a direct comparison with the COMSOL result. “One inference time” must be tied to preprocessing, batch size, hardware and whether FLASH3D's setup time is included before the claim can be reproduced.

### The evaluation that would establish a reliable early-design simulator

Report the layer geometry, material and boundary parameters, power-map resolution, curved-boundary treatment, standard-cell aggregation rule and reference discretization. Separate steady-state error from transient response and test local hotspots, interfaces and cooling boundaries. Give per-case runtimes, hardware, preprocessing, memory use and solver tolerances for COMSOL, DeepOHeat and FLASH3D. Test changes in geometry, material and power maps rather than only repeated cases from one design family. Show whether the temperature errors change a floorplan, cooling decision or thermal-throttling decision.

The [FLASH3D](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1065) record describes spectral decomposition, transfer matrices and accelerated power decomposition for 3D steady-state thermal analysis. The detailed explanation above separates settled temperature from transient behavior and analytical speed from reference fidelity. It also separates maximum error from average error, and DeepOHeat slice throughput from the COMSOL comparison. This card is the compact evidence record.

## Reconstructing and controlling a running system

[Seeing Through Silicon](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1907) combines sparse temperature sensors with activity counters. Sensors measure only selected locations; counters provide indirect information about heat generation. Combining them may reduce ambiguity about unobserved temperatures. The description reports 0.48°C reconstruction RMSE and 0.95-second inference, but does not specify sensor layout or spatial resolution. Whether that delay suits control depends on how quickly the system heats and how often control runs. It also depends on the cost of a missed hotspot.

<span id="explanation-dac-2026-research1907"></span>

### Seeing Through Silicon: reconstructing hidden temperatures is an observability problem

### Why neither input modality is enough

A 3D-IC temperature field has a value at many locations across several layers. On-chip thermal sensors observe temperature only at their physical locations. They provide local state but leave the regions between sensors and other tiers unmeasured. Performance counters provide indirect evidence about activity and heat generation. They do not directly say how heat spreads through materials, interfaces, cooling paths or neighboring layers.

The reconstruction task therefore has two parts. One is to infer where heat is being generated. The other is to infer how that heat is transported through the 3D structure. A model trained only on counters can miss transport and boundary effects. A model trained only on sparse sensors can miss a hotspot outside the sensor layout. Combining the signals can reduce ambiguity. This works only if the model learns the relation between observations, power and the thermal field. It must do so under the relevant physical conditions.

### What the physics-informed conditional diffusion model does

The captured description treats reconstruction as constrained inference over the heat equation. The heat equation relates temperature change to heat generation, material-dependent transport and boundary conditions. A physics-informed model adds a penalty or constraint. This makes a proposed temperature field not only statistically plausible from the observations. It also makes the field consistent with the stated thermal relationships.

The method uses a conditional diffusion framework. In this setting, diffusion sampling generates a field conditioned on the available sensor readings and performance-counter signals. The conditioning supplies evidence about the particular running state; the heat-equation constraint limits physically inconsistent completions of the unobserved volume. The architecture explicitly models vertical inter-layer coupling. This is necessary because heat from one tier can affect temperatures in another tier.

The source reports deterministic sampling. This matters for runtime because repeatedly sampling many possible fields would increase inference cost. Deterministic sampling can produce one repeatable reconstruction path, but repeatability is not the same as uncertainty estimation. A monitoring controller also needs to know when the observations are insufficient and the reconstructed hotspot is uncertain.

### What the reported numbers establish

The official description reports 0.48°C RMSE versus 13.08°C for single-source baselines. It describes this as more than 94% lower estimation error. It also reports an inference time of 0.95 seconds versus 147 seconds for finite-element simulation. It also reports R² above 0.99 against the FEM reference. RMSE measures an aggregate discrepancy over the evaluated field and cases. It does not identify the maximum local error. It also does not identify whether the error is concentrated near a safety-critical hotspot. R² indicates explained variance relative to the reference distribution; it does not guarantee correct absolute temperature at every location.

The 0.95-second reconstruction time can support control only relative to the system's thermal time scale and control period. A controller needs enough time to observe, reconstruct, decide, and apply an action before a temperature limit is crossed. The source does not report sensor layout, spatial resolution, sensor drift, or unseen power traces. It also does not report FEM configuration, controller period, actuation delay, or closed-loop temperature violations. The evidence therefore supports multimodal reconstruction, not a demonstrated safe dynamic thermal-management loop.

### The evaluation that would establish observability and control value

Report sensor count and placement, counter semantics, tier geometry, power traces, thermal parameters, reconstruction resolution and train/test split. Test unseen power maps, sensor failures or drift, changing cooling conditions and hotspots between sensors and across tiers. Report per-location and per-tier errors, maximum error, hotspot detection recall, and false alarms. Also report uncertainty calibration and inference latency on the target controller hardware. Then close the loop: measure decision latency, actuation cost, temperature-limit violations, performance loss and energy under matched baselines.

The [Seeing Through Silicon](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1907) record describes physics-informed conditional-diffusion reconstruction from sparse sensors and activity counters. The detailed explanation above separates heat generation from transport and local observation from volumetric inference. It also separates aggregate RMSE/R² from hotspot safety, and reconstruction speed from closed-loop control evidence. This card is the compact evidence record.

[AILFM](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1302) learns thread-migration and voltage/frequency choices from reference policies. Moving work can change temperature and cache access time simultaneously. A useful evaluation must charge for migration, data movement, and policy execution. It must check temperature violations rather than only average performance. Those numerical results are absent from the captured description.

<span id="explanation-dac-2026-research1302"></span>

### AILFM: scheduling LFM inference requires a joint thermal, locality and kernel policy

### What the scheduler controls

Large foundation-model inference is a sequence of different kernels. Some kernels perform substantial arithmetic; others repeatedly read weights, activations or key/value state. On a many-core system, a thread's location affects which cache and network path it uses. In a 3D static non-uniform cache architecture (S-NUCA), cache access latency depends on the source and destination locations. It also depends on the 3D network-on-chip path.

The scheduler has at least two physical controls. Thread migration changes where work executes and can improve access locality or load balance. However, it moves execution state and may cause additional cache or network traffic. Voltage/frequency (V/f) scaling changes performance and power. A higher operating point can complete work sooner while increasing heat generation. A lower point can reduce power while extending the time the system remains active. These controls interact because migration changes both access latency and where power is generated.

The thermal state is also delayed. Heat accumulates and propagates through the stack rather than changing only at the instant a scheduling action occurs. A policy that reacts to current temperature alone can miss a future hotspot. A policy that lowers frequency too aggressively can preserve temperature headroom while harming inference latency. The useful decision must account for current observations, kernel behavior, core variation and cache locality. It must also account for the thermal consequence of the action.

### What active imitation learning contributes

The captured description presents AILFM as an active-imitation-learning scheduler trained from Oracle demonstrations. An Oracle is a reference policy that selects actions using information or computation not available to the deployed lightweight scheduler. Imitation learning trains the deployed policy to reproduce those decisions from observable features. “Active” indicates that the learner selects or emphasizes informative examples rather than treating every demonstration as equally useful; the source does not specify the query rule or Oracle construction.

AILFM is described as using core-level performance variation and kernel-specific behavior as policy inputs. This matters because one fixed action can have different effects on different cores and kernels. A policy that copies only average system behavior may migrate a memory-heavy kernel onto a path with poor cache latency. It may also raise frequency on a thermally constrained tier. The source's qualitative claim is that the learned policy generalizes across diverse LFM workloads. No workload list, trace split, Oracle gap or unseen-kernel test is supplied.

### What the captured evidence does and does not show

The official description says AILFM outperforms state-of-the-art scheduling baselines and maintains thermal safety. It provides no numeric latency, throughput, energy, temperature, migration overhead, policy overhead or generalization values. “Thermal safety” needs a temperature threshold, sampling period, spatial scope, duration and violation rule. “Performance” needs a defined end-to-end inference metric and must include any migration, cache warm-up, network traffic, policy execution and V/f transition cost.

The result is a policy learned from an Oracle. The Oracle's quality and information access are therefore part of the experiment. A policy can appear near-optimal if its demonstrations use certain information. This may be future information, exact simulator state or a workload distribution unavailable at deployment. The comparison must therefore separate Oracle generation, training traces, held-out traces and truly unseen kernels. It must also report the cost of the policy itself.

### The evaluation that would establish a safe scheduling result

Report the 3D stack, core and cache topology, NoC latency, V/f states, thermal model, temperature limits and control interval. Give workload and kernel traces, Oracle objective and information, train/test split, and migration and transition costs. Also give policy latency, throughput or tail-latency, energy, and peak and per-tier temperature. Finally, give the number and duration of thermal violations. Test workload phase changes, unseen kernels, heterogeneous core speeds, cache contention and sensor/model error. Compare thermal-only, locality-only, static V/f and non-learned policies under equal action costs.

The [AILFM](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-dac-2026-research1302) record describes active imitation learning for kernel- and core-aware thread migration and V/f control on 3D S-NUCA many-cores. The detailed explanation above separates migration from V/f effects and cache locality from thermal transport. It also separates Oracle imitation from independent optimality, and qualitative safety claims from the missing end-to-end policy measurements. This card is the compact evidence record.

[Tasa](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-iccad-2025-1103) combines different core types, thermal balancing, and bandwidth sharing for language-model inference. Its abstract reports temperature reductions separately for three core counts. Those conditions must stay attached to the numbers; they do not establish a package-independent benefit or measured silicon operation.

<span id="explanation-iccad-2025-1103"></span>

## Tasa: treat thermal headroom and memory bandwidth as one architecture problem

### The workload creates two different bottlenecks

LLM inference has a prompt-processing stage and an autoregressive decoding stage. During prompt processing, many tokens can be handled together. During decoding, each new token depends on the previously generated sequence and the stored key/value cache. This makes decoding sequential at the request level and repeatedly reads a large amount of data.

Tasa starts from the claim that 3D stacking can supply more memory bandwidth. It does so by placing several DRAM dies above a logic die. That solves a data-supply problem but changes the thermal problem. The logic die sits farther from the heat sink and concentrates compute power beneath the memory stack. Adding cores can therefore increase bandwidth and arithmetic capacity while raising local temperature, thermal gradients and frequency throttling.

The method has two coupled parts. It places high-performance P-cores beside high-efficiency E-cores. The P-cores have systolic arrays for compute-intensive GEMM/fully connected layers. The E-cores have MAC-tree arrays for memory-intensive GEMV/attention layers. It then shares unused P-core bandwidth with E-cores. It does this by moving part of the KV cache. It also schedules cache placement according to batch size and current bandwidth use. The thermal design changes where power is generated; the dataflow design changes which memory channels carry the work.

### The thermal analysis establishes why placement matters

The paper simulates a four-layer memory stack with 8 TB/s bandwidth and a 48-core GPU-like logic die delivering 196 TFLOPS. It uses HotSpot 6.0 for GPT-3 66B inference with batch size 32. Under the stated model, the logic die reaches a simulated peak of 361.79 °C. The DRAM layers are reported between 355.66 and 359.11 °C. These are simulator outputs under the paper's thermal parameters, not measured temperatures of a fabricated stack.

The important result is spatial, not only absolute. The 3D design has a reported hotspot gap of 11.1 °C versus 2.5 °C for the comparable 2D distribution. Take processing-element cores growing from 24 to 72. The simulated peak then rises by 23.3 °C in 3D and 15.3 °C in 2D. Increasing the distance between cores lowers the simulated peak by 10.32 °C, but increases area to 2.25 times. This exposes the design tradeoff: spacing can reduce heat concentration, but it consumes the area that makes high parallelism useful.

Thermal temperature, gradient and scalability are different conditions. A design can have an acceptable average temperature while containing a local hotspot. It can also remain below a limit at one core count while becoming infeasible when scaled. Tasa therefore evaluates floorplan and core-ratio choices instead of applying one global temperature correction after the architecture is fixed.

### Heterogeneous cores create a controlled tradeoff

The 48-core configuration uses four 12-GB DRAM dies and 48 GB per stack. It has 768 banks per die and 16 banks per core. Each logic core has 128 KB of SRAM, and the base frequency is 1 GHz. The P-core contains two 32×32 systolic arrays and targets GEMM. The E-core contains twelve 32×1 MAC trees and targets GEMV-like attention. The E-core can read from local DRAM or bypass parts of the local buffer. This reduces redundant movement for attention's memory-heavy operation.

The core ratio is not a cosmetic configuration. More P-cores can raise peak compute throughput and power density. More E-cores can spread heat and serve attention efficiently, but may reduce peak GEMM throughput. Tasa explores 3:1 and 5:1 P:E ratios and varies E-core placement, including increased central clustering. The selected floorplan changes the heat sources themselves. It is not equivalent to migrating a fixed workload after a hotspot appears.

The architecture uses a hierarchy of communication. P-cores connect directly to a root E-core inside a group; E-cores connect groups through a router-based global network. This lets an E-core coordinate local bandwidth sharing while the global mesh handles inter-group communication. The paper's claim depends on this topology. The cache and bandwidth path must exist before the scheduler can exploit it.

### Bandwidth sharing is a cache-allocation problem

The dataflow maps fully connected layers to P-cores and attention layers to E-cores. The QKV/projection work is pipelined with attention at head granularity, and tensor parallelism spans multiple devices. Parameters are partitioned to avoid remote memory access; the KV cache is initially held in E-cores.

During a fully connected operation, P-cores may not use all of their local DRAM bandwidth because batching creates reuse. During the attention phase, E-cores need KV-cache bandwidth. Tasa uses the otherwise unused P-core bandwidth through the local fat-tree network. For one attention head, the paper models latency as `max(KV_P / BW_shared, KV_E / BW_core)`. The cache split should therefore balance the two terms rather than place all KV data in one core type.

`BW_shared` changes with P-core activity and batch size. Tasa maintains a batch-size-indexed lookup table, records current cache allocation, and migrates KV data as the batch changes. The allocation is not free in the abstract. It must preserve the next iteration's useful cache and hide migration latency where possible. It must also handle both increasing and decreasing batch sizes. This is why the scheduling mechanism is part of the architecture result rather than a separate software optimization.

### Read the reported measurements with their denominators

The evaluation uses LLaMA-65B and GPT-3 66B in FP16/BF16. It uses conversational requests sampled from ShareGPT and dynamic request addition for stable batch sizes. It uses Poisson arrivals for QPS experiments. The temperature threshold is 85 °C in the model; DVFS triggers when the maximum exceeds that threshold. Baselines are eight A100 40 GB GPUs and eight A100 GPUs plus AttAcc PIM. A third baseline is an eight-device homogeneous 3D-stacked accelerator with the same overall Tasa configuration.

The simulator combines Timeloop, Accelergy, Ramulator 2.0, HotSpot 6.0 and an AttAcc-derived framework. Operator performance uses Timeloop and DRAM accesses use Ramulator. Energy and area use extended Accelergy/FinCACTI assumptions, including ASAP7 logic and modeled stacked DRAM. The result is a multi-tool simulation study. It is not a chip measurement or a demonstrated package with the stated thermal materials.

Take batch size 32 and input/output lengths 512/512. Tasa's average peak-temperature reduction versus Homo-3D is then 3.96 °C for 48 cores. It is 6.10 °C for 60 cores and 5.99 °C for 72 cores. Across frequency comparisons, the paper reports ranges of 3.63–5.55 °C, 5.73–9.37 °C and 5.12–7.91 °C for those core counts. The range and average answer different questions; the abstract's 5.55/9.37/7.91 values are maxima within the explored settings.

For the 48-core performance comparison, the paper reports average throughput speedups of 2.85× over A100-only and 2.12× over A100+AttAcc. It reports 1.33× over Homo-3D. It reports average energy-efficiency improvements of 2.07× and 1.61× over A100-only and A100+AttAcc. It also reports up to 3.35× performance in a stated comparison. Without bandwidth sharing, Tasa's latency is worse than Homo-3D at increasing QPS; with sharing it outperforms Homo-3D. The results therefore do not support attributing the performance to thermal heterogeneity alone. The P/E design, cache placement, bandwidth sharing, frequency response and simulation baselines jointly produce the reported result.

### What the paper establishes and what remains open

Tasa provides a coherent architecture-level mechanism. It allocates compute-heavy and memory-heavy operators to different core structures. It places those structures to flatten heat flow. It uses temporarily unused bandwidth to serve KV-cache reads. It reports lower peak temperature and higher simulated throughput than its baselines. These results are under its modeled 3D stack, thermal parameters, 85 °C policy and selected core ratios. They are also under its workloads, traffic and simulator stack.

It does not establish fabricated-silicon temperature or package-level cooling feasibility. It does not establish area/cost including manufacturing, or controller and migration overhead under all request patterns. It also does not establish transfer to other memory stacks and thermal interface materials. It also does not show that the 85 °C DVFS policy exactly matches a physical device's reliability limit. The 361.79 °C simulated value illustrates the need to understand the model and threshold conventions. It should not be repeated as a physical operating claim.

The long-term question is whether 3D architecture should be optimized on a joint thermal-throughput frontier. The alternative is maximizing memory bandwidth first and fixing heat later. Tasa supports that hypothesis for a specific simulated design space. A stronger result would require a reproducible stack model, calibrated thermal parameters, and explicit migration cost. It would also require matched end-to-end baselines, and eventually package or silicon measurements.

[Recorded paper evidence](../observed-subthemes/3d-stacking-and-thermal-management.md#paper-iccad-2025-1103)

## The cross-paper question

The research opportunity is to connect fast estimation to decisions that remain safe when the estimator is wrong. That is a hypothesis motivated by this group, not a demonstrated historical trend. A convincing comparison would use common package structures, calibrated references, and unseen power maps. It would report hotspot errors, total analysis cost, and sustained throughput under the same temperature limit.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2026-research1846"></span>

### COOL: A Cooling-Aware Point Transformer Framework for Thermal Prediction in Advanced 3D/3.5D IC Packaging

DAC 2026 · Record: `dac-2026-research1846`

[Read the step-by-step explanation](#explanation-dac-2026-research1846)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the COOL card with the captured official source; explains package thermal prediction from first principles and separates heterogeneous point representation, boundary-condition loss, hotspot error, NMAE, solver speedup and transfer limits.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

3D/3.5D packages create cross-layer heat coupling and complex cooling boundaries that make high-fidelity thermal simulation expensive during iterative design.

**Mechanism / artifact:**

Cooling-aware point transformer representing dies, interposers, TIMs, heat spreaders and cooling structures as annotated 3D point clouds with geometry, material and power attributes, plus an explicit-boundary physics-informed loss.

**Workload — the work tested:**

Constructed benchmark of multi-package thermal designs; package count, point resolution, geometries, power maps, materials, cooling conditions and held-out split are unspecified.

**Hardware and manufacturing assumptions:**

Advanced 3D/3.5D packages with heterogeneous materials and cooling structures; thermal parameters, solver convergence, FEM hardware, surrogate hardware and preprocessing pipeline are unspecified.

**Baseline — the comparison method:**

Commercial finite-element-method solvers

Existing learning-based thermal predictors

Accuracy target, hardware, preprocessing and solver setup parity are unspecified

**Reported measurements:**

The official description reports 2.4% normalized mean absolute error on the constructed multi-package benchmark and more than 15.7x speedup versus commercial FEM solvers; normalization, error aggregation, timing boundary and convergence target are unspecified.

**Limits on the conclusion:**

A global NMAE does not bound maximum or hotspot error; a small average can hide errors at thin interfaces, cooling boundaries or the hottest point.

A point-cloud representation can omit thin structures or require more points and preprocessing when resolution increases; the description does not quantify this tradeoff.

A physics-informed boundary loss constrains the learned output to the stated model but does not validate unknown materials, boundary conditions or cooling structures outside the training distribution.

The official description supplies no benchmark size, spatial resolution, material parameters, error distribution, FEM hardware, preprocessing cost or unseen-structure test; no general thermal-safety or solver-replacement claim follows.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, thermal field reproduction or independent package/cooling transfer validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1846&sess=sess112)

DAC 2026 official description and data/review-packets/dac-2026-research1846.json: cross-layer thermal coupling; annotated heterogeneous 3D point clouds; geometry/material/power attributes; explicit boundaries; PI-BC loss; 2.4% NMAE and >15.7x FEM speedup claims.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** commercial finite-element-method solvers

existing learning-based thermal predictors

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1846&sess=sess112

**Hardware or process assumptions:** Advanced 3D/3.5D packages with dies, interposers, TIMs, heat spreaders, and cooling structures; thermal properties and solver settings are unspecified.

**Limits:** The description omits benchmark size, spatial resolution, material parameters, boundary conditions, FEM hardware, and error distribution.

Speedup and NMAE trade off fidelity, preprocessing, and solver convergence; transfer to unseen package/cooling structures is unknown.

Official description only; thermal validity requires full-paper and independent review.

**Method or artifact:** Cooling-aware point transformer, heterogeneous 3D point-cloud representation, explicit geometric boundaries, and physics-informed boundary-condition loss.

**Metrics:** 2.4% normalized mean absolute error

More than 15.7x speedup versus commercial FEM solvers

**Problem:** 3D/3.5D packaging creates cross-layer heat coupling and complex cooling structures that make high-fidelity thermal solvers too slow for iterative co-design.

**Workload or benchmark:** Constructed benchmark of multi-package thermal designs; package geometries, power distributions, materials, and held-out split are unspecified.

</details>

<span id="paper-dac-2026-research553"></span>

### From Fluid Dynamics to Chip Design: PDE Foundation Model Address Data Bottleneck in 3D-ICs Thermal Simulation

DAC 2026 · Record: `dac-2026-research553`

[Read the step-by-step explanation](#explanation-dac-2026-research553)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the PNO-Therm card with the captured official source; explains PDE foundation-model transfer from first principles and separates shared mathematical structure, target-data percentage, total preparation cost, equal-data metrics, training resources and FEM speedup.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Per-chip 3D-IC thermal models trained from scratch require many expensive simulation examples and do not exploit shared structure between heat conduction and diffusion-type PDEs.

**Mechanism / artifact:**

A foundation neural operator pretrained on diverse PDE families and targeted fine-tuned for 3D-IC thermal temperature-field prediction.

**Workload — the work tested:**

Thermal simulation across three representative 3D-IC designs; geometries, power maps, field variables, discretization, train/test split and target-data generation procedure are unspecified.

**Hardware and manufacturing assumptions:**

3D-IC thermal fields evaluated against FEM solvers; materials, cooling boundaries, numerical precision, GPU hardware, FEM hardware, convergence criteria and preprocessing are unspecified.

**Baseline — the comparison method:**

Previous state-of-the-art learned thermal model

Finite-element-method solver

Pretraining, target-data, hardware and accuracy-target parity are unspecified

**Reported measurements:**

The official description reports use of less than 20% of prior training data, 6–10x lower MAE at equal dataset sizes, 3.5x lower GPU memory consumption, more than 3x faster training and approximately 940x speedup versus FEM across three designs; absolute errors, timing boundaries, aggregation and solver target are unspecified.

**Limits on the conclusion:**

Shared mathematical structure between diffusion-like PDEs does not guarantee transfer across new materials, geometries, cooling boundaries or power distributions; the pretraining corpus and transfer protocol are not supplied.

Using less than 20% of target training data does not establish less than 20% of total preparation cost because pretraining, FEM data generation, fine-tuning and validation remain separate costs.

Equal-data MAE, GPU memory, training time and FEM speedup measure different resources and cannot be combined into one multiplicative gain; solver fidelity and convergence conditions are unspecified.

The official description supplies no absolute error, hotspot error, field definition, FEM hardware/time, pretraining corpus, split, adaptation overhead or unseen-structure test; three designs do not establish broad transfer.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, operator reproduction or independent thermal transfer validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH553&sess=sess167)

DAC 2026 official description and data/review-packets/dac-2026-research553.json: per-chip thermal-data bottleneck; diffusion/PDE foundation neural operator; targeted fine-tuning; less-than-20% data; 6–10x MAE, 3.5x GPU-memory, >3x training-speed and approximately 940x FEM-speed claims across three designs.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** previous state-of-the-art learned thermal model

finite-element-method solver

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH553&sess=sess167

**Hardware or process assumptions:** 3D-IC thermal fields modeled against finite-element-method solvers; materials, boundary conditions, GPU, and numerical precision are unspecified.

**Limits:** The description omits absolute error, field variables, FEM hardware/time, pretraining corpus, and transfer protocol.

Speedup and accuracy depend on discretization and solver comparison boundaries; three designs do not establish broad transfer.

Official description only; thermal fidelity and extrapolation require paper-level verification.

**Method or artifact:** PDE foundation neural operator pretraining followed by targeted thermal fine-tuning for 3D-IC temperature fields.

**Metrics:** Less than 20% of prior training data

6–10x lower MAE at equal data

3.5x lower GPU memory consumption

More than 3x faster training

Approximately 940x speedup versus FEM

**Problem:** Per-chip thermal models trained from scratch require large datasets and fail to exploit shared structure between heat conduction and other diffusion-type PDEs.

**Workload or benchmark:** Thermal simulation across three representative 3D-IC designs; geometries, power maps, mesh resolution, train/test split, and FEM configuration are unspecified.

</details>

<span id="paper-dac-2026-research132"></span>

### Legotherm: Modular and Reusable Thermal Model for Chiplet-Based Heterogeneous Integration

DAC 2026 · Record: `dac-2026-research132`

[Read the step-by-step explanation](#explanation-dac-2026-research132)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the LegoTherm card with the captured official source; explains reduced-order thermal modules and interface-port aggregation from first principles and separates mesh fidelity, reassembly validity, mean error, hotspot accuracy, solver speed and total design-loop time.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Hundreds of thermal simulations across power, cooling and structural scenarios make detailed FEM and compact models costly or inflexible for complex chiplet stacks with cross-scale interconnects.

**Mechanism / artifact:**

Modular discretization builds high-fidelity 3D meshes with micro-interconnection detail, then reduced-order thermal modules aggregate thermally coupled interface ports for rapid scenario reassembly.

**Workload — the work tested:**

Industrial-scale 2.5D and 3D heterogeneous-packaging thermal benchmarks with varying power distributions, cooling conditions and stack structures; mesh sizes, module cases and scenario split are unspecified.

**Hardware and manufacturing assumptions:**

Chiplet-based 2.5D/3D integration with cross-scale micro-interconnects and thermal coupling; materials, cooling conditions, solver hardware, convergence criteria and module-generation cost are unspecified.

**Baseline — the comparison method:**

COMSOL

Finite-element methods

Compact thermal models

Mesh, convergence, preprocessing and total design-loop accounting are unspecified

**Reported measurements:**

The official description reports up to 10.39x speedup versus COMSOL, mean relative error below 0.40%, and thermal design iteration time reduced from weeks to half a day; case mapping, error aggregation, runtime boundary and iteration accounting are unspecified.

**Limits on the conclusion:**

Interface-port aggregation can preserve the response seen at calibrated boundaries without preserving local behavior under unseen neighboring structures, power ranges or cooling conditions.

Mean relative error does not bound maximum or hotspot error, especially near micro-interconnects, thin interfaces and material boundaries.

Solver speedup is not the same as total design-loop reduction; module construction, mesh generation, reassembly, preprocessing, convergence checks and design inspection must be counted.

The official description supplies no mesh sizes, port definitions, calibration data, cooling conditions, absolute runtimes or error distribution across scenarios; no universal reusable-module or hotspot-preservation claim follows.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, reduced order reconstruction or independent reassembly/hotspot validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH132&sess=sess112)

DAC 2026 official description and data/review-packets/dac-2026-research132.json: repeated thermal-analysis bottleneck; high-fidelity modular discretization; micro-interconnection detail; reduced-order modules; thermally coupled interface-port aggregation; 10.39x COMSOL speedup, <0.40% mean relative error and weeks-to-half-day iteration claims.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** COMSOL

finite-element methods

compact thermal models

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH132&sess=sess112

**Hardware or process assumptions:** Chiplet-based 2.5D/3D integration with cross-scale micro-interconnects and thermal coupling; industrial benchmark details are not public in the description.

**Limits:** The official description does not give mesh sizes, calibration data, absolute runtimes, cooling conditions, or error distributions across scenarios.

**Method or artifact:** Modular discretization and reduced-order thermal modules with interface-port aggregation, preserving hotspot accuracy while allowing rapid scenario reassembly.

**Metrics:** up to 10.39x speedup over COMSOL

mean relative error below 0.40%

design iteration time from weeks to half a day

hotspot accuracy

**Problem:** Hundreds of thermal simulations across power, cooling, and structural scenarios make FEM and compact thermal models too inflexible or expensive for complex chiplet stacks.

**Workload or benchmark:** Industrial-scale 2.5D and 3D heterogeneous-packaging thermal benchmarks with varying power distributions, cooling conditions, and stack structures.

</details>

<span id="paper-dac-2026-research1907"></span>

### Seeing Through Silicon: Multimodal Thermal Reconstruction via Physics-Informed Diffusion

DAC 2026 · Record: `dac-2026-research1907`

[Read the step-by-step explanation](#explanation-dac-2026-research1907)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the Seeing Through Silicon card with the captured official source; explains thermal reconstruction as an observability and constrained-inference problem and separates sensor/counter roles, heat-equation physics, aggregate error, deterministic inference and closed-loop control evidence.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

A 3D-IC temperature field is volumetric and cannot be directly observed at all locations using sparse thermal sensors or performance counters alone.

**Mechanism / artifact:**

Physics-informed conditional diffusion reconstruction that fuses sparse thermal sensors with performance-counter heat-generation signals, constrains inference through the heat equation and models vertical inter-layer coupling.

**Workload — the work tested:**

3D-IC thermal monitoring and FEM reference fields; designs, sensor count/layout, counter traces, reconstruction resolution, power maps and train/test split are unspecified.

**Hardware and manufacturing assumptions:**

3D IC with vertical heat coupling, on-chip thermal sensors and performance counters; package, materials, cooling boundaries, sensor characteristics, FEM configuration and target inference hardware are unspecified.

**Baseline — the comparison method:**

Single-source thermal reconstruction baselines

Finite-element simulation

Observation conditions, hardware and reference-simulation parity are unspecified

**Reported measurements:**

The official description reports 0.48°C versus 13.08°C RMSE, more than 94% lower estimation error, 0.95 s versus 147 s inference time and R² > 0.99 against FEM; field aggregation, timing boundaries, hardware and endpoint mapping are unspecified.

**Limits on the conclusion:**

Counters indicate activity or heat generation but do not directly observe thermal transport; sparse sensors observe local states but leave unmeasured volume, so fusion quality depends on sensor layout and model validity.

A physics-informed heat-equation constraint can reject inconsistent fields under the stated model but does not prove accuracy under changed materials, cooling, power traces, sensor drift or model mismatch.

RMSE and R² are aggregate reference-fit measures; they do not bound maximum hotspot error, hotspot detection recall, uncertainty or temperature-limit violations.

The official description supplies no sensor layout, spatial resolution, FEM hardware, error distribution, controller period, actuation delay, unseen power maps or closed-loop experiment; no safe dynamic thermal-management claim follows.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, sensor/reconstruction reproduction or independent closed loop thermal control validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1907&sess=sess114)

DAC 2026 official description and data/review-packets/dac-2026-research1907.json: sparse heterogeneous observations; performance-counter heat generation and thermal sensors; heat-equation-constrained conditional diffusion; vertical coupling; 0.48°C/13.08°C RMSE, >94% reduction, 0.95s/147s timing and R² >0.99 claims.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** single-source thermal reconstruction

finite-element simulation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1907&sess=sess114

**Hardware or process assumptions:** 3D IC with vertical heat coupling, performance counters, and sparse on-chip sensors; package, materials, thermal boundary conditions, and FEM configuration are unspecified.

**Limits:** The description omits sensor count/layout, design set, spatial resolution, FEM hardware, and error distribution.

High R² and speedup depend on reference simulation and observation conditions; sensor drift and unseen power maps are unresolved.

Official description only; thermal fidelity and closed-loop claims require paper-level verification.

**Method or artifact:** Multimodal conditional diffusion reconstruction constrained by heat-equation physics and inter-layer coupling.

**Metrics:** 0.48°C versus 13.08°C RMSE

More than 94% lower estimation error

0.95 s versus 147 s inference time

R² > 0.99

**Problem:** 3D-IC thermal fields are volumetric and poorly observable from either performance counters or sparse sensors alone, limiting real-time thermal management.

**Workload or benchmark:** 3D integrated-circuit thermal monitoring and finite-element reference fields; designs, sensor layouts, power traces, and reconstruction resolution are unspecified.

</details>

<span id="paper-dac-2026-research1302"></span>

### Active Imitation Learning for Thermal- and Kernel-Aware LFM Inference on 3D S-NUCA Many-Cores

DAC 2026 · Record: `dac-2026-research1302`

[Read the step-by-step explanation](#explanation-dac-2026-research1302)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the AILFM card with the captured official source; explains thermal-aware scheduling from first principles and separates thread migration, V/f control, 3D cache locality, thermal delay, Oracle imitation, policy overhead and missing safety measurements.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

3D S-NUCA many-cores provide bandwidth and locality but introduce thermal constraints and non-uniform cache latency that make thread migration and V/f control difficult across diverse LFM kernels.

**Mechanism / artifact:**

Active imitation-learning scheduler trained from Oracle thermal policies with kernel-aware and core-aware policy features for thread migration and voltage/frequency decisions.

**Workload — the work tested:**

Large-foundation-model inference across diverse kernels and workloads; model identities, traces, phase changes, Oracle construction, split and unseen-kernel set are unspecified.

**Hardware and manufacturing assumptions:**

3D-stacked S-NUCA many-core with 3D NoC, non-uniform cache latency, thread migration and V/f states; stack technology, topology, thermal model, frequency states, sensors and control interval are unspecified.

**Baseline — the comparison method:**

State-of-the-art scheduling baselines

Oracle demonstrations used for imitation

Action costs, information access and objective parity are unspecified

**Reported measurements:**

The official description qualitatively reports improved performance over state-of-the-art baselines, thermal safety and generalization across diverse LFM workloads; no latency, throughput, energy, temperature, overhead or generalization values are supplied.

**Limits on the conclusion:**

Migration changes execution location, cache locality, network traffic and power density; its benefit cannot be judged from placement or average performance alone without migration and cache-warm-up cost.

V/f scaling trades instantaneous power and speed against thermal accumulation and completion time; the source gives no frequency states, transition overhead or temperature trajectory.

Imitation quality depends on the Oracle's information, objective and demonstrations; an Oracle using future or unavailable state does not establish deployable optimality or generalization.

The official description supplies no thermal threshold, violation rule, workload traces, topology, policy latency, energy, peak/per-tier temperature, migration overhead or closed-loop experiment; no quantitative thermal-safety or LFM-performance claim follows.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, scheduler reproduction or independent closed loop thermal/performance validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1302&sess=sess125)

DAC 2026 official description and data/review-packets/dac-2026-research1302.json: 3D S-NUCA thermal/non-uniform-latency challenge; active imitation learning; Oracle thermal policies; core and kernel behavior; thread migration and V/f scaling; qualitative baseline, safety and generalization claims.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** state-of-the-art scheduling baselines

Oracle demonstrations used for imitation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1302&sess=sess125

**Hardware or process assumptions:** 3D-stacked S-NUCA many-core with 3D NoC, non-uniform cache latency, thread migration, and V/f scaling; stack technology, thermal model, and frequency states are unspecified.

**Limits:** No latency, energy, temperature, migration overhead, or generalization values are supplied.

Oracle quality, thermal constraints, workload traces, and 3D implementation assumptions are unspecified.

Official description only; scheduler claims require paper-level verification.

**Method or artifact:** Active imitation-learning scheduler trained from Oracle thermal policies with kernel-aware and core-aware policy features.

**Metrics:** Outperforms state-of-the-art baselines qualitatively

Maintains thermal safety qualitatively

**Problem:** 3D S-NUCA systems offer bandwidth and locality but introduce thermal constraints and non-uniform cache latency, making migration and voltage/frequency control difficult for diverse LFM kernels.

**Workload or benchmark:** Large-foundation-model inference across diverse kernels and workloads; models, traces, thermal limits, and Oracle construction are unspecified.

</details>

<span id="paper-dac-2026-research1065"></span>

### FLASH3D: A Fast Layered Analytical Solver for High-Accuracy Steady-State Thermal Simulation of 3D ICs

DAC 2026 · Record: `dac-2026-research1065`

[Read the step-by-step explanation](#explanation-dac-2026-research1065)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the FLASH3D card with the captured official source; explains steady-state analytical thermal simulation from first principles and separates modal decomposition, transfer matrices, power-map resolution, maximum error, transient scope and speedup comparison boundaries.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

High-fidelity 3D-IC thermal simulation is too slow for early thermal-aware design exploration.

**Mechanism / artifact:**

Layered analytical steady-state thermal solver combining spectral modal decomposition, transfer matrix propagation and accelerated power decomposition for fine-grained 3D power maps and complex boundaries.

**Workload — the work tested:**

3D-IC steady-state temperature distributions with curved-edge boundaries and standard-cell-level power maps; designs, layer counts, resolutions, power cases and reference discretization are unspecified.

**Hardware and manufacturing assumptions:**

Layered 3D-IC thermal structures with material and cooling boundaries; geometry/material parameters, solver hardware, numerical precision, reference mesh and preprocessing are unspecified.

**Baseline — the comparison method:**

COMSOL

DeepOHeat machine-learning thermal simulator

Hardware, discretization, preprocessing, accuracy target and timing boundaries are unspecified

**Reported measurements:**

The official description reports more than four orders of magnitude speedup versus COMSOL, computation reduced from minutes to milliseconds, maximum absolute error below 0.5 K, and approximately 10x lower error than DeepOHeat while processing roughly 2000 slices per inference; per-case runtimes, error aggregation and setup boundaries are unspecified.

**Limits on the conclusion:**

The method is described for steady-state temperature fields; these results do not establish transient accuracy, heating/cooling response or workload-switching behavior.

A maximum absolute error below 0.5 K is conditioned on the tested reference, points, geometry, materials and boundaries; it does not establish accuracy for unseen stacks or local interfaces without those conditions.

The COMSOL speedup and DeepOHeat slice-throughput comparison use different baselines and should not be combined; preprocessing, hardware, batch size and solver convergence are not reported.

The official description supplies no complete geometry/material assumptions, absolute per-case runtimes, discretization, memory use or independent reproduction; early-design usefulness remains to be tested through a decision-level thermal flow.

**Source and location**

Evidence tier: Primary captured official DAC description only; no full paper extraction, numerical solver reproduction or independent transient/transfer validation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1065&sess=sess156)

DAC 2026 official description and data/review-packets/dac-2026-research1065.json: steady-state scope; spectral modal decomposition; transfer matrix method; accelerated power decomposition; curved-edge and standard-cell-level maps; COMSOL speed/error claims and DeepOHeat 2000-slice/10x-error claim.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** high_official_description

**Baselines:** COMSOL

DeepOHeat machine-learning thermal simulator

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH1065&sess=sess156

**Hardware or process assumptions:** Not established in the captured evidence.

**Limits:** The description does not expose all geometry/material assumptions, absolute runtimes, or accuracy under transient rather than steady-state conditions.

**Method or artifact:** Layered analytical steady-state thermal solver with spectral decomposition, transfer matrices, and accelerated power decomposition.

**Metrics:** over four orders of magnitude speedup over COMSOL

below 0.5 K maximum absolute error

roughly 10X lower error than DeepOHeat

approximately 2000 slices per inference

**Problem:** High-fidelity 3D-IC thermal simulation is too slow for early thermal-aware design.

**Workload or benchmark:** 3D-IC temperature distributions with complex boundaries, curved edges, fine-grained power maps, and standard-cell-level distributions.

</details>

#### Additional source assessment

This separately recorded check is dated 2026-09-06. It supplements the original record above and retains its own scope and uncertainty.

[Assessment record](../../dac/data/flash3d-primary-recovery-v1.json)

[Assessed source](https://63dac.conference-program.com/presentation/?id=RESEARCH1065&sess=sess112)

**Extraction scope**

Official description and institutional announcement; no full paper or verified implementation recovered

**Interpretation limits**

Agreement between an official description and a university announcement does not independently validate numerical performance.

Temperature agreement with a simulator is not measured-silicon validation.

Bounded non-recovery does not establish that a paper or artifact is unavailable.

**Headline metric status**

withheld_pending_fullpaper_conditions

**Independent review status**

pending

<span id="paper-iccad-2025-1103"></span>

### Tasa: Thermal-aware 3D-Stacked Architecture Design with Bandwidth Sharing for LLM Inference

ICCAD 2025 · Record: `iccad-2025-1103`

[Read the step-by-step explanation](#explanation-iccad-2025-1103)

**Updated source-backed reading card**

Reviewed 2026-09-08. Reconciles the abstract card with arXiv version 3; separates simulated thermal analysis, heterogeneous core/floorplan choices, KV-cache bandwidth sharing, and end-to-end modeled speedups, preserving the simulator and threshold conditions.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

3D-stacked DRAM over a logic die can increase memory bandwidth for autoregressive LLM decoding while increasing power density, thermal gradients, hotspot risk and scalability limits.

**Mechanism / artifact:**

Tasa combines thermal-aware heterogeneous P-cores for GEMM/fully connected work and E-cores for memory-intensive GEMV/attention work with a hierarchical NoC, E-core placement exploration, adaptive KV-cache partitioning and bandwidth-sharing scheduling based on P-core utilization and batch size.

**Workload — the work tested:**

LLaMA-65B and GPT-3 66B in FP16/BF16; ShareGPT conversational requests, dynamic stable batches and Poisson request arrivals for QPS tests; 48/60/72-core stacks, 3:1 and 5:1 P:E ratios, input/output length 512/512 and batch size 32 for thermal comparisons.

**Hardware and manufacturing assumptions:**

Four DRAM dies over one logic die; 48 GB/stack, 768 banks/die, 16 banks/core, 128 KB SRAM/core, 1 GHz, 6 TB/s stack data rate, 32×32 systolic arrays in P-cores and 32×1 MAC-tree arrays in E-cores. Thermal threshold 85 °C with DVFS; modeled TIM/TSV, silicon, heat-sink and DRAM parameters; Timeloop, Accelergy/FinCACTI, Ramulator 2.0, HotSpot 6.0 and AttAcc-derived simulation, including ASAP7 logic estimates.

**Baseline — the comparison method:**

Eight NVIDIA A100 40 GB GPUs

Eight A100 GPUs plus AttAcc PIM

Eight homogeneous 3D-stacked accelerators with the same overall Tasa configuration (Homo-3D)

**Reported measurements:**

Thermal reduction versus Homo-3D at batch 32 and 512/512 input/output: average peak-temperature reduction 3.96 °C, 6.10 °C and 5.99 °C for 48, 60 and 72 cores; frequency-comparison ranges 3.63–5.55 °C, 5.73–9.37 °C and 5.12–7.91 °C.

Average throughput speedup in the 48-core evaluation: 2.85× over A100-only, 2.12× over A100+AttAcc and 1.33× over Homo-3D; up to 3.35× in a stated comparison. Average energy-efficiency improvement: 2.07× over A100-only and 1.61× over A100+AttAcc.

Thermal analysis baseline: 3D peak rises 23.3 °C from 24 to 72 cores versus 15.3 °C for 2D; increasing core spacing lowers peak by 10.32 °C at 2.25× area in the stated simulation.

**Limits on the conclusion:**

All temperature, area, energy and throughput results are modeled with the stated HotSpot/Timeloop/Accelergy/Ramulator/AttAcc flow and thermal parameters; they are not fabricated-silicon or package measurements.

The 85 °C threshold and DVFS response, memory-stack cooling, thermal calibration, controller/migration overhead, process/library assumptions and manufacturing cost require independent verification. The simulated 361.79 °C logic-die peak should not be presented as a physical operating temperature.

The 2.85×/2.12×/1.33× comparisons combine heterogeneous cores, 3D bandwidth, thermal response, cache placement and bandwidth sharing; they do not isolate one mechanism or establish transfer to other models, traffic, stacks, cooling systems or baselines.

No simulator execution or independent reproduction was performed here; package feasibility and silicon validation remain open.

**Source and location**

Evidence tier: Primary arxiv preprint v3 and official ICCAD record; selected manuscript reading, simulator execution and independent acceptance not performed. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://arxiv.org/pdf/2508.07252v3)

Version 3: Sections III–V pages 3–7 for thermal analysis, P/E cores and bandwidth sharing; Tables I–II pages 7–8 for hardware and thermal parameters; Sections VI-A–C pages 8–10 and Figures 11–14 for ShareGPT/Poisson evaluation, thermal reductions, throughput, energy efficiency and QPS latency; official ICCAD DOI 10.1109/ICCAD66269.2025.11240805.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** high_primary_preprint

**Baselines:** homogeneous 3D-stacked architecture

GPU baselines

state-of-the-art heterogeneous PIM-based LLM accelerator

**Evidence locators:** Not established in the captured evidence.

**Evidence url:** https://arxiv.org/abs/2508.07252

**Hardware or process assumptions:** 3D-stacked multi-DRAM-die-over-logic architecture with thermal constraints and heterogeneous cores; technology, cooling, and memory-stack assumptions require full-paper verification.

**Limits:** The evidence is an author preprint abstract; full-paper verification is needed for thermal-model calibration, area/cost overhead, memory bandwidth assumptions, and comparison fairness.

**Method or artifact:** Heterogeneous 3D-stacked architecture with high-performance cores for compute-intensive operators, high-efficiency cores for memory-intensive attention operators, cross-stack thermal balancing, and bandwidth-sharing scheduling.

**Metrics:** 5.55, 9.37, and 7.91 degree Celsius peak-temperature reductions

2.85x Llama-65B inference speedup

2.21x GPT-3 66B inference speedup

thermal scalability and bandwidth utilization

**Problem:** 3D stacking increases memory bandwidth for autoregressive LLM decoding but creates more severe temperature, thermal-gradient, and scalability constraints than 2D designs.

**Workload or benchmark:** Llama-65B and GPT-3 66B inference with 48-, 60-, and 72-core configurations; comparisons include GPU and heterogeneous PIM-based accelerators.

</details>

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
