# Long Memory and Fractional Processes

Long memory processes decay autocorrelations hyperbolically rather than exponentially, so distant past influences persist with practical force across long horizons. This lesson develops fractional differencing with parameter d between stationary and nonstationary regimes, ARFIMA identification through spectral poles at zero frequency, and estimation hazards where long memory masquerades as structural breaks or regime shifts. Students finish by explaining why sample autocorrelations of long memory series converge slowly, and how aggregation transforms short memory processes toward long memory limits.

Fractional differencing applies fractional differencing operator powers whose binomial expansion coefficients decay hyperbolically. ARFIMA models combine fractional differencing with short memory ARMA components, spectral densities diverging like frequency to the power minus two d near zero. Stationarity holds for d below one half while invertibility needs d above minus one half, intermediate nonstationary long memory regimes extending definitions through differencing. Hurst exponents in hydrology quantified the phenomenon empirically decades before parametric ARFIMA formalized estimation, Nile flood records motivating the theory historically.

Estimation confronts slow convergence head on. Whittle likelihood in frequency domain exploits spectral pole structure efficiently for Gaussian series, while wavelet estimators regress log wavelet variances on scales robustly across nonstationarities. Exact maximum likelihood through Durbin Levinson algorithms handles moderate samples with fractional differencing matrices. Sample autocorrelations at long lags remain highly variable and biased, standard confidence bands based on Bartlett formulas understating uncertainty severely. Rescaled range analysis of network traffic showed long memory in Ethernet arrivals displacing Poisson assumptions with engineering consequences for buffer sizing.

Structural breaks mimic long memory closely enough to confound identification. Level shifts generate slowly decaying sample autocorrelations indistinguishable at moderate samples from fractional integration, debates in macroeconomics over the persistence of inflation resolving only through break aware testing. Spurious long memory from aggregation works opposite direction: aggregating short memory processes with random coefficients generates genuine long memory limits in cross sectional time series. Model selection therefore pairs fractional estimates with break tests and out of sample forecast comparisons, since in sample fit alone cannot arbitrate persistence explanations.

Fractional Brownian motion carries long memory into continuous time. Gaussian processes with Hurst parameter above one half exhibit persistent increments correlating over long lags, self similarity scaling paths exactly across time dilations. Rough volatility research inverted the perspective in finance, finding log volatility paths rougher than Brownian motion with Hurst parameters near one tenth estimated from option surfaces. Estimation software now spans Whittle, wavelet, and detrended fluctuation methods, with method agreement itself becoming a diagnostic when persistence explanations compete.

Students should define fractional differencing operators through hyperbolic coefficient decay. Students should derive spectral poles at zero frequency for ARFIMA models. Students should explain autocorrelation estimation bias under long memory sampling. Students should distinguish structural breaks from genuine fractional persistence in diagnostics. Students should explain Hurst parameter scaling in fractional Brownian motion.

Students should check that spectral densities diverge at zero frequency for positive d. Students should verify that wavelet regressions recover fractional parameters consistently. Students should confirm that break shifts inflate long memory estimates spuriously. Students should recheck stationarity bounds on fractional differencing parameters. Students should examine aggregation generating long memory limits from short components. Students should test whether forecast comparisons arbitrate break versus fractional explanations. Students should sanity check Hurst estimates against rescaled range diagnostics.

Students should apply these mechanisms to a volatility persistence investigation. They should separate regime shift explanations from fractional long memory in variance patterns. They should verify predictions against wavelet and Whittle estimates jointly. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram spectral pole behavior across fractional parameter values. They should calculate autocorrelation decay rates from stated d values. Finally, they should explain why long memory inflates estimation uncertainty at long lags.

## Key ideas

- Fractional differencing decays autocorrelations hyperbolically.
- ARFIMA spectra diverge at zero frequency with parameter d.
- Wavelet and Whittle estimators target long memory parameters.
- Structural breaks mimic fractional persistence spuriously.
- Aggregation generates long memory from short components.
