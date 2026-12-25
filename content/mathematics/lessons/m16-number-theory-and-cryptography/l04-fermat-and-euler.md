# Fermat and Euler

What is the remainder when three to the power one hundred is divided by seven? Three to the hundredth has forty-eight digits, yet the remainder can be found in your head in under a minute. Two theorems, Fermat's and Euler's, make it easy, and one idea lies behind both.

Start by watching the powers of three modulo seven. Three to the first is three. Three squared is nine, which leaves two. Multiply by three again: six. Again: eighteen, which leaves four. Again: twelve, which leaves five. Again: fifteen, which leaves one. Once a power leaves one, the next power is back to three and the pattern repeats. So the remainders cycle three, two, six, four, five, one, with a period of six. Six is one less than seven, and that is no accident.

Fermat's little theorem says: if p is a prime and x is a whole number that p does not divide, then x to the power p minus one is congruent to one modulo p. Pierre de Fermat stated it in a letter to Bernard Frénicle de Bessy in 1640. In paraphrase, he wrote that he would send the proof if he did not fear it would be too long. Leonhard Euler proved it in 1736.

Here is the idea, shown with three and seven. Take the six nonzero remainders, one through six, and multiply each by three. The results leave three, six, two, five, one and four: the same six numbers in a different order. That is forced. No product can leave zero, because seven is prime and divides neither factor. And no two can leave the same remainder, since if three times i and three times j matched, multiplying both by five, the inverse of three modulo seven, would make i and j match. So multiplying by three only shuffles the remainders.

Now multiply all six shuffled numbers together. On one hand, the product is three to the sixth times one times two and so on up to six. On the other hand, it is the same six remainders in a new order, so it is congruent to one times two up to six. That product, 720, shares no factor with seven, so it has an inverse, and we may cancel it from both sides, as the lesson on modular arithmetic allowed. What remains is three to the sixth congruent to one. The same argument works for any prime and any number it does not divide.

Here is the worked case: three to the hundredth modulo seven. Step one: seven is prime and does not divide three, so by Fermat's theorem, three to the sixth is congruent to one. Step two: divide the exponent by six. One hundred is sixteen sixes, ninety-six, plus four. Step three: so three to the hundredth is three to the sixth, sixteen times over, times three to the fourth. Each three to the sixth counts as one, so the whole thing is congruent to three to the fourth. Step four: three to the fourth is eighty-one, and eighty-one is seventy-seven plus four. The remainder is four. Step five: check against the cycle. The cycle has length six, one hundred leaves four on division by six, and the fourth entry of three, two, six, four is four.

The usual mistake is to reduce the exponent by the modulus instead of by the cycle length. One hundred leaves two on division by seven, so someone might compute three squared, nine, and answer two. Exponents repeat every p minus one steps, not every p steps, so the exponent is reduced modulo six.

Euler extended the theorem to any modulus. For a positive integer n, Euler's totient function, phi of n, counts the whole numbers from one to n that share no factor with n. For a prime p, phi of p is p minus one. For fifteen, inclusion and exclusion from the counting module gives the answer: fifteen numbers, minus five multiples of three, minus three multiples of five, plus one for fifteen itself, counted twice, leaves eight. They are one, two, four, seven, eight, eleven, thirteen and fourteen. For a product of two different primes, the count is always one less than the first prime times one less than the second. For fifteen, that is two times four, which is eight.

Euler's theorem, published in the 1760s, says that if x and n share no factor greater than one, then x to the power phi of n is congruent to one modulo n. The proof is the same shuffle, using only the numbers coprime to n. Multiply the eight numbers coprime to fifteen by seven and you get seven, fourteen, thirteen, four, eleven, two, one and eight, the same eight shuffled. So seven to the eighth is congruent to one modulo fifteen.

Your turn. Find the remainder when two to the power thirty-five is divided by fifteen. Answer before going on.

Two and fifteen share no factor, and phi of fifteen is eight, so two to the eighth is congruent to one. Thirty-five is four eights, thirty-two, plus three. So two to the thirty-fifth is congruent to two cubed, which is eight. The remainder is eight.

Running the theorem backwards needs care. Passing the test does not prove a number prime: 341 is eleven times thirty-one, yet two to the 340th leaves one on division by 341.

You can now shrink a huge exponent with either theorem, compute phi for a product of two primes, and explain the shuffle behind both.

## Key ideas

- Fermat's little theorem says that if a prime p does not divide x, then x to the power p minus one is congruent to one modulo p.
- Multiplying the nonzero remainders by x only shuffles them, so cancelling their product proves the theorem.
- Three to the hundredth leaves four on division by seven, because the exponent is reduced modulo six, and one hundred leaves four.
- Euler's totient phi of n counts the numbers up to n coprime to n, and phi of fifteen is two times four, which is eight.
- Euler's theorem says x to the power phi of n is congruent to one modulo n whenever x and n are coprime, so two to the thirty-fifth leaves eight modulo fifteen.
