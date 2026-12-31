# Chinese Remainder and Euler Totient

## Overview

Simultaneous congruences with coprime moduli combine uniquely into one congruence modulo their product. This lesson proves the Chinese remainder theorem, develops the Euler totient from prime factorization, and applies Euler's theorem computations. These tools underpin RSA correctness and calendar-cycle problems alike.

## The Remainder Theorem

Given pairwise coprime moduli m1 through mk, any residue choices have a solution modulo the product, unique modulo that product. Constructive proof multiplies inverse coefficients for each modulus. The result counts solutions multiplicatively: product-many residue combinations, each realized once. Garner and mixed-radix methods solve large systems efficiently in computing practice.

Euler's totient phi(n) counts integers up to n coprime to n. Multiplicative formulas give phi of prime powers directly, and coprime arguments multiply. Sum of phi over divisors equals n itself, a beautiful identity. Density of units falls as n grows with many small prime factors.

## Applications and Computations

Euler's theorem a^phi(m) congruent one for units generalizes Fermat. Cycle lengths divide phi(m), often much smaller than phi itself. Carmichael function gives maximal exponent cycles for practical reductions. RSA uses phi(pq) equals (p minus 1)(q minus 1) for key inverses.

- Coprime moduli combine congruences uniquely.
- Product modulus counts combined solutions.
- Inverse constructions solve simultaneous systems.
- Totient counts units coprime to modulus.
- Multiplicativity simplifies totient computations.
- Divisor sums of phi equal n identically.
- Euler theorem generalizes Fermat little cases.

Garner algorithms have mixed radix worth implementing. Sequential CRT merges congruences modulus by modulus efficiently. Big modulus arithmetic multiplies coprime components reconstructively. Secret sharing Shamir polynomials congruences threshold reconstructions. Asymmetric residue computations parallelize modular operations hardware. Students should merge congruence systems through Garner steps in examples.

Totient averages have densities worth estimating. Summatory phi n^2 3/pi^2 asymptotics averages. Coprime pairs density 6/pi^2 zeta connections values. Jordan totients generalizations higher powers counting. Farey lengths phi sums order statistics relate. Students should estimate totient sums comparing asymptotic formulas in examples.

Students should check coprime moduli pairwise gcd ones. Students should verify CRT existence product modulus uniqueness. Students should confirm constructions inverse coefficient sums combine. Students should recheck totients unit counts coprime listings. Students should examine multiplicativity coprime arguments separate compute. Students should test prime power formulas phi(p^k) direct. Students should verify divisor sums phi totals equal arguments. Students should check Euler exponents unit cycles divide phi. Students should confirm Carmichael maxima exponent cycles compute. Students should sanity-check densities coprime pair proportions estimate.

Students should recheck CRT through simultaneous substitution verifications. Students should verify totients through coprime enumeration counts. Students should examine multiplicativity through factor coprime splits. Students should test Euler through power reductions numerical. Students should confirm divisor identities through phi sum evaluations. Students should check Garner merges through intermediate modulus steps. Students should verify secret shares through threshold reconstruction thresholds. Students should sanity-check asymptotics through summatory comparisons.

Students should recheck CRT through coprimality uniqueness audits. Students should verify totients through multiplicative formula computations. Students should examine Euler reductions through exponent cycle lengths. Students should test divisor sums through identity evaluations. Students should confirm constructions through inverse coefficient recombinations. Students should sanity-check densities through coprime proportion estimates.

Residue number systems have hardware worth noting. Parallel small moduli additions multiplications independently compute. Chinese remaindering reconstructs overflow ranges dynamically. Fault tolerance residue codes errors corrections detect. Cryptographic secret sharing CRT thresholds distribute trust. Students should implement residue arithmetic small systems verifying reconstruction in examples.

Students should recheck Garner merges intermediate remainder steps. Students should verify secret reconstruction polynomial evaluation thresholds. Students should examine residue overflow ranges product bounds guarantee. Students should test totient densities summatory asymptotic comparisons. Students should sanity-check CRT solutions simultaneous substitution proofs.

## Key ideas

For practice, solve x congruent 2 mod 3, 3 mod 5, 2 mod 7 by CRT construction. Compute phi(360) from factorization. Verify divisor sum equals 36 listing divisors of 36. Reduce 5^222 modulo 33 using Euler theorem. Find unit cycles and Carmichael value for modulus 33.

Next lessons apply CRT in RSA decryption correctness. Students deeper still meet multiplicative groups structure of unit residues next.
