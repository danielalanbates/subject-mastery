# Dynamical Modeling of Gene Regulation

A wiring diagram says who regulates whom, but only a dynamical model says how much, how fast, and what happens when a parameter changes. This lesson develops how ordinary differential equations convert regulatory rules into quantitative predictions, how Hill functions capture saturating dose response, and how model calibration against time course data exposes which parameters the measurements actually determine. Students finish by explaining why two models with identical wiring can predict opposite outcomes, and why a fitted model with perfect curves can still be wrong about every parameter.

The standard transcription model tracks messenger RNA with production and decay terms: synthesis rate set by active regulator concentration through a Hill function, minus first order degradation. Protein dynamics add translation and dilution by growth, so steady states emerge from balance rather than being assumed. Hill functions compress binding cooperativity into one equation with threshold and steepness parameters, capturing the observed sigmoid response of promoters to transcription factor dose. Delay terms matter when transcription, export, and translation consume a sizable share of response time, because delayed negative feedback oscillates where instant feedback merely stabilizes.

Parameter inference is the discipline's hard core. Time course measurements of RNA and protein constrain some parameters tightly, such as degradation rates from chase experiments, while leaving others sloppy, with wide confidence ranges that barely change fit quality. Sloppiness is not failure: it correctly reports that the data determine certain combinations, like the ratio of synthesis to decay, while individual values remain free. Profile likelihood analysis maps these ranges honestly, and experimental design then targets the perturbation that cuts the widest uncertainty, usually a dose series or a timed induction.

Models earn trust by prediction, not by fit. The repressilator, a synthetic three repressor ring built in Escherichia coli, oscillated as its equations predicted before construction, converting modeling from description into design. Cell cycle models predicted the order and timing of cyclin accumulation waves that experiments later confirmed phase by phase. Failure modes instruct equally: models that fit wild type data perfectly yet fail on knockouts reveal missing regulatory edges, which is how network reverse engineering corrects wiring diagrams with quantitative feedback.

Deterministic equations assume molecule counts large enough that fractions behave smoothly, an assumption that fails for transcription factors present in tens of copies per cell. Stochastic simulation methods track integer molecule events individually, reproducing the burst statistics that single cell measurements reveal and the cell to cell variability that averages hide. Choosing between deterministic and stochastic frameworks is therefore a modeling decision with experimental consequences: the deterministic model predicts the population mean trajectory, while the stochastic model predicts its spread, and both predictions are testable against single cell data.

Students should derive messenger and protein steady states from synthesis, degradation, translation, and dilution terms. Students should interpret Hill threshold and steepness parameters against measured dose response curves. Students should explain sloppy parameter combinations that data constrain only as ratios. Students should contrast predictive validation against knockout data with interpolation within fitted conditions. Students should separate deterministic mean trajectory predictions from stochastic single cell spread predictions.

Students should check that degradation rates from chase data fix RNA half lives independently. Students should verify that delayed negative feedback crosses into oscillation at predicted delay lengths. Students should confirm that profile likelihood exposes unconstrained parameters honestly. Students should recheck repressilator period predictions against built strain measurements. Students should examine knockout failures revealing missing regulatory edges. Students should test whether dose series tighten threshold estimates as predicted. Students should sanity check model residuals against measurement noise structure.

Students should apply these mechanisms to a modeled stress response circuit. They should separate parameter uncertainty from structural wiring errors in prediction failures. They should verify predictions against perturbation time courses. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should derive the steady state of a two gene cascade with Hill regulation. They should calculate oscillation onset from delay and degradation values. Finally, they should explain why perfect fitting curves can hide wrong parameters.

## Key ideas

- Differential equations turn wiring into quantitative predictions.
- Hill functions encode threshold and steepness of regulation.
- Sloppy parameters are constrained only in combination.
- Delayed feedback oscillates where instant feedback stabilizes.
- Prediction on new perturbations is the real model test.
