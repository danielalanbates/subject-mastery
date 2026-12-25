# Integration by Partial Fractions

When two chemicals react molecule for molecule, the reaction slows as both are used up. In one common case, which chemists call second order, the speed at each moment is proportional to the amount left of the first chemical times the amount left of the second. Take a made-up case with simple numbers: two units of the first chemical, three of the second, and a rate constant of one. After x units have reacted, two minus x and three minus x remain, so the rate is the quantity two minus x, times the quantity three minus x. How long does it take to make one unit?

Time comes from the rate by an earlier idea. The rate is the derivative of x with respect to time, so by the inverse function rule the derivative of time with respect to x is one over the rate. Integrating gives the time: the integral from zero to one of one over the product of two minus x and three minus x, d x. That integrand is a rational function, a polynomial divided by a polynomial, and neither substitution nor parts fits it. Partial fractions does: split the fraction into simpler fractions, each of which integrates to a logarithm.

Why should such a split exist? Run it forward. Add one over two minus x and negative one over three minus x, using the common denominator. The numerator becomes three minus x, minus the quantity two minus x, which is one. So those two simple fractions add up to exactly our integrand. Partial fractions is that addition run backward: when the denominator factors into distinct straight-line pieces, the fraction equals a sum of constants over those pieces.

Here is the worked case, doing the split from scratch.

Step one: write the form. Set one over the product of two minus x and three minus x equal to m over two minus x, plus n over three minus x, where m and n are unknown constants.

Step two: clear the denominators. Multiply both sides by the product. The left side becomes one. The right side becomes m times the quantity three minus x, plus n times the quantity two minus x.

Step three: choose helpful values of x. Both sides are straight-line expressions in x that agree wherever the fractions make sense, so they agree everywhere, even at two and three. At x equal to two, the n term vanishes and the equation reads one equals m times one, so m is one. At x equal to three, the m term vanishes and one equals n times negative one, so n is negative one.

Step four: check the split. At zero the original fraction is one sixth. The split gives one half minus one third, also one sixth.

Step five: integrate each piece. An antiderivative of one over two minus x is the negative natural logarithm of two minus x; the minus sign comes from the chain rule, since the inside has derivative negative one. Likewise for three minus x. So an antiderivative of the whole integrand is the natural logarithm of three minus x, minus the natural logarithm of two minus x.

Step six: evaluate from zero to one. At one, that is the natural logarithm of two, because the natural logarithm of one is zero. At zero, it is the natural logarithm of three halves. The difference is the natural logarithm of four thirds, about zero point two nine time units.

The same formula answers a sharper question. Making one and a half units takes the natural logarithm of two, about zero point six nine. So the next half unit takes longer than the whole first unit. As x approaches two, the first chemical runs out, the natural logarithm of two minus x heads to negative infinity, and the time grows without bound. In this model the reaction never quite finishes.

Two refinements cover other denominators. A repeated factor, such as x minus one squared, needs a term for each power: a constant over x minus one and another over x minus one squared. A factor like x squared plus one, with no real zeros, gets a numerator m x plus n, and leads to a logarithm and an inverse tangent.

The usual mistake is to split a fraction whose top is not of lower degree than its bottom. Try x squared over the quantity x squared minus one. No sum of constants over x minus one and x plus one can equal it, because for very large x such a sum shrinks toward zero, while x squared over x squared minus one stays near one. Divide first: x squared over x squared minus one is one, plus one over x squared minus one. Only the leftover fraction gets split.

Your turn. Split three over the product of x and x plus three into two simple fractions, and give an antiderivative. Answer before going on.

Write it as m over x plus n over x plus three, and clear denominators: three equals m times the quantity x plus three, plus n times x. At x equal to zero, three equals three m, so m is one. At x equal to negative three, three equals negative three n, so n is negative one. The split is one over x minus one over x plus three. An antiderivative is the natural logarithm of the absolute value of x, minus the natural logarithm of the absolute value of x plus three, plus a constant.

You can now split a rational function into partial fractions, dividing first when needed, and integrate the pieces.

## Key ideas

- Partial fractions reverses the addition of fractions, writing a rational function as a sum of constants over the factors of its denominator.
- The constants are found by clearing denominators and choosing values of x that make one factor zero.
- One over the product of two minus x and three minus x splits into one over two minus x, minus one over three minus x.
- In the made-up reaction, making one unit takes the natural logarithm of four thirds, about zero point two nine time units.
- When the numerator's degree is not lower than the denominator's, divide first, as x squared over x squared minus one is one plus one over x squared minus one.
