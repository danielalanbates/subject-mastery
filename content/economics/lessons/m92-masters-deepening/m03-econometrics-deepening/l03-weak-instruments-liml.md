# Weak Instruments and LIML

Weak instruments correlate feebly with endogenous regressors, biasing two stage least squares toward OLS and distorting test sizes beyond conventional thresholds. This lesson develops first stage F and effective F diagnostics quantifying identification strength, LIML and Fuller estimators resisting many instrument biases, and Anderson Rubin confidence sets inverting robust tests valid at any identification strength. Students finish by explaining why a t statistic above two proves nothing under weak identification, and how robust sets can be unbounded honestly.

Two stage least squares bias toward OLS scales inversely with first stage strength measured by F statistics. Thresholds near ten originated Staiger Stock simulations, while Montiel Olea Pflueger effective F statistics refine single endogenous regressor diagnostics accounting heteroskedasticity. Many instruments bias 2SLS toward OLS even when each instrument is individually strong, jackknife instrument variables and LIML reducing many moment pathologies. Limited information maximum likelihood treats reduced forms jointly, estimator behavior closer to normality under weak identification than 2SLS normal approximations. Fuller modifications bound LIML tails where eigenvalues approach singularities.

Robust inference inverts Anderson Rubin statistics testing coefficients directly without relying on first stage strength. AR confidence sets remain valid with irrelevant instruments, potentially empty or unbounded when data carry little identifying information, outcomes correctly reporting ignorance rather than manufacturing precision. Conditional likelihood ratio tests by Moreira refine power within robust families. Identification strength estimation itself becomes inferential object, confidence intervals for first stage parameters informing set widths readers interpret. Weak instrument robust practice therefore reports AR or CLR sets alongside conventional intervals whose coverage is suspect.

Empirical literatures accumulated casualties before diagnostics standardized. Tax and schooling IV estimates with first stage F near conventional minima showed size distortions simulations predicted, replication waves reestimating with robust methods. Angrist Pischke multivariate first stage F statistics extend single regressor diagnostics to multiple endogenous variables in specifications. Split sample and jackknife IV implementations offer finite sample repairs practitioners adopt for many instrument designs. Honest weak identification reporting treats strength statistics as results in their own right, not footnotes qualifying point estimates.

Conditional likelihood ratio inference recovers power within robust families. Moreira's CLR test conditions on first stage sufficient statistics, achieving near optimal power among identification robust procedures in single instrument settings. Kleibergen Lagrange multiplier statistics extend robust testing to overidentified systems with heteroskedasticity corrections. Practical software now reports AR, CLR, and conventional intervals jointly, divergence among them serving as weak identification alarms readers interpret before point estimates.

Students should measure first stage strength through F and effective F statistics. Students should derive 2SLS bias toward OLS under weak identification. Students should explain LIML many instrument bias resistance over 2SLS. Students should construct Anderson Rubin sets valid without identification strength assumptions. Students should explain conditional likelihood ratio power among robust tests.

Students should check that first stage F values predict size distortions empirically. Students should verify that LIML estimates depart OLS bias under many instruments. Students should confirm that AR sets widen appropriately as strength vanishes. Students should recheck Fuller tails guarding LIML singularities. Students should examine multivariate first stage diagnostics for multiple endogenous regressors. Students should test whether jackknife IV reduces finite sample bias in simulations. Students should sanity check robust sets against conventional intervals under weak designs.

Students should apply these mechanisms to a published IV replication audit. They should separate identification strength evidence from exclusion argument quality. They should verify predictions against robust confidence sets recomputed from data. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram 2SLS bias toward OLS across first stage strengths. They should calculate effective F statistics from stated first stage results. Finally, they should explain why t statistics mislead under weak identification.

## Key ideas

- Weak instruments bias 2SLS toward OLS systematically.
- Effective F statistics refine strength diagnostics heteroskedastically.
- LIML resists many instrument biases better than 2SLS.
- Anderson Rubin sets stay valid at any identification strength.
- Unbounded robust sets honestly report absent identification.
