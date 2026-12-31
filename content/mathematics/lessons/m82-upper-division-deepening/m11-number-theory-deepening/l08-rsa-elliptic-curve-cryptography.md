# Cryptography: RSA, Diffie-Hellman, and Elliptic Curve Systems

RSA encryption relies on factorization hardness of semiprime moduli with trapdoor exponentiation, Diffie-Hellman key exchange exploits discrete logarithm difficulty in finite fields, elliptic curve cryptography achieves smaller keys through point multiplication hardness, and primality proving algorithms generate safe cryptographic primes at scale. This lesson develops applied number theory depth. Students know modular exponentiation from congruence lessons, and cryptographic systems deploy hardness assumptions with security reductions.

RSA key generation chooses large prime pairs forming moduli with Euler totients for exponent inverses. Encryption exponentiation is easy while decryption via totient inverses constitutes trapdoor. Padding schemes defeat malleability through probabilistic encodings in modern standards. Side-channel attacks exploit timing and power leakage beyond mathematical hardness. Students should execute textbook RSA examples with small primes through modular inversions.

Diffie-Hellman exchanges public exponentials whose shared secret combines private exponents commutatively. Discrete logarithm hardness scales with field sizes through index calculus attacks on finite fields. Man-in-the-middle vulnerabilities require authenticated variants through signatures. ElGamal encryption extends exchange ideas to public-key encryption through ephemeral keys. Students should simulate Diffie-Hellman exchanges through small prime field computations.

Elliptic curve cryptography works over finite field points with scalar multiplication hardness through generic group bounds. Curve standardization selects primes with twist-secure parameters against invalid curve attacks. Pairings on embedding-friendly curves enable identity-based encryption through bilinear maps at survey depth. Post-quantum alternatives lattice schemes are migrating standards beyond elliptic systems. Students should implement elliptic curve scalar multiplication through double-and-add algorithms in examples.

Security proof discipline has forms worth rehearsing. Semantic security games define encryption indistinguishability through adversarial advantage bounds, random oracle heuristics model hash idealized behaviors, and reductionist proofs transfer hardness assumptions to scheme security under polynomial overheads. Implementation attacks bypass proofs through side channels requiring constant-time complementary defenses. Students should formalize indistinguishability games for probabilistic encryption schemes in examples.

Key management scale has structures worth stating. Certificate infrastructures authenticate public keys through signature chains, key escrow debates balance lawful access against systemic vulnerability, and threshold cryptography splits secrets among quorums through secret sharing polynomials. Homomorphic encryption schemes compute on ciphertexts through lattice noise management at survey depth. Students should design threshold signing quorums through Shamir sharing computations in examples.

Students should check RSA decryption through totient inverse congruences. Students should verify padding randomness through encoding simulations. Students should confirm Diffie-Hellman shared secrets through commutativity computations. Students should recheck discrete logarithm hardness against field sizes. Students should examine ElGamal ciphertexts through ephemeral key pairs. Students should test elliptic scalar multiplication through double-and-add chains. Students should verify curve parameters against twist security criteria. Students should check pairing bilinearity through embedding computations. Students should confirm primality certificates through Pratt recursion checks. Students should examine side-channel countermeasures through implementation reviews.

Students should sanity-check key exchanges against both parties computations. Students should recheck modular inversions through product identities. Students should verify point additions through chord-tangent slopes. Students should examine signature verifications through public key equations. Students should test threshold reconstructions through interpolation points. Students should confirm security reductions through advantage accounting.

Students should verify RSA round trips through totient exponent identities. Students should confirm Diffie-Hellman secrets through commutativity checks. Students should recheck elliptic additions through slope formulas. Students should examine padding schemes through probabilistic encoding steps.

Students should verify signatures through public exponent equations. Students should recheck scalar multiplications through addition chains.

Students should sanity-check exchanges numerically.

For practice, students should generate RSA keys through prime selection computations explicitly. They should simulate Diffie-Hellman exchanges through modular exponentiations. Finally, they should implement elliptic curve arithmetic over small finite fields.

## Key ideas
- RSA security rests on factoring hardness.
- Diffie-Hellman hides secrets in discrete logs.
- Elliptic curves shrink keys through point hardness.
- Padding schemes defeat malleability attacks.
- Post-quantum lattices replace elliptic systems.
