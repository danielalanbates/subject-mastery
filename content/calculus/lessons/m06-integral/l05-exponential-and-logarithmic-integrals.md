# Exponential and Logarithmic Integrals

When a new drug is tested, pharmacologists measure its concentration in the blood at intervals and compute the area under the concentration curve. That area measures the body's total exposure to the drug. After a dose, the concentration of many drugs falls roughly exponentially, so the area is an integral of an exponential function. This lesson integrates exponential functions, then fills the one gap the power rule left open, which leads to the natural logarithm.

Start with the exponential. The derivative of e to the x is e to the x, so an antiderivative of e to the x is e to the x itself, plus c. With a constant k in the exponent, the chain rule says the derivative of e to the k x is k times e to the k x. So an antiderivative of e to the k x is one over k, times e to the k x. This is a substitution with u equal to k x, done in one's head.

Here is the worked case, a made-up drug. Its concentration t hours after a dose is ten times e to the negative one half t, in milligrams per liter. What is the area under the curve over the first four hours?

Step one: write the integral, from zero to four, of ten e to the negative one half t, d t.

Step two: find an antiderivative. Here k is negative one half, so one over k is negative two. An antiderivative of e to the negative one half t is negative two e to the negative one half t, and ten times that is negative twenty e to the negative one half t.

Step three: check by differentiating. The chain rule brings down negative one half, and negative twenty times negative one half is ten, as required.

Step four: evaluate. At four the antiderivative is negative twenty times e to the negative two, which is about negative two point seven one. At zero it is negative twenty. Subtracting, negative two point seven one minus negative twenty is about seventeen point three milligram hours per liter.

Step five: read the result. As the upper limit grows, e to the negative one half t shrinks toward zero, so the area creeps up toward twenty. The first four hours deliver about eighty-six percent of all the exposure the dose will ever give. Twenty is the starting concentration, ten, divided by the rate constant, one half.

Now the gap. The power rule gives an antiderivative of x to the n for every n except negative one, where it would divide by zero. So what is an antiderivative of one over x? The lesson on exponential and logarithm derivatives found that the derivative of the natural logarithm of x is one over x, for positive x. For negative x, the chain rule shows that the natural logarithm of negative x also has derivative one over x. Both cases are covered by one formula: the integral of one over x, d x, is the natural logarithm of the absolute value of x, plus c.

Why should a logarithm be the area under one over x? Compare the area under one over x from one to two with the area from two to four. Stretch the first region sideways by a factor of two and squash it vertically by a factor of two. Its area is unchanged, and the curve one over x lands exactly on itself, so the first region becomes the second. The two areas are equal. The area from one to four is therefore twice the area from one to two. Doubling the endpoint adds the same amount of area each time, turning multiplication into addition, which is exactly what a logarithm does. Grégoire de Saint-Vincent described this property of the curve in a book of 1647, and Alphonse Antonio de Sarasa linked it to logarithms in 1649. Indeed, the area from one to two is the natural logarithm of two, about zero point six nine three, and from one to four it is twice that.

The usual mistake is to reach for the logarithm whenever a fraction appears. The integral of one over the quantity x squared plus one is not the natural logarithm of the quantity x squared plus one. Differentiate that logarithm and the chain rule produces two x over the quantity x squared plus one, with an extra two x on top. The logarithm pattern needs the top to be the derivative of the bottom, up to a constant. The integral of one over the quantity x squared plus one is in fact the inverse tangent of x, from the lesson on inverse trigonometric functions.

Your turn. Find the integral from zero to one of two x over the quantity x squared plus one, d x. Answer before going on.

Here the top is the derivative of the bottom. Let u be x squared plus one, so d u is two x, d x, and the limits become one and two. The integral becomes the integral from one to two of one over u, d u, which is the natural logarithm of two minus the natural logarithm of one. That is about zero point six nine three, the same number the first module found by tables as the slope of two to the x at zero.

You can now integrate exponential functions, explain why the area under one over x is a logarithm, and tell when the logarithm pattern applies.

## Key ideas

- An antiderivative of e to the k x is one over k times e to the k x, by a substitution with u equal to k x.
- For the made-up drug with concentration ten e to the negative one half t, the area over four hours is about seventeen point three milligram hours per liter, approaching twenty.
- The integral of one over x, d x, is the natural logarithm of the absolute value of x, plus c, filling the power rule's gap at negative one.
- The area under one over x from one to four is twice the area from one to two, which is why that area behaves as a logarithm.
- The logarithm pattern applies only when the top is the derivative of the bottom: the integral of one over x squared plus one is the inverse tangent, not a logarithm.
