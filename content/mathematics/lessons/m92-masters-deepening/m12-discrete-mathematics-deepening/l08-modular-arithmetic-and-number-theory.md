# Modular Arithmetic and Elementary Number Theory

Congruences modulo $n$ make $\mathbb{Z}/n\mathbb{Z}$ a ring; units, Euler's theorem, the Chinese remainder theorem, and primality testing build computational number theory. This lesson develops modular arithmetic with its cryptographic and algorithmic applications.

$a \equiv b \pmod{n}$ means $n$ divides $a - b$; congruences add and multiply. Residues coprime to $n$ form the unit group $(\mathbb{Z}/n\mathbb{Z})^*$ of order Euler's totient $\varphi(n)$. Euler's theorem: $a^{\varphi(n)} \equiv 1 \pmod{n}$ for $\gcd(a, n) = 1$; Fermat's little theorem is the prime case. Chinese remainder: pairwise coprime moduli make $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$, simultaneous congruences solvable uniquely modulo the product — CRT-based reconstruction speeds arithmetic and underlies Garner algorithms. Wilson's theorem: $(p - 1)! \equiv -1 \pmod p$ for prime $p$.

The extended Euclidean algorithm computes gcds and inverses in logarithmic steps; Bézout coefficients certify. Prime counting $\pi(x) \sim x / \log x$ (prime number theorem) calibrates density: random odd numbers near $2^k$ are prime with probability about $2 / (k \ln 2)$, the arithmetic behind key generation. Miller-Rabin probable-prime tests run error $4^{-k}$ per round by repeated squaring witnesses; AKS gives deterministic polynomial primality. RSA cryptography is Euler's theorem with trapdoor factoring: $n = pq$, $\varphi(n) = (p - 1)(q - 1)$, encryption exponent inverting modulo $\varphi$.

Discrete logarithms invert exponentiation modulo primes: easy forward, $O(\sqrt{p})$ baby-step giant-step generically, polynomial only with structure (index calculus subexponential). Diffie-Hellman key exchange and elliptic curve cryptography rest on tuned hardness. Quadratic reciprocity determines Legendre symbol $(p/q)(q/p)$ by mod-4 signs — Gauss's golden theorem bridging quadratic forms and class numbers. Mersenne primes, perfect numbers, and pseudoprimes populate the computational frontier where theory meets large-scale search.

Elliptic curve cryptography moves the group from $\mathbb{Z}/p$ to points on $y^2 = x^3 + ax + b$ over finite fields, group law by chord-tangent geometry: discrete logarithm harder per bit, keys at 256 bits matching 3072-bit RSA security. Pairings on elliptic curves enable identity-based encryption and short signatures — algebraic geometry as protocol infrastructure, Hasse's theorem bounding point counts. Lattice cryptography resists quantum algorithms: learning-with-errors problems believed hard for classical and quantum computers alike, post-quantum standardization choosing lattice schemes because this lesson's hard problems are falling to Shor's algorithm in the factoring and discrete-log families.

Zero-knowledge proofs complete the applied arc: interactive protocols/proving knowledge of discrete logarithms without revealing them, Sigma protocols formalized from modular exponentiation identities. Verifiable computation and succinct arguments (SNARKs) build on polynomial commitments over finite fields, KZG commitments being inner products in disguise with trusted setups debated openly. Elementary congruence manipulation — this lesson's core — has become the arithmetic substrate of deployed trust infrastructure, a trajectory from Bézout coefficients to multi-party computation worth stating plainly to students.

Finite field arithmetic at scale uses the same CRT decompositions for fast multiplication — Karatsuba, Toom-Cook, FFT-based Schönhage-Strassen — numbers represented by residues and recombined. Every big-integer library is this lesson compiled.

Exercises at the frontier keep the subject honest: primality proving for hundred-digit integers, discrete logarithms in 256-bit prime fields, and lattice reduction attacks all run in seconds-to-hours with algorithms from this lesson and its descendants. Theory sets the exponents; engineering wins the constants.

For practice, students should solve $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$ by CRT, verifying modulo $105$. They should compute $7^{100} \bmod 13$ by Fermat reduction. Finally, they should execute extended Euclid on $240$ and $46$, exhibiting Bézout coefficients, and run one Miller-Rabin round for $341$ showing it is a Fermat pseudoprime base $2$ but caught by strong test.

## Key ideas
- Congruences form the ring $\mathbb{Z}/n\mathbb{Z}$; units are residues coprime to $n$, counted by $\varphi$.
- Euler and Fermat theorems exponentiate; CRT decomposes combined moduli.
- Extended Euclid inverts and certifies gcds logarithmically.
- Prime density $1/\log x$ and Miller-Rabin make primality computational.
- RSA is Euler's theorem with factoring trapdoor; discrete log is its hard inverse.
