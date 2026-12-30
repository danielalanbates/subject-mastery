# Monotone, Fatou, and Dominated Convergence

The construction of the integral was built so that limits and integrals interact well. This lesson proves the three convergence theorems that carry the load in all of analysis. They differ in their hypotheses: monotone convergence assumes an increasing sequence, Fatou assumes nothing but nonnegativity and gives an inequality, and dominated convergence pays for an equality with a dominating integrable function.

The monotone convergence theorem states that if $f_n \geq 0$ are measurable and $f_n$ increases pointwise to $f$, then

$$\int f_n \, d\mu \longrightarrow \int f \, d\mu.$$

The proof is short because the definition of the integral does the work. Fix a simple function $\varphi \leq f$ with $\varphi \geq 0$. Since $f_n$ increases to $f$, eventually $f_n$ exceeds $c\varphi$ for any constant $c < 1$, on the set where $\varphi$ is positive. Integrating gives $\liminf \int f_n \geq c \int \varphi$. Letting $c \to 1$ and then taking the supremum over all such $\varphi$ yields $\liminf \int f_n \geq \int f$. Monotonicity gives the reverse inequality $\int f_n \leq \int f$ for every $n$, and the theorem follows. Notice what made it work: the integral of a nonnegative function is a supremum over simple minorants, and increasing sequences eventually capture every minorant proportionally.

Fatou's lemma drops monotonicity and keeps nonnegativity: for measurable $f_n \geq 0$,

$$\int \liminf_n f_n \, d\mu \leq \liminf_n \int f_n \, d\mu.$$

The mass can escape in the limit, but it cannot appear from nowhere. The proof applies monotone convergence to the increasing sequence $g_n = \inf_{k \geq n} f_k$, which rises to $\liminf f_n$, and uses $g_n \leq f_k$ for all $k \geq n$ to bound $\int g_n \leq \inf_{k \geq n} \int f_k$. A standard example shows the inequality can be strict: on $[0,1]$ with Lebesgue measure, let $f_n$ be $n$ times the indicator of $(0, 1/n)$. Each $f_n$ integrates to one, but $f_n(x) \to 0$ for every $x > 0$, so the limit function is zero almost everywhere and integrates to zero. The mass concentrates at a point and vanishes from every fixed location.

Dominated convergence restores equality under a domination hypothesis. If $f_n$ are measurable, converge pointwise almost everywhere to $f$, and there is an integrable function $g$ with $|f_n| \leq g$ for all $n$, then $f$ is integrable and

$$\int f_n \, d\mu \longrightarrow \int f \, d\mu.$$

The proof applies Fatou twice. First to $g - f_n$ and $g + f_n$ for real functions, or to $g - |f_n - f|$ in the complex case after reducing to real and imaginary parts. Fatou's inequality in each application becomes a reverse inequality for the integrals of $f_n$, and together they force convergence. The dominating function is the price of preventing mass from escaping either to infinity, as in the concentration example, or off to infinity in space, as with bumps sliding rightward along the line.

The three theorems form a decision procedure. If a sequence is monotone and nonnegative, use monotone convergence and take limits freely. If a sequence is nonnegative but wild, use Fatou to get a one-sided bound, which often suffices for finiteness proofs. If a sequence is dominated, use dominated convergence and pass the limit inside. In applications to Fourier series, probability, and partial differential equations, almost every interchange of limit and integral is one of these three moves.

A useful corollary is continuity of the integral as a function of a parameter. If $f_t$ depends measurably on $t$ and is dominated locally in $t$, then $t \mapsto \int f_t \, d\mu$ is continuous. The characteristic function computation is the model: differentiating under the integral sign is dominated convergence applied to difference quotients. Students should keep this application in view; it is the form in which dominated convergence first earns money outside measure theory courses.

For practice, students should verify the concentration example in full detail, including measurability of each $f_n$ and the pointwise limit computation. They should apply Fatou to show that a pointwise limit of probability densities on $\mathbb{R}$ is a sub-density, integrating to at most one, and explain where the missing mass went. Finally, they should prove that if $f_n$ increases to $f$ and each $f_n$ is integrable with $\int f_n \leq M$, then $f$ is integrable, as a direct corollary of monotone convergence.

## Key ideas
- Monotone convergence: increasing nonnegative sequences pass limits through the integral.
- Fatou's lemma: $\int \liminf f_n \leq \liminf \int f_n$ for nonnegative measurable functions; mass can escape but not appear.
- Dominated convergence: pointwise convergence plus an integrable majorant gives equality of limits.
- The dominating function prevents both concentration escape and escape to infinity.
- Differentiation under the integral sign is dominated convergence applied to difference quotients.
