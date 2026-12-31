# Taylor and Maclaurin Series

The lesson on the ratio test added up ten to the n over n factorial, got about twenty-two thousand twenty-five, and stated without proof that the sum is e to the tenth, minus one. Why should a sum of powers of ten over factorials know anything about e? Because a function's power series, if it has one, is fixed by the function's derivatives at a single point, and the derivatives of e to the x are as simple as derivatives get.

Suppose a function f equals a power series with center c on some interval around c. Put x equal to c: every term but the first vanishes, so the constant term is f of c. Differentiate the series term by term, as the previous lesson allows, and put x equal to c again. Only the term from x minus c to the first power survives, so its coefficient is f prime of c. Differentiate a second time: the term with x minus c squared becomes two times its coefficient, so that coefficient is the second derivative at c, divided by two. After n derivatives, the term with x minus c to the n has become n factorial times its coefficient, while earlier terms have vanished and later terms still carry a factor of x minus c. So the coefficient of x minus c to the n must be the n-th derivative of f at c, divided by n factorial.

That series is called the Taylor series of f centered at c. Brook Taylor published it in 1715, though James Gregory had used such series in 1671. When the center is zero it is called a Maclaurin series, after Colin Maclaurin, whose Treatise of Fluxions of 1742 used that case heavily and credited Taylor. The argument also proves uniqueness: a function has at most one power series at a given center, however the series is found.

Now e to the x, centered at zero. Every derivative of e to the x is e to the x, which is one at zero, so every coefficient is one over n factorial. The series is one, plus x, plus x squared over two factorial, plus x cubed over three factorial, and so on. Its radius is infinite, and the next lesson shows that it equals e to the x for every x. Put x equal to ten. Then e to the tenth is one plus the sum of ten to the n over n factorial, from n equal to one. That sum is therefore e to the tenth minus one, about twenty-two thousand twenty-five point five.

Here is the worked case: the Maclaurin series of the sine.

Step one: list the derivatives. Sine, cosine, negative sine, negative cosine, then sine again: the cycle repeats every four derivatives.

Step two: evaluate at zero. Sine of zero is zero and cosine of zero is one, so the values run zero, one, zero, negative one, and then repeat.

Step three: divide by the factorials. The even coefficients vanish. The coefficient of x is one, of x cubed negative one over three factorial, or negative one sixth, and of x to the fifth one over five factorial, or one over one hundred twenty.

Step four: write the series. The sine of x is x, minus x cubed over six, plus x to the fifth over one hundred twenty, and so on, with odd powers only and alternating signs. Odd powers fit, because the sine of negative x is the negative of the sine of x.

Step five: check it. At x equal to one half, the first term gives zero point five. Subtracting one eighth over six, about zero point zero two zero eight, leaves about zero point four seven nine two. Adding one thirty-second over one hundred twenty brings it to about zero point four seven nine four three, which is the sine of one half to five decimal places.

The cosine needs no new derivatives. Differentiate the sine series term by term, and the cosine of x appears as one, minus x squared over two factorial, plus x to the fourth over four factorial, and so on. The Kerala school had both series, again credited to Madhava, and Newton found the sine series independently in the late 1660s.

The usual mistake is to forget the factorial and use the n-th derivative itself as the coefficient. For e to the x, that gives one plus x plus x squared plus x cubed, and so on, which is the geometric series for one over the quantity one minus x. It agrees with e to the x in value and slope at zero, but at x equal to one half it gives two instead of about one point six five. Differentiating x to the n, n times, produces n factorial, and the coefficient must cancel it.

Your turn. Without taking any derivatives, what is the coefficient of x cubed in the Maclaurin series of e to the two x? Answer before going on.

Replace x by two x in the series for e to the x. The cubed term becomes the quantity two x, cubed, over three factorial, which is eight x cubed over six, so the coefficient is four thirds. The long way agrees: the third derivative of e to the two x is eight at zero, and eight over three factorial is four thirds. By uniqueness, it had to.

You can now build a Taylor series from derivatives at a center, explain the factorials, and write the series for e to the x, sine and cosine.

## Key ideas

- If a function equals a power series centered at c, the coefficient of x minus c to the n must be the n-th derivative at c divided by n factorial, so the series is unique.
- A Taylor series may have any center c, and a Maclaurin series is the case centered at zero.
- Every derivative of e to the x is one at zero, so its series is the sum of x to the n over n factorial, and at x equal to ten this explains the sum e to the tenth minus one.
- The sine's derivatives at zero cycle through zero, one, zero and negative one, giving x minus x cubed over six plus x to the fifth over one hundred twenty, and so on.
- Differentiating the sine series term by term gives the cosine series, one minus x squared over two plus x to the fourth over twenty-four, and so on.
