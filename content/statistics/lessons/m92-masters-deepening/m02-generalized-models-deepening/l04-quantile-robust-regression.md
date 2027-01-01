# Quantile and Robust Regression

Quantile regression estimates conditional quantiles directly by minimizing asymmetric absolute loss, revealing distributional effects slopes that mean regression averages away. This lesson develops checker loss geometry yielding quantile estimating equations through subgradients, robust M estimation bounding influence of outlying responses, and inference under heteroskedasticity through bootstrap or sandwich methods. Students finish by explaining why median regression resists outliers that destroy least squares, and how quantile crossings expose model failures means conceal.

The pinball loss weights positive and negative residuals asymmetrically by quantile level tau. Its subgradient conditions equate weighted sign counts to tau proportions, characterizing solutions without differentiability at observed points. Linear programming formulations solve quantile regressions exactly, with vertex solutions interpolating tau quantile observations. Conditional quantile coefficients varying across tau reveal heteroskedasticity and distributional treatment effects, such as interventions compressing outcome spread while moving medians modestly. Growth chart standards in medicine are quantile regressions institutionalized, where percentile curves as functions of age define clinical normality.

Robust M estimation generalizes the idea with bounded influence functions. Huber loss behaves quadratically near center and linearly in tails, limiting outlier leverage while retaining efficiency at normal models. Tukey bisquare redescends influence to zero for extreme outliers, paying with nonconvexity and multiple roots requiring careful starting values. Generalized method of moments moment conditions unify quantile and robust estimating equations under sandwich variance theory. Breakdown points quantify worst case contamination tolerable before estimates escape, median based methods achieving fifty percent resistance unattainable for least squares.

Inference for quantiles requires density estimation at the quantile or resampling. Sandwich forms involve conditional densities at fitted quantiles, estimated by kernel smoothing with bandwidth sensitivity practitioners report transparently. Bootstrap distributions capture quantile estimator variability without density nuisance choices, at computational costs modern hardware absorbs. Quantile crossing where estimated curves intersect violating monotonicity needs rearrangement corrections post estimation. Reporting standards therefore pair quantile coefficient tables with bootstrap intervals and crossing checks as routine completeness.

Censoring and expectiles extend the quantile program. Censored quantile regression adapts pinball estimation when outcomes are censored at known thresholds, as in top coded income data where Powell estimators recover latent quantiles under censoring assumptions. Expectile regression replaces absolute loss with asymmetric squared loss, yielding smooth estimating equations whose tau equals one half coincides with mean regression and extremes approach quantiles. Both extensions keep the same lesson: choosing the loss functional chooses the distributional feature estimated, and reporting must name that feature rather than defaulting to mean language.

Students should derive quantile estimating equations from pinball loss subgradients. Students should trace linear programming vertex solutions interpolating quantile observations. Students should contrast Huber bounded influence against bisquare redescending weights. Students should explain quantile crossing violations requiring rearrangement corrections. Students should contrast censored quantile estimation against expectile smooth loss alternatives.

Students should check that sign balance conditions hold at fitted quantiles. Students should verify that median regression withstands contamination fractions least squares cannot. Students should confirm that sandwich variances involve conditional densities at quantiles. Students should recheck bootstrap distributions against asymptotic intervals. Students should examine heteroskedasticity revealed by varying quantile coefficients. Students should test whether redescending estimators converge to intended roots from multiple starts. Students should sanity check quantile curves for crossings across covariate ranges.

Students should apply these mechanisms to a wage distribution policy evaluation. They should separate median effects from distributional compression in treatment impacts. They should verify predictions against quantile coefficient profiles with intervals. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram pinball loss asymmetry for stated quantile levels. They should calculate sign balance statistics at fitted medians. Finally, they should explain why quantile slopes reveal effects means conceal.

## Key ideas

- Pinball loss estimates conditional quantiles by asymmetric weighting.
- Subgradient balance conditions characterize quantile solutions.
- Bounded influence functions limit outlier leverage systematically.
- Quantile inference needs density estimates or bootstrap.
- Varying coefficients across quantiles expose heteroskedasticity.
