# First-Order Differential Equations

A first-order equation $y' = f(x, y)$ asks for curves whose slope at each point is prescribed. Separable equations split variables; linear equations $y' + P(x) y = Q(x)$ solve by integrating factors; exact equations are gradients in disguise. This lesson builds the three classical methods and the geometry of direction fields.

Separable equations $y' = g(x) h(y)$ rearrange to $\frac{dy}{h(y)} = g(x) dx$ and integrate both sides — with care at zeros of $h$, which are equilibrium solutions that separation can lose. The logistic equation $y' = ry(1 - y/K)$ separates to the sigmoid solution family, equilibria at $0$ and $K$ with stability read from the sign of $h$ between them. Direction fields plot slope segments $f(x, y)$ on a grid; solution curves thread them, equilibria are horizontal lines of zero slope when they occur. Qualitative reading — concavity from slope changes, asymptotes, monotonicity intervals — often answers modeling questions before any formula.

Linear equations solve by the integrating factor $\mu(x) = \exp\left(\int P(x) dx\right)$: multiplying through makes the left side $\frac{d}{dx}[\mu y]$, integrate, divide. Bernoulli equations $y' + P y = Q y^n$ linearize under $u = y^{1-n}$. Exact equations $M(x, y) + N(x, y) y' = 0$ with $M_y = N_x$ on a rectangle are the differential of a potential $F$ with $F_x = M$, $F_y = N$, solutions given by $F(x, y) = C$ level sets. Integrating factors exist non-constructively in the plane; the rectangle condition is what the fundamental theorem for line integrals needs.

Reduction of order and substitution extend reach: equations homogeneous in the sense $y' = F(y/x)$ submit to $v = y/x$; equations missing $y$ submit to $p = y'$; equations missing $x$ submit to $p(y) = y'$ with $y'' = p \, dp/dy$. Singular solutions — envelopes of general solution families not obtainable by specializing constants — arise in Clairaut equations $y = x y' + \phi(y')$ and signal genuine geometry, the evolute and caustics of optics.

Modeling fluency matters as much as methods: exponential decay and growth, Newton cooling $y' = -k(y - T_{\text{env}})$, mixing tanks, drug dosing with clearance, radioactive chains. Each is linear or separable with constants read off the physics; the professional skill is translating words into $f(x, y)$ and initial conditions, then checking units and equilibria before computing.

Direction-field literacy is a modeling skill in itself. Isoclines — curves where the slope equals a constant $c$, given by $f(x, y) = c$ — organize the field before any solution exists: for autonomous equations $y' = f(y)$ the isoclines are horizontal lines and equilibria partition the axis into sign-constant bands, so stability is read by arrows pointing toward or away from equilibria. For equations with explicit $x$-dependence, shifting and scaling symmetries reduce families: if $f$ depends only on $y - mx$, particular solutions are lines; if $f$ is homogeneous of degree zero, rays suffice. These reductions are the qualitative face of Lie symmetry methods, which classify equations by transformation groups and systematically produce the textbook substitutions.

Singularities of the direction field deserve equal attention. Where $f$ blows up — vertical slopes — solutions may have vertical tangents, cusps, or fail to exist as functions $y(x)$ while existing as curves parametrized by arc length. The general theory parametrizes solution curves by $x(t), y(t)$ with $\dot{x} = 1/\phi$, $\dot{y} = f/\phi$ for any nonvanishing $\phi$, converting implicit geometry to parametric flow. Envelope solutions, where families fold, are caustics in optics and shocks in conservation laws; the distinction between general solutions from separation constants and singular envelopes is exactly the distinction between foliations and their focal sets.

For practice, students should solve $y' = xy^2$ with $y(0) = 1$ by separation and find where the solution blows up. They should solve $y' + 2y = e^{-x}$ by integrating factor with $y(0) = 0$. Finally, they should verify exactness of $(2xy + 1) + (x^2 + 2y) y' = 0$, find the potential, and sketch two solution curves as level sets.

## Key ideas
- Separable equations split and integrate; equilibria at zeros of $h$ need separate checking.
- Linear equations solve by integrating factors $\mu = e^{\int P}$.
- Exact equations on rectangles are potentials: $F_x = M$, $F_y = N$, solutions are level sets.
- Homogeneous and missing-variable equations reduce by standard substitutions.
- Direction fields and equilibria give qualitative answers before formulas do.
