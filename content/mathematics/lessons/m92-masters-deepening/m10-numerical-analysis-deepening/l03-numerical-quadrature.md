# Numerical Quadrature

Integrating numerically means approximating $\int_a^b f$ by weighted sums $\sum w_i f(x_i)$ exact for polynomials up to some degree. Newton-Cotes rules — trapezoid, Simpson — use equispaced nodes; Gaussian quadrature chooses optimal nodes for degree $2n - 1$ exactness with $n$ points. This lesson derives error terms and adaptive strategies.

Trapezoid on $n$ subintervals has error $-\frac{(b - a) h^2}{12} f''(\xi)$; Simpson's rule $\frac{h}{3}[f_0 + 4 f_1 + 2 f_2 + \cdots + f_n]$ has error $O(h^4)$ with $f^{(4)}$. Composite rules refine $h$ globally; Richardson extrapolation accelerates convergence by combining grids, Romberg integration being trapezoid-plus-extrapolation to high order for smooth integrands. Endpoint singularities degrade all of them until graded meshes or variable transformations restore rates.

Gaussian quadrature is optimal: nodes at zeros of Legendre polynomials on $[-1, 1]$ (mapped to $[a, b]$) integrate polynomials through degree $2n - 1$ exactly with $n$ evaluations. Gauss-Kronrod pairs embed error estimates by adding nodes. tanh-sinh (double exponential) quadrature handles endpoint singularities and infinite intervals by exponential variable change clustering points doubly exponentially — the professional's robust default for hard integrals. Monte Carlo quadrature estimates high-dimensional integrals at $O(n^{-1/2})$ dimension-free rates, the only survivor when dimensions explode.

Adaptive quadrature subdivides where error estimates disagree, recursively, until tolerance met: the algorithm inside every serious numerical library. Improper integrals on infinite intervals split at infinity transforming variables; oscillatory integrals $\int f(x) e^{i \omega x} dx$ for large $\omega$ need Filon or asymptotic methods, stationary phase points dominating where naive sampling fails entirely.

Roundoff caps quadrature accuracy the way truncation drives it down: sums of $n$ terms accumulate rounding $O(n u)$ naively or $O(\log n \cdot u)$ pairwise, so extreme refinement eventually worsens results — optimal $n$ balances truncation against rounding, a general phenomenon in every method of this module. Compensated summation and extended accumulators push the wall outward. For periodic integrands the trapezoid rule is spectrally accurate — error decays faster than any power for smooth periodic functions, Fourier coefficients decaying superalgebraically — the trapezoidal rule on the circle being the DFT in disguise from the FFT lesson.

Multidimensional quadrature multiplies difficulties: tensor-product Gauss rules cost $n^d$ evaluations, sparse grids (Smolyak) recover much accuracy at polylogarithmic overhead for mixed smoothness, quasi-Monte Carlo low-discrepancy sequences achieve $O((\log n)^d / n)$ for bounded-variation integrands in moderate dimensions. Bayesian quadrature treats integrands as Gaussian processes and integrates posteriors, error bars included. The professional question is never just accuracy: it is accuracy per evaluation for this integrand's structure, and the methods above are the menu.

Infinite intervals transform by substitution or truncation with tail bounds: Gauss-Laguerre quadrature integrates against $e^{-x}$ weights on $[0, \infty)$ with Laguerre polynomial nodes, Gauss-Hermite likewise on the line — weighted Gaussian rules for the classical orthogonal families from the approximation lessons. Doubly-infinite and oscillatory cases layer transformations before rules.

Error estimation remains the softer science: embedded pairs, refinement comparisons, and extrapolation differences all estimate rather than bound. Interval quadrature encloses rigorously where needed. The adaptive algorithms in QUADPACK and their successors encode decades of failure-driven heuristics.

For practice, students should derive Simpson's rule by integrating the quadratic interpolant on three equispaced nodes and verify exactness degree three. They should compute $\int_0^1 e^{-x^2} dx$ by 2-point and 3-point Gauss-Legendre rules and compare errors against a refined reference. Finally, they should design a tanh-sinh transformation for $\int_0^1 x^{-1/2} dx$ and explain why endpoint clustering restores convergence.

## Key ideas
- Newton-Cotes: trapezoid $O(h^2)$, Simpson $O(h^4)$, Romberg extrapolation accelerates.
- Gaussian quadrature: Legendre zeros give degree $2n-1$ exactness with $n$ points.
- Gauss-Kronrod pairs estimate error; adaptive subdivision spends evaluations where needed.
- Tanh-sinh handles endpoint singularities; Monte Carlo survives high dimensions at $n^{-1/2}$.
- Oscillatory integrals need Filon or asymptotic methods at large frequencies.
