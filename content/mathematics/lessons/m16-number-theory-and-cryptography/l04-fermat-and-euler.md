# Fermat and Euler

Imagine calculating seven raised to the power of one hundred million, then finding the remainder when that result is divided by eleven. No computer could easily hold the digits of such a massive number. However, in the realm of number theory, there is a secret shortcut. By using the work of Pierre de Fermat and Leonhard Euler, we can find that remainder in seconds using mental math. These theorems allow us to shrink enormous exponents to a manageable size. They form the mathematical backbone of the encryption protecting your credit card numbers every time you shop online.

Fermat’s Little Theorem is a major bridge between modular arithmetic and the world of exponents. Pierre de Fermat noticed a strange pattern: if you take any prime number, let’s call it p, and any other number x that is not a multiple of p, then x raised to the power of p minus one is always congruent to one modulo p. This means that if you divide that large power by p, the remainder is guaranteed to be one. This discovery turned out to be the foundation for much of modern number theory and digital security.

Let’s try a small example. Let the prime number p be five and choose x to be three. Fermat’s theorem predicts that three raised to the power of four should be congruent to one modulo five. Three to the fourth power is eighty-one. When we divide eighty-one by five, it goes in sixteen times with a remainder of one. The theorem holds. This creates a cycle. If three to the fourth power is one, then three to the eighth power is also one. Every four steps, the remainder resets to one.

The reason this works is elegant. Consider the set of remainders modulo five, excluding zero: one, two, three, and four. If you multiply each by three and find the new remainders, you get three, one, four, and two. These are the same numbers, just shuffled. When you multiply the original set together and compare it to the product of the shuffled set, the factors cancel out. This leaves us with the clean result of one. This shuffling property is a fundamental characteristic of prime numbers when we use modular arithmetic.

A century later, Leonhard Euler realized this pattern was not just for primes. He generalized the idea to work with any integer n using the Euler totient function, represented by the Greek letter phi. The totient of n, written as phi of n, counts how many numbers between one and n are relatively prime to n. Relatively prime means they share no common factors other than one. For a prime number p, every number smaller than it is relatively prime, so phi of p is simply p minus one.

Let’s calculate the totient of ten. The numbers from one to ten are one through ten. We discard any that share a factor with ten. Two, four, six, eight, and ten are out because they are even. Five is out because it divides ten. That leaves one, three, seven, and nine. There are four such numbers, so phi of ten equals four. Euler’s Theorem states that if x and n are relatively prime, then x raised to the power of phi of n is congruent to one modulo n.

This brings us back to our opening puzzle: seven raised to the power of one hundred million modulo eleven. Euler’s Theorem tells us that exponents live in their own modular world. If we work modulo n, we can reduce the exponent modulo phi of n. To solve our puzzle, we first find phi of eleven. Since eleven is prime, phi of eleven is ten. We then take our huge exponent, one hundred million, and divide it by ten. The remainder of that division is zero.

Since the remainder is zero, seven raised to the power of one hundred million is congruent to seven raised to the power of zero modulo eleven. Anything to the power of zero is one. A calculation that seemed impossible becomes trivial. This ability to shrink powers is the final piece needed to understand modern cryptography. In our next lesson, we will see how these cycles allow two people to exchange secret messages. We will combine Euclid’s algorithm with Euler’s theorem to build the Rivest-Shamir-Adleman, or RSA, algorithm.

## Key ideas

- Fermat's Little Theorem states that for a prime p and an integer x not divisible by p, x raised to the power of p minus one is congruent to one modulo p.
- Euler's totient function, phi of n, counts the number of integers from one to n that are relatively prime to n.
- For any prime number p, the value of the totient function phi of p is always p minus one.
- Euler's Theorem generalizes Fermat's discovery, stating that x raised to the power of phi of n is congruent to one modulo n, provided x and n share no common factors.
- These theorems allow us to simplify modular exponentiation by reducing the exponent modulo the totient of the modulus.
