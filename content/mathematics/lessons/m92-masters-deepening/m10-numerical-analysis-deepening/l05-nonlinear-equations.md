# Solving Nonlinear Equations

Root-finding for $f(x) = 0$ ranges from bracketed bisection through secant extrapolation to Newton's quadratic convergence and fixed-point iteration with contraction theory. Systems generalize to multivariate Newton with Jacobians. This lesson develops the methods, their convergence orders, and globalization strategies.

Bisection halves a sign-changing bracket: guaranteed linear convergence with rate one half, $n$ steps buying $n$ binary digits, robustness unmatched and speed mediocre. False position interpolates endpoints linearly keeping brackets. Secant iterates $x_{n+1} = x_n - f(x_n) \frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$ with superlinear order the golden ratio $\varphi \approx 1.618$, no derivatives needed, convergence fragile without safeguards. Newton $x_{n+1} = x_n - f(x_n)/f'(x_n)$ is quadratic near simple roots — error squares each step — and diverges from poor starts, cycles on contrived functions, and crawls at multiple roots unless multiplicity-corrected or accelerated by Aitken $\Delta^2$.

Fixed-point iteration $x = g(x)$ converges linearly when $|g'| \leq L < 1$ on an interval mapping into itself, by Banach contraction from the topology module; error bounds follow from $L$. Steffensen's method accelerates fixed points to quadratic without derivatives. Broyden methods generalize secant to systems with rank-one Jacobian updates; Anderson acceleration extrapolates fixed-point sequences in modern solvers.

Globalization makes local methods production-grade: bracketed Newton (keep a sign change, bisect when Newton exits), line-search damping on $|\!f\!|$ decrease, homotopy continuation deforming easy problems into hard ones. Systems $F(x) = 0$ in $\mathbb{R}^n$ use Newton with Jacobian solves — line-search plus $LU$ or iterative inner solves — the engine inside nonlinear PDE solvers and optimization KKT systems. Multipoint evaluations and parallel root-finding with Durand-Kerner for all polynomial roots simultaneously complete the toolbox.

Homotopy continuation deserves emphasis as the global method of last resort: deform $F(x) = 0$ from a start system with known solutions through a parameter path, tracking solution curves with predictor-corrector steps in $(x, t)$ jointly. Bézout counts bound total complex solutions for polynomial systems; numerical algebraic geometry software enumerates them all with monodromy loops permuting solutions around branch points. Chemical reaction networks, kinematics inverse problems, and power-flow equations are its applications.

Systems structure matters: sparse Jacobians change Newton linear algebra (the solvers lesson again), banded and arrowhead patterns from discretized PDEs. Inexact Newton solves linear systems to forcing-term tolerances proportional to current nonlinear residual — Eisenstat-Walker — balancing inner Krylov iterations against outer progress, the standard architecture inside production PDE codes. Finite-difference Jacobians cost $n$ evaluations; automatic differentiation supplies exact Jacobians at small multiples of function cost, and quasi-Newton Broyden updates interpolate when even that is dear.

Convergence theory quantifies orders via error constants: Newton error $e_{n+1} \approx \frac{f''(\xi)}{2 f'(x^*)} e_n^2$ at simple roots; multiple roots degrade to linear with factor $(m - 1)/m$ unless multiplicity-aware modifications restore quadratic rates. Ostrowski's efficiency index weighs order against evaluations per step, multipart evaluations and simultaneous methods competing — Durand-Kerner for polynomial roots, Traub's family for single roots. Stopping criteria deserve care: step size, residual, and forward error are three different numbers, and robust codes check combinations scaled to problem conditioning from the error-analysis lesson.

For practice, students should run Newton by hand-analytically on $x^2 - 2$ from $x_0 = 1$, verifying quadratic error squaring, and on $x^3 - 2x + 2$ exhibiting the classic 2-cycle from $x_0 = 0$. They should prove bisection's error bound $(b - a) / 2^n$ and compute iterations for $10^{-12}$ accuracy. Finally, they should apply secant to $e^x = 3$ and estimate its order empirically from three iterates via log ratios.

## Key ideas
- Bisection halves a bracket every step; the secant method converges faster than linearly without needing derivatives.
- Newton: quadratic near simple roots, fragile globally; multiplicity and damping repairs.
- Fixed-point iteration converges under contraction $|g'| < 1$ with explicit error bounds.
- Bracketed and line-search globalizations make Newton production-safe; Broyden updates Jacobians cheaply.
- Systems inherit Newton with Jacobian solves; polynomial roots go parallel via Durand-Kerner.
