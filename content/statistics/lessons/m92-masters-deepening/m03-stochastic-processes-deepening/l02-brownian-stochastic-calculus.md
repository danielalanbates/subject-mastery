# Brownian Motion and Stochastic Calculus

Brownian motion is the canonical continuous nowhere differentiable random path, and Itô calculus differentiates functions along such paths through quadratic variation corrections ordinary calculus never sees. This lesson develops Brownian path properties including infinite variation and quadratic variation almost surely equal to elapsed time, Itô integrals against adapted processes preserving martingale character, and Itô's lemma converting drift and diffusion into directional derivatives finance models consume directly. Students finish by explaining why a particle path with no velocity still supports a calculus, and how the correction term prices convexity in every stochastic differential equation.

Brownian motion starts at zero, has independent increments, and increments over intervals are normal with variance equal to duration. Paths are continuous yet almost surely nowhere differentiable, with variation infinite at every scale while quadratic variation converges to time elapsed. Lévy characterization identifies processes by continuous paths plus martingale properties in independent coordinates. Reflection principles and local time constructions expose path decompositions hitting times and occupation densities rely on. Scaling symmetry B c t equals c B t in distribution governs universality arguments when many small independent contributions aggregate.

Itô integration integrates adapted processes against Brownian motion by left endpoint approximations, deliberately excluding future information that would create arbitrage. The Itô integral is a martingale with variance equal to expected integrated squares, the isometry powering L2 theories of stochastic differential equations. Stratonovich integrals use midpoints obeying ordinary chain rules, their midpoint evaluation requiring conversion corrections to interpret as Itô integrals. Skorokhod integrals anticipate future information in Malliavin calculus frameworks. Financial no arbitrage arguments select Itô integration where trading cannot foresee increments, turning modeling convention into economic assumption.

Itô's lemma differentiates composite functions f of X t for diffusion processes including second derivative corrections from quadratic variation density. Drift terms gain half sigma squared f double prime contributions absent from deterministic calculus. Linear stochastic differential equations solve through integrating factors and variation of constants, with Ornstein Uhlenbeck processes modeling mean reversion in interest rates and physical systems. Geometric Brownian motion solving lognormal dynamics prices European options in Black Scholes derivations where martingale representation theorems guarantee hedging completeness under market assumptions.

Existence theory controls which equations admit solutions at all. Lipschitz drift and diffusion coefficients guarantee unique strong solutions, while pathwise uniqueness plus weak existence combine through Yamada Watanabe into strong existence. Euler Maruyama discretization approximates solutions with strong order one half and weak order one convergence, rates practitioners verify before trusting simulation calibrations. Reflected and constrained diffusions extend the calculus to boundaries, modeling queueing workloads and rate floors where unconstrained equations would leave their domains.

Students should characterize Brownian motion through independent Gaussian increments and continuity. Students should explain quadratic variation converging to elapsed time almost surely. Students should construct Itô integrals preserving martingale properties under adapted integration. Students should apply Itô corrections converting second derivatives into drift adjustments. Students should explain Lipschitz conditions guaranteeing unique strong solutions.

Students should check that independent increments have variances equal to durations. Students should verify that nowhere differentiability coexists with finite quadratic variation. Students should confirm that Itô isometry preserves integrated square expectations. Students should recheck left endpoint adaptiveness excluding anticipative information. Students should examine Ornstein Uhlenbeck stationary distributions from linear equations. Students should test whether Stratonovich conversions match Itô drift corrections. Students should sanity check simulated quadratic variation against elapsed time.

Students should apply these mechanisms to an interest rate model calibration. They should separate diffusion estimates from drift identification weakness in short samples. They should verify predictions against term structure fitting errors. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram Brownian path increments with quadratic variation accumulation. They should calculate Itô corrections for stated second derivatives. Finally, they should explain why nondifferentiable paths still support calculus.

## Key ideas

- Brownian paths are continuous yet nowhere differentiable.
- Quadratic variation accumulates linearly almost surely.
- Itô integrals against adapted processes stay martingales.
- Left endpoint rules exclude anticipative information.
- Second derivative corrections price convexity in diffusions.
