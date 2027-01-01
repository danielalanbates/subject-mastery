# Survival Analysis: Hazards and Cox Models

Survival analysis models time to event data with censoring, where hazard functions describe instantaneous risk conditional on survival and Cox partial likelihood estimates covariate effects without specifying baseline hazards. This lesson develops Kaplan Meier nonparametric survival estimation under independent censoring, Cox proportional hazards partial likelihood eliminating baseline nuisance functions, and competing risks frameworks where events preclude each other. Students finish by explaining why censored subjects still contribute information, and when a hazard ratio misleads because hazards cross over follow up time.

Censoring truncates observation without erasing information. Subjects leaving study alive contribute survival up to exit times, and likelihood contributions become survival probabilities rather than densities for censored cases. Kaplan Meier product limit estimators multiply conditional survival fractions across event times, with Greenwood variance formulas quantifying precision loss as risk sets thin. Independent censoring assumptions license these calculations, while informative dropout linked to prognosis biases estimates that sensitivity analyses must bound. Left truncation adds delayed entry complications when subjects enter risk sets after origin times, handled by counting process formulations.

Cox proportional hazards models multiply a shared baseline hazard by covariate exponentials. Partial likelihood conditions on risk sets at event times, cancelling the baseline entirely and yielding semiparametric efficiency for regression coefficients. Breslow estimators recover baseline hazards after coefficient fitting for absolute risk prediction. Schoenfeld residuals test proportionality by revealing time varying coefficient patterns, and stratified Cox models allow baseline variation across groups while sharing coefficients. Hazard ratios summarize effects only while proportionality holds, crossings over time demanding time varying coefficients or restricted mean survival summaries instead.

Competing risks change estimands fundamentally. Death precludes subsequent relapse observation, so cause specific hazards and subdistribution hazards answer different questions about incidence. Kaplan Meier complements overestimate cause specific cumulative incidence by treating competitors as censored, a bias Fine Gray subdistribution models correct for absolute risk prediction. Multi state models generalize transitions among health states with covariate effects per transition. Clinical reporting must name the estimand, cause specific etiologic effects or subdistribution prognostic risks, because regulators and clinicians read different decisions from the same dataset.

Accelerated failure time models parameterize survival directly. Log survival times modeled as regressions with error distributions let covariates scale time itself, reporting time ratios clinicians interpret naturally. Weibull family members support both proportional hazards and accelerated failure interpretations simultaneously, a duality no other standard family shares. Cure fraction models add a plateau component for subjects never experiencing events, separating incidence from timing in long term cancer follow up where Kaplan Meier curves flatten visibly.

Students should compute Kaplan Meier estimates from risk sets and event counts sequentially. Students should trace Cox partial likelihood conditioning out baseline hazards at event times. Students should test proportionality through Schoenfeld residual patterns over time. Students should distinguish cause specific hazards from subdistribution cumulative incidence estimands. Students should contrast accelerated failure time ratios against hazard ratios interpretively.

Students should check that censored likelihood contributions use survival probabilities correctly. Students should verify that risk set conditioning cancels baseline hazards in partial likelihood. Students should confirm that Greenwood intervals widen as risk sets thin. Students should recheck informative censoring sensitivity bounds in reports. Students should examine crossing hazards invalidating single ratio summaries. Students should test whether stratification improves fit where proportionality fails by group. Students should sanity check cumulative incidence against competing risk sums.

Students should apply these mechanisms to a transplant registry analysis. They should separate death competing risk effects from relapse hazard effects. They should verify predictions against multi state transition counts. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram Kaplan Meier steps over a small risk table. They should calculate partial likelihood contributions at two event times. Finally, they should explain why censored subjects inform survival estimates.

## Key ideas

- Censoring contributes survival likelihood without event times.
- Kaplan Meier multiplies conditional survival fractions.
- Cox partial likelihood eliminates baseline hazards by conditioning.
- Proportionality failures demand time varying effects.
- Competing risks require naming the estimand explicitly.
