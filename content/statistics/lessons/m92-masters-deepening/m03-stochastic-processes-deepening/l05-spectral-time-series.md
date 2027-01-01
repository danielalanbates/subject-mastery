# Spectral Analysis of Time Series

Spectral analysis represents stationary series as integrals over frequencies, separating variance contributions by oscillation rate through spectral densities estimable from periodograms smoothed over neighboring frequencies. This lesson develops Cramér representations decomposing series into orthogonal frequency components, Whittle likelihood fitting parametric spectra without time domain recursion, and bandpass filtering isolating business cycle frequencies in macroeconomic data. Students finish by explaining why smoothing periodograms is unavoidable, and how aliased frequencies corrupt high frequency inference from sampled data.

Stationary processes admit spectral representations as stochastic integrals against orthogonal increments over frequency bands. Spectral density collects variance per frequency interval, so total variance integrates the density over all frequencies. ARMA spectra have closed rational forms determined by autoregressive and moving average polynomials, letting Whittle likelihood fit parameters by matching periodogram ordinates to theoretical spectra approximately Gaussian at distinct Fourier frequencies. Periodogram ordinates at distinct frequencies are asymptotically independent exponentials, a property making Whittle estimation efficient and simple. Seasonal components appear as peaks at annual and harmonics frequencies in economic and environmental series.

Raw periodograms are inconsistent estimators, their variance failing to vanish as sample grows because each ordinate uses one squared Fourier coefficient. Smoothing across neighboring frequencies trades variance against bias at spectral peaks and troughs narrow relative to bandwidth. Lag window estimators taper autocovariances instead, equivalent smoothing choices with different leakage characteristics. Tapering data windows reduce spectral leakage from strong components bleeding into distant frequencies, Hanning and multitaper estimators controlling bias variably. Degrees of freedom accounting tracks smoothing bandwidth into confidence interval widths analysts report.

Aliasing folds frequencies above Nyquist back into observed bands when sampling intervals exceed oscillation periods. Anti aliasing filters before sampling prevent folding in instrumented data, while astronomical and econometric series may carry aliasing from fixed sampling clocks engineers choose carefully. Bandpass filters isolate frequency bands for cycle extraction, with filter leakage and phase shift artifacts documented in business cycle dating debates. Cross spectra between series pairs at each frequency support coherence based lead lag analysis for coupled systems. Spectral conclusions therefore report sampling rates, tapers, and bandwidths as inseparably as point estimates.

Multitaper estimation improves the bias variance frontier adaptively. Orthogonal tapers applied to the same segment yield multiple approximately independent spectral estimates whose average controls leakage better than single window smoothing at equal bandwidth. Adaptive weighting downweights tapers where leakage bias estimates grow, a refinement Thomson introduced for geophysics spectra now standard in neuroscience oscillation analysis. Wavelet variance complements Fourier spectra for nonstationary series by localizing variance by scale and time jointly, exposing volatility bursts that global spectra average invisibly across decades.

Students should represent stationary series through Cramér spectral integrals over frequency. Students should derive Whittle likelihood fitting parametric spectra from periodogram ordinates. Students should explain periodogram inconsistency requiring frequency smoothing windows. Students should identify aliasing folding high frequencies into observed bands. Students should explain multitaper averaging improving leakage control over single tapers.

Students should check that spectral densities integrate to total process variance. Students should verify that periodogram ordinates become asymptotically independent exponentials. Students should confirm that tapering reduces leakage from strong spectral peaks. Students should recheck bandwidth choices trading bias against variance. Students should examine coherence estimates between paired series by frequency. Students should test whether anti aliasing filters remove folded components. Students should sanity check peak frequencies against known seasonal periods.

Students should apply these mechanisms to a macroeconomic cycle dating analysis. They should separate genuine cycle bands from filter artifacts in extracted components. They should verify predictions against alternative taper and bandwidth choices. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram spectral density integration partitioning total variance. They should calculate smoothed periodogram degrees of freedom from bandwidth choices. Finally, they should explain why raw periodograms cannot converge without smoothing.

## Key ideas

- Spectral densities partition variance by frequency.
- Cramér representations decompose series orthogonally by band.
- Whittle likelihood fits spectra through periodogram ordinates.
- Smoothing trades bias against variance unavoidably.
- Aliasing folds unsampled frequencies into observed bands.
