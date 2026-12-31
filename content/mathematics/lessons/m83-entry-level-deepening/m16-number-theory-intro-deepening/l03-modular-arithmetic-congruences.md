# Modular Arithmetic and Congruences

## Overview

Congruences compare numbers by their remainders, turning divisibility into equations. This lesson defines congruence modulo m, develops arithmetic in residue classes, and solves linear congruences. Fermat's little theorem and Euler's theorem preview exponent reductions used in primality testing.

## Residue Classes

Integers a and b are congruent modulo m when m divides a minus b. Addition, subtraction, and multiplication respect congruence classes, so computations may reduce inputs freely. Division requires inverses: cancel a factor only when coprime to the modulus. Residue systems complete modulo m list classes 0 through m minus one.

A linear congruence ax congruent b (mod m) has solutions exactly when gcd(a,m) divides b, then gcd-many solutions modulo m. Euler's theorem states a^phi(m) congruent one for units a. Fermat's little theorem is Euler's special case for prime moduli. Exponent reduction modulo m minus one handles large powers with prime moduli.

## Cancellation Caveats

Zero divisors modulo composites block cancellation: 2 times 3 congruent 6, but 2 times 6 congruent 12, both 0 modulo 6, yet 3 not congruent 6. Units are exactly the cancellable residues. Euler's totient counts units and governs exponent cycles. These caveats explain why prime moduli dominate modular practice.

- Congruence means equal remainders modulo m.
- Arithmetic respects residue class operations.
- Cancellation needs coprime factors only.
- Linear congruences solvable iff gcd divides target.
- Euler theorem reduces unit exponents modulo phi.
- Fermat handles prime modulus exponents specially.
- Zero divisors break naive cancellation.

Calendar congruences have cycles worth computing. Weekday shifts modulo seven date arithmetic problems solve. Easter computus lunar solar cycles congruence algorithms. Zeller formulas weekday computations calendars direct. Leap cycles Gregorian four-hundred year congruences periodicities. Students should compute calendar shifts through modular weekday counts in examples.

Hash functions have modular designs worth recognizing. Polynomial rolling hashes residues string comparisons accelerate. Checksums modulo eleven ISBN validations error detections. Linear congruential generators pseudorandom residues sequences produce. Moduli choices periods maximize generator quality statistically. Students should evaluate hash residues collisions detecting tampering in examples.

Students should check congruence divisibility difference moduli present. Students should verify operations preserve classes arithmetic combinations. Students should confirm cancellations coprime factor conditions required. Students should recheck linear solvability gcd divides targets. Students should examine Euler reductions exponents phi cycles. Students should test Fermat prime exponent reductions apply. Students should verify zero divisor failures composite cancellations. Students should check residues completeness systems modulo representatives. Students should confirm solutions counts gcd many classes. Students should sanity-check powers repeated reduction steps verify numerically.

Students should recheck classes through remainder equalities. Students should verify operations through representative substitutions. Students should examine cancellations through coprime condition checks. Students should test solutions through direct congruence substitutions. Students should confirm reductions through Euler totient cycles. Students should check Fermat conditions prime moduli apply. Students should verify counts through residue system listings. Students should sanity-check computations through alternative reduction paths.

Students should recheck congruences through class operation audits. Students should verify solvability through gcd divisibility checks. Students should examine exponents through Euler Fermat reductions. Students should test cancellations through coprime factor conditions. Students should confirm solutions through substitution verifications. Students should sanity-check residues through complete system listings.

Discrete logarithms have exponent inverting difficulties worth noting. Primitive roots generate unit groups cyclically modulo primes. Baby-step giant-step algorithms square root time complexities. Index calculus methods large prime fields attack feasibly. Pohlig-Hellman smooth order factorizations exploit group structures. Students should solve small discrete logarithms comparing methods in examples.

Students should recheck exponents through cycle length determinations. Students should verify discrete logarithms through exponentiation inverse checks. Students should examine primitive roots generate unit groups cyclically. Students should test baby-step giant-step matches through interval tables. Students should sanity-check reductions through repeated squaring verifications numerically.

## Key ideas

For practice, compute 3^100 modulo 7 by Fermat reduction. Solve 6x congruent 8 modulo 14 and list solutions. Find all residues modulo 10 satisfying x^2 congruent 1. Verify Euler theorem for a equals 2, m equals 9. Explain why 2 cannot cancel from 2 times 3 congruent 2 times 6 modulo 6.

Later lessons deploy congruences in primality tests and RSA encryptions. Students continuing onward meet Chinese remainder recombinations of solution sets next.
