# Approximation Theory and the FFT

Best approximation in norm, orthogonal polynomials, and fast Fourier transforms are one subject: representing functions efficiently in bases where transforms are cheap. Chebyshev expansions converge exponentially for analytic functions; the FFT evaluates trigonometric polynomials at $n$ roots of unity in $O(n \log n)$ operations. This lesson develops approximation rates and the Cooley-Tukey algorithm.

Weierstrass approximation — polynomials uniformly dense in $C([a,b])$ — quantifies by smoothness: Jackson's theorem gives rates $O(n^{-k})$ for $k$-times differentiable functions from trigonometric or algebraic polynomial best approximation. Bernstein polynomials prove density constructively with slow rates; Chebyshev series achieve near-best rates for analytic functions, coefficients computed by discrete cosine transforms at Chebyshev nodes. Minimax polynomials equioscillate the error by Chebyshev's alternation theorem: equioscillation certifies optimality. Remez exchange computes them iteratively.

Orthogonal polynomials from linear algebra: Legendre for $L^2$ on $[-1, 1]$ with weight one, Chebyshev with weight $(1 - x^2)^{-1/2}$, Hermite for Gaussian weight, Laguerre for half-line — each family tied to a quadrature and a Sturm-Liouville problem. Three-term recurrences evaluate stably (Clenshaw's algorithm for series), avoiding the monomial basis's exponential ill-conditioning. Least squares approximation in discrete norms is projection — Gram matrices, QR — from the solvers lesson, conditioning governed by basis orthogonality.

The discrete Fourier transform $\hat{f}_k = \sum_{n=0}^{N-1} f_n \omega^{-nk}$ with $\omega = e^{2\pi i / N}$ costs $O(N^2)$ naively. Cooley-Tukey factorization for composite $N$ splits even and odd indices recursively: $O(N \log N)$ when $N$ is a power of two, Bluestein for primes. FFT-based convolution, polynomial multiplication via three transforms, spectral PDE solvers, and audio compression all spend this speedup. FFTW and pocketfft are highly tuned implementations; the algorithm's butterfly structure parallelizes across cores and GPUs.

Compressed sensing revisits sampling: sparse signals in a basis are recovered from far fewer samples than Nyquist demands when measurements are incoherent — random sampling matrices, $L^1$ recovery — MRI acceleration being the deployed triumph. Approximation theory's modern form says smoothness or sparsity buys efficiency, in samples as in operations.

Wavelets adapt resolution locally: multiresolution analyses decompose signals by scale and position, $n$-term wavelet approximation achieves rates for piecewise smooth functions that linear methods cannot, and JPEG2000 encodes images in exactly this basis. Matching pursuit and greedy algorithms compute sparse approximations iteratively. The approximation-theoretic moral repeats: structure — smoothness, sparsity, oscillation — decides the basis, and the basis decides the rate.

Fast transforms proliferate by group: FFT on $\mathbb{Z}_N$, Walsh-Hadamard for dyadic groups, spherical harmonics transforms for sphere data in weather models, fast multipole methods accelerating potential evaluations in astrophysics and boundary integrals — $O(n \log n)$ replaces $O(n^2)$ across computational science through hierarchical compression. FFT-based preconditioners diagonalize Toeplitz systems asymptotically: circulant approximations invert convolutions in $O(n \log n)$.

Rounding in FFTs grows like $O(\sqrt{\log N} \cdot u)$ statistically — gentler than naive DFT's $O(N u)$ — one more reason splitting structure wins beyond operation counts. Mixed-radix FFTs handle composite sizes; prime-size Bluestein embeds in convolution; arbitrary-size libraries auto-select. Spectral methods for PDEs — Chebyshev collocation, Fourier pseudospectral — inherit these transforms wholesale, differentiation becoming multiplication in coefficient space exactly as in the Fourier analysis of the functional module.

For practice, students should prove equioscillation optimality for best uniform linear approximation of $|x|$ on $[-1, 1]$ by constants, identifying the alternation points. They should derive the Cooley-Tukey even-odd split for $N = 4$ and count operations against naive DFT. Finally, they should explain why monomial-basis least squares fails in floating point by $n \approx 12$ while Chebyshev-basis least squares remains stable, referencing condition numbers.

## Key ideas
- Jackson rates tie approximation speed to smoothness; Chebyshev series are near-best for analytic functions.
- Alternation certifies minimax optimality; orthogonal polynomial families match weights and intervals.
- Three-term recurrences and Clenshaw evaluate series stably.
- Cooley-Tukey FFT computes DFTs in $O(N \log N)$, powering convolution and spectral methods.
- Sparsity buys sampling efficiency: compressed sensing beats Nyquist for structured signals.
