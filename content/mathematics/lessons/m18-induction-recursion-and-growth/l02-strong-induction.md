# Strong Induction

Chicken McNuggets were at one time sold in boxes of six, nine and twenty. Which orders could be made exactly? Twelve could, as two sixes. Fifteen could, as six plus nine. Twenty-three could not: neither twenty-three nor three, the amount left after a box of twenty, is a sum of sixes and nines. Keep going and the gaps thin out. Forty-three is the last number that cannot be made, and every number from forty-four up can. Proving that last claim needs a form of induction in which the step looks further back than one case.

Strong induction keeps the base case and changes the hypothesis. To prove the statement for k plus one, it assumes the statement for every case from the start up to k, not just for k alone. That sounds more powerful, but it is not a new principle. Apply ordinary induction to the statement "the claim holds for every number up to n", and the weak form proves exactly what the strong form promises. What changes is convenience. Strong induction is the right tool when a case breaks into smaller cases whose sizes you cannot predict, or when it rests on a case several steps back.

Here is the worked case: every whole number from two upward is a prime or a product of primes. A prime, from the number theory module, is a whole number above one whose only positive divisors are one and itself. Step one: name the statement for n, that n is a prime or a product of primes. Step two: the base case. Two is prime. Step three: the hypothesis. Assume that, for some k at least two, every number from two up to k is a prime or a product of primes. The target is k plus one. Step four: if k plus one is prime, the target holds at once. Step five: otherwise k plus one has a divisor other than one and itself, so it equals r times s, with r and s both between two and k. The hypothesis covers both, since both lie in the range already assumed. Each is a prime or a product of primes, so their product, k plus one, is a product of primes. Step six: watch it work on eighty-four. Eighty-four is not prime; it is twelve times seven. Seven is prime. Twelve is three times four, and four is two times two. So eighty-four is two times two times three times seven. Notice what the step needed: facts about twelve and seven, nowhere near eighty-three. A hypothesis about eighty-three alone would have been useless.

This proves that a factorization exists. That it is unique, the same primes however you start, is a separate theorem, and this argument says nothing about it.

Now the McNuggets. The claim is that every number from forty-four up is a sum of sixes, nines and twenties. The step is simple: if n minus six can be made, add one box of six and n can be made. That step reaches back six places, so it needs six base cases in a row. Forty-four is six times four, plus twenty. Forty-five is nine times five. Forty-six is six plus two twenties. Forty-seven is nine plus three sixes plus twenty. Forty-eight is six times eight. Forty-nine is nine plus two twenties. For any n from fifty on, n minus six lies between forty-four and n minus one, so the strong hypothesis covers it, and one more box of six finishes the job.

And why is forty-three impossible? Any mix of sixes and nines is a multiple of three, and it is never exactly three. Using no twenties leaves forty-three, which is not a multiple of three. One twenty leaves twenty-three, not a multiple of three either. Two twenties leave three, a multiple of three but too small to make. So forty-three cannot be made.

The usual mistake is to check too few base cases. Suppose you checked only forty-four and then used the six-box step. That proves fifty, fifty-six, sixty-two and so on, but says nothing about forty-five or fifty-one. The rule: when the step reaches back r places, you need r consecutive base cases, so that every number has a chain leading down to one of them. The same mistake appears whenever a step uses two earlier cases. If the step for n uses n minus one and n minus two, the base must include the first two cases, not one.

Your turn. Stamps come in four-cent and seven-cent values. Make eighteen, nineteen, twenty and twenty-one cents, and explain why that settles every amount from eighteen up. Answer before going on.

Eighteen is one four plus two sevens. Nineteen is three fours plus one seven. Twenty is five fours. Twenty-one is three sevens. The step adds a four-cent stamp, so it reaches back four places, and these four consecutive amounts are exactly the base cases it needs. Any amount from twenty-two on is four more than an amount already covered. Seventeen, by the way, cannot be made: after none, one or two sevens, what is left is seventeen, ten or three, and none of those is a multiple of four.

You can now choose between weak and strong induction, set the right number of base cases, and prove that every number from two upward factors into primes.

## Key ideas

- Strong induction assumes the statement for every case up to k to prove it for k plus one, and it follows from ordinary induction.
- Every whole number from two upward is a prime or a product of primes, because a number that is not prime splits into two smaller factors already covered.
- Eighty-four splits as twelve times seven and then as two times two times three times seven, using cases far below eighty-three.
- With boxes of six, nine and twenty, forty-three cannot be made, and every number from forty-four up can, by six base cases and a step that adds a six.
- A step that reaches back r places needs r consecutive base cases.
