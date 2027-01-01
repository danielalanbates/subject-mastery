# Option Pricing and Stochastic Volatility

Option pricing transfers risk neutral valuation from Black Scholes constant volatility foundations to stochastic volatility surfaces where implied smiles encode jump and volatility risks markets price. This lesson develops martingale pricing through equivalent measures and hedging replication arguments, Heston square root variance dynamics generating smiles with correlation skews, and jump diffusion extensions capturing discontinuous crashes the diffusion only model cannot jump. Students finish by explaining why implied volatility varies with strike in complete markets data, and what no arbitrage alone cannot determine about real world dynamics.

Replication arguments price options by portfolios mimicking payoffs dynamically, no arbitrage forcing option values equal replication costs under frictionless continuous trading. Risk neutral valuation follows: discounted expectations under share measures where drift equals risk free rates price derivatives regardless of investor preferences. Black Scholes lognormal diffusions yield closed forms where volatility is the sole unobservable parameter, implied volatilities inverting market prices revealing model misspecification as strike and maturity patterns. Smile skews steep in equity indices document crash insurance premia diffusion models cannot generate.

Stochastic volatility models recurse variance as traded factor processes. Heston dynamics correlate spot shocks with variance shocks negatively in equities, generating leverage skews with parameters fit by characteristic functions through Fourier inversion. Volatility risk premia separate risk neutral variance drift from physical variance dynamics, variance swap rates identifying premia empirically. Rough volatility research found log volatility paths rougher than Brownian scaling suggests, fractional kernels improving short dated option fits with parameters estimated from high frequency data. Jump components added as compound Poisson arrivals produce smile wings at short maturities diffusion tails miss.

Hedging practice disciplines pricing models operationally. Delta gamma vega hedges rebalance exposures whose realized costs test model adequacy through P and L attribution daily. American exercise boundaries and barrier features complicate replication through free boundary problems. Model risk management requires reserving against calibration errors where liquid instruments do not pin parameters, regulatory frameworks codifying valuation adjustments. Pricing therefore reports model classes and hedging residuals alongside values, interpolation surfaces between listed strikes recognized as assumptions with quoted market consequences.

Local volatility models invert smiles into deterministic functions. Dupire formulas derive local variance surfaces from call price derivatives across strikes and maturities, calibrating smiles exactly by construction. Local volatility dynamics nonetheless imply unrealistic forward skews and hedge ratios in practice, defects stochastic volatility models repair through genuine state variables. Hybrid local stochastic models combine both, calibration complexity budgets deciding production adoption where risk systems must reconcile surface fits against hedging stability.

Students should derive risk neutral pricing from replication and no arbitrage arguments. Students should trace Black Scholes implied volatility patterns diagnosing diffusion misspecification. Students should explain Heston correlation generating equity skew surfaces. Students should contrast jump diffusion short maturity wings against diffusion tails. Students should explain Dupire inversion deriving local volatility from option surfaces.

Students should check that replicating portfolios match option payoffs pathwise under assumptions. Students should verify that implied smiles persist across maturities systematically. Students should confirm that characteristic function fits match option surfaces numerically. Students should recheck variance risk premia identification from swap rates. Students should examine rough volatility scaling in high frequency estimates. Students should test whether hedging residuals validate model classes daily. Students should sanity check American boundaries against early exercise data.

Students should apply these mechanisms to a structured product valuation review. They should separate calibration fit from hedging residual evidence in model approval. They should verify predictions against realized hedge slippage records. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram smile surfaces across strikes and maturities. They should calculate Black Scholes prices from stated inputs for comparison. Finally, they should explain why no arbitrage leaves physical dynamics free.

## Key ideas

- Replication costs price options under no arbitrage.
- Risk neutral expectations need no preference assumptions.
- Implied smiles diagnose diffusion model failures.
- Stochastic variance correlations generate leverage skews.
- Jumps fill short maturity wings diffusions miss.
