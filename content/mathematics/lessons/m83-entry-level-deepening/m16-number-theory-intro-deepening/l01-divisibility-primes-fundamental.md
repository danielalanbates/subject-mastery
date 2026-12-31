# Divisibility Primes and Fundamental Theorem

## Overview

Every composite integer breaks uniquely into primes, and that single fact organizes much of elementary number theory. This lesson states divisibility, proves Euclid's lemma for prime divisors, and establishes existence and uniqueness of prime factorization. Students finish by using factorizations to compute greatest common divisors, least common multiples, and divisor counts.

## Divisibility and Prime Divisors

An integer a divides b when b equals a times some integer, written a|b. Divisors come in positive-negative pairs, so attention focuses on positive divisors. Two is the smallest prime; one is neither prime nor composite by convention. Primes are integers greater than one whose only positive divisors are themselves and one. Composites factor nontrivially, while units (plus or minus one) factor trivially.

Euclid's lemma says a prime dividing a product divides one factor. The proof uses Bezout's identity: if p divides ab but not a, then gcd(a,p) equals one, so inverse relations force p to divide b. Corollaries include uniqueness of factorization: cancel common prime factors from two factorizations until both sides are empty. Existence follows by strong induction: either n is prime, or n-factorization descends to smaller factors.

## Greatest Common Divisors from Factorizations

The gcd takes minimum exponents prime by prime, while the lcm takes maximum exponents. Their product equals the product of the numbers when both are positive. Euler's totient function phi counts units modulo n using prime exponents multiplicatively. The divisor function counts divisors by adding one to each exponent and multiplying. Prime factorization therefore converts arithmetic questions into exponent bookkeeping.

- Divisibility means exact integer quotient existence.
- Euclid's lemma: primes divide products through one factor.
- Factorization exists by induction on size.
- Uniqueness follows cancelling common prime factors.
- Gcd takes minima, lcm takes maxima exponents.
- Units moduli count via totient multiplicative formulas.
- Speed matters: factorization drives most elementary computations.

Twin primes have patterns worth conjecturing. Twin prime pairs primes differing by two conjecturally infinite. Prime gaps oscillate unboundedly yet averages log n scale. Riemann hypothesis approaches gap bounds deep analytic methods. Smooth numbers power factoring algorithms sieving smooth parts. Students should chart prime gaps comparing logarithmic expectations in examples.

Sieve methods have efficiencies worth understanding. Eratosthenes sieves eliminate multiples primes upto square roots efficiently. Segmented sieves cache ranges memory constrained intervals. Counting primes pi(x) logarithmic integral approximations density. Legendre formulas inclusion-exclusion prime counts partial sieves. Students should sieve ranges verifying pi counts against approximations in examples.

Students should check divisibility remainders quotient witnesses present. Students should verify primes divisor exclusions trivial only. Students should confirm factorizations exponent products reconstruct numbers. Students should recheck uniqueness cancellations prime by prime. Students should examine gcds minima exponents prime lists. Students should test lcms maxima exponents prime lists. Students should verify divisor counts multiples exponents added one. Students should check totients multiplicative prime power formulas. Students should confirm sizes trial divisions square roots suffice. Students should sanity-check reconstructions multiplied prime powers equal originals.

Students should recheck factors through multiplication reconstructions. Students should verify gcd lcm product identities numerically. Students should examine exponents through prime lists alignings. Students should test counts through divisor enumeration listings. Students should confirm primality through root trial divisions. Students should check units coprime listings against totients. Students should verify Euclid lemma cancellations reasoning steps. Students should sanity-check inductiveness through smaller factor descents.

Students should recheck factorizations through uniqueness audits. Students should verify gcd lcm through minima maxima checks. Students should examine counts through divisor totient formulas. Students should test primality through square root trial sufficiency. Students should confirm reconstructions through prime power products. Students should sanity-check identities through numeric product verifications.

## Key ideas

For practice, factor 360 completely, compute its gcd and lcm with 126, and count divisors. Verify the product identity gcd times lcm equals 360 times 126. Then factor 899 and explain why trial division up to its square root suffices. Finally, find phi(360) and list integers between 1 and 360 coprime to 360 through the multiplicative formula.

This page connects to primes recognition and modular arithmetic ahead. Factorization hardness underlies modern cryptography later. Students continuing deeper meet unique factorization domains generalizations next.
