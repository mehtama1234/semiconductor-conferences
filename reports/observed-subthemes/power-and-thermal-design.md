# Power and thermal design

This subject has 1 record in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.

[Definitions used in the paper records](../reading-guide-v1.md)

## Understand the parent subject first

- [Design methodology and tooling](../themes/design-methodology-and-tooling.md)

## Energy belongs to an execution, not just an algorithm name

An algorithm specifies computation, but its energy use depends on how hardware executes it. The same operations can use different resources, move data over different paths, and take different amounts of time. An energy estimate must therefore describe both the workload and its implementation.

The selected record, [The Synchoros Approach](../observed-subthemes/power-and-thermal-design.md#paper-dac-2026-research2851), estimates energy for algorithms mapped to a coarse-grained reconfigurable array, or CGRA. Such an array provides configurable connections among processing resources that perform operations at a larger granularity than individual Boolean gates.

Although the taxonomy calls this subject power and thermal design, the captured paper concerns energy estimation. It supplies no temperature analysis or thermal-management result. That distinction prevents the topic label from implying evidence the paper does not provide.

## Mapping determines which resources do the work

A mapping assigns algorithm operations to available processing elements and schedules their execution. It also determines how intermediate values reach their consumers and where values wait when a consumer cannot use them immediately.

Two valid mappings can therefore have different energy costs despite computing the same result. One may use more local storage; another may require more communication or leave resources active for longer. Counting arithmetic operations alone would miss these differences.

Synchoros's description does not identify the target array, supported operations, scheduling rules, or memory hierarchy. It should not be assumed to handle every CGRA architecture or to include a particular communication model. Those details are required to establish what the estimate covers.

## Power, duration, and energy must remain distinct

Power is the rate at which energy is used. Total energy accumulates that rate over execution time. A lower-power mapping can still consume more energy if it takes sufficiently longer. A faster mapping can also consume more energy if its power increase outweighs the time reduction.

The measurement boundary matters as well. Energy inside the processing array is not necessarily the energy of the complete application. Input transfers, external memory, configuration, and host-side work may fall outside an array-only model. They should be identified explicitly rather than silently included or excluded.

The captured description does not provide that boundary or the treatment of preparation and idle periods. It therefore cannot support a full-system energy claim, even if the proposed estimator is intended to guide early design choices.

## Fast estimation and accurate estimation are separate claims

Detailed implementation analysis can be expensive, motivating a cheaper estimate during exploration. The engineering tradeoff is whether the cheaper method preserves enough information to choose among candidate mappings correctly.

The source calls Synchoros agile and accurate. It reports no prediction error, runtime, calibration procedure, reference tools, or measured hardware comparison. These adjectives remain proposed qualities, not independently established results. A reader cannot infer an error bound or a speedup from the title.

Validation should compare estimates and references for the same executions under matching technology, operating conditions, and activity assumptions. If a model is calibrated on particular mappings, testing those same mappings is weaker evidence. Evaluating previously unseen algorithms or resource-use patterns is stronger.

## The ranking can matter more than average error

An estimator used for design search must distinguish the choices that matter. A low average error can coexist with incorrect ordering of two attractive candidates. Conversely, a systematic offset may have limited effect on ranking while still making an absolute energy-budget claim unreliable.

A useful evaluation would therefore report both numerical error and the energy of the mapping selected using the estimator. The reference method would check that energy. It should expose difficult cases, not only a mean across easy examples. Preparation and calibration costs also belong in the total exploration budget.

## What would establish the methodology's value?

The decisive comparison would hold task correctness and the target array fixed. It would explore alternatives under a stated budget. It would verify that the chosen mappings reduce reference-measured energy. The experiment should identify unsupported architectures, workload changes requiring recalibration, and all excluded system costs.

Synchoros motivates energy-aware mapping exploration rather than optimization by arithmetic count or execution speed alone. The available record supports that purpose, but not a quantitative energy advantage, temperature improvement, or measured-silicon accuracy claim. Those outcomes remain evidence requirements for the full methodology.

<span id="explanation-dac-2026-research2851"></span>

## Synchoros: an energy estimator must model interconnect effects without losing the speed needed for CGRA exploration

A coarse-grained reconfigurable array (CGRA) contains programmable processing resources and configurable connections. An algorithm mapped to a CGRA becomes a concrete execution. Operations are assigned to resources and values move through interconnect. Storage holds intermediate results. Control or configuration determines when each operation runs. Energy therefore depends on the mapping and physical implementation, not only on the algorithm's operation count.

The Synchoros record addresses an early-design problem. Detailed post-route analysis can account for wires and implementation effects but may be too slow to evaluate many candidate mappings. A fast model can support exploration. It is useful only if its predictions are close enough to a reference. They must also preserve the ordering of choices that a designer would select. “Agile” concerns estimation cost; “accurate” concerns error against a defined reference. They are separate properties.

The claimed technical difference is inclusion of interconnect impact using properties of a synchoros VLSI design style for post-route-accurate estimation. The estimator must specify what it predicts. The quantity may be dynamic switching energy, leakage, total power, execution energy, energy per operation, or another quantity. It must also identify the design stage, technology, voltage, frequency and activity assumptions. It must also identify the wire model, memory/access model, configuration cost, idle periods and measurement boundary. A model that estimates array switching but excludes external memory or setup cannot be read as a full-application energy estimate.

Mapping is the input to the estimator. A mapping determines placement, routing, parallelism, buffering, communication distance, resource utilization and execution duration. Two mappings can perform the same arithmetic while using different wire lengths, congestion, storage accesses and active time. The estimator should therefore be tested across changes in functionality, dimensions and parallelism. Testing only small variations near one design point is not enough. It should also state which CGRA architectures and interconnect structures are outside its model.

Validation needs paired executions. For each algorithm and mapping, run the proposed estimator and a reference post-route method. Use the same netlist or generated design, technology, operating point, activity trace and workload. Report absolute error, relative error, distribution, worst cases, calibration and prediction runtime. If the model claims post-route accuracy, show which post-route quantities are used as the reference. Also show whether the comparison is before or after place-and-route. “98% accuracy” is not interpretable without the error definition, sample count, range, outliers and whether it means 2% relative error or a different score.

Design-space exploration adds a ranking requirement. A model can have a low average error while selecting the wrong mapping. This can happen because two candidates are close. It can also happen because errors vary systematically with wire length and parallelism. Evaluate pairwise ranking, top-k overlap, selected-mapping energy under the reference, and Pareto choices across energy and performance. Also evaluate total search time including model setup and calibration. Compare against a cycle-level or early power model and against post-layout estimation. Keep the candidate mappings and reference boundary identical.

Energy must remain distinct from power and temperature. Power is the rate of energy use; energy integrates it over execution. A lower-power mapping can consume more energy if it runs longer. The captured record provides no thermal analysis, temperature distribution, cooling condition or thermal-management result. The paper belongs to energy estimation within the selected taxonomy, not evidence for a thermal improvement.

The source reports that Synchoros achieves 98% estimation accuracy relative to post-route results. This is across algorithms with variation in functionality, dimensions and parallelism. The captured record does not provide prediction runtime, calibration details, error distribution or technology/process conditions. It also does not provide the exact reference boundary, silicon measurements or independent reproduction. The evidence supports an interconnect-aware CGRA energy-estimation direction and a reported accuracy claim under undisclosed conditions. It does not support general full-system energy or thermal improvement. It also does not establish a general full-system energy or thermal guarantee.

## Compare the results carefully

First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.

A conference description can explain the proposal and leave out the full experiment. A link to an author's preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.

## Complete captured evidence

These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.

<span id="paper-dac-2026-research2851"></span>

### An Agile and Accurate Energy Estimation Methodology for CGRA-Mapped Algorithms: The Synchoros Approach

DAC 2026 · Record: `dac-2026-research2851`

[Read the step-by-step explanation](#explanation-dac-2026-research2851)

**Updated source-backed reading card**

Reviewed 2026-09-08. Deepens the existing Synchoros treatment into a paper-level reading; distinguishes estimation speed from accuracy, defines interconnect/mapping and measurement boundaries, explains ranking validation, preserves the reported 98% claim, and separates energy evidence from thermal or silicon evidence.

This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.

[Correction register](../../data/editorial-paper-corrections-v1.json)

**Problem:**

Early CGRA mapping exploration needs energy estimates that are fast enough to use across candidates while accounting for interconnect effects that simpler models omit.

**Mechanism / artifact:**

Interconnect-aware Synchoros energy-estimation methodology for CGRA-mapped algorithms using synchoros VLSI design properties to approximate post-route results; predicted quantity, wire/activity model, calibration and supported architecture are unspecified.

**Workload — the work tested:**

CGRA-mapped algorithms varying in functionality, dimensions and parallelism; algorithm set, mappings, activity traces, technology, operating point, sample count, error definition and unseen-design split are unspecified.

**Hardware and manufacturing assumptions:**

CGRA processing elements, configurable interconnect, memories and post-route implementation; process node, voltage, frequency, wire extraction, switching/leakage, external memory, configuration and thermal assumptions are unspecified.

**Baseline — the comparison method:**

Cycle-level power model

Post-layout/post-route estimation

Same algorithms, mappings, technology, operating point, activity, candidate set and energy boundary are required; silicon measurement and independent reproduction are unspecified

**Reported measurements:**

Energy-estimation agility and accuracy are claimed; the source reports 98% estimation accuracy relative to post-route results, but no prediction runtime, error definition/distribution, calibration cost, process condition, ranking quality, silicon correlation or full-system energy result is reported.

**Limits on the conclusion:**

Energy prediction must identify whether it covers switching, leakage, execution energy, memory, configuration, external transfers and idle time. Interconnect-aware estimation can still be architecture- or process-specific and must be paired with the same post-route boundary.

Average estimation accuracy does not establish correct design-space ranking. Report relative/absolute error, worst cases, top-k or pairwise ranking, selected-mapping reference energy, calibration and total exploration time across unseen mappings and architectures.

The source reports 98% accuracy relative to post-route results, but conditions and error definition are not exposed. No prediction runtime, calibration, process, silicon or thermal results are reported; the evidence supports an energy-estimation direction, not general full-system energy or thermal improvement.

**Source and location**

Evidence tier: Primary captured official DAC description plus existing chapter level synchoros discussion; no full paper extraction, reproduced interconnect model, error distribution or measured silicon correlation. This is the stored source classification; the location and limits below determine what was actually read.

[Open the recorded source](https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2851)

DAC 2026 official description; existing chapter-level Synchoros discussion; captured Problem, Mechanism / artifact, Workload, Hardware, Baseline, Measurements and Limits fields; no manuscript pages.

<details markdown="1">
<summary>Original captured fields — superseded for this reading card</summary>

** page source tier:** medium_official_description

**Baselines:** cycle-level power model

post-layout estimation

**Evidence locators:** DAC 2026 official description

**Evidence url:** https://63dac.conference-program.com/?post_type=page&p=16&id=RESEARCH2851

**Hardware or process assumptions:** CGRA architecture and mapped datapaths; power models and process assumptions are unspecified.

**Limits:** No prediction error, runtime, calibration, process, or silicon results are reported.

Models may be architecture-specific.

Official description only; measured correlation is required.

**Method or artifact:** Energy-estimation methodology for CGRA-mapped algorithms.

**Metrics:** Energy-estimation agility and accuracy are claimed qualitatively

**Problem:** Energy estimates for CGRA mappings are needed early but can be expensive or inaccurate.

**Workload or benchmark:** CGRA kernels and mappings; technology, measurements, and reference tools are unspecified.

</details>

## What remains to establish

Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. This subject has one paper. One paper supports a case study. It does not show that the idea recurs, and it does not show a long-term trend.

[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)
