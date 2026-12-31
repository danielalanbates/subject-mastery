# Continuity and the Intermediate Value

There is exactly one number that equals its own cosine, about zero point seven three nine. No amount of rearranging solves the equation cosine x equals x, yet we can be certain the number exists, and we can pin it down to any accuracy we like. The certainty comes from a theorem about unbroken functions, and this lesson builds up to it.

First, what unbroken means. A function f is continuous at an input c when three things hold. One, f of c is defined. Two, the limit of f of x as x approaches c exists. Three, that limit equals f of c. In words, the value at c is exactly where the nearby values were heading. Each condition rules out one kind of break. A hole, like the one at two in the fraction x squared minus five x plus six, over x squared minus four, from the lesson on limit laws, fails the first condition. A jump, like the parking fee at two hours from the lesson on one-sided limits, fails the second. A function that equals x plus one everywhere except at two, where it equals ten, fails the third, since its limit at two is three.

A function is continuous on an interval when it is continuous at every input in that interval. Most functions met so far are continuous wherever they are defined. Polynomials, sine, cosine and exponentials are continuous everywhere, and a fraction of polynomials is continuous wherever its denominator is not zero. The limit laws are the reason. If f and g are continuous at c, then their sum, difference and product have limits equal to their values at c, so these are continuous too, and so is the quotient when g of c is not zero.

Now the theorem. The intermediate value theorem says that if f is continuous on the closed interval from p to q, then f takes every value between f of p and f of q somewhere in that interval. In particular, if f of p is negative and f of q is positive, then f equals zero somewhere between them. A continuous function cannot get from below the axis to above it without crossing.

This looks too obvious to need proof, and for a long time nobody gave one. In 1817 the Prague priest and mathematician Bernard Bolzano published a proof that does not lean on pictures. His title, paraphrased, promised a purely analytic proof that between two values giving results of opposite sign, an equation has at least one real root. Augustin-Louis Cauchy gave another proof in his textbook of 1821. The theorem is subtler than it looks. Using fractions alone, x squared minus two is negative at one and positive at two, yet it is never zero at any fraction, because the square root of two is irrational. The theorem depends on the real numbers having no gaps.

Here is the worked case: locating the number equal to its own cosine. Let f of x be cosine x minus x, with x in radians. It is continuous, as a difference of continuous functions, and its zeros are exactly the numbers we want.

Step one: find a sign change. F of zero is one minus zero, which is one, so it is positive. F of one is the cosine of one, about zero point five four, minus one, so it is negative. By the theorem, a zero lies between zero and one.

Step two: test the midpoint, one half. The cosine of one half is about zero point eight eight, more than one half, so f is positive there. The sign change, and so a zero, lies between one half and one.

Step three: test the new midpoint, three quarters. The cosine of three quarters is about zero point seven three, a little less than zero point seven five, so f is negative there. The zero lies between one half and three quarters.

Step four: test five eighths, which is zero point six two five. Its cosine is about zero point eight one, more than zero point six two five, so f is positive. The zero lies between five eighths and three quarters.

Each test halves the interval, so after twenty tests the zero is known to within about one millionth. This is the bisection method, and here it closes in on about zero point seven three nine.

The usual mistake is to use the theorem without checking continuity. The function one over x is negative at negative one and positive at one, but it is never zero. The theorem does not apply, because one over x is not continuous at zero, which lies inside the interval. A sign change proves a zero only for a function continuous on the whole closed interval.

Your turn. The function x squared minus x equals two at negative one and also two at two. Does the intermediate value theorem say it has no zero between negative one and two? Answer before going on.

No. The theorem promises only the values between the two end values, and here both ends give two, so it promises nothing about zero. In fact the function is zero at x equals zero and at x equals one. When there is no sign change, the theorem is silent, not negative.

You can now test continuity at a point with three conditions, prove that a zero exists from a sign change, and trap it by bisection.

## Key ideas

- A function is continuous at c when f of c is defined, the limit as x approaches c exists, and that limit equals f of c.
- Polynomials, sine, cosine and exponentials are continuous everywhere, and sums, products and quotients of continuous functions are continuous wherever no denominator is zero.
- The intermediate value theorem says a function continuous on the closed interval from p to q takes every value between f of p and f of q, so a sign change forces a zero.
- Bisection traps a zero by testing midpoints, and applied to cosine x minus x it finds the one number equal to its own cosine, about zero point seven three nine.
- A sign change without continuity proves nothing, as one over x shows, and the absence of a sign change does not rule out zeros, as x squared minus x shows.
