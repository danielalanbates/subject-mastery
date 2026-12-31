# Derivatives and the Mean Value Theorem

The derivative measures instantaneous rate of change. When $f$ is defined near $a$, the derivative at $a$ is the limit of difference quotients as $h$ tends to zero:

$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}.$$

When this limit exists, $f$ is differentiable at $a$. Geometrically it is the slope of the tangent line, the best linear approximation: $f(a + h) \approx f(a) + f'(a) h$ with error $o(h)$, negligible compared to $h$ itself. Differentiability implies continuity, but not conversely: $|x|$ is continuous at zero and differentiable everywhere except zero, where left and right slopes disagree.

Rules for computing derivatives follow from limit algebra. Sums, products, and quotients differentiate by the product rule $\frac{d}{dx}[f g] = f' g + f g'$ and quotient rule. The chain rule handles compositions:

$$\frac{d}{dx} f(g(x)) = f'(g(x)) \cdot g'(x).$$

Inverse functions differentiate by reciprocals: if $g$ is the inverse of a differentiable $f$ at a point where $f' \neq 0$, then $g'(y) = \frac{1}{f'(x)}$ where $y = f(x)$. Implicit differentiation applies the chain rule to equations. The elementary derivatives — powers, exponentials, logarithms, trigonometric functions and their inverses — are computed once and tabulated; everything else is built from them by these rules.

The mean value theorem is the crown of differential calculus. If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, there exists a point $c$ in the open interval such that

$$f'(c) = \frac{f(b) - f(a)}{b - a}.$$

Somewhere the tangent is exactly parallel to the secant. The proof applies the extreme value theorem to an auxiliary function that subtracts the secant line: the auxiliary function vanishes at both endpoints, attains an extremum inside unless constant, and Fermat's theorem says the derivative vanishes at an interior extremum. Rolle's theorem is the special case $f(a) = f(b)$, promising a critical point inside.

Corollaries cascade. If $f' = 0$ everywhere on an interval, $f$ is constant there. If $f' > 0$ everywhere, $f$ is strictly increasing. Monotonicity tests via sign of derivative, concavity tests via the second derivative, and local extrema occur at critical points where the derivative vanishes, classified by the second derivative test when it is nonzero. The mean value theorem also bounds derivatives: $|f(x) - f(y)| \leq M |x - y|$ when $|f'| \leq M$ everywhere, the Lipschitz estimate that underlies existence and uniqueness theory for differential equations.

Higher derivatives iterate the notion. The second derivative $f''$ describes concavity and curvature effects; Taylor's theorem with remainder quantifies approximation by polynomials: for $f$ sufficiently smooth,

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k + R_n(x), \qquad R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!} (x - a)^{n+1}$$

for some $\xi$ between $a$ and $x$, by the Lagrange form of the remainder, itself a mean value theorem application. Letting $n \to \infty$ when the remainder tends to zero gives Taylor series, whose convergence questions belong to the power series lesson. L'Hôpital's rule, mentioned in the continuity lesson, is likewise a corollary of the Cauchy mean value theorem applied to numerator and denominator separately.

A cautionary example keeps theory honest. The function $f(x) = x^2 \sin(1/x)$ for $x \neq 0$ and $f(0) = 0$ is differentiable everywhere, including at zero where $f'(0) = 0$ by the squeeze theorem, yet its derivative is discontinuous at zero. Differentiability of $f$ does not imply continuity of $f'$. Darboux's theorem adds that derivatives nonetheless have the intermediate value property, a strictly weaker regularity than continuity.

For practice, students should prove the derivative of $x^2$ from the limit definition, computing the difference quotient $2a + h$ and letting $h \to 0$. They should verify Rolle's theorem hypotheses fail instructively for $f(x) = \tan x$ on $[0, \pi]$. Finally, they should use the mean value theorem to prove $|\sin x - \sin y| \leq |x - y|$ for all real $x, y$, by bounding the derivative of sine between $-1$ and $1$.

## Key ideas
- $f'(a)$ is the limit of difference quotients; it is the best linear approximation slope.
- Differentiable implies continuous, not conversely; $|x|$ at zero is the standard counterexample.
- Product, quotient, chain, and inverse rules compute derivatives of built functions.
- Mean value theorem: some $c$ has $f'(c)$ equal to the secant slope; Rolle and all monotonicity tests follow.
- Taylor's theorem quantifies polynomial approximation with an explicit remainder.
