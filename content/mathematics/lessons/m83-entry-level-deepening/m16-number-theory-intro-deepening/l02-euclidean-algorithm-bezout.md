# Euclidean Algorithm and Bezout Identity

## Overview

Greatest common divisors can be found without factoring anything, using repeated remainders. This lesson presents the Euclidean algorithm, proves its correctness and termination, and derives Bezout's identity expressing gcds as integer combinations. Extended Euclid computes modular inverses that cryptography depends on daily.

## The Algorithm

Divide a by b leaving remainder r; then gcd(a,b) equals gcd(b,r). Repeat until remainder zero; the last nonzero remainder is the gcd. Termination follows since positive remainders strictly decrease. Each step reverses through quotients q_i, and back-substitution produces integers x, y with ax + by = gcd(a,b). This is Bezout's identity.

Lame's theorem bounds steps by five times the digits of the smaller number. Fibonacci pairs are worst cases forcing maximal divisions. The extended algorithm tracks coefficient pairs iteratively avoiding back-substitution bookkeeping. Modular inverses appear when gcd(a,m) equals one: ax congruent one modulo m for the Bezout coefficient x, reduced modulo m.

## Inverses and Linear Combinations

Two integers are coprime exactly when Bezout coefficients exist with combination one. Inverses modulo m exist exactly for units coprime to m. The set of combinations ax + by is precisely multiples of gcd. Solving ax congruent b modulo m reduces to scaled Bezout solutions when divisibility holds. These facts power RSA key generation and linear congruence solving throughout.

- Remainders preserve gcds step by step.
- Decreasing remainders force termination quickly.
- Back-substitution yields Bezout coefficients.
- Fibonacci pairs maximize division steps.
- Coprime pairs have combination one identities.
- Inverse coefficients solve unit congruences.
- Linear combinations are exactly gcd multiples.

Extended algorithms have coefficient histories worth tracking. Iterative coefficient pairs update remainders quotients combinedly. Matrix products encode Euclid steps 2-by-2 determinant one. Continued fraction convergents coincide Bezout coefficients numerators. Half-gcd algorithms speed giant integer practical computations. Students should track coefficients through iterative extended steps in examples.

Subresultant theory has generalizations worth previewing. Polynomial gcds Euclidean algorithms remainder sequences analogize. Sturm sequences sign variations root counts polynomials. Sylvester resultants common root conditions determinants encode. Fraction-free methods exact rational arithmetic growth controls. Students should analogize integer Euclid steps polynomial remainder sequences in examples.

Students should check remainders decrease strictly each step. Students should verify gcd invariance division step pairs. Students should confirm Bezout combinations substitute gcd values. Students should recheck inverses coprime unit conditions necessary. Students should examine Fibonacci worst cases divisions maximize incoming. Students should test coefficients histories back-substitutions reconstruct. Students should verify solutions linear congruences gcd divisibility conditions. Students should check uniqueness modulo reduced inverses classes. Students should confirm termination positive remainder descents. Students should sanity-check steps Lame bounds digit counts.

Students should recheck steps through remainder quotient listings. Students should verify coefficients through combination evaluations. Students should examine inverses through unit congruence products. Students should test termination through decreasing remainder chains. Students should confirm worst cases Fibonacci pair steps. Students should check matrix products encode step combinations. Students should verify congruences through substitution solution families. Students should sanity-check gcds through divisor common maximums.

Students should recheck algorithm through termination invariant audits. Students should verify Bezout through coefficient combination evaluations. Students should examine inverses through coprime congruence products. Students should test worst cases through Fibonacci step counts. Students should confirm solutions through gcd divisibility criteria. Students should sanity-check coefficients through iterative history updates.

Half-gcd splits have recursion worth noting. Divide-and-conquer coefficients recombine matrix products efficiently. Binary gcd uses parity shifts avoiding divisions subtractions. Lehmer algorithms shrink numbers leading digits only. GMP libraries implement subquadratic gcds giant inputs. Students should compare gcd algorithms through operation counts in examples.

Students should sanity-check coefficients through final combination evaluations. Students should verify inverses through product congruence checks. Students should recheck matrix determinant products one identities. Students should examine histories iterative updates accumulate correctly.

## Key ideas

For practice, run Euclid on 1071 and 462 recording remainders. Back-substitute to express 21 as a combination. Invert 17 modulo 3120 using extended Euclid. Solve 14x congruent 30 modulo 100 and list all solutions. Confirm Lame's bound against Fibonacci pair (610, 377) step counts.

Next pages apply inverses in modular arithmetic and RSA contexts. Students proceeding further meet continued fractions encodings of quotients next.
