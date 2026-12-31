# Using Taylor Series

In the 1820s Augustin-Louis Cauchy pointed to a function that wrecks a natural hope. Take e to the power negative one over x squared, and give it the value zero at x equal to zero. Near zero it is extremely flat: at one tenth it is e to the negative one hundred, whose decimal begins with forty-three zeros. Every derivative of this function at zero is zero, so its Maclaurin series is zero plus zero plus zero, which converges everywhere, to zero. Yet the function is positive at every x except zero, and at x equal to one it is one over e, about zero point three seven. A Taylor series can converge and still miss its function. So when we use the first few terms of a series, we need a separate way to know how far off we are.

The Taylor polynomial of degree n is the Taylor series cut off after the term with x minus c to the n. The remainder is the true value minus the polynomial's value. The degree one polynomial is the linear approximation from the module on applications of derivatives.

The tool for the remainder is this. Take the derivative numbered n plus one, evaluated at some point z between c and x. The remainder of the degree n Taylor polynomial equals that derivative times x minus c to the power n plus one, divided by n plus one factorial. So the error looks exactly like the next term of the series, except that the derivative is taken at an unknown point instead of at the center. Joseph-Louis Lagrange gave this form in 1797. For degree zero it says that f of x minus f of c equals f prime of z times the quantity x minus c, which is the mean value theorem. The general case is proved with Rolle's theorem, like the mean value theorem itself.

We never learn z. We need only the largest size the derivative can reach between c and x, and that gives a guaranteed bound on the error. The degree one case explains something seen earlier: the error is a second derivative times the step squared, over two, so doubling a small step roughly quadruples the error of a linear approximation.

Here is the worked case: estimate e to the one half with the Taylor polynomial of degree three at zero.

Step one: write the polynomial. It is one, plus x, plus x squared over two, plus x cubed over six.

Step two: evaluate at one half. That is one, plus one half, plus one eighth, plus one forty-eighth, about one point six four five eight.

Step three: write the remainder. Every derivative of e to the x is e to the x, so the remainder is e to the z, times one half to the fourth, over four factorial, for some z between zero and one half. One half to the fourth over twenty-four is one over three hundred eighty-four.

Step four: bound the unknown factor. The value e to the z is largest at the right end, where it is the square root of e. Since e is less than four, the square root of e is less than two. So the error is less than two over three hundred eighty-four, which is one over one hundred ninety-two, about zero point zero zero five two. Since e to the z is at least one, the error is also at least one over three hundred eighty-four, about zero point zero zero two six.

Step five: check. A calculator gives e to the one half as about one point six four eight seven, so the true error is about zero point zero zero two nine, between the two bounds. The estimate is low because every omitted term is positive.

The same reasoning shows that e to the x equals its series for every x, as the previous lesson promised. For a fixed x, the remainder is at most a fixed number times x to the n plus one over n plus one factorial. Factorials outgrow powers, so the remainder shrinks to zero. The sine and cosine work the same way, since none of their derivatives exceeds one in size.

The usual mistake is to bound the derivative at the center instead of across the whole stretch. In the worked case, using e to the zero, which is one, gives a bound of about zero point zero zero two six. But the true error is about zero point zero zero two nine, so that bound is broken. The point z can be anywhere in the stretch, so the bound must cover the worst place.

When the series alternates in sign with shrinking terms, there is a shortcut from the module on sequences and series: the error is smaller than the first term left out.

Your turn. Approximate the cosine of one half by one, minus x squared over two, plus x to the fourth over twenty-four. At most how far off can it be? Answer before going on.

The next term is x to the sixth over seven hundred twenty, and the terms alternate and shrink. At one half that term is one sixty-fourth over seven hundred twenty, about twenty-two millionths, so the error is smaller than that. The estimate, about zero point eight seven seven six zero four, is in fact off by just under twenty-two millionths.

You can now cut off a Taylor series and bound the error, with Lagrange's form or the alternating series bound.

## Key ideas

- A Taylor series can converge without equaling its function, as Cauchy's e to the negative one over x squared shows, so approximations need an error bound.
- Lagrange's remainder says the error of the degree n Taylor polynomial is the next derivative at some unknown point between c and x, times x minus c to the n plus one, over n plus one factorial.
- For e to the one half, the degree three polynomial gives about one point six four five eight, with error between one over three hundred eighty-four and one over one hundred ninety-two.
- The derivative must be bounded over the whole stretch from c to x; bounding it at the center alone can give a false bound.
- For an alternating series with shrinking terms, the error is smaller than the first omitted term.
