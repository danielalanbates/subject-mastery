# GMM and Moment Conditions Theory

Generalized method of moments estimates parameters by matching sample moments to population expectations, with optimal weighting matrices delivering efficiency bounds across conditional moment restrictions. This lesson develops two step GMM with optimal weight matrices from moment covariance inverses, Hansen J tests of overidentifying restrictions, and continuously updated estimators resisting many moment biases. Students finish by explaining why adding moment conditions can worsen estimates, and how weighting choices decide efficiency in practice.

Moment based estimation starts from population conditions E of m of parameters data equals zero. Sample analogues averaged over observations define objective functions quadratic in moment discrepancies weighted by positive definite matrices. Identity weighting yields consistency under identification with inefficient variances computable through sandwich formulas. Optimal weighting inverts the long run covariance of moments, two step procedures estimating weights from preliminary consistent fits. Efficient GMM achieves semiparametric efficiency bounds when moment sets span optimal instruments, the projection logic parallel semiparametric estimating equation theory. Heteroskedasticity and autocorrelation consistent estimators of long run covariances extend the same weighting logic to serially correlated moment series in time series applications.

Overidentification tests joint compatibility of moment sets. Hansen J statistics compare minimized objectives against chi squared distributions with degrees of freedom counting excess moments, rejection signaling some conditions fail at estimated parameters. Many instruments bias J tests toward acceptance while biasing estimates toward OLS analogues, the many moments pathology literature documents extensively. Continuously updated GMM minimizes ratio objectives eliminating two step bias propagation, at computational costs profiling weight matrices per evaluation. Empirical likelihood alternatives construct nonparametric likelihoods honoring moments with Bartlett corrections improving chi squared calibrations.

Conditional moment restrictions in nonparametric settings generalize finite moments. Series estimators approximate conditional expectations with expanding bases, sieve GMM delivering root n targets under smoothness and growth conditions dimension of basis relative sample size. Simulation based estimation extends moments to indirect inference frameworks when likelihoods are intractable, binding parameters through auxiliary model matching. Weak identification parallels instrumental variables pathologies, Anderson Rubin style robust inference extending naturally through moment inversion. GMM thus unifies linear IV, maximum likelihood score matching, and simulated methods under one asymptotic roof.

Empirical likelihood and generalized empirical likelihood refine GMM inference. Empirical likelihood assigns data probabilities maximizing entropy subject to moment constraints, yielding likelihood ratio style tests with Bartlett correctable chi squared calibrations. Exponential tilting and empirical exponential likelihood variants trade computational stability against accuracy across moment dimensions. Exponentially tilted estimators center moments exactly at estimates, attractive in asset pricing Euler equation applications where moment failures must read zero by construction for interpretation.

Students should construct GMM objectives from moment condition discrepancies and weighting matrices. Students should derive optimal weights inverting long run moment covariances. Students should apply Hansen J tests counting overidentifying degrees of freedom. Students should explain continuously updated estimation avoiding two step weight bias. Students should contrast empirical likelihood tilting against quadratic GMM objectives.

Students should check that moment conditions hold at true parameters in expectation. Students should verify that optimal weighting minimizes asymptotic parameter variance. Students should confirm that many moments bias J tests toward acceptance. Students should recheck sandwich variances under heteroskedasticity and clustering. Students should examine sieve dimension growth conditions for conditional moments. Students should test whether continuously updated fits improve finite sample bias. Students should sanity check moment fits against empirical likelihood alternatives.

Students should apply these mechanisms to a Euler equation estimation for consumption. They should separate moment selection validity from weighting efficiency in results. They should verify predictions against overidentification tests and alternative weightings. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram two step GMM weighting iterations. They should calculate optimal weights from stated moment covariances. Finally, they should explain why excess moments can degrade estimation.

## Key ideas

- Moments define GMM objectives through weighted discrepancies.
- Optimal weights invert long run moment covariances.
- Overidentification tests check joint moment compatibility.
- Many moments bias estimates and weaken tests simultaneously.
- Continuous updating avoids two step weight propagation biases.
