# Verification and validation

This article explains the subject first. Then it links to the 52 papers on it in the selected research sample.

A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.

[Definitions used in the paper records](../reading-guide-v1.md)

## A design can only be called correct against a written requirement

A requirement can describe an output, a sequence of states, a timing limit, or information that must stay private.

- **Verification** checks whether the design meets those statements.
- **Validation** asks whether the statements and the design meet the intended use.

The two questions can need different experiments.

## Tests try some behaviors, and proofs cover only what they assume

A circuit can have very many input combinations and internal states.

- **Simulation** runs a model of the design on selected inputs. It compares each run with the expected result. A test that never reaches a faulty state cannot expose that fault.
- **Formal verification** uses reasoning about a specified set of behaviors. Its conclusion depends on the model, the assumptions and the **property** proved (the exact statement that must hold).

A **timeout** happens when a check is stopped because it ran past its time limit. A timeout is an unresolved check. It is not a pass.

## The subthemes run tests faster, prove properties, or choose better inputs

- **Simulation** methods run a model faster.
- **Emulation** builds a version of the design on other hardware and runs tests on it.
- **Formal** methods search for violations of a property, or prove that a property holds.
- **Test generation** picks inputs likely to expose errors.
- **Coverage** measures say which behaviors the tests exercised. A coverage measure means something only once it defines what it counts.

## A fair test uses known faults and reports what was missed

1. Judge detection against known faults, or against reference behavior that was established independently.
2. State the design sizes and the properties checked. State the **test budget** (the time and computing allowed). State the unresolved checks, the false alarms and the missed faults.
3. When a generated test raises a score, check whether it finds new errors on designs that were not used while developing the method.

More tests help only if they improve the relevant coverage or detection.

## A check needs stated conditions that define the right answer

A check can only be judged against conditions that say what the right answer is.

> **Example.** A storage unit accepts a write of value 7 to address A. A later read of A should return 7, but only if:
>
> - the write completed;
> - no later write changed A;
> - the read was allowed;
> - no failure outside the contract (the written rules the unit promises to follow) occurred.
>
> Without those conditions, a comparison with 7 may call allowed behavior a defect. It may also accept behavior that should be rejected.

A verification method must make five things explicit:

1. what object is under test;
2. what behavior is required;
3. which inputs and starting states are allowed;
4. what kind of execution the test represents;
5. which observations decide the result.

These depend on each other. Better test generation does not fix a wrong expected result. A correct expected result cannot catch an error that the chosen observations leave out.

**Be careful:** the examples below were made up for teaching. They do not come from the papers. The linked paper explanations record where each fact appears in the manuscript. They also record the reported results and the unresolved discrepancies. This discussion connects the papers' mechanisms. It does not claim that a combined system was reproduced. It does not claim exhaustive verification.

## What a failure means depends on what is being checked

A failure means different things for a processor circuit and for firmware running on device models. **Firmware** is the low-level software built into a device. A **peripheral** is a separate device that the processor exchanges data with.

| What is checked | Compared against | What a mismatch means |
| --- | --- | --- |
| A processor implementation (a particular circuit) | A reference instruction model of allowed software-visible behavior | An architectural disagreement. Internal signals and clock-by-clock timing need not match. |
| Firmware talking to devices | Peripheral models that supply input bytes, status flags and interrupts | A software problem in that environment, not automatically a circuit defect |

Reaching more software branches in a device model does not count as covering more processor states.

- [RISCSmith](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research150) and [LiFU](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research2533) test processors.
- The [SystemC embedded-fuzzing explanation](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research616) tests firmware against peripheral models.

**Be careful:** these papers share a chapter, so their testing mechanisms can be compared. Their bug counts cannot be merged. Their coverage denominators (the totals that each coverage percentage is divided by) cannot be merged either.

## A test must both reach an error and observe it at the right moment

A test finds an error only if it reaches the error and looks at the right moment. A **register** is a small storage location inside a processor.

> **Worked example.** An arithmetic operation should write 5 to a register, but writes 6. The next instruction clears the register to zero.
>
> - Checking only the final value: 0 = 0, so the error is missed.
> - Checking right after the arithmetic: 6 ≠ 5, so the error is caught.
>
> More runs of a final-state-only checker need not reveal it.

The observation must also look at results at the point where they become final. A processor can do work internally and later discard it. A **committed** result is one that the processor has made final. Treating every temporary internal write as a committed result causes false alarms. Watching only registers can miss a wrong memory write or a wrong **exception** (an event in which the processor stops normal work to handle an error or a special case).

RISCSmith's method, as recovered from its manuscript, shows why two things are needed together:

- building test programs in which instructions depend on each other's results, so that interactions between instructions can be reached;
- recording intermediate effects before later instructions overwrite them.

Its [individual discussion](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research150) links the construction and logging method to manuscript Section 3. It keeps an observed disagreement separate from a confirmed finding of which part is responsible for a defect.

More observation can expose errors. It also adds run time. It also adds more **traces** (records of what happened during a run) to analyze. So compare the number of distinct, independently supported findings for the full budget of a test **campaign** (a complete planned round of testing). Do not compare the number of logged events.

## A reference model is a tool for checking, and it can also be wrong

An **implementation** is one actual built or coded version of a design. When two implementations disagree, that shows a difference. It does not show which one is wrong.

**Differential testing** runs related inputs through two implementations and compares what they visibly do. A mismatch shows they differ under the comparison rule. The mistake may be in either one, or in:

- the reference;
- the event matching;
- the initial state;
- the supported features;
- the test generator.

Agreement between implementations is also limited evidence. Two implementations can share a wrong interpretation. They can also both leave out the same behavior. A third implementation helps only if its relevant assumptions and code are independent enough. Counting the tools that agree cannot replace checking the requirement.

A useful failure report records:

- input bytes and initial state;
- configurations and revisions;
- permitted behaviors;
- the first relevant difference;
- a replay procedure.

**Reduction** removes the unneeded parts of a failing input while keeping the same failure. A shorter program that raises an unrelated exception has not kept the finding.

> **Worked example (illustrative counts, not from the linked papers).** 100 failing inputs reduce to 3 distinct causes. Two are confirmed against the specification. One is disputed.
>
> The supported summary is **2 confirmed causes and 1 unresolved**, not 100 new bugs.

## A coverage score measures how much of a defined set the tests reached

A coverage percentage means little unless you know what was being counted.

- **Line coverage:** did selected source lines run?
- **Branch coverage:** were selected alternatives in the control flow taken? (The **control flow** is the order in which a program's steps run, including its choices between paths.)
- **State or transition coverage:** were defined states, or changes between them, reached?

Each measure needs a denominator. The denominator must state what was counted and which points were excluded. It must also state which points can actually be reached in the setup.

> **Worked example.**
>
> - 90 of 100 recorded points reached: **90%**.
> - 950 of a different 1,000-point set reached: **95%**.
>
> Neither number says which test campaign checked more useful behaviour. Nor does it say whether either found a fault, or whether both missed the same critical case.

Scores can be compared only after their definitions and targets are matched. The processor papers show this. RISCSmith measures coverage on the Spike reference model. LiFU reports coverage from a tool that reads the hardware code, with help from proofs. Their percentages do not measure one shared set of states. So they cannot be ranked against each other. The [cross-paper discussion](../observed-subthemes/processor-and-rtl-verification.md#what-connects-the-three-proposals) keeps that distinction.

Coverage can still guide testing. A newly reached branch may justify keeping an input that exposes behavior earlier tests missed.

**Be careful:** blaming the test generator for every unreachable point wastes resources. Quietly removing hard points raises the score without any better testing. Rules for excluding points need evidence. They must also be reported openly.

## A formal proof holds only inside its model and assumptions

A proof covers exactly the property it states, inside the model it assumes, and nothing more.

A formal check reasons about every behavior in a stated model, under stated assumptions. If the model leaves out a relevant input or interaction, the proof does not cover that case. A **cycle** is one tick of the clock that steps the circuit forward.

> **Example.** Property: whenever a request is accepted, a response arrives within four cycles.
>
> - If the assumptions accidentally forbid every accepted request, the property "holds" without testing anything.
> - A separate reachability check (can acceptance ever happen?) exposes this.
> - It still does not show the remaining assumptions are realistic.

Three outcomes must be reported separately. A **bounded search** checks behavior only up to a fixed number of cycles. An **unbounded proof** covers every length of run. A **solver** is the program that carries out the formal check.

| Outcome | What it establishes |
| --- | --- |
| Bounded search finds no violation in ten cycles | Less than an unbounded proof. A failure at cycle eleven is outside the search |
| Unbounded proof | The stated property holds in the stated model, under its assumptions |
| Solver timeout | Nothing yet: an unresolved check |

A solver timeout does not establish correctness. It also does not produce a **counterexample** (a concrete case that breaks the property). So these outcomes must not be grouped under one success count.

Formal and simulation evidence can work together. Simulation runs the design in a concrete environment. It gives a trace that can be run again. Formal reasoning can cover combinations within its model that random testing may miss. Their joint value depends on how their models, assumptions and properties relate to each other. It does not come from adding their coverage scores.

## A wrong model of the surroundings can report false failures or hide real ones

A wrong device model can report failures that the real device cannot have. It can also hide real failures.

> **Example.** Firmware reads a ready flag, then receives bytes from a device queue.
>
> - A simulator that changes the flag independently of the queue may allow a state the real peripheral cannot produce. A crash from that state may be caused by the model, not the firmware.
> - A model that leaves out a real unusual event can cause the opposite problem: missed faults.

The SystemC study's [expanded explanation](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research616) separates functional peripheral behavior (what the device does) from cycle-accurate hardware timing (when it does it, clock tick by clock tick). It also separates finding deliberately inserted bugs from discovering new bugs in unchanged software. Neither experiment should be presented as if it were the other, without saying so.

- A **false positive** is a report that matches no relevant real fault.
- A **false negative** is a fault the method misses.

Fewer crash reports do not prove that both rates improved. Measuring either rate needs proper **ground truth**: independently established knowledge of which faults really exist. That includes investigating more than a favorable subset of the outputs.

## The cost of testing includes investigating each failure, not only producing tests

A campaign's cost covers every step from generating tests to explaining each failure. It is not just the number of tests.

A campaign spends resources on:

1. generating inputs;
2. running them;
3. checking outputs;
4. reducing failures;
5. finding their causes.

Suppose running tests or investigating failures is the slowest step. Then faster generation only makes the list of tests waiting to run longer. Calls to remote models, simulator copies running in parallel and human review are all costs. They are costs even when the main reported result gives only the test count.

> **Worked example (illustrative).**
>
> - 100 tests × 1 second = **100 seconds** of execution.
> - 60 tests × 2 seconds = **120 seconds**.
>
> Forty percent fewer tests is not automatically less elapsed time.

**Parallelism** means running several tasks at the same time. It changes elapsed time. It also changes resource use. Report both.

LiFU's [individual explanation](../observed-subthemes/processor-and-rtl-verification.md#explanation-dac-2026-research2533) covers selection, **mutation** (making small changes to existing inputs), feedback and overlapping execution. A shared campaign can spend its effort more usefully. But an evaluation must separate the effect of coordination from the effects of extra methods, formal assistance and extra computing power.

## Each kind of observation supports one limited statement

Each observation supports one statement. A stronger claim needs more evidence.

| Observation | Supported statement | Additional evidence needed for a stronger claim |
| --- | --- | --- |
| A repeatable mismatch | The compared executions disagree under the recorded setup | Requirement-based diagnosis identifying the faulty component |
| More covered points | More of a defined observation set was reached | Matched definitions, meaningful behavior, and independently confirmed findings |
| No violation within a bound | The specified search found none within that scope | Coverage beyond the bound or an appropriate unbounded proof |
| A formal proof | The stated property holds in the stated model under its assumptions | Assumption validation and correspondence to the implemented system |
| Fewer reports to inspect | The investigation queue is smaller | Evidence about missed faults and the validity of removed reports |

## Three open ideas to test over time, and what would count against each

Three possible readings of the evidence are worth testing. Each row names what would weaken its reading.

| Hypothesis | Test | What would weaken it |
| --- | --- | --- |
| Passing useful information between verification stages can matter more than producing more independent tests (motivated by dependency-preserving mutation, intermediate observations and feedback-directed allocation) | Remove each information path, keeping tools and resources fixed | Gains disappear once computing power or checker strength is made equal |
| A more faithful execution environment can lower total investigation cost, despite slower simulation | Measure both simulator time and independently classified investigation effort | Modeling costs dominate, or the stricter environment hides meaningful failures |
| Claims transfer better when they report a resolved failure and its assumptions, not just a coverage percentage | Can independent users replay, diagnose and classify the finding under the declared setup? | The report omits needed state, depends on unavailable parts, or changes meaning on replay |

These are interpretations that can be tested. They are not observed ISCA–DAC–ICCAD time trends. Testing them still needs comparable conference editions and comparable classes of target designs. It also needs comparable budgets, comparable depth of source reading and comparable rules for confirming findings.

**Be careful:** conference labels alone do not show that tools are becoming more alike. They also do not show that one venue's verification methods are better than another's.

**RTL** (register-transfer level) describes a circuit as registers and the logic between them. The [processor and RTL chapter](../observed-subthemes/processor-and-rtl-verification.md) now has three expanded discussions based on the manuscripts. Other verification subthemes below still need more detailed writing. Their sources also still need to be recovered. This summary does not resolve their evidence gaps. It does not settle whether their models match the real hardware. It does not complete an independent scientific review. It does not complete an independent check that readers understand the text.

## Subthemes and how to study them

Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.

### [Simulation emulation and testing](../observed-subthemes/simulation-emulation-and-testing.md)

20 selected records in this theme. Start with [GPU-Fuzz: Finding Memory Errors in Deep Learning Frameworks](../observed-subthemes/simulation-emulation-and-testing.md).

### [Formal analysis and verification](../observed-subthemes/formal-analysis-and-verification.md)

10 selected records in this theme. Start with [Beyond Exact: Tight WCET Analysis of GPU Kernels with Branch Divergence](../observed-subthemes/formal-analysis-and-verification.md).

### [Formal and functional verification](../observed-subthemes/formal-and-functional-verification.md)

7 selected records in this theme. Start with [PRO-V-R1: Reasoning Enhanced Programming Agent for RTL Verification](../observed-subthemes/formal-and-functional-verification.md).

### [Formal and equivalence verification](../observed-subthemes/formal-and-equivalence-verification.md)

4 selected records in this theme. Start with [Miter-Aware LUT Mapping: Aligning Structure and Solvability for Efficient Logic Equivalence Checking](../observed-subthemes/formal-and-equivalence-verification.md).

### [Hardware security validation](../observed-subthemes/hardware-security-validation.md)

3 selected records in this theme. Start with [Automated Discovery, Classification, and Systematic Security Verification Methodology for Undocumented Instructions](../observed-subthemes/hardware-security-validation.md).

### [Processor and RTL verification](../observed-subthemes/processor-and-rtl-verification.md)

3 selected records in this theme. Start with [RISCSmith: Finding RISC-V CPU Bugs via Rich Instruction Construction and On-the-Fly Differential Analysis](../observed-subthemes/processor-and-rtl-verification.md).

### [Simulation and emulation](../observed-subthemes/simulation-and-emulation.md)

3 selected records in this theme. Start with [Activity-Aware Partitioning for Effective Multi-Threaded Event-Driven RTL Simulation](../observed-subthemes/simulation-and-emulation.md).

### [Emulation and prototyping](../observed-subthemes/emulation-and-prototyping.md)

1 selected records in this theme. Start with [A Boolean Processor-Based Hardware Emulation System with Reconfigurable Interconnects](../observed-subthemes/emulation-and-prototyping.md).

### [Physical verification](../observed-subthemes/physical-verification.md)

1 selected records in this theme. Start with [DRCGen: A Controllable DRC Violation Case Generator with Cross-PDK Transferability for Rule-Deck and Tool Validation](../observed-subthemes/physical-verification.md).

## Representative source-backed records

The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper's evidence card.

## Paper cards: what changes and where it stops

- [DRCGen: A Controllable DRC Violation Case Generator with Cross-PDK Transferability for Rule-Deck and Tool Validation](../observed-subthemes/physical-verification.md#paper-dac-2026-research907) — DAC 2026.
- [Parallelizing Complementary Approximate Reachability](../observed-subthemes/formal-and-equivalence-verification.md#paper-dac-2026-research896) — DAC 2026.
- [RTL-Benchmt: Dynamic Maintenance of RTL Generation Benchmark Through Agent-Assisted Analysis and Revision](../observed-subthemes/simulation-and-emulation.md#paper-dac-2026-research874) — DAC 2026.
- [Provably Probabilistic Safe Controller Synthesis for Vision-Based Neural Network Control Systems](../observed-subthemes/formal-analysis-and-verification.md#paper-dac-2026-research720) — DAC 2026.
- [HLSDebugger: Identification and Correction of Logic Bugs in HLS Code with LLM Solutions](../observed-subthemes/simulation-emulation-and-testing.md#paper-iccad-2025-1027) — ICCAD 2025.
- [RIROS: A Parallel RTL Fault SImulation FRamework with TwO-Dimensional Parallelism and Unified Schedule](../observed-subthemes/simulation-emulation-and-testing.md#paper-iccad-2025-114) — ICCAD 2025.
- [Software-Style Hardware Debugging: A Hardware Generation, Simulation and Debugging Framework](../observed-subthemes/simulation-emulation-and-testing.md#paper-iccad-2025-1137) — ICCAD 2025.
- [Uncertainty-Guided Live Measurement Sequencing for Fast SAR ADC Linearity Testing](../observed-subthemes/simulation-emulation-and-testing.md#paper-iccad-2025-1117) — ICCAD 2025.
- [Stateful Embedded Fuzzing Using Peripheral-Accurate SystemC Virtual Prototypes](../observed-subthemes/processor-and-rtl-verification.md#paper-dac-2026-research616) — DAC 2026.
- [The Phantom of PCIe: Constraining Generative Artificial Intelligences for Practical Peripherals Trace Synthesizing](../observed-subthemes/simulation-and-emulation.md#paper-dac-2026-research514) — DAC 2026.
- [Activity-Aware Partitioning for Effective Multi-Threaded Event-Driven RTL Simulation](../observed-subthemes/simulation-and-emulation.md#paper-dac-2026-research440) — DAC 2026.
- [Lyra: A Hardware-Accelerated RISC-V Verification Framework with Generative Model-Based Processor Fuzzing](../observed-subthemes/simulation-emulation-and-testing.md#paper-dac-2026-research358) — DAC 2026.

## What the evidence supports

These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.

## Limits and next evidence

The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.

Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.

[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)
