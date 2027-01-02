# Qubits, Superposition, and Measurement

A qubit stores complex amplitudes over basis states whose squared magnitudes give measurement probabilities, geometric structure captured by the Bloch sphere for pure states. This lesson develops state vectors and normalization, single-qubit rotations through unitary gates, and projective measurement with state collapse and uncertainty relations. Students finish by explaining why relative phase matters while global phase does not, and how measurement irreversibly samples amplitudes rather than revealing hidden values.

Classical bits take values zero or one, while qubits occupy unit vectors in two-dimensional complex Hilbert space expressed as superpositions alpha|0> plus beta|1> with |alpha|^2 plus |beta|^2 equal one. Measurement in the computational basis returns zero with probability |alpha|^2 and one with probability |beta|^2, post-measurement state collapsing to the observed basis state. Relative phase between alpha and beta controls interference behavior in subsequent operations, while multiplying both amplitudes by a common phase factor changes no observable statistics because probabilities and inner products cancel the global factor. Pauli matrices X, Y, Z generate rotations: X flips basis states like a NOT gate, Z leaves populations unchanged while flipping relative phase sign, and Hadamard maps basis states to equal superpositions with plus or minus relative phases.

Bloch sphere representations parameterize pure qubit states by polar and azimuthal angles, north and south poles corresponding to |0> and |1>, equatorial points to equal superpositions. Unitary gates act as rotations of Bloch vectors; the Hadamard, for example, rotates the Z axis to the X axis. Mixed states from entanglement with unobserved systems or classical randomness lie inside the sphere with reduced vector length, density matrices extending state descriptions beyond pure vectors. Measurement generalization through positive operator-valued measures allows outcomes beyond orthogonal projections, photon detectors and weak measurements exploiting those structures. Uncertainty relations bound joint precision of incompatible observables such as spin components along perpendicular axes, complementarity quantifying information tradeoffs measurement choices force.

No-cloning follows from linearity: no unitary copies arbitrary unknown quantum states because copying maps would need inner-product preservation impossible across nonorthogonal inputs. Quantum teleportation circumvents copying by consuming entanglement and classical communication to transfer states without measuring them directly. Measurement disturbance formalizes information-disturbance tradeoffs adversaries and error correction protocols exploit. Graduate quantum literacy begins with these axiomatic pieces because algorithms in later lessons are choreographies of superposition, interference through phase kickback, and measurement sampling whose correctness proofs manipulate amplitudes exactly at this level. Students who treat qubits as probabilistic bits miss interference, the phenomenon every quantum speedup ultimately spends.

Students should normalize qubit state amplitudes and compute outcome probabilities. Students should explain global phase irrelevance against relative phase significance. Students should trace Pauli gates as Bloch sphere rotations. Students should describe mixed states inside the Bloch sphere geometry. Students should prove no-cloning from linearity constraints.

Students should check that amplitudes satisfy normalization after gate applications. Students should verify that measurement probabilities sum to unity always. Students should confirm that global phase factors cancel observable statistics. Students should recheck rotation compositions against unitary products. Students should examine density matrices for mixed state preparations. Students should test incompatibility bounds for perpendicular spin measurements. Students should sanity check teleportation resources consumed against state transferred.

Students should apply these mechanisms to a single-qubit gate sequence verification. They should separate population effects from phase effects in gate actions. They should verify predictions against tomography measurements on hardware. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should compute measurement probabilities for sample amplitudes. They should sketch Bloch vectors through Hadamard and phase rotations. Finally, they should explain why global phases vanish observably.

## Key ideas

- Amplitudes squared give measurement outcome probabilities.
- Relative phase drives interference between paths.
- Global phase factors cancel from all observables.
- Unitary gates rotate Bloch sphere state geometrically.
- No-cloning forbids copying arbitrary unknown states.
