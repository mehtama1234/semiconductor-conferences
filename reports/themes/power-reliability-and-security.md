# Power, reliability, and security

This article explains the subject first. Then it links to the 78 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## Reliability, security and power each limit how much useful work a system does

- **Reliability** asks whether a system keeps producing correct results under faults, such as flipped bits or failing parts.
- **Security** asks what an adversary, meaning an attacker, can observe or change.
- **Power** is the rate of energy use. It affects electrical supply and temperature.

This article covers the three together for one reason. Protections and operating limits change how much useful work a system can do.

## Every protection has a cost, so the threat must be named first

- **Detecting** a wrong value needs extra information, repeated work, or a check against a constraint. A constraint is a rule that a correct value must follow.
- **Correcting** it needs enough information to tell the possible errors apart.
- **Isolation** keeps parts of a system apart. It may restrict sharing.
- **Recovery** may stop work and restart it.

So the benefit depends on which error or attack is being considered. It also depends on the cost of the added work.

## Each subtheme protects against a different kind of problem

- **Fault tolerance** keeps or recovers computation after faults.
- **Side-channel** work studies information that can be learned from timing, power or shared resources. This can happen even when direct access is blocked.
- **Privacy-preserving computation** changes how protected inputs are processed.
- **Energy** methods change when or how hardware runs.

Progress in one category does not show protection in another.

## A fair test states the possible faults or attacker actions, and measures work with protection switched on

1. State which faults can occur, or which actions an attacker can take.
2. Measure undetected failures, false alarms, recovery time, and performance with the protection switched on.
3. Include the energy used per correct completed job.
4. If faults are injected on purpose, say where and how.

A fault model is a statement of what can go wrong. Results from that experiment apply to the tested fault model. This holds until broader evidence exists.

## Saving energy, tolerating faults and resisting attacks are separate requirements on the same result

Saving energy, tolerating faults and resisting attacks are three separate requirements on the same result.

| Design goal | What it must still deliver |
| --- | --- |
| Energy saving | The required work, completed |
| Fault tolerance | The required result, kept or recovered, under a stated **fault model** (what can go wrong) |
| Security | No specified attacker observation or change, under a stated **threat model** (what an attacker can do) |

These goals are related. They are not interchangeable descriptions of "robustness".

Two examples show why one check cannot prove both:

- A computation returns the right number. But how long it takes reveals a secret. It is functionally correct. It still fails confidentiality, which means keeping the secret hidden.
- A confidential computation returns corrupted data after an uncorrected hardware fault.

**Be careful:** the examples below are teaching constructions. Linked chapters keep their source locations and limits. This overview discussion does not establish a reproduced protection or a general security guarantee.

## Power and energy are counted differently, and lower power can still use more energy

Lower power can still mean more energy per job. This is because energy also depends on time.

**Power** is energy used per unit of time. At constant power, energy = power × elapsed time.

> **Worked example.**
>
> - 100 watts for 1 second: 100 × 1 = **100 joules**.
> - 70 watts for 1.6 seconds: 70 × 1.6 = **112 joules**.
>
> The lower-power run uses more energy for the same job.

When power changes over time, add up the energy used in each time interval. Another way is to integrate the measured power trace. The power trace is the record of power over time, and integrating it sums that record over the whole run. State which parts of the system the measurement covers:

- accelerator-only power is not whole-node power;
- whole-node power is not facility power;
- a configured power allowance is not actual consumption.

The [Lit Silicon discussion](../observed-subthemes/energy-and-thermal-efficiency.md#lit-silicon-one-gpus-temperature-can-affect-other-gpus-progress) keeps its power-cap policies, measured and predicted ratios, and throughput definition separate.

**Be careful:** its preprint-backed evidence must not be restated as complete-training or facility energy savings. A fair comparison also needs the same amount of useful completed work.

## When workers wait for each other, slowing one down costs time only once it becomes the slowest

When workers wait for each other, slowing one down costs nothing until it becomes the slowest.

> **Worked example.** Two workers must both finish before a shared next step. Worker A takes 8 milliseconds; B takes 10.
>
> - Lower A's power so it takes 9: the shared step still starts at **10**. No loss.
> - Lower it further so A takes 12: A is now the slowest, and completion moves to **12**.

So a power controller needs more than average utilization, which is how busy the hardware is on average. It needs:

- the relevant dependency, meaning which work waits for which;
- the current workload;
- how the system responds to its action.

Measurements can become out of date. Changing settings can itself cost time. A policy that helps in one phase of a workload may hurt in another.

The [systems theme](systems-applications-and-workloads.md) adds waiting in queues and service targets. The [chiplet theme](chiplets-3d-and-packaging.md) adds temperature limits that hold over long periods.

**Be careful:** temperature prediction, cooler operation and longer lifetime are three different evidence claims. A short favorable power trace does not establish all three.

## A protection result means something only for the faults it was tested against

A protection result means something only for the faults it was tested against.

A fault model states:

- which locations can change;
- how many bits or components can be hit;
- how long the effect lasts;
- whether faults can happen together.

Testing one flipped bit does not show protection against bigger faults. A failing chip needs its own test. So does a burst of errors across several stored words. So does a lasting defect.

Three outcomes need separate counts and timing:

1. **Detection:** noticing something is wrong.
2. **Correction:** rebuilding an allowed value.
3. **Recovery:** restoring usable operation, for example by retrying or restarting.

An error that is detected but not corrected is not a correct completed result.

> **Worked example: parity.** Store one extra bit so the total number of ones is even.
>
> - Flip one bit: parity changes, so the error is detected.
> - Flip two bits: parity is unchanged, so the error is not detected.
> - Even for one flipped bit, parity does not say which bit was wrong.
>
> Enough redundancy to detect an error is less than enough to correct it.

The expanded [Cerberus explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-isca-2026-program-004) and [CLUE-ECC explanation](../observed-subthemes/memory-hierarchy-and-persistence.md#explanation-dac-2026-research676) link the boundaries of each code, meaning where its protection starts and ends, to where faults occur.

**Be careful:** their current evidence does not make those protections universal or independently reproduced. A code that protects one part of a transfer path does not protect errors introduced elsewhere.

## Running copies helps only if they fail independently and a sound rule picks the answer

Running copies helps only if the copies fail independently. A sound rule must also decide between them.

- Running a calculation **twice** can detect a mismatch. But if both copies make the same error, they still agree.
- **Three copies with majority voting** can hide one disagreeing output, under a suitable fault model.
- Shared inputs, common software, shared power, or the voter itself can cause common failures.

> **Worked example.** Each copy fails independently with probability `p`. Majority voting fails when at least two of three fail:
>
> `3p²(1−p) + p³`
>
> At `p = 0.01`: 3 × 0.0001 × 0.99 + 0.000001 = **0.000298**.

The reduction relies on independence and on the assumed voting behavior. It does not hold for one common event that corrupts all three.

**Be careful:** these are mathematical examples, not measured reliability estimates for this corpus.

Fault injection means adding errors on purpose to test a protection. Fault-injection results should say where errors were introduced. They should also say whether that matches the physical cause being studied. A fault can be overwritten before it is ever used. That is different from a fault that the protection corrected. Count these separately:

- silent corruption;
- detected failures;
- successful corrections;
- retries;
- incomplete jobs.

## A security claim must name the attacker and exactly what stays protected

A security claim names who the attacker is. It also names exactly what stays protected.

A threat model states what an attacker can access, observe, alter and repeat. It also states which components are trusted. Blocking direct reads of secret values does not always hide the timing of accesses or the behavior of shared resources.

A **side channel** is an observation outside the intended data interface that can reveal something about the protected computation.

> **Example (conceptual).** Two secret-dependent operations return identical public output, but take different times.
>
> Whether that difference leaks anything useful depends on the observer. It depends on what they can measure, on noise and repeats, and on what else they know.

Identical output alone does not show that the secret stays hidden.

The [side-channel chapter](../observed-subthemes/side-channel-and-hardware-security.md) and [hardware/system-security chapter](../observed-subthemes/hardware-and-system-security.md) protect different boundaries under different attack assumptions. Their broad labels cannot show that a defense covers every observer or attack. Deeper source recovery and explicit threat-model comparison are still needed.

Encryption also does not give every protection at once. These are separate tasks:

- hiding message contents;
- detecting unauthorized changes;
- preventing replay, meaning an attacker sending an old valid message again;
- hiding access patterns.

A speed result for one encryption computation comes with its settings, its correctness conditions and its supported operations. Those conditions must be reported with the result before it is applied elsewhere.

## A protection's cost should be counted per acceptable completed result

Judge a protection by the energy used per acceptable result, including failures. Do not judge it by the cost per attempt.

A protection can add metadata (extra stored information about the data), checks, redundant runs, isolation or recovery work. Its extra cost in normal operation and its cost when failures happen answer different questions. The average recovery cost can be low even when rare outages last a long time. A good result on a benchmark without faults says little about how much work gets done during repeated errors.

> **Worked example (simple repeat-until-success model, independent attempts).**
>
> - Unprotected attempt: 10 energy units, but only 90% succeed. Expected energy per success = `10/0.9` ≈ **11.11 units**.
> - Protected attempt: 11 units, always succeeds under the model. Energy per success = **11 units**.
>
> The protected design costs more per attempt, yet less per acceptable result.

Real systems need measured success conditions and retry policies. Silent corruption is a wrong result that no check notices. It may hide the fact that a retry is needed at all.

So reliability, security and efficiency must all be judged against one defined output requirement. Throughput is the amount of useful work completed per unit of time. Discarded work should not increase the counted useful throughput. An undetected wrong answer should not increase it either.

## Each reported observation supports a narrower claim than the one often drawn from it

Each reported observation supports a narrower claim than the one people often draw from it.

| Reported observation | Stronger claim still requiring evidence |
| --- | --- |
| Lower device power | Lower energy per acceptable complete job |
| Lower simulated temperature | Validated operating behavior or lifetime improvement |
| Detected injected faults | Coverage of the intended physical fault population |
| Successful correction | Correct operation across the whole protected path |
| Reduced leakage in one experiment | Protection under the stated broader adversary capabilities |
| Small fault-free overhead | Acceptable recovery, availability, and performance under failures |

The [verification theme](verification-and-validation.md) explains the shared evidence rules. Checks hold only under their conditions. Two checks that agree may share the same mistakes. A check that times out has not given an answer. The [physical-design theme](physical-design-and-manufacturing.md) explains why power delivery and geometry can change the conditions a protection operates under.

## Three long-term hypotheses, and the tests that would weaken each

Three interpretations are worth testing. The table names what would weaken each one.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Energy management gains from dependency-aware control, rather than isolated component targets | Compare complete useful work and energy across changing workload phases, with control overhead included | Local policies do equally well, or observation delay removes the benefit |
| Protection must match the physical and logical boundary where failure occurs | Test other fault locations, bursts, persistent faults and shared causes within the claimed scope | Protection works only for convenient injections that do not represent the target failures |
| Efficiency comparisons mean more when they count acceptable results under explicit fault and threat models | Compare full costs with those requirements held fixed | Gains rely on weaker protection, or leave out recovery and discarded work |

These are limited interpretations. They are not demonstrated ISCA–DAC–ICCAD trends over time. They still need comparable editions, workloads, fault populations, attacker capabilities, source depth and measurement boundaries.

**Be careful:** this expanded overview discussion does not complete individual-paper writing, source reconciliation, independent review, or scientific acceptance.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Side channel and hardware security](../observed-subthemes/side-channel-and-hardware-security.md)

30 selected records in this theme. Start with [Semi-Virtual Addressing to Enhance Memory Safety on Microcontrollers](../observed-subthemes/side-channel-and-hardware-security.md).

### [Hardware and system security](../observed-subthemes/hardware-and-system-security.md)

11 selected records in this theme. Start with [Stone-Skimming: Attacking Big-Data Analytics Applications with Page Table Walk](../observed-subthemes/hardware-and-system-security.md).

### [Accelerator reliability](../observed-subthemes/accelerator-reliability.md)

10 selected records in this theme. Start with [Accshield: Operator-Aware Robust Scheduling for Fault-Tolerant AI Accelerators](../observed-subthemes/accelerator-reliability.md).

### [Reliable and secure ml](../observed-subthemes/reliable-and-secure-ml.md)

4 selected records in this theme. Start with [STAC: Spatial-Temporal Activation Contextualization for Resilient LLM Inference](../observed-subthemes/reliable-and-secure-ml.md).

### [Secure and robust ml](../observed-subthemes/secure-and-robust-ml.md)

4 selected records in this theme. Start with [STRAP-ViT: Segregated Tokens with Randomized Transformations for Defense Against Adversarial Patches in ViTs](../observed-subthemes/secure-and-robust-ml.md).

### [Thermal and reliability modeling](../observed-subthemes/thermal-and-reliability-modeling.md)

4 selected records in this theme. Start with [Neural Domain Decomposition for Scalable Multi-Physics: Chip-Scale Thermal-Stress Analysis](../observed-subthemes/thermal-and-reliability-modeling.md).

### [Privacy preserving compute](../observed-subthemes/privacy-preserving-compute.md)

3 selected records in this theme. Start with [Sparsee: Unlocking Sparsities in Encrypted Sparse Matrix Multiplication via Hardware-Software Co-Design](../observed-subthemes/privacy-preserving-compute.md).

### [Privacy preserving computing](../observed-subthemes/privacy-preserving-computing.md)

3 selected records in this theme. Start with [FBS: Accelerating CNN Inference over RNS-CKKS with Fewer Bootstrapping Sparsity](../observed-subthemes/privacy-preserving-computing.md).

### [Energy and thermal efficiency](../observed-subthemes/energy-and-thermal-efficiency.md)

2 selected records in this theme. Start with [Early Design Stage Thermal Prediction and Optimization: Machine-Learning Driven Approach](../observed-subthemes/energy-and-thermal-efficiency.md).

### [Reliability and fault tolerance](../observed-subthemes/reliability-and-fault-tolerance.md)

2 selected records in this theme. Start with [PuDGhost: Experimental Analysis of Computation Result Corruption in Processing-using-DRAM Operations on Real DRAM Chips and Implications for Future Systems](../observed-subthemes/reliability-and-fault-tolerance.md).

### [Fault tolerance and reliability](../observed-subthemes/fault-tolerance-and-reliability.md)

1 selected records in this theme. Start with [SERA-Float: A Soft Error Resilient Approximate Floating-Point Computing Format](../observed-subthemes/fault-tolerance-and-reliability.md).

### [Power integrity and reliability](../observed-subthemes/power-integrity-and-reliability.md)

1 selected records in this theme. Start with [GEMIR: Graph-Based Joint Modeling of Electromigration and IR Drop for Power Grid](../observed-subthemes/power-integrity-and-reliability.md).

### [Reliable and efficient compute](../observed-subthemes/reliable-and-efficient-compute.md)

1 selected records in this theme. Start with [Adaptive Multiply-Accumulate Unit with Scalable Critical Path for Aggressive Voltage Underscaling DNN Accelerators](../observed-subthemes/reliable-and-efficient-compute.md).

### [Reliable and secure AI systems](../observed-subthemes/reliable-and-secure-ai-systems.md)

1 selected records in this theme. Start with [WFH-BFs: Dynamic Defense Against DNN Bit-Flips via a Weight Function Hierarchy](../observed-subthemes/reliable-and-secure-ai-systems.md).

### [Reliable and secure compute](../observed-subthemes/reliable-and-secure-compute.md)

1 selected records in this theme. Start with [Real-Time, Lightweight, High Coverage Error Detection and Correction for CRYSTALS with Small-Modulus Paths](../observed-subthemes/reliable-and-secure-compute.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [Lit Silicon: A Case Where Thermal Imbalance Couples Concurrent Execution in Multiple GPUs](../observed-subthemes/energy-and-thermal-efficiency.md#paper-isca-2026-program-153) — ISCA 2026.
- [PuDGhost: Experimental Analysis of Computation Result Corruption in Processing-using-DRAM Operations on Real DRAM Chips and Implications for Future Systems](../observed-subthemes/reliability-and-fault-tolerance.md#paper-isca-2026-program-024) — ISCA 2026.
- [ECC Enabled Reliable and Performant Processing-in-Memory](../observed-subthemes/reliability-and-fault-tolerance.md#paper-isca-2026-program-009) — ISCA 2026.
- [TAMI-MPC: Trusted Acceleration of Minimal-Interaction MPC for Efficient Nonlinear Inference](../observed-subthemes/privacy-preserving-compute.md#paper-dac-2026-research989) — DAC 2026.
- [MACH: Memory-Aware Configuration Generation for Homomorphically Encrypted Neural Networks](../observed-subthemes/privacy-preserving-compute.md#paper-dac-2026-research897) — DAC 2026.
- [Tdsnap: Enabling Secure Function-as-a-Service with Trusted Domain Snapshots](../observed-subthemes/hardware-and-system-security.md#paper-dac-2026-research876) — DAC 2026.
- [TT-SEAL: TTD-Aware Selective Encryption for Adversarially-Robust and Low-Latency Edge AI](../observed-subthemes/side-channel-and-hardware-security.md#paper-dac-2026-research848) — DAC 2026.
- [SERA-Float: A Soft Error Resilient Approximate Floating-Point Computing Format](../observed-subthemes/fault-tolerance-and-reliability.md#paper-iccad-2025-1109) — ICCAD 2025.
- [Energon: Unveiling Transformers from GPU Power and Thermal Side-Channels](../observed-subthemes/side-channel-and-hardware-security.md#paper-iccad-2025-1000) — ICCAD 2025.
- [Runtime-ADAR: Runtime Anomaly Detection and Attack Recovery in Encrypted DNNs](../observed-subthemes/secure-and-robust-ml.md#paper-dac-2026-research821) — DAC 2026.
- [DRIFT: Harnessing Inherent Fault Tolerance for Efficient and Reliable Diffusion Model Inference](../observed-subthemes/reliable-and-secure-ml.md#paper-dac-2026-research816) — DAC 2026.
- [E³-CODE: Embedded and Efficient Error-Correcting Code for Error-Resilient Neural Networks](../observed-subthemes/reliable-and-secure-ml.md#paper-dac-2026-research800) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
