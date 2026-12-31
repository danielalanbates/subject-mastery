# RSA Cryptography Introduction

## Overview

RSA encrypts messages by exponentiation modulo a product of two primes, relying on factoring hardness. This lesson explains key generation, encryption, decryption correctness via Euler theorem, and signature verification. Security depends on prime size, padding schemes, and never reusing moduli.

## Key Generation and Correctness

Choose distinct primes p and q, set n equals pq, phi equals (p minus 1)(q minus 1). Pick e coprime to phi, compute d through extended Euclid with ed congruent one mod phi. Encryption c equals m^e mod n; decryption m equals c^d mod n. Correctness: m^(ed) congruent m modulo n by Euler theorem when m coprime, and CRT when not.

Textbook RSA without padding leaks patterns deterministically and allows small-exponent attacks. OAEP padding randomizes encryption with provable security reductions. Signing hashes messages then exponentiates with d; verification exponentiates with e. PKCS constructions standardize signature formats against forgery.

## Security Assumptions

Breaking RSA equals factoring n in practice, though no proof equates them. Quantum Shor algorithms factor efficiently, motivating post-quantum migration. Prime generation uses Miller-Rabin probable primes with enough rounds. Side channels timing leak secrets implementations must constant-time defend.

- Key generation picks primes product modulus.
- Euler totient inverts public exponent privately.
- Exponentiation encrypts, inverse exponent decrypts.
- Padding defeats textbook determinism attacks.
- Signatures invert encryption directions usefully.
- Factoring hardness grounds RSA security.
- Quantum factoring threatens modulus longevity.

Diffie-Hellman exchanges have discrete logs worth contrasting. Public exponents shared secrets discrete logarithm hardness grounds. ElGamal encryptions randomized ciphertexts exponent masking. Elliptic curves groups smaller keys stronger security offer. Pairings identity-based encryptions exotic capabilities enable. Students should contrast factoring discrete log hardness assumptions in examples.

Padding attacks have histories worth learning. Bleichenbacher PKCS oracle adaptive chosen ciphertext recoveries. Padding oracles error distinctions timing leaks exploit. OAEP proofs random oracle reductions security formalize. Constant-time implementations side channels defend practically. Students should catalog padding attack vectors defenses pairings in examples.

Students should check primes generation probable primality sufficient. Students should verify totient inverses extended Euclid compute. Students should confirm encryption exponentiations modulo reductions. Students should recheck decryption Euler theorem correctness proofs. Students should examine padding randomization deterministic leaks prevent. Students should test signatures hash exponent verify directions. Students should verify sizes moduli bits security levels adequate. Students should check prime distinctness secrecy never publish factors. Students should confirm exponent coprimality phi conditions hold. Students should sanity-check roundtrips test messages encrypt decrypt recover.

Students should recheck keys through exponent inverse products. Students should verify encryptions through modular exponent computations. Students should examine paddings through randomness entropy sources. Students should test signatures through hash verify pairings. Students should confirm prime sizes through bit length audits. Students should check secrecy factors never disclosed anywhere. Students should verify correctness through Euler CRT arguments. Students should sanity-check deployments through padding scheme standards.

Students should recheck RSA through key correctness audits. Students should verify encrypt decrypt through Euler arguments. Students should examine paddings through attack defense pairings. Students should test signatures through hash exponent directions. Students should confirm security through factoring hardness sizes. Students should sanity-check primes through probable primality rounds.

Key sizes have standards worth following. NIST guides modulus lengths security years paired. 2048-bit moduli nearing deprecation timelines schedule. 3072-bit RSA matches 128-bit symmetric strengths. Hybrid encryption symmetric bulk asymmetric key exchange standard. Students should select parameters matching target security horizons in examples.

Students should recheck key sizes security horizon standards. Students should verify hybrid encryption asymmetric symmetric roles division. Students should examine post-quantum migrations lattice signature alternatives. Students should test oracle defenses constant time implementations. Students should sanity-check roundtrips padded encrypt decrypt recoveries.

## Key ideas

For practice, generate RSA keys p equals 61, q equals 53, e equals 17 computing d. Encrypt message 65 and decrypt verifying recovery. Explain why m equals 0 or 1 encrypts trivially. Show small exponent root attacks when e equals 3 unpadded. Discuss oracle padding choices (named schemes) justifying choices.

Next topics cover elliptic curve systems replacing RSA deployments. Students continuing farther meet Diffie-Hellman key exchange protocols next.
