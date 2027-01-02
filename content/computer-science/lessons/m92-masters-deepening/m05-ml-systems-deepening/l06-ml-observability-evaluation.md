# ML Observability and Model Evaluation

Production machine learning observability monitors data drift, prediction distributions, and delayed outcome performance, detecting failures evaluation metrics computed at training time cannot foresee. This lesson develops shadow deployments and canary analysis comparing candidate models against live traffic, delayed label pipelines joining outcomes arriving weeks after predictions, and slice based evaluation exposing subgroup failures aggregate accuracy hides. Students finish by explaining why offline metrics decay silently in production, and how feedback loops from model predictions contaminate future training labels.

Shadow mode runs candidate models on live inputs without affecting decisions, logging predictions later scored against incumbent outputs and eventual outcomes. Canary releases expose small traffic fractions to new models with automatic rollback triggers on guardrail metrics. A/B testing frameworks randomize users between model versions measuring causal policy effects including downstream behavior changes predictions induce. Delayed labels arrive through conversion windows, billing cycles, and clinical follow ups, evaluation pipelines joining predictions to outcomes with maturity waiting periods censoring recent cohorts honestly. Performance estimates that include immature cohorts, whose outcomes have not yet arrived, bias comparisons toward models evaluated on fresher partial labels.

Drift monitoring separates types with different responses. Data drift tracks input distribution changes from population shifts, pipeline breakages, or upstream schema changes detected featurewise and jointly. Concept drift shifts conditional outcome relationships while inputs stay stable, detectable only through labeled outcomes decay patterns. Prediction drift monitors output distributions as leading indicators before labels arrive. Alert thresholds calibrated against historical false alarm rates prevent dashboard fatigue operators learn to ignore, incident reviews tracing missed detections to threshold economics.

Feedback loops corrupt naive retraining continuously. Recommendations shape clicks training data records, lending decisions determine repayment observability by approval selection, policing allocations generate arrest records in patrolled areas. Counterfactual logging with exploration traffic, propensity weighting, and reject inference methods correct selection biases where randomization budgets allow. Slice evaluations by subgroup, geography, and value segments expose concentrated failures aggregate metrics average away. Model risk governance therefore treats monitoring design as evaluation methodology, not dashboard decoration after deployment decisions.

Decision value transcends predictive accuracy metrics. Calibration curves comparing predicted probabilities against realized frequencies decide threshold policy quality in lending and medical triage where ranking alone misallocates action. Cost sensitive evaluation weighs false positive and false negative harms asymmetrically per deployment context, ROC summaries hiding operating point economics. Value of information calculations compare model driven decisions against incumbent rules in monetary terms, adoption criteria finance reviews recognize. Threshold reviews then recur whenever error costs shift, recalibrating operating points without retraining.

Students should design shadow deployments scoring candidates against live outcomes. Students should trace delayed label joins handling censored recent cohorts honestly. Students should distinguish data drift from concept drift through label availability timing. Students should explain feedback contamination of training labels through model induced selection. Students should explain calibration quality deciding threshold policy value.

Students should check that shadow predictions score against mature outcomes only. Students should verify that canary guardrails trigger rollbacks on threshold breaches. Students should confirm that drift alarms distinguish pipeline failures from population shifts. Students should recheck slice metrics revealing subgroup degradation aggregates hide. Students should examine exploration logging correcting selection biases. Students should test whether rejected applicants outcomes admit reject inference adjustments. Students should sanity check monitoring thresholds against historical false alarm economics.

Students should apply these mechanisms to a churn model production incident review. They should separate drift detection failures from label delay artifacts in metric decay. They should verify predictions against mature cohort scoring. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram shadow scoring with delayed label maturation. They should calculate canary sample sizes for stated guardrail effects. Finally, they should explain why offline metrics decay silently in production.

## Key ideas

- Shadow scoring evaluates candidates on live traffic safely.
- Delayed labels censor recent cohorts in honest evaluation.
- Data drift and concept drift need different detectors.
- Slice metrics expose subgroup failures averages hide.
- Prediction feedback contaminates future training labels.
