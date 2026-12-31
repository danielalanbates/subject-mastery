# Holomorphic Functions and Cauchy-Riemann Equations

A function $f(z) = u(x, y) + i v(x, y)$ built from real functions $u$ and $v$ is complex differentiable at a point exactly when $u$ and $v$ satisfy a coupled pair of partial differential equations. Those are the Cauchy-Riemann equations, and they are the working characterization of holomorphicity used in every computation.

Write $f(x + iy) = u(x,y) + i v(x,y)$. For the complex derivative to exist, the directional derivatives along the real and imaginary axes must agree with a single complex number $f'(z)$. Comparing the difference quotient along $h$ real and along $h$ imaginary gives the Cauchy-Riemann equations:

$$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}.$$

When $u$ and $v$ have continuous first partial derivatives, these equations are also sufficient: $f$ is holomorphic at the point with $f'(z) = u_x + i v_x$. In Wirtinger shorthand, holomorphicity is the vanishing of $\frac{\partial f}{\partial \bar{z}}$, the derivative with respect to the conjugate variable. The equations say that the real Jacobian of $f$ as a map $\mathbb{R}^2 \to \mathbb{R}^2$ is a rotation composed with a scaling — multiplication by a complex number — which is why holomorphic maps preserve angles and orientation.

Polynomials in $z$ with complex coefficients are holomorphic everywhere, as differentiation is termwise. The exponential, sine, and cosine are holomorphic on the whole plane. Rational functions are holomorphic away from their poles, the zeros of the denominator. By contrast, $\bar{z}$, $|z|^2$, and $z^{1/2}$ as a globally defined single-valued function are not holomorphic: the conjugate fails Cauchy-Riemann outright, since $u = x$, $v = -y$ gives $u_x = 1 \neq -1 = v_y$. Real-valued holomorphic functions are constant on connected open sets, because $v \equiv 0$ forces $u_x = u_y = 0$ by the equations — a rigidity with no real analogue.

Holomorphic functions are infinitely differentiable, a theorem far stronger than real analysis allows. Differentiability once implies all higher derivatives exist, proved via the Cauchy integral formula in two lessons. Power series with complex coefficients converge in disks and define holomorphic functions inside. The identity theorem is the uniqueness engine: if two holomorphic functions on a connected open set agree on a set with a limit point inside the set, they agree everywhere. Merely knowing values on a sequence converging inside the domain determines the function on the whole domain. Real analytic functions share a version of this, but real differentiable functions emphatically do not.

Singularities classify the failures of holomorphicity. A point is a removable singularity when $f$ is holomorphic in a punctured neighborhood and bounded near the point; the function extends holomorphically across it. A pole of order $m$ is a point where $(z - z_0)^m f(z)$ extends holomorphically and nonvanishingly — equivalently $|f(z)| \to \infty$ at a controlled polynomial rate. An essential singularity is neither: near it, $f$ behaves as wildly as Casorati-Weierstrass and Picard theorems describe. The function $e^{1/z}$ has an essential singularity at zero; $\frac{\sin z}{z}$ has a removable one with value $1$ at zero after extension.

For practice, students should verify Cauchy-Riemann for $f(z) = z^2$ by computing $u = x^2 - y^2$, $v = 2xy$ and checking the equations, then confirm $f'(z) = 2z$. They should show $f(z) = \bar{z}$ fails the equations at every point. Finally, they should classify the singularity at zero of $f(z) = \frac{e^z - 1}{z}$ and give the extended value, and of $g(z) = \frac{1}{z^2}$ and its pole order.

## Key ideas
- Cauchy-Riemann: $u_x = v_y$ and $u_y = -v_x$ characterize complex differentiability for smooth real parts.
- Holomorphic maps are locally rotations with scaling: they preserve angles and orientation.
- Once holomorphic, always infinitely differentiable; the identity theorem gives rigid uniqueness.
- Real-valued holomorphic functions on connected open sets are constant.
- Singularities are removable, poles of finite order, or essential, by growth behavior.
