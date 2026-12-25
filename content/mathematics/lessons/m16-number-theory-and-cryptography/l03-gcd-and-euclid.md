# GCD and Euclid's Algorithm

You have a tap, a five-litre jug and a three-litre jug, with no markings. Can you measure exactly four litres? Swap them for a six-litre jug and a four-litre jug, and try for exactly one litre. The first can be done and the second never can. The difference lies in each pair's greatest common divisor.

The greatest common divisor, or GCD, of two positive integers is the largest integer that divides both. The GCD of six and four is two, and the GCD of five and three is one. Two numbers whose GCD is one are called coprime. Listing divisors is hopeless for large numbers. Euclid's Elements, from around 300 BC, gives a better method, now called Euclid's algorithm.

It rests on one observation. Divide m by n, getting a quotient q and a remainder r, so that m is q times n plus r. Any number dividing both m and n also divides m minus q times n, which is r. Any number dividing both n and r also divides q times n plus r, which is m. So the pair m and n has exactly the same common divisors as the pair n and r, and therefore the same GCD. Repeat. The remainders shrink and cannot go below zero, so eventually one is zero. When the pair is some number and zero, the GCD is that number, since every number divides zero.

Here is the worked case: the GCD of ninety-one and thirty-five. Step one: ninety-one is two thirty-fives, which is seventy, plus twenty-one. Next pair: thirty-five and twenty-one. Step two: thirty-five is one twenty-one plus fourteen. Next pair: twenty-one and fourteen. Step three: twenty-one is one fourteen plus seven. Next pair: fourteen and seven. Step four: fourteen is two sevens exactly, with remainder zero. The last remainder that was not zero is seven, so the GCD is seven. Check: ninety-one is seven times thirteen, thirty-five is seven times five, and thirteen and five share no divisor except one.

Now run the steps backwards. Step three says seven is twenty-one minus fourteen. Step two says fourteen is thirty-five minus twenty-one, so seven is twenty-one minus the quantity thirty-five minus twenty-one, which is two twenty-ones minus one thirty-five. Step one says twenty-one is ninety-one minus two thirty-fives. Substituting, seven is two ninety-ones minus five thirty-fives. Check: two times ninety-one is 182, five times thirty-five is 175, and the difference is seven.

This is known as Bézout's identity: the GCD of two integers can always be written as one integer times the first plus another integer times the second, and the backward pass of Euclid's algorithm finds them. Conversely, every combination is a multiple of the GCD, since the GCD divides both numbers. So the combinations are exactly the multiples of the GCD.

Now the jugs. Every amount you can make is a combination of the two sizes: fills of one jug minus emptyings of the other. With jugs of six and four litres, every combination is a multiple of two, so one litre is impossible. With five and three, the GCD is one, and four is two fives minus two threes. In practice: fill the five and pour it into the three, leaving two. Empty the three and pour in the two. Fill the five again and top up the three, leaving four.

Bézout's identity also settles the question left open in the lesson on modular arithmetic, about when a number has an inverse. If x and n are coprime, then one equals some s times x plus some t times n, so s times x is congruent to one modulo n, and s is an inverse. For three modulo ten, one is ten minus three times three, so negative three is an inverse, which is congruent to seven, as found before. If x and n share a factor greater than one, that factor would have to divide one, so no inverse exists.

The least common multiple, or LCM, of two positive integers is the smallest positive integer that both divide. It is tied to the GCD by a neat rule: the GCD times the LCM equals the product of the two numbers. The reason is that each number is the GCD times a leftover part, and the two leftovers are coprime. The LCM must contain the GCD once and each leftover once, no more. For ninety-one and thirty-five, the leftovers are thirteen and five, so the LCM is seven times thirteen times five, which is 455. Check: 455 is five times ninety-one and thirteen times thirty-five.

The usual mistake is to take the product as the LCM. Ninety-one times thirty-five, 3,185, is a common multiple, but not the least; it is seven times too big. The product equals the LCM only when the two numbers are coprime.

Your turn. Use Euclid's algorithm to find the GCD of eighty-four and thirty-six, then use it to find their LCM. Answer before going on.

Eighty-four is two thirty-sixes, seventy-two, plus twelve. Thirty-six is three twelves exactly. So the GCD is twelve. The LCM is eighty-four times thirty-six divided by twelve, which is eighty-four times three, or 252. Check: 252 is three eighty-fours and seven thirty-sixes.

You can now run Euclid's algorithm by ear, reverse it to get Bézout's identity, find inverses, and get the LCM from the GCD.

## Key ideas

- Replacing a pair m and n by n and the remainder of m on division by n keeps the same common divisors, which is why Euclid's algorithm finds the GCD.
- Euclid's algorithm on ninety-one and thirty-five gives remainders twenty-one, fourteen, seven and zero, so the GCD is seven.
- Bézout's identity says the GCD is a combination of the two numbers, as seven is two ninety-ones minus five thirty-fives.
- A number has an inverse modulo n exactly when it is coprime to n, and Bézout's identity produces that inverse.
- The GCD times the LCM equals the product of the two numbers, so the LCM of ninety-one and thirty-five is 455.
