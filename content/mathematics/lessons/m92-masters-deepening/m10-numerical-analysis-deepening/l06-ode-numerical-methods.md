# Numerical Methods for Ordinary Differential Equations

Integrating $y' = f(t, y)$ numerically trades exact formulas for step-by-step approximation. Explicit Euler has first-order accuracy; Runge-Kutta methods raise order through stage slopes; multistep Adams methods reuse history. Stability — not accuracy — limits step size on stiff problems, and implicit methods with Newton solves answer. This lesson develops local error analysis and stability regions.

One step of explicit Euler $y_{n+1} = y_n + h f(t_n, y_n)$ has local truncation error $O(h^2)$ and global error $O(h)$: accuracy halves with step halving, cost doubles. Midpoint and Heun extrapolate to second order. Classical Runge-Kutta 4 evaluates slopes at four stages — $k_1$ at the start, $k_2, k_3$ at midpoints with half-step estimates, $k_4$ at the endpoint — combining to fourth-order global accuracy, the default workhorse. Embedded pairs like RK45 estimate error from a lower-order companion formula for free, driving adaptive step control: accept, reject, and resize steps to hold local error near tolerance.

Stability governs stiff decay $y' = \lambda y$, $\text{Re } \lambda \ll 0$: explicit methods need $|h \lambda|$ inside a bounded stability region — Euler requires $h |\lambda| < 2$ on the real axis — while the true solution decays in time $1/|\lambda|$, forcing millions of steps for accuracy-irrelevant stability. Implicit Euler and trapezoid are A-stable: stable for all $h$ with $\text{Re } \lambda < 0$, at the cost of nonlinear solves per step. Backward differentiation formulas — BDF2 and variable-order BDF in production codes like CVODE — balance order and stability for stiff systems. Rosenbrock methods linearly implicitize stages for mildly stiff problems.

Systems couple everything: Jacobians $f_y$ drive implicit solves, sparsity patterns drive linear algebra, error weights per component drive step acceptance. Dense output interpolates for event location — root-finding on solution components to detect threshold crossings. Chaotic systems amplify errors exponentially with Lyapunov exponents, putting horizons on predictability regardless of method: weather prediction to about two weeks is this lesson's stability theory at planetary scale.

Exponential integrators treat stiff linear parts exactly: split $y' = Ly + N(y)$ with $Ly$ stiff linear and $N$ nonlinear, propagate $e^{hL}$ analytically and $N$ explicitly — lawson's method, exponential Rosenbrock schemes, and Lawson-type Runge-Kutta dominate diffusion and Schrödinger simulations where $L$ is diagonal in Fourier space. Spectral deferred correction iterates collocation solutions to arbitrary order, one sweep at a time.

Delay and neutral equations, differential-algebraic equations, and stochastic differentials each spawn solver families: Radau IIA collocation handles DAEs index by index; stochastic Runge-Kutta methods track strong and weak convergence orders for SDEs driven by Brownian increments from the probability module. Event detection and dense output turn steppers into hybrid-system simulators — circuit breaks, gear shifts, threshold neurons. Accuracy control via error-per-unit-step versus error-per-step conventions changes step acceptance measurably; both are defensible, mixing them is not.

Validation culture matters as much as order theory: convergence studies on manufactured solutions with known answers, residual and conservation checks in production runs, and step-size tolerance proportionalities tested empirically because asymptotic regimes arrive late. Hairer's test sets codified stiff and nonstiff benchmarks; modern solver selection is empirical as much as theoretical — match method family to stiffness, sparsity, and tolerance regime, then verify.

For practice, students should verify Euler's global $O(h)$ error on $y' = y$ by explicit error recursion, and RK4's local $O(h^5)$ by Taylor matching. They should compute stability limits for explicit Euler and RK4 on $y' = -1000 y$ and state the step counts for $t \in [0, 1]$ at each. Finally, they should implement in analysis an adaptive step rule doubling and halving $h$ based on estimated local error per unit step, describing the controller.

## Key ideas
- Euler is first order; RK4 is fourth order with embedded error pairs for adaptivity.
- Local truncation error per step compounds to global order one less.
- Stiff decay forces explicit step restrictions $|h\lambda|$ bounded; implicit A-stable methods lift them.
- BDF multistep methods dominate production stiff solvers; Rosenbrock linearizes stages.
- Chaos caps predictability: Lyapunov exponents grow any method's error exponentially.
