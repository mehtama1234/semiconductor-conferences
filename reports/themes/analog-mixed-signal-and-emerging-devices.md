# Analog, mixed-signal, and emerging devices

This article explains the subject first. Then it links to the 38 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## In these systems, physical effects do part of the computing

- **Digital** circuits hold values as bit patterns, which can take only separate, fixed values.
- **Analog** computation uses quantities that can vary smoothly, such as voltage or current.
- **Optical** computation uses properties of light.
- **Quantum** computation uses quantum states and operations. Quantum physics describes how matter behaves at the scale of atoms and smaller.

These approaches differ greatly. But each one must state exactly how a physical state represents the input. Each one must also state how the output is read.

## The device's own operation is only part of the cost: conversion and correction count too

Inputs may need converting from digital values. Outputs may need measuring and converting back.

Noise, which is random unwanted change in a signal, can change the result. Temperature, differences between devices, and measurement precision can also change it. Here, **calibration** adjusts operation using measured device behavior. Calibration also costs time or hardware.

Any claimed saving must include the conversion, control and correction work done outside the device itself.

## The subthemes use very different physics, with different accuracy measures

- **Analog circuit automation** designs circuits whose signals vary smoothly.
- **Compute-in-memory** performs calculations inside or next to the memory that stores the data.
- **Photonic** work uses optical components, which handle light.
- **Quantum hardware and control** prepares, changes and measures quantum states.
- **Emerging memory** studies new storage technologies with different physical properties.

These subthemes are grouped in one theme. That does not mean their accuracy or performance measures can replace one another.

## A fair test says where the evidence comes from and counts the whole path from input to output

1. Say whether the evidence comes from equations, simulation, a fabricated device, or a complete system.
2. Report precision, error, calibration, conversion cost, temperature and device variation, under the intended workload. The workload is the set of tasks the system is meant to run.

A device operation that uses little energy shows the cost of only one part. A claim about a whole application needs the cost of the full path from inputs to usable outputs.

## Track how a number is held as a physical quantity

When a physical effect does arithmetic, the way a number is held as a voltage sets how precise it is.

A computation must represent its inputs, transform them, and make its output available.

- In a **digital** interface, a value may be a bit pattern.
- In an **analog** operation, a quantity that can vary smoothly stands for a value within a defined range. Voltage and current are examples.

**Conversion** changes a value from one of these forms into the other. It adds to the computation's cost and error. It is not a detail to ignore.

> **Worked example.** Voltages from 0 to 1 volt stand for numbers from 0 to 1.
>
> - A measured 0.6 volt means 0.6 under this mapping.
> - An unintended shift of 0.01 volt changes the number by 0.01.
> - A different mapping would change that sensitivity.

So precision comes from three things together: the mapping, the device and the measurement. The number of output bits alone does not set it.

**Be careful:** these examples were made up for teaching. They are not taken from the papers. The linked chapters keep separate the evidence that comes from a manuscript, from a short description, from simulation and from a measured device. Analog, photonic, quantum and emerging-memory systems are grouped under one theme. That does not make them able to replace one another.

## Conversion sets both a range and a resolution

A converter fixes which values can be told apart, and which cannot be recovered at all. Its **range** is the span of values it accepts. Its **resolution** is the smallest difference between values that it can tell apart.

- A **digital-to-analog converter** turns a code into a physical signal.
- An **analog-to-digital converter** assigns a code to a measured signal.

> **Worked example (ideal converter).** A 1-volt range split into 256 equal intervals:
>
> 1,000 millivolts ÷ 256 ≈ **3.906 millivolts** per interval.

More codes can tell smaller intervals apart in the ideal model. They do not remove noise, distortion, or uncertainty in the input. Distortion is a change in the signal that follows a fixed pattern instead of being random.

An input outside the supported range can **saturate**: different physical values all give the same code at the edge of the range. From that code alone, no later arithmetic can tell which original value produced it. This holds unless extra information or assumptions are used. Inside the range, random error and systematic distortion are separate problems.

When the number of codes is fixed, choosing the range is a trade-off:

- A wider range prevents saturation, but makes intervals wider.
- A narrower range improves nominal resolution, which is the resolution on paper, but excludes valid inputs.

So report how the input values are spread, which is the input distribution. Also report the required error. Do not report only the converter width, which is its number of bits.

## Arithmetic done by device physics works only under a stated model

In principle a device can multiply and add with no added cost. That holds only under a stated model of how the device behaves. Every value also needs a stated encoding, which is a rule for how the value is represented.

Apply a voltage to a **conductance** (how easily a device passes current). Under a simple linear model, the current equals their product. Adding currents together gives a sum of products. This is the opportunity: the device physics can do part of the sum. Then not every multiplication has to run in digital logic.

The implementation must still handle:

- signed values, which can be negative as well as positive;
- finite operating ranges;
- effects of the wires that connect the devices;
- how the output is measured (sensed).

A conductance cannot represent any signed real number without an encoding method. Large arrays, which are grids of many devices, can also behave differently from one isolated device. This happens because their wiring changes the applied and observed signals.

The [analog compute-in-memory chapter](../observed-subthemes/analog-compute-in-memory.md) lists relevant proposals. Judge them after counting input preparation, output conversion, corrections and data movement. An efficient internal operation does not mean an equally efficient complete application.

> **Worked example (illustrative energy budget, not a measurement).**
>
> | Step | Energy units |
> | --- | --- |
> | Input conversion | 4 |
> | Physical arithmetic | 1 |
> | Output conversion | 3 |
> | Control | 2 |
> | **Total** | **10** |
>
> Halving arithmetic energy saves 0.5 unit: **5%** of the total.

Which steps are included in the cost count can change how a large gain at the device level should be interpreted.

## Calibration cannot recover information that was never observed

Correction can undo a distortion that is known and does not change. It cannot undo noise or clipping that it never observed. Clipping is the cutting off of values at the edge of the range.

**Calibration** uses observations to estimate and compensate for departures from intended behavior.

> **Worked example.** Over a validated range, a device follows `measured = 1.1 × input + 0.02`.
>
> - Correction: subtract 0.02, then divide by 1.1.
> - This works only while those two parameters still apply.
> - If they change slowly (drift) with temperature or time, the correction becomes inaccurate.

This simple formula does not remove random noise that was not observed. It does not undo arbitrary clipping. Two different inputs giving the same saturated output cannot be told apart from that output. A learned correction may use extra regular patterns in the signal. Then it works only when those patterns are present.

An ADC is an analog-to-digital converter. [The ADC-calibration discussion](../observed-subthemes/analog-calibration-and-modeling.md#blind-adc-calibration-what-the-output-metrics-mean) keeps measurements from a converter test chip separate from a correction unit that is built into the chip and runs at the required live sample rate. The sample rate is the number of measurements taken per second. "Train once" does not, by itself, show that the method works on every device, every input or every unforeseen error. The storage the model needs still matters. Inference latency, which is the delay before the model gives its answer, still matters. Power and the supported operating conditions also still matter.

Different accuracy measures answer different questions:

- **Noise-and-distortion ratios** describe signal quality under an agreed way of measuring it.
- **Application accuracy** counts or scores task outcomes.
- A **relative preservation ratio** says what share of a baseline accuracy is kept. It is not an absolute accuracy.

> **Worked example.** Keeping 99% of a baseline accuracy of 80%: 0.99 × 80% = **79.2%**, not 99% task accuracy.

## A measured time span and a predicted time span must stay separate

A week of measurements and a ten-year prediction are different kinds of evidence.

A memory device can change its electrical state over time, even when the stored information should not change. This slow change is called drift. A compensation method may predict the device's future behavior from a drift model, which is a formula fitted to measured changes. That prediction is not the same evidence as observing the device for that long.

The [VeRA+ discussion](../observed-subthemes/analog-calibration-and-modeling.md#vera-correcting-memory-drift-without-retraining-on-the-chip) keeps a one-week interval of measurements on a real device separate from ten years of simulated drift. It also keeps the preparation done offline, away from the chip, separate from the fact that the chip does no retraining. A compact correction format can reduce the extra storage needed. That does not mean energy or elapsed time fall by a matching amount.

To test whether the correction keeps working over the long term:

1. vary the set of devices tested and the operating conditions;
2. keep the leftover (residual) errors;
3. check where the extrapolation, which is the prediction beyond the measured time, stops matching observations.

A model that fits one interval well still needs evidence for the later interval. It also needs evidence for the devices it is meant to be used on.

## A description of a circuit needs its electrical details, not only its connections

Knowing which terminals connect is not enough to predict how a circuit behaves electrically. A terminal is a point where a wire attaches to a part.

**Connectivity** says which terminals are joined. Circuits with the same connectivity can behave differently when component values, the power supply, the load or the physical layout change. So a learning model that predicts an electrical property needs the information that causes that property.

[Hyperanalog's explanation](../observed-subthemes/analog-circuit-learning.md#a-learned-representation-is-not-yet-a-circuit-result) records what the captured source is missing: its targets, datasets and measurements. "Hypergraph" names a representation where one relationship can join several objects. It does not say which electrical constraints are encoded. A learned model counts as engineering evidence only when it serves a stated later task and a checked decision. Its name proves nothing.

The same point appears in [AI-assisted EDA](ai-assisted-eda.md): prediction, generation and checking stay separate jobs. A circuit predicted to be good must still meet its requirements under the intended conditions.

## Keep the different physical ways of computing separate

Optical, quantum and analog systems all need their input and output costs counted. They do not share one measure of correctness.

- **Optical** systems carry information in properties of light. They need suitable preparation and measurement.
- **Quantum** systems change quantum states. They produce measurement outcomes under their own model.

Classical controllers, which are ordinary electronic control circuits, can be large parts of either kind of system. Data movement can be a large part too. Both kinds of system need input and output costs counted. That does not mean they share a correctness measure or equal numerical precision.

The expanded [neuromorphic, quantum, and non-von-Neumann chapter](../observed-subthemes/neuromorphic-quantum-and-non-von-neumann.md) keeps these topics separate: numerical computation done by physical effects, representing values with light, classical control of quantum systems, compilation and simulation. Compilation means translating a program into operations the hardware can run.

- A control processor's response time is not a quantum algorithm's end-to-end speedup.
- A simulation result is not measured operation of the real device.

**Be careful:** the taxonomy, which is the list of categories, still has broad labels that overlap. These links connect related ideas for the reader. They do not quietly move papers into other categories. They are not evidence that every technology solves the same problem.

## Compare the whole path from input to output against a required output quality

Each claimed device benefit needs further evidence about the whole path.

| Claimed benefit | Evidence that must come with it |
| --- | --- |
| More nominal representable levels | Usable range, noise, distortion, and effective discrimination (how many levels can actually be told apart) |
| Low-energy device arithmetic | Conversion, sensing, control, correction, and transfer costs |
| Reusable calibration | Unfamiliar-device behavior, update needs, and live execution cost |
| Long-term accuracy preservation | Measured duration, extrapolation assumptions, and absolute task quality |
| A better learned circuit model | Defined targets, appropriate data splits, and validated downstream decisions |

The [architecture theme](architecture-and-accelerators.md) explains the numerical boundary. The [systems theme](systems-applications-and-workloads.md) explains the completed-task boundary. Both apply here. A comparison that keeps only the internal operation count equal can miss changed outputs, extra preparation, or a response time too slow to use.

## Three long-term ideas, and the tests that could show them wrong

Three possible interpretations are worth testing. For each one, the table says what result would weaken it.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| As physical arithmetic gets better, more of the total cost moves to conversion and control | Measure the cost of each part and the total cost, with the same required output quality | Those surrounding costs are already small, or they fall along with the device cost |
| Reusable compensation can reduce the engineering effort needed for each device when leftover errors stay predictable | Test devices that were held out from preparation, changed inputs, temperature ranges and elapsed time, and count the cost of preparation and updates | Correction fails outside familiar conditions, or its cost cancels the expected benefit |
| Device advantages become usable only when the device and the way numbers are represented are designed together (representation-aware co-design) | Compare the same computation with explicit encoding, range, error and output checks | Gains disappear after conversion, or at the application's required quality |

These are interpretations with stated limits. They are not established ISCA–DAC–ICCAD time trends. They are not claims that one technology will replace another. Comparable tasks, evidence depth, hardware conditions and conference editions are still needed.

**Be careful:** this overview is not the end of the work. The paper write-ups are uneven. Full sources, device checks and independent review are still open.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Neuromorphic quantum and non von neumann](../observed-subthemes/neuromorphic-quantum-and-non-von-neumann.md)

8 selected records in this theme. Start with [Photomt : Accelerating Zero-Knowledge Proofs with a Photonic-Electronic Merkle Tree Engine](../observed-subthemes/neuromorphic-quantum-and-non-von-neumann.md).

### [Analog compute in memory](../observed-subthemes/analog-compute-in-memory.md)

4 selected records in this theme. Start with [RM-CIMA: An Analog Computing-in-Memory Accelerator for a Robust UAV Trajectory Tracking Framework](../observed-subthemes/analog-compute-in-memory.md).

### [Photonic and optical compute](../observed-subthemes/photonic-and-optical-compute.md)

4 selected records in this theme. Start with [ROSA: Robust and Energy-Efficient Microring-Based Optical Neural Networks via Optical Shift–and–Add and Layer-Wise Hybrid Mapping](../observed-subthemes/photonic-and-optical-compute.md).

### [Quantum hardware and control](../observed-subthemes/quantum-hardware-and-control.md)

4 selected records in this theme. Start with [NIAQ: Adaptive Non-Ideality-Aware Qubit Readout for Long-Term Accuracy](../observed-subthemes/quantum-hardware-and-control.md).

### [Analog layout and circuit automation](../observed-subthemes/analog-layout-and-circuit-automation.md)

3 selected records in this theme. Start with [AMS Layout Automation Using Circuit-Level Analog Standard Cells and Self-Biasing Techniques in Digital PnR Tools](../observed-subthemes/analog-layout-and-circuit-automation.md).

### [Analog and mixed signal design](../observed-subthemes/analog-and-mixed-signal-design.md)

2 selected records in this theme. Start with [Floquet-Based Subspace Projection Method for Time-Domain PPV Computation](../observed-subthemes/analog-and-mixed-signal-design.md).

### [Analog calibration and modeling](../observed-subthemes/analog-calibration-and-modeling.md)

2 selected records in this theme. Start with [Train Once, Calibrate Always: Machine-Learning-Assisted Blind Calibration for Analog-to-Digital Converters](../observed-subthemes/analog-calibration-and-modeling.md).

### [Device modeling and simulation](../observed-subthemes/device-modeling-and-simulation.md)

2 selected records in this theme. Start with [Weak-Form Physics-Informed Neural Network for Self-Supervised Learning in Semiconductor Device Simulation](../observed-subthemes/device-modeling-and-simulation.md).

### [Emerging device design](../observed-subthemes/emerging-device-design.md)

2 selected records in this theme. Start with [Duplication-Aware Retiming and Cell Interface Redesign for Superconductor Circuit Minimization](../observed-subthemes/emerging-device-design.md).

### [Emerging memory and devices](../observed-subthemes/emerging-memory-and-devices.md)

2 selected records in this theme. Start with [M²CAM: A Multi-Level Memristor-Based Self-Adaptive CAM Architecture for Genome Processing Acceleration](../observed-subthemes/emerging-memory-and-devices.md).

### [Analog and mixed signal synthesis](../observed-subthemes/analog-and-mixed-signal-synthesis.md)

1 selected records in this theme. Start with [Noisexplore: A Device-Aware Hierarchical Noise Modeling and DTCO Framework for Analog In-Pixel Computing Architectures](../observed-subthemes/analog-and-mixed-signal-synthesis.md).

### [Analog circuit learning](../observed-subthemes/analog-circuit-learning.md)

1 selected records in this theme. Start with [Hyperanalog: Domain-Aware Hypergraph Transformer for Analog Circuit Representation Learning](../observed-subthemes/analog-circuit-learning.md).

### [Analog circuit optimization](../observed-subthemes/analog-circuit-optimization.md)

1 selected records in this theme. Start with [COmPOSER: Circuit Optimization of mm-Wave/rf Circuits with Performance-Oriented Synthesis for Efficient Realizations](../observed-subthemes/analog-circuit-optimization.md).

### [Emerging and nonvon neumann compute](../observed-subthemes/emerging-and-nonvon-neumann-compute.md)

1 selected records in this theme. Start with [iADS: In-Situ Adaptive Diffusion Sampling Architecture Based on Voltage-Tunable P-Bits](../observed-subthemes/emerging-and-nonvon-neumann-compute.md).

### [RF and mixed signal design](../observed-subthemes/rf-and-mixed-signal-design.md)

1 selected records in this theme. Start with [ASG-MOENN: Adaptive Sparsely-Gated Mixture of Experts Neural Network for Digital Predistortion in Quadrature Switched-Capacitor Power Amplifiers](../observed-subthemes/rf-and-mixed-signal-design.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [Jsplace: A Shape-Controllable and Length-Matching Placement for Rapid Single-Flux-Quantum Circuits](../observed-subthemes/emerging-device-design.md#paper-dac-2026-research875) — DAC 2026.
- [Diffsp: Differentiable Sequence Pair-Based Analog Placement](../observed-subthemes/analog-layout-and-circuit-automation.md#paper-dac-2026-research776) — DAC 2026.
- [SP2RINT: Spatially-Decoupled Physics-Constrained Progressive Inverse Optimization for Diffractive Optical Neural Network Training](../observed-subthemes/photonic-and-optical-compute.md#paper-dac-2026-research760) — DAC 2026.
- [Alphaplacer: Analog Placement Enhanced by Monte Carlo Tree Search](../observed-subthemes/analog-layout-and-circuit-automation.md#paper-dac-2026-research713) — DAC 2026.
- [NeuroPDE: A Neuromorphic PDE Solver Based on Spintronic and Ferroelectric Devices](../observed-subthemes/neuromorphic-quantum-and-non-von-neumann.md#paper-iccad-2025-130) — ICCAD 2025.
- [Adder-DCIM: A Parallel Bit-Flexible Digital CIM Joint Model Compression Framework for AdderNet Inference](../observed-subthemes/emerging-memory-and-devices.md#paper-iccad-2025-1) — ICCAD 2025.
- [Simulation Framework and Optimization of Superconducting Transmon-Tunable Coupler-Transmon System for Qudit Gates](../observed-subthemes/neuromorphic-quantum-and-non-von-neumann.md#paper-iccad-2025-1094) — ICCAD 2025.
- [ASG-MOENN: Adaptive Sparsely-Gated Mixture of Experts Neural Network for Digital Predistortion in Quadrature Switched-Capacitor Power Amplifiers](../observed-subthemes/rf-and-mixed-signal-design.md#paper-dac-2026-research656) — DAC 2026.
- [Duplication-Aware Retiming and Cell Interface Redesign for Superconductor Circuit Minimization](../observed-subthemes/emerging-device-design.md#paper-dac-2026-research520) — DAC 2026.
- [Hyperanalog: Domain-Aware Hypergraph Transformer for Analog Circuit Representation Learning](../observed-subthemes/analog-circuit-learning.md#paper-dac-2026-research445) — DAC 2026.
- [AMS Layout Automation Using Circuit-Level Analog Standard Cells and Self-Biasing Techniques in Digital PnR Tools](../observed-subthemes/analog-layout-and-circuit-automation.md#paper-dac-2026-research407) — DAC 2026.
- [Light-Bound Transformers: Hardware-Anchored Robustness for Silicon-Photonic Computer Vision Systems](../observed-subthemes/photonic-and-optical-compute.md#paper-dac-2026-research3237) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
