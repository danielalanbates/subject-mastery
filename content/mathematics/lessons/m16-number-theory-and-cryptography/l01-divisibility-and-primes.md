# Divisibility and Primes

Write any three-digit number twice in a row, such as 285,285. The result is always divisible by seven, by eleven and by thirteen. The trick works because writing 285 twice is the same as multiplying it by 1,001, and 1,001 is seven times eleven times thirteen. This module studies questions like this: what divides what, and which numbers everything else is built from.

Say that d divides n when n equals d times some integer. Three divides twelve, because twelve is three times four. Be careful with the wording: "three divides twelve" is a statement, true or false, while "twelve divided by three" is a calculation with the answer four.

One property does a great deal of work. If d divides two numbers, it divides their sum and their difference. The reason is a single line: if m is d times j and n is d times k, then m plus n is d times the quantity j plus k, and m minus n is d times the quantity j minus k. Seven divides 700 and 707, so it divides their sum, 1,407.

When d does not divide n, there is a remainder. The division theorem says that for any integer n and any positive integer d, there is exactly one way to write n as a quotient times d, plus a remainder that is at least zero and less than d. Seventeen is three times five, plus two, so dividing seventeen by five gives quotient three and remainder two. Negative seventeen is negative four times five, plus three, so the remainder is three.

The usual mistake is to give negative two as that remainder, because seventeen leaves two. Some calculators and programming languages do report negative two. This course always takes the remainder from zero up to one less than the divisor, so every integer has exactly one of d possible remainders.

A prime is a whole number greater than one whose only positive divisors are one and itself. Two, three, five, seven and eleven are prime. A whole number greater than one that is not prime is called composite: nine is three times three. One is not prime, by agreement, and the reason is uniqueness. Every whole number greater than one can be written as a product of primes in exactly one way, apart from order: twelve is two times two times three, and no other set of primes works. If one counted as prime, twelve could also be one times two times two times three, and uniqueness would fail.

Are there infinitely many primes? Euclid, around 300 BC, gave the argument met in the lesson on proof by contradiction. Take any finite list of primes. Multiply them and add one. That new number leaves remainder one when divided by any prime on the list, because it is one more than a multiple of each. So none of the listed primes divides it. But every whole number greater than one has some prime divisor, so its prime divisors are primes missing from the list. The new number need not be prime itself. For the list three and five, the product plus one is sixteen, which is not prime, yet its only prime factor, two, is missing from the list. For the list two, three and seven, the product plus one is forty-three, a new prime. Either way, no finite list contains every prime.

To find primes, use the sieve of Eratosthenes, devised in the third century BC by the same scholar who estimated the size of the Earth. An earlier lesson counted the primes up to thirty with it; here it runs to one hundred.

Step one: write down the whole numbers from two to one hundred. That is ninety-nine numbers. Step two: two is prime. Strike out every larger multiple of two, from four to one hundred. That removes forty-nine numbers and leaves fifty. Step three: the next survivor, three, is prime. Strike out its multiples, but start at nine, three times three, because six was already struck as a multiple of two. That removes sixteen more and leaves thirty-four. Step four: five is prime. Start at twenty-five, and strike twenty-five, thirty-five, fifty-five, sixty-five, eighty-five and ninety-five, six numbers, leaving twenty-eight. Step five: seven is prime. Start at forty-nine, and strike forty-nine, seventy-seven and ninety-one, leaving twenty-five. Step six: stop. The next survivor is eleven, and eleven times eleven is 121, beyond one hundred. Twenty-five primes remain.

Two reasons make the sieve efficient. Each round starts at the square of the prime, because any smaller multiple has a smaller prime factor and was already struck. And the sieve can stop once the square passes the limit, because a composite number up to one hundred is a product of two factors, and they cannot both exceed ten. So it must have a prime factor of ten or less.

Your turn. Is 323 prime? Which primes do you need to try? Answer before going on.

Seventeen times seventeen is 289 and eighteen times eighteen is 324, so a factor pair of 323 must include a number of seventeen or less. Try the primes up to seventeen. Two, three, five, seven, eleven and thirteen fail, but seventeen works: 323 is seventeen times nineteen. It is composite.

You can now find quotients and remainders for any integer, explain why the primes never run out, and run the sieve knowing where each round starts and when to stop.

## Key ideas

- The number d divides n when n is d times an integer, and a number dividing two others also divides their sum and difference.
- Every integer n can be written uniquely as a quotient times d plus a remainder from zero to d minus one, so negative seventeen leaves remainder three on division by five.
- One is not prime because counting it would spoil the unique factorization of every whole number into primes.
- Any finite list of primes, multiplied together with one added, gives a number whose prime factors are all missing from the list.
- The sieve of Eratosthenes starts each round at the square of the prime and can stop at the square root of the limit, leaving twenty-five primes up to one hundred.
