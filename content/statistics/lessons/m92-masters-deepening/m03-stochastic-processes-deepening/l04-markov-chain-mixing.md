# Markov Chain Mixing Times

Mixing times quantify how many steps a Markov chain needs to approach stationarity from worst case starts, with spectral gaps, conductance, and coupling constructions bounding convergence rates. This lesson develops total variation distance to stationarity and mixing time definitions at conventional thresholds, Cheeger inequalities linking conductance to spectral gaps, and coupling proofs bounding convergence through meeting times of paired chains. Students finish by explaining why a chain can mix slowly even when spectral intuition suggests fast convergence, and how conductance bottlenecks locate physically in state space partitions.

Total variation distance measures worst event probability discrepancies between distributions. Mixing time at tolerance one quarter conventionally scales within constant factors of tolerances exponentially smaller, a robustness making definitions interchangeable up to constants practitioners state explicitly. Stationary distributions from detailed balance identify limits ergodic chains approach geometrically under aperiodicity and irreducibility. Reversible chains admit eigenvalue decompositions where the second largest eigenvalue modulus sets geometric rates through spectral gaps. Nonreversible chains escape eigenvalue intuitions through singular values and pseudospectral effects that delay mixing beyond eigenvalue predictions.

Conductance captures bottleneck geometry directly. Edge expansion ratios minimize boundary flow relative to set volume, small conductance certifying sparse cuts that random walks cross rarely. Cheeger inequalities sandwich spectral gap between conductance squared over two and twice conductance, relating geometry to algebra quantitatively. Laziness modifications remove periodicity obstructions by holding states with probability at least one half, converting bipartite oscillations into convergence without changing stationary laws materially. Metastability interpretations follow: chains linger in conductance separated regions for exponential times before mixing globally.

Coupling constructs paired chains with identical transition rules forced to meet, bounding total variation by meeting failure probabilities. Independent couplings meet through stationarity collisions, while maximal couplings in simulated annealing and Gibbs sampling meet faster through coordinated randomness. Path coupling extends contraction estimates on Hamming metrics to mixing bounds for interacting particle systems. Simulated annealing cooling schedules and MCMC diagnostics both lean on mixing analyses, the former needing equilibration at each temperature, the latter needing effective sample sizes reflecting autocorrelation decay.

Cutoff phenomena sharpen mixing descriptions. Many chains transition abruptly from far to near stationary around a concentrated mixing time, with total variation dropping from near one to near zero in a window small relative to mixing scale. Product chains and random transpositions exhibit cutoff through coupon collector and eigenfunction analyses, while other chains mix gradually without sharp thresholds. Log Sobolev inequalities bound mixing through entropy decay faster than spectral methods in high dimensions, with constants governing concentration for Gibbs samplers on structured distributions.

Students should define mixing times through total variation thresholds from worst starts. Students should trace Cheeger inequalities bounding spectral gaps by conductance. Students should explain laziness removing periodicity obstructions to convergence. Students should construct couplings bounding variation distance by meeting probabilities. Students should explain cutoff windows concentrating mixing times sharply in product chains.

Students should check that tolerance constants change mixing times only by constant factors. Students should verify that conductance bottlenecks slow crossing between regions. Students should confirm that spectral gaps control geometric convergence rates. Students should recheck coupling meeting times against empirical convergence. Students should examine nonreversible chains defying eigenvalue predictions. Students should test whether metastable regions match conductance partitions. Students should sanity check effective sample sizes against autocorrelation estimates.

Students should apply these mechanisms to an MCMC sampler deployment review. They should separate mixing burn in from Monte Carlo error in posterior estimates. They should verify predictions against multi chain convergence diagnostics. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram conductance bottlenecks between metastable regions. They should calculate spectral gap bounds from stated conductance values. Finally, they should explain why bottlenecks dominate mixing behavior.

## Key ideas

- Mixing times measure worst start convergence to stationarity.
- Spectral gaps set geometric rates for reversible chains.
- Conductance bottlenecks bound gaps through Cheeger inequalities.
- Laziness cures periodicity obstructions directly.
- Couplings bound variation by meeting time probabilities.
