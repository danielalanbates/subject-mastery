# Linear Systems and the Matrix Exponential

Linear systems $\mathbf{x}' = A \mathbf{x}$ with constant matrix $A$ are solved completely by spectral analysis. The matrix exponential $e^{At}$ propagates initial data: $\mathbf{x}(t) = e^{At} \mathbf{x}_0$. Eigenvalues of $A$ dictate growth, decay, oscillation, and resonance. This lesson builds the solution theory.

Define $e^{At} = \sum_{k=0}^{\infty} \frac{A^k t^k}{k!}$, converging in operator norm for all $t$ by comparison with the scalar exponential. It satisfies $\frac{d}{dt} e^{At} = A e^{At} = e^{At} A$, $e^{A0} = I$, and $e^{A(s + t)} = e^{As} e^{At}$. Uniqueness makes $e^{A t} \mathbf{x}_0$ the solution with $\mathbf{x}(0) = \mathbf{x}_0$. If $A = V \Lambda V^{-1}$ is diagonalizable, $e^{At} = V e^{\Lambda t} V^{-1}$: coordinates decay or grow as $e^{\lambda_i t}$ independently. Real eigenvalues give exponential modes; complex pairs $a \pm bi$ give spirals $e^{at}(\cos bt, \sin bt)$ in invariant planes. Defective matrices produce polynomial factors $t e^{\lambda t}$ through Jordan blocks — resonance within the homogeneous system.

Nonhomogeneous systems $\mathbf{x}' = A \mathbf{x} + \mathbf{g}(t)$ solve by variation of parameters: $\mathbf{x}(t) = e^{At} \mathbf{x}_0 + \int_0^t e^{A(t - s)} \mathbf{g}(s) \, ds$, Duhamel's principle. Fundamental matrices $\Phi(t)$ with $\Phi' = A \Phi$, $\Phi(0) = I$ generalize $e^{At}$ to time-varying $A(t)$. Wronskians measure volume distortion: $\det \Phi(t)$ evolves by Liouville's formula $\frac{d}{dt} \det \Phi = \operatorname{tr}(A) \det \Phi$.

Stability is spectral: all eigenvalues with negative real part gives asymptotic stability of the origin; any positive real part gives instability; purely imaginary eigenvalues need diagonalizability care. The trace-determinant plane classifies planar systems: saddles ($\det < 0$), nodes, foci, centers by signs of trace $\tau$ and determinant $\Delta$ — the phase portrait atlas. Centers, all solutions periodic, are structurally unstable: arbitrarily small perturbations turn centers into spirals, while hyperbolic equilibria persist under perturbation by the implicit function theorem.

Time-varying systems $\mathbf{x}' = A(t) \mathbf{x}$ lose the exponential formula but keep fundamental matrices: solutions are $\Phi(t) \mathbf{c}$ with $\Phi' = A \Phi$, and $\Phi(t) = e^{At}$ only when $A$ commutes with its integrals. Magnus expansions and Floquet theory organize periodic $A(t)$: solutions over one period compose to a monodromy matrix whose eigenvalues — Floquet multipliers — decide stability of periodically driven systems, parametric resonance in Mathieu's equation being the classic instability tongue diagram. Quantum mechanics' time-ordered exponentials and control theory's switched systems speak this language natively.

Jordan structure governs transient growth invisible to eigenvalues: nonnormal $A$ with $\| e^{At} \|$ peaking far above eigenvalue predictions amplifies perturbations transiently before decaying — pseudospectra quantify this, and applications from fluid instability to ecological networks depend on it. The Kreiss constant bounds transient growth from resolvent norms. Diagonal dominance, logarithmic norms, and contraction metrics refine eigenvalue stability into computable certificates, the Lyapunov lesson's bridge to this one. Students should distrust eigenvalue-only conclusions for nonnormal systems on principle.

Simultaneous block diagonalization (real Schur form) is the numerically preferred middle ground: unitary similarity triangularizes over $\mathbb{C}$ or quasi-triangularizes over $\mathbb{R}$, exposing eigenvalues without eigenvector conditioning disasters. Matrix exponential algorithms — scaling and squaring with Padé approximants — implement $e^{At}$ the way LAPACK does it.

For practice, students should diagonalize $A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$, compute $e^{At}$, and solve $\mathbf{x}' = A \mathbf{x}$ with $\mathbf{x}(0) = (1, 0)$. They should classify the origin for trace-determinant pairs $(2, 5)$, $(0, 4)$, $(-1, -2)$, $(3, 2)$ in the trace-determinant plane. Finally, they should solve $\mathbf{x}' = A \mathbf{x} + (1, 0)^{\top}$ by variation of parameters for their $A$ from the first exercise and find the equilibrium.

## Key ideas
- $e^{At}$ is the propagator: $\mathbf{x}(t) = e^{At} \mathbf{x}_0$, diagonalized spectrally when possible.
- Eigenvalues dictate decay, growth, spirals; Jordan blocks add polynomial factors.
- Variation of parameters solves nonhomogeneous systems by Duhamel convolution.
- Trace-determinant plane classifies planar linear portraits; centers are structurally unstable.
- Stability of the origin is read from real parts of eigenvalues.
