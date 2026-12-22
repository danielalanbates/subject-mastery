# Microstates and the Microcanonical Ensemble

Imagine holding a sealed, thermally insulated flask containing a fixed volume of gas at a fixed total energy. From the outside, the macroscopic state is remarkably simple, specified completely by three thermodynamic parameters: energy, volume, and particle number. But inside, a colossal number of particles are moving, colliding, and constantly reconfiguring themselves. How does the complex microscopic motion of trillions of molecules give rise to smooth thermodynamic quantities like temperature and pressure?

In our previous lesson, we used quantum perturbation theory to approximate discrete energy levels. Now, we bridge microscopic quantum or classical states with macroscopic thermodynamics using statistical mechanics. The foundational concept of this bridge is the ensemble, a conceptual collection of a vast number of virtual copies of the system, each sharing the same macroscopic constraints but occupying different microscopic configurations.

To formalize this, we distinguish between a macrostate and a microstate. A macrostate is specified by macroscopic variables like total energy, volume, and particle number. A microstate is a specific, fully detailed quantum state of the system, or in classical mechanics, a precise point in phase space specifying the position and momentum of every particle. Vastly different microstates can correspond to the exact same macrostate.

We represent an isolated system using the microcanonical ensemble. In this ensemble, total energy, volume, and particle number are strictly fixed. The fundamental postulate of statistical mechanics states that for an isolated system in equilibrium, every accessible microstate compatible with the fixed macroscopic energy is equally likely to occur. There is no preferred microstate.

Let us call the total number of accessible microstates Omega. Because every accessible microstate is equally probable, the probability of finding the system in any single specific microstate is simply one divided by Omega. Counting these microstates is the central task of statistical mechanics.

Ludwig Boltzmann connected this microscopic count of states to macroscopic thermodynamics. He defined entropy, represented by capital S, as Boltzmann's constant times the natural logarithm of Omega. Boltzmann's constant, approximately one point three eight times ten to the negative twenty-three joules per kelvin, acts as the fundamental conversion factor between state counting and thermal physics.

Because the logarithm is a monotonically increasing function, a macrostate with more accessible microstates has higher entropy. When an isolated system evolves naturally, it spontaneously moves toward macrostates with the largest number of microstates because those macrostates are overwhelmingly more probable. This provides a statistical foundation for the second law of thermodynamics: systems evolve toward maximum entropy because they evolve toward maximum microscopic probability.

To see how counting microstates yields temperature, consider two isolated systems, system one and system two, brought into weak thermal contact so they exchange energy while their total energy remains fixed. The combined number of microstates is the product of the microstates of system one and system two. Taking the natural logarithm converts this product into a sum. Total entropy becomes the entropy of system one plus the entropy of system two.

The combined system exchanges energy until total entropy reaches a maximum. Setting the derivative of total entropy with respect to energy to zero shows that, at equilibrium, the partial derivative of entropy with respect to energy for system one equals the partial derivative for system two.

This leads directly to the definition of absolute thermodynamic temperature. One divided by temperature is defined as the partial derivative of entropy with respect to energy, keeping volume and particle number constant. When two systems have equal values for this derivative, no net heat flows between them, and they are in thermal equilibrium. Energy naturally flows from higher to lower temperature until their temperatures equalize.

Let us walk through a simple example. Consider a lattice model of four non-interacting, distinguishable magnetic spins in an external magnetic field. Suppose an up spin has energy zero and a down spin has energy epsilon. If the total macrostate energy is fixed at one epsilon, exactly one spin must point down while three point up. Since any one of the four spins could be the one pointing down, the number of microstates, Omega, is exactly four.

The entropy of this state is Boltzmann's constant times the natural logarithm of four. The natural logarithm of four is about one point three nine. Multiplying one point three nine by Boltzmann's constant gives about one point nine two times ten to the negative twenty-three joules per kelvin. This is comparable to Boltzmann's constant itself, which makes physical sense for a tiny system of four spins. If all four spins pointed up, the energy would be zero, yielding only one microstate. The logarithm of one is zero, so that state has zero entropy.

While the microcanonical ensemble describes isolated systems with fixed energy, real systems usually exchange energy with a thermal reservoir. In our next lesson, we will introduce the canonical ensemble, where systems maintain a fixed temperature rather than fixed energy, using the partition function.

## Key ideas

- A microstate specifies the precise microscopic quantum state or phase space point of a system, whereas a macrostate is defined by macroscopic thermodynamic variables such as energy, volume, and particle number.
- The fundamental postulate of statistical mechanics states that an isolated system in equilibrium is equally likely to occupy any of its accessible microstates.
- Entropy is defined as Boltzmann's constant multiplied by the natural logarithm of the number of accessible microstates.
- Thermodynamic temperature is defined as the reciprocal of the partial derivative of entropy with respect to energy at constant volume and particle number.
