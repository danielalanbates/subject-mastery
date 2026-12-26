# Integration by Parts

The derivative of the natural logarithm is one over x, one of the simplest results in the course. Now run it the other way. What function has the natural logarithm of x as its derivative? None of the rules so far will say. Substitution finds no inside expression to work on. Yet the answer is short: x times the natural logarithm of x, minus x. Differentiate it and see. The product rule turns x times the natural logarithm of x into the natural logarithm of x plus one, and the minus x removes the one. The method that finds such answers, instead of guessing them, is integration by parts. It is the product rule run backward.

Start from the product rule. For two functions u and v of x, the derivative of u times v is u times the derivative of v, plus v times the derivative of u. Integrate both sides. The left side, an integral of a derivative, gives back u times v. Rearranging, and writing d v for the derivative of v times d x, and d u likewise, gives the rule: the integral of u, d v, equals u times v, minus the integral of v, d u.

Why should trading one integral for another help? Because the trade changes which factor gets differentiated. The rule takes a product, differentiates one factor, u, and integrates the other, d v. If differentiating u makes it simpler, and integrating d v does not make it worse, the new integral is easier than the old. Choosing the parts is the whole skill.

Here is the worked case: the integral from zero to one of x times e to the x, d x.

Step one: choose the parts. Differentiating x gives one, which is simpler. Integrating e to the x gives e to the x, which is no worse. So let u be x and d v be e to the x, d x.

Step two: find the missing pieces. Then d u is just d x, and v is e to the x.

Step three: apply the rule. The integral of x e to the x, d x, equals x e to the x, minus the integral of e to the x, d x. That last integral is easy: e to the x. So an antiderivative is x e to the x minus e to the x.

Step four: evaluate from zero to one. At one, it is e minus e, which is zero. At zero, it is zero minus one, which is negative one. Zero minus negative one is one. The area is exactly one.

Step five: check by differentiating. The product rule turns x e to the x into e to the x plus x e to the x. Subtract the derivative of e to the x, which is e to the x, and what remains is x e to the x, the function we started with.

The opening answer comes the same way. For the integral of the natural logarithm of x, d x, take u to be the natural logarithm of x and d v to be plain d x. Then d u is one over x, d x, and v is x. The rule gives x times the natural logarithm of x, minus the integral of x times one over x, d x. That last integrand is just one, whose integral is x. So the answer is x times the natural logarithm of x, minus x, plus a constant. The trick was to treat the missing second factor as one.

The usual mistake is a poor choice of parts. Take x e to the x again, but let u be e to the x and d v be x, d x. Then v is x squared over two, and the new integral is of x squared over two times e to the x, a higher power than before. The method has not failed; it has been pointed the wrong way. A useful habit is to let u be the factor that simplifies when differentiated: a logarithm, which turns into a power, or a power of x, which drops a degree each time. Exponentials and sines are good choices for d v, because they integrate without growing. The second common slip is losing the minus sign in front of the new integral.

Brook Taylor, remembered for Taylor series, is usually credited with first publishing it, in his book on increments of 1715, though earlier geometric arguments come close to the same idea.

Your turn. Find the integral from zero to pi of x times the sine of x, d x. Answer before going on.

Let u be x, so d u is d x, and let d v be the sine of x, d x, so v is the negative cosine of x. The rule gives negative x times the cosine of x, plus the integral of the cosine of x, which is the sine of x. So an antiderivative is negative x cosine x, plus sine x. At pi, the cosine is negative one and the sine is zero, giving pi. At zero, everything is zero. The answer is pi. A check from earlier: one arch of the sine curve has area two, and the factor x weights each strip of the arch by its position. The arch is balanced around its middle, pi over two, so the weighted total is pi over two times two, which is pi.

You can now choose parts that simplify, apply the rule to definite and indefinite integrals, and integrate the natural logarithm.

## Key ideas

- Integration by parts reverses the product rule: the integral of u, d v, equals u times v minus the integral of v, d u.
- Choose u as the factor that gets simpler when differentiated, such as a power of x or a logarithm, and d v as a factor that integrates without growing.
- The integral from zero to one of x times e to the x is exactly one, with antiderivative x e to the x minus e to the x.
- The natural logarithm of x integrates to x times the natural logarithm of x, minus x, by taking d v to be plain d x.
- Letting u be e to the x in x times e to the x raises the power of x, a sign the parts were chosen the wrong way round.
