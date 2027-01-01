# Decision Theory: Admissibility and Minimax

Decision theory grades estimators by risk functions averaged over parameter values, defining admissibility as undominated performance and minimaxity as insurance against worst case parameter choices. This lesson develops risk comparisons through dominating estimators, Bayes rules as admissible candidates under conditions, and minimax theorems connecting least favorable priors to worst case optimality. Students finish by explaining why an estimator can be inadmissible everywhere yet used daily, and how minimax insurance prices uncertainty about parameters.

Risk of an estimator delta at parameter theta is expected loss under theta, a function administrators compare pointwise across the parameter space. Estimator delta one dominates delta two when its risk is everywhere no worse and somewhere strictly better. Admissible estimators admit no dominator, while inadmissible ones are provably improvable everywhere, sometimes by explicit shrinkage constructions. Complete class theorems characterize admissible rules as Bayes rules or limits thereof under regularity, converting search over estimators into search over priors. Generalized Bayes rules with improper priors enlarge the admissible boundary candidates practitioners actually use.

Minimax rules minimize maximum risk over the parameter space, the statistician's insurance contract against adversarial parameters. Least favorable priors attain minimax risk exactly at Bayes estimators against those priors, a duality paralleling game theory saddle points. Constant risk estimators achieving minimax values under squared error characterize normal mean problems elegantly. Minimax regret variants shift loss baselines to opportunity costs for decision problems. Applications include sequential testing, where minimax stopping rules bound expected sample sizes worst case, and nonparametric estimation where minimax rates certify method optimality across function classes.

Inadmissibility results surprise productively. Sample means in dimensions three and higher are inadmissible under squared error by James Stein domination, previewing shrinkage theory next in this module. Bounded parameter spaces restore admissibility for means because domination requires room to shrink toward interior values. Randomized estimators occasionally dominate deterministic ones under discrete losses where randomization convexifies decision sets. Complete class characterizations can fail without regularity, producing admissible non Bayes estimators in pathological models. Decision theory therefore disciplines estimator proposals: exhibit risk functions, test domination, and state which optimality currency, Bayes, minimax, or admissibility, the recommendation claims.

Bayes estimators minimize posterior expected loss for the loss actually charged. Squared error loss yields posterior means, absolute error yields posterior medians, and zero one loss yields posterior modes, so reporting choices encode loss commitments whether analysts state them or not. Posterior expected loss computations convert credible summaries into decisions with quantified regret under the analyst's own beliefs. Frequentist risk evaluation of those same Bayes rules across parameter values then grades the insurance purchased, completing the decision theoretic audit loop from beliefs to behavior.

Students should compare estimator risk functions pointwise across parameter spaces. Students should characterize admissible rules through complete class theorems under regularity. Students should derive minimax optimality through least favorable prior duality. Students should explain regret based minimax variants shifting loss baselines. Students should derive Bayes estimators from posterior expected loss under stated losses.

Students should check that dominating estimators improve risk everywhere strictly somewhere. Students should verify that Bayes rules against least favorable priors attain minimax risk. Students should confirm that normal mean constant risk estimators achieve bounds. Students should recheck inadmissible means in dimensions three and higher. Students should examine randomized estimators dominating deterministic competitors. Students should test whether improper prior Bayes rules remain admissible. Students should sanity check minimax rates against lower bound constructions.

Students should apply these mechanisms to a sensor calibration estimator choice. They should separate worst case insurance costs from average performance gains. They should verify predictions against risk computations across parameter grids. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram risk curves for competing estimators over a parameter range. They should calculate minimax risk from stated least favorable priors. Finally, they should explain why inadmissible estimators can still dominate practice.

## Key ideas

- Risk functions compare estimators parameter by parameter.
- Admissibility means no estimator dominates everywhere.
- Bayes rules populate the admissible complete class.
- Minimax duality links least favorable priors to insurance.
- James Stein results expose inadmissibility in high dimensions.
