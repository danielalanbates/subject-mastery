# Mixed Models and Variance Components

Mixed models combine fixed effects shared across units with random effects drawn per group, partitioning variance into systematic and cluster specific components that determine standard errors and predictions for new groups. This lesson develops best linear unbiased prediction for random effects given variance components, REML estimation correcting fixed effects degrees of freedom loss, and marginal versus conditional interpretations that change substantive conclusions. Students finish by explaining why ignoring clustering understates standard errors, and how random slopes let treatment effects vary legitimately across sites.

Random effects model group deviations as draws from zero mean distributions with estimable variances. Subjects, clinics, or regions contribute intercepts and slopes varying around population values, shrunk toward fixed predictions according to group sample sizes and variance ratios. BLUP formulas compute these shrunken predictions as conditional expectations under joint normality, an application of Henderson mixed model equations solving fixed and random effects jointly. Prediction for existing groups borrows strength while prediction for new groups uses fixed effects plus zero random deviation with wider intervals reflecting new group variance. Variance component estimates drive every downstream quantity, making their estimation method consequential.

REML estimates variance components from error contrasts orthogonal to fixed effects, removing degrees of freedom bias that maximum likelihood carries when many fixed parameters are fitted. ML and REML fits are incomparable across differing fixed structures by likelihood ratio tests, a practical trap for stepwise model selection. Boundary estimates at zero variance collapse random effects and produce singular fits software reports with warnings. Profile likelihood intervals for variance components handle skewness that Wald intervals on variance scales misrepresent badly.

Marginal and conditional readings answer different questions. Fixed coefficients conditional on random effects describe within cluster effects holding group deviations fixed, while marginal interpretations average over random effect distributions for population level statements. Logistic mixed models force the distinction numerically, because conditional odds ratios exceed marginal ones systematically through non collapsibility. Generalized linear mixed models integrate random effects distributions intractably, approximated by Laplace methods, Gauss Hermite quadrature, or Bayesian computation. Analysts must state which interpretation policy claims target before reporting coefficients, since the same fit supports both readings with different obligations.

Crossed and nested structures demand explicit specification care. Students crossed with items, or clinics crossed with physicians, require both randomizations coded distinctly, since nested formula shortcuts silently impose hierarchy assumptions the design never had. Variance component misspecification at crossed factors biases fixed effect standard errors in directions simulation studies document carefully. Model formulas therefore encode experimental design literally, and reviewers audit nesting syntax against randomization diagrams before trusting any fitted variance.

Students should derive BLUP shrinkage from variance component ratios and group sizes. Students should explain REML estimation through fixed effect orthogonal contrasts. Students should contrast conditional predictions for existing groups against new group prediction intervals. Students should distinguish marginal against conditional coefficient interpretations in nonlinear models. Students should explain crossed random effects specification against nested shortcuts.

Students should check that random effect predictions shrink toward fixed values for small groups. Students should verify that REML corrects variance bias from fitted fixed parameters. Students should confirm that boundary variance estimates signal singular fits. Students should recheck likelihood comparisons restricted to identical fixed structures. Students should examine non collapsibility gaps between conditional and marginal odds ratios. Students should test whether quadrature accuracy changes variance estimates materially. Students should sanity check standard errors against cluster robust alternatives.

Students should apply these mechanisms to a multicenter trial analysis. They should separate site heterogeneity from treatment effect variation in outcome patterns. They should verify predictions against random slopes fits and marginal summaries. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram BLUP shrinkage as group size grows. They should calculate prediction variance for new groups from variance components. Finally, they should explain why clustering widens intervals when modeled correctly.

## Key ideas

- Random effects shrink group predictions by variance ratios.
- BLUPs are conditional expectations under joint normality.
- REML removes fixed effects bias from variance estimates.
- Boundary variances collapse random effects to singular fits.
- Marginal and conditional coefficients answer different questions.
