# The Fourier Transform in $L^1$ and $L^2$

For $f \in L^1(\mathbb{R}^n)$, $\hat{f}(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} dx$ is bounded uniformly continuous and vanishes at infinity (Riemann-Lebesgue). Convolution becomes multiplication. Plancherel extends the transform to a unitary on $L^2$. This lesson proves Riemann-Lebesgue, develops inversion, and connects to the Hilbert-space Fourier theory of the functional module.

Riemann-Lebesgue: $\hat{f}(\xi) \to 0$ as $|\xi| \to \infty$. Proof: step functions are dense in $L^1$; for an interval indicator, $\hat{f}$ is a sinc-type explicit decaying like $1/|\xi|$; uniform approximation in $L^1$ gives uniform convergence of transforms since $|\hat{f}(\xi)| \leq \| f \|_1$, preserving decay in limit. Continuity of $\hat{f}$ follows by dominated convergence. Convolution theorem $\widehat{f * g} = \hat{f} \hat{g}$ for $f, g \in L^1$ by Fubini. Inversion: if $f, \hat{f} \in L^1$, then $f(x) = \int \hat{f}(\xi) e^{2\pi i x \cdot \xi} d\xi$ almost everywhere — proved by Gaussian approximate identities: convolve with $e^{-\pi |x|^2 / \varepsilon}$-type kernels, use Fourier inversion on Gaussians exactly computable by completing squares in complex analysis tradition, let $\varepsilon \to 0$ with $L^1$ continuity of translation.

Plancherel identity $\int |\hat{f}|^2 = \int |f|^2$ for $f \in L^1 \cap L^2$ by approximating $f$ with nice functions and polarization: inner products $\langle \hat{f}, \hat{g} \rangle = \langle f, g \rangle$ extend by density to unitary $L^2 \to L^2$ with inverse given by reflected transform $\hat{f}(-\xi)$... inverse is $\xi \mapsto \hat{f}(-\xi)$ under this normalization. Multipliers characterize Sobolev spaces: $H^s$ norms equivalent to weighted $L^2$ norms of $(1 + |\xi|^2)^{s/2} \hat{f}$.

Uncertainty principles bound concentration: a nonzero function and its Fourier transform cannot both be compactly supported (analyticity from Paley-Wiener: compact support in time makes $\hat{f}$ entire, vanishing on sets forces zero), Hardy uncertainty $\| f \| $ decay rates constrain Gaussian products. Sampling theorem: bandlimited functions determined by samples at Nyquist rate, sinc interpolation — the bridge to the numerical module's FFT.

Approximate identities unify the proofs: Gaussian kernels, Fejér means on the torus, Poisson kernels for the disk — each an $L^1$ family concentrating at zero with transforms converging to one pointwise, dominated convergence doing the rest. Tauberian theorems read asymptotics of averages from transform singularities: Hardy-Littlewood-Karamata relating power series growth to integral averages, Wiener's theorem characterizing Fourier series of measures with nonvanishing transforms as invertible in convolution algebras.

Restriction theory asks where $\hat{f}$ lives for structured $f$: Fourier restriction to curves and surfaces gains integrability over hypersurfaces, Stein-Tomas theorem the model case, decoupling inequalities of Bourgain-Demeter-Guth the modern sharp forms in harmonic analysis and number theory. Paley-Wiener characterizes compactly supported transforms as entire functions of exponential type — complex analysis governing $L^2$ support dichotomies, uncertainty made analytic. The Fourier transform is measure theory's most computational unitary.

Schwartz-space pedagogy closes the circle: $\mathcal{S}(\mathbb{R}^n)$ is Fourier-invariant, tempered distributions extend the transform by duality $\langle \hat{T}, \varphi \rangle = \langle T, \hat{\varphi} \rangle$, and every tempered distribution has a transform — polynomial and exponential growths all admitted, derivatives of delta becoming monomials and monomials becoming derivatives of delta in return.  Frequency-domain reasoning about smoothing, dispersion, and sampling all flows from the formulas proved in this lesson.

For practice, students should prove Riemann-Lebesgue for interval indicators by direct integration, then density extension. They should verify convolution-multiplication by Fubini on $L^1$ functions. Finally, they should prove Plancherel for Schwartz functions using Gaussian regularization and identify the unitary inverse formula.

## Key ideas
- $L^1$ Fourier transforms are bounded, continuous, vanishing at infinity (Riemann-Lebesgue).
- Convolution becomes multiplication by Fubini; inversion holds when both sides are integrable.
- Plancherel: $L^2$ isometry extends to a unitary isomorphism by density.
- Sobolev norms are weighted $L^2$ norms on the frequency side.
- Uncertainty principles and sampling theory bound joint time-frequency concentration.
