# Quantum Fourier Transform and Phase Estimation

The quantum Fourier transform maps basis states to phase-weighted superpositions whose interference encodes periodicities, and phase estimation extracts eigenvalues from controlled unitary powers into binary registers. This lesson develops QFT circuit constructions with swap networks, iterative phase estimation without large registers, and amplitude estimation reusing phase precision for Monte Carlo speedups. Students finish by explaining how eigenvalue phases appear as computational basis patterns after inverse transforms, and why controlled-power ladders dominate circuit depths.

The quantum Fourier transform on n qubits maps |j> to a tensor product of single-qubit states carrying phases determined by binary digits of j. Circuit constructions apply Hadamards interleaved with controlled phase rotations decreasing by powers of two, finishing with qubit swaps reversing order. Exact QFT gates include exponentially small rotations at deep levels hardware approximates by truncating tiny angles, dropping gates below noise thresholds with controlled accuracy losses. Semi-classical iterative variants measure qubits sequentially feeding outcomes forward as classical controls, replacing the coherent multi-qubit QFT register with adaptive operations suited to near-term hardware constraints, though the controlled-U operations themselves remain entangling two-register operations. Inverse transforms run circuits backward with conjugated phases.

Phase estimation prepares eigenstates of a unitary U with eigenvalue exp(2 pi i phi), applies controlled U powers 2^k onto register qubits through control structures, then inverse QFT reads phi bits into the register with probabilistic rounding to nearest representable fractions. Precision scales with register size, failure probabilities controlled by additional ancilla qubits and majority logic analyses. The primitive powers Shor period finding, quantum counting, and Hamiltonian simulation readout, each specifying unitaries whose eigenphases encode answers. Eigenstate preparation remains the practical bottleneck in most applications because probe states must overlap desired eigenvectors substantially, overlaps hardware experiments characterize through preparation fidelities.

Amplitude estimation applies phase estimation to Grover-like amplitude operators whose eigenphases encode success probabilities, estimating amplitudes quadratically faster than classical sampling for fixed precision. Finance Monte Carlo pricing literature builds on this primitive with state-preparation loading caveats dominating end-to-end resource estimates. Iterative amplitude estimation removes QFT registers through repeated sampling and classical inference at more repetitions with shallower circuits. Quantum amplitude estimation error bounds scale inverse-linearly in queries versus classical inverse-square-root sampling, headline speedups whose data-loading assumptions graduate analysts must itemize explicitly. QFT literacy therefore spans transform circuits, estimation protocols, and oracle loading costs as one resource stack, because phase precision theorems assume eigenstate access and controlled powers hardware budgets price separately.

Phase estimation precision also interacts with unitary implementation errors, approximate controlled powers accumulating coherent phase biases estimators must bound. Randomized compiling and error mitigation characterize those biases through hardware calibration cycles.

Students should trace QFT circuit stages Hadamards and controlled phases. Students should derive bit patterns encoding eigenvalue phases. Students should explain controlled-power ladders amplifying phase resolution. Students should describe iterative estimation replacing register transforms. Students should diagnose eigenstate overlap limitations in phase estimation.

Students should check that bit-reversed outputs decode phases correctly. Students should verify that truncated rotations preserve accuracy tolerances. Students should confirm that ancilla counts control rounding failure probabilities. Students should recheck eigenstate preparation fidelities against overlap requirements. Students should examine amplitude estimates against classical sampling variances. Students should test iterative variants against register-based precision. Students should sanity check data-loading costs in amplitude estimation claims.

Students should apply these mechanisms to a Hamiltonian eigenvalue estimation prototype design. They should separate phase precision theory from eigenstate preparation practicality. They should verify predictions against exact diagonalization benchmarks. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should simulate QFT outputs for small basis states. They should sketch controlled-power ladders for phase registers. Finally, they should explain how phases become bit patterns.

## Key ideas

- QFT circuits distribute basis information into phase patterns.
- Controlled powers amplify eigenphases into register bits.
- Inverse transforms read phases as computational outcomes.
- Eigenstate preparation overlaps bound practical precision.
- Amplitude estimation converts phases into sampling speedups.
