# Fourier Series Convergence

A $2\pi$-periodic $L^1$ function expands in trigonometric series with coefficients $c_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x) e^{-inx} dx$. Pointwise, uniform, and $L^2$ convergence have different sufficient conditions and different failure modes. This lesson develops Fejér summability, Dirichlet-Jordan pointwise criteria, Carleson's theorem statement, and Gibbs phenomenon.

Fejér's theorem: Cesàro means $\sigma_N f = \frac{S_0 + \cdots + S_N}{N + 1}$ of partial sums converge uniformly to $f$ for continuous periodic $f$, via Fejér kernel positivity and approximate-identity estimates — summability succeeds where raw partial sums oscillate. Dirichlet-Jordan: if $f$ is piecewise monotone near $x$, $S_N f(x)$ converges to $\frac{f(x+) + f(x-)}{2}$. Dini's criterion via Dini derivates gives pointwise convergence under integral conditions. At jump discontinuities Gibbs phenomenon overshoots by about 9% of the jump, ringing that does not shrink with $N$ — localized kernel mass, mitigated by Lanczos sigma factors and filtering in signal processing.

$L^2$ theory is clean: trigonometric system is a complete orthonormal basis of $L^2(\mathbb{T})$; Parseval and Riesz-Fischer give series convergence in norm for every $L^2$ function, coefficients exactly the inner products. Carleson's theorem (1966) — almost everywhere pointwise convergence for $L^2$ functions — was a sensation using maximal operators and time-frequency analysis; Hunt extended to $L^p$, $p > 1$. Absolute convergence under Hölder continuity of order $\alpha > 1/2$ type conditions yields uniform convergence to continuous sums.

Applications span PDEs (separation solutions), signal processing (filter design), and harmonic analysis's maximal operators from the measure module. Fourier series on intervals by even/odd extension: cosine series for Neumann problems, sine series for Dirichlet — boundary conditions encoded in extension choice, Gibbs relocated to boundary mismatches.

Summability methods organize the theory of divergent-looking convergence. Abel summability assigns values via radial limits in the disk — Poisson kernel means identical to Abel means for periodic functions — and Tauberian theorems (Hardy-Littlewood) convert Abel convergence plus slow oscillation into ordinary convergence. Borel and Lambert summability extend reach further. Cesàro summability of order $\alpha$ interpolates.

Localization principles govern pointwise behavior: convergence at $x_0$ depends only on $f$ near $x_0$ for Riemann integrable functions (Riemann localization principle), proved by kernel decay away from the point. This is why local regularity hypotheses — Dini conditions, bounded variation near the point, Hölder continuity — suffice, and why Gibbs ringing is a local phenomenon at jumps. Cesàro means at jumps converge to midpoints without overshoot because Fejér kernels are positive.

Gibbs phenomenon has engineering cures with theory behind them: Lanczos sigma factors damp ringing by smoothing kernels, exponential convergence filters restore spectral accuracy near discontinuities in pseudospectral PDE solvers, and jump detection plus filtering restores pointwise accuracy in computed solutions. The phenomenon is kernel localization made visible, and the cures are kernel design.  Fej'er's theorem also yields an alternative Weierstrass approximation proof via trigonometric polynomials, and Jackson kernels improve rates under Lipschitz hypotheses. Summability in $L^p$ follows by Young's convolution inequality from kernel $L^1$ bounds, the Young inequality from the $L^p$ module doing the work.  The contrast between Cesaro summability, almost everywhere convergence, and uniform convergence is the lesson's permanent lesson: mode of convergence is part of any theorem statement, never an afterthought, and hypotheses must name which mode they deliver before applications can rely on them safely.

For practice, students should compute Fourier coefficients of the square wave and verify $L^2$ Parseval numerically in the limit. They should prove Fejér convergence for trigonometric polynomials directly from kernel normalization. Finally, they should locate discontinuities and Gibbs overshoot intervals for the sawtooth function and estimate overshoot ratio.

## Key ideas
- Fejér Cesàro means converge uniformly for continuous functions via positive kernels.
- Dirichlet-Jordan gives pointwise convergence to midpoint values at jumps.
- Gibbs overshoot persists at discontinuities at about 9% of jump size.
- $L^2$ convergence is complete-basis orthogonal expansion; Carleson gives almost-everywhere pointwise for $L^2$.
- Extensions encode boundary conditions: sine series for Dirichlet, cosine for Neumann problems.
