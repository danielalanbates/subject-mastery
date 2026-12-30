# Laplace Transform Methods

The Laplace transform $\mathcal{L}\{f\}(s) = \int_0^{\infty} e^{-st} f(t) \, dt$ converts linear constant-coefficient equations with initial conditions into algebra. Differentiation becomes multiplication by $s$ minus initial values; convolution becomes product. This lesson builds the transform table essentials, inversion by partial fractions, and delta-function forcing.

Convergence needs exponential order: $|f(t)| \leq M e^{ct}$ gives convergence for $s > c$. Key pairs: $\mathcal{L}\{1\} = 1/s$, $\mathcal{L}\{e^{at}\} = 1/(s - a)$, $\mathcal{L}\{\sin \omega t\} = \omega / (s^2 + \omega^2)$, $\mathcal{L}\{t^n\} = n! / s^{n+1}$. Differentiation: $\mathcal{L}\{f'\} = s F(s) - f(0)$, $\mathcal{L}\{f''\} = s^2 F(s) - s f(0) - f'(0)$. Shifts: $e^{at} f(t)$ shifts $s \mapsto s - a$; delayed functions $f(t - a) u(t - a)$ multiply by $e^{-as}$, $u$ the unit step. Convolution theorem: $\mathcal{L}\{f * g\} = F(s) G(s)$. Inversion goes through partial fractions and table lookup, including Heaviside expansions for step forcing.

Delta forcing $\delta(t - t_0)$ is the ideal impulse: $\mathcal{L}\{\delta\} = 1$, and equation solutions jump through kicks. The Green's function of a linear operator is the impulse response, and Duhamel superposition solves arbitrary forcing by convolution with $G$. Transfer functions $H(s) = Y(s) / F(s)$ organize engineering: poles are modes, zeros are cancellations, Bode plots read frequency response from $|H(i\omega)|$. The final value theorem reads $t \to \infty$ limits from $s \to 0$ behavior when limits exist.

Bilateral Laplace transforms and Fourier transforms are relatives: Fourier is Laplace on the imaginary axis, $s = i\omega$, for $L^1$ functions. Bromwich inversion contours connect to complex analysis residues — poles of $F(s)$ give modes $e^{p_k t}$ with amplitudes from residues, the partial fractions made analytic. Z-transforms discretize everything for digital control.

Operational calculus extends beyond ODEs: transfer functions of infinite-dimensional systems, heat equations, and delay equations all transform to algebra in $s$, with branch cuts replacing poles for distributed systems. Inversion by contour deformation — Bromwich integrals collapsed onto singularities — unifies residues, branch cuts, and saddle points as one complex-analytic method, the Tauberian theorems reading long-time behavior from $s \to 0$ singularities: a pole at zero gives constants, a branch point gives power-law decay tails. Electrical engineers meet the same objects as impedance and admittance; control theorists as Bode and Nyquist criteria, stability read from Nyquist plot encirclements of $-1$.

Discontinuities and impulses need distribution care: $\delta'$ derivatives of delta, step responses differentiating to impulses, Green's functions satisfying jump conditions $[y'] = 1$ across the source. Periodic forcing expands in Fourier series whose transforms are line spectra — sums of deltas on the imaginary axis — sampled-data systems Z-transform exactly. The transform method's boundary is nonlinearity: superposition fails, and perturbation or numerical methods take over, which is why this lesson's scope is honestly stated as linear constant-coefficient theory.

Initial-value versus boundary-value thinking distinguishes transforms from eigenfunction expansions: Laplace handles causal initial data on half-lines, while Sturm-Liouville expansions handle spatial boundary conditions on bounded domains. Hybrid problems — heat on a bounded interval with time-dependent forcing — use both, Laplace in time and sine series in space, each transform doing the half of the problem it diagonalizes.

For practice, students should solve $y'' + 3y' + 2y = \delta(t)$, $y(0) = y'(0) = 0$, by transforming, inverting by partial fractions, and verifying the impulse response. They should solve $y' + y = u(t - 1)$ with $y(0) = 0$ using the shift theorem, describing the response before and after the step. Finally, they should compute the transfer function of the damped oscillator $y'' + 2\zeta y' + y = f$ and identify resonance by its poles.

## Key ideas
- Laplace converts differentiation to multiplication and convolution to products, initial conditions included.
- Shifts encode exponentials and delays; partial fractions invert rational transforms.
- Delta impulses and Green's functions solve arbitrary forcing by superposition.
- Transfer functions place poles as modes; inversion residues recover time-domain responses.
- Fourier is the imaginary-axis restriction; Z-transform discretizes the theory.
