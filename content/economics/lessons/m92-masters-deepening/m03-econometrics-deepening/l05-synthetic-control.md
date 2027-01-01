# Synthetic Control Methods

Synthetic control constructs counterfactuals for single treated units as weighted combinations of untreated donors, matching pre treatment outcomes so post treatment gaps estimate causal effects case by case. This lesson develops Abadie Diamond Hainmueller weight optimization minimizing pre period fit subject to simplex constraints, placebo permutation inference across donor units, and augmented variants correcting imperfect pre fit through outcome modeling. Students finish by explaining why a weighted average of regions can stand in for an unobservable California, and how donor pool choices manufacture or destroy credibility.

The method targets aggregate interventions single units receive: a state tax reform, a city smoking ban, a country reunification. Donor weights nonnegative summing to one match treated unit pre treatment outcomes and covariates, the synthetic control approximating treated trajectory absent treatment. Post period gaps between treated and synthetic outcomes estimate effects case study by case study. California tobacco control evaluations founding the literature matched smoking rates before Proposition ninety nine implementation, gaps opening thereafter attributing reductions causally under donor pool assumptions. German reunification and Basque terrorism applications extended case study geography.

Inference proceeds by permutation. Placebo synthetic controls constructed for each donor as if treated produce gap distributions against which true unit gaps rank, exact style p values from ranks rather than asymptotic standard errors. Pre fit quality measured by root mean squared prediction errors gates credibility, poor matches warning donor pools cannot reproduce treated units. Leave one donor out and covariate balance exercises probe weight fragility. Augmented synthetic control adds outcome regression bias correction to relax exact matching demands, ridge regularized variants smoothing weights when donors many and periods short.

Generalized synthetic control and matrix completion methods scale the logic to many treated units and latent factors. Interactive fixed effects models estimate unit and time factors jointly, treated effects identified from factor residuals. Synthetic difference in differences combines unit weighting with time weighting and fixed effects robustness, doubly robust readings practitioners now default to in staggered adoption settings. Donor contamination through spillovers or treated units in pools remains the standing design threat reviewers audit through pool construction rules predeclared before outcomes examined.

Conformal inference modernizes synthetic control uncertainty. Performing placebo assignments across pre treatment residuals generates prediction intervals for post treatment counterfactual paths without donor exchangeability asymptotics. Short pre periods limit conformal resolution, jackknife and cross validation variants extracting sharper bounds from limited calibration data. Reporting gaps with conformal bands alongside point estimates has become expected practice in applied case studies where single treated units make conventional standard errors fictitious.

Students should construct synthetic weights minimizing pre treatment discrepancies under simplex constraints. Students should estimate effects as post treatment gaps against synthetic trajectories. Students should conduct placebo permutation inference across donor units. Students should apply augmented corrections when pre fit remains imperfect. Students should explain conformal prediction bands for single unit counterfactual paths.

Students should check that synthetic matches achieve low pre period prediction errors. Students should verify that placebo gaps calibrate inference ranks correctly. Students should confirm that donor weights remain sparse and interpretable. Students should recheck leave one out weight stability. Students should examine augmented bias corrections against perfect fit benchmarks. Students should test whether donor contamination biases counterfactual paths. Students should sanity check covariate balance between treated and synthetic units before treatment.

Students should apply these mechanisms to a city level minimum wage case study design. They should separate donor pool adequacy from effect magnitude in credibility assessment. They should verify predictions against placebo distributions and augmented estimates. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram synthetic weight construction matching pre treatment trajectories. They should calculate placebo rank p values from stated gap orderings. Finally, they should explain why exact pre fit gates causal credibility.

## Key ideas

- Synthetic weights reproduce treated units from donor combinations.
- Pre treatment fit quality gates counterfactual credibility.
- Placebo permutations supply exact style inference ranks.
- Augmentation corrects imperfect matches through outcome models.
- Generalized variants scale factors to many treated units.
