# Complex Numbers and Elementary Functions

Complex analysis studies functions of a complex variable, and it begins with algebra. A complex number is a point $z = x + iy$ with real part $x$, imaginary part $y$, and imaginary unit $i$ satisfying $i^2 = -1$. The modulus $|z| = \sqrt{x^2 + y^2}$ is its distance from the origin, and the argument $\arg z$ is its polar angle. Polar form $z = r e^{i\theta}$ turns multiplication into addition of angles: $|zw| = |z||w|$ and $\arg(zw) = \arg z + \arg w$ modulo $2\pi$.

The exponential function on the complex plane is defined by its power series or by Euler's formula $e^{x + iy} = e^x(\cos y + i \sin y)$. It satisfies the same addition law $e^{z + w} = e^z e^w$ and is periodic with period $2\pi i$: $e^{z + 2\pi i} = e^z$. Euler's identity $e^{i\pi} + 1 = 0$ is the famous special case. Consequently the equation $e^z = 1$ has infinitely many solutions $z = 2k\pi i$, and exponentials in the complex plane are never injective on the whole plane — a first hint that complex analysis trades global simplicity for local rigidity.

Trigonometric functions extend by the same formulas, defined through the exponential. Sine and cosine become entire functions on the whole plane, built from combinations of $e^{iz}$ and $e^{-iz}$, and they keep their familiar addition formulas. But growth changes character: $\sin(iy) = i \sinh y$ grows exponentially along the imaginary axis, so sine is unbounded in every direction at infinity in the plane. Identities like $\cos^2 z + \sin^2 z = 1$ survive because they are algebraic consequences of the exponential definitions, valid for all complex $z$.

Logarithms expose multivaluedness honestly. Since $e^z$ takes every nonzero value infinitely often, a logarithm of $z$ is any $w$ with $e^w = z$, and all such $w$ differ by multiples of $2\pi i$. The principal logarithm $\log z = \ln|z| + i \arg z$ with $\arg z \in (-\pi, \pi]$ is single-valued on the plane slit along the negative real axis, and holomorphic there. Powers $z^a = e^{a \log z}$ inherit a branch choice. Students must internalize that in complex analysis, "the" logarithm does not exist globally; branches are chosen on simply connected domains avoiding the singularity, and formulas are checked branch by branch.

Roots of unity give the algebra a workout. The equation $z^n = 1$ has exactly $n$ solutions $e^{2k\pi i/n}$ for $k = 0, \dots, n-1$, vertices of a regular $n$-gon. Every nonzero complex number has exactly $n$ distinct $n$th roots, equally spaced in angle. The fundamental theorem of algebra — every nonconstant polynomial with complex coefficients has a complex root — is where this module is heading; it will fall out of Liouville's theorem in a later lesson. Note the contrast with real analysis: complex polynomials always factor completely over $\mathbb{C}$.

Limits, continuity, and differentiability in the complex plane use the same epsilon-delta language with complex modulus replacing absolute value. A function $f$ is holomorphic on an open set when it is complex differentiable at every point: the limit $\lim_{h \to 0} \frac{f(z + h) - f(z)}{h}$ exists for $h$ complex tending to zero through all directions. That all-directions requirement is far stronger than real differentiability, and it is the source of every miracle in this subject. The next lesson characterizes holomorphic functions by the Cauchy-Riemann equations.

For practice, students should compute the modulus and a principal argument of $-1 + i\sqrt{3}$, obtaining modulus $2$ and argument $2\pi/3$. They should solve $z^3 = -7$ completely, listing all three roots in polar form. Finally, they should verify $e^{i\pi} + 1 = 0$ from Euler's formula and explain in one sentence why $e^z = 1$ has no single solution the way $\log 1 = 0$ does on the real line.

## Key ideas
- $z = x + iy$ has modulus $|z|$ and argument; polar form makes multiplication add angles.
- $e^{z}$ is $2\pi i$-periodic and satisfies $e^{z + w} = e^z e^w$ everywhere.
- Sine and cosine extend to entire functions but grow exponentially off the real axis.
- Complex logarithms are multivalued; branches live on slit or simply connected domains.
- $z^n = 1$ has $n$ roots at the vertices of a regular n-gon; complex differentiability will force rigidity.
