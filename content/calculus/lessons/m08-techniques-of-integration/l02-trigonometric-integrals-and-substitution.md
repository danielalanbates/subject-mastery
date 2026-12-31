# Trigonometric Integrals and Substitution

Archimedes, in his short work Measurement of a Circle, showed that a circle's area equals that of a right triangle whose two shorter sides are the radius and the circumference. That triangle's area is pi times the radius squared. Calculus ought to reach the same result on its own. A quarter of a circle of radius two, centered at the origin, lies under the curve y equals the square root of the quantity four minus x squared, from x equal to zero to two. Its area is the integral of that square root. Yet substitution finds no inside derivative standing by, and parts alone does not finish the job. What does work? A change of variable borrowed from trigonometry, followed by an identity that lowers a power of cosine.

Take the powers first, since the substitution will produce one. The square of the cosine is awkward: no simple rule integrates it directly. The fix is an identity from trigonometry. The double-angle formula says the cosine of two theta equals two times the cosine squared of theta, minus one. Solve it for the square: the cosine squared of theta equals one half of the quantity one plus the cosine of two theta. The square has turned into a first power of a cosine, at a doubled angle, which integrates directly. The sine squared works the same way, with a minus sign: one half of the quantity one minus the cosine of two theta.

Odd powers use a different trick. In the cosine cubed, peel off one factor of cosine. What is left is a cosine squared, which the Pythagorean identity turns into one minus the sine squared. Now every factor is written with sines except the one peeled-off cosine, and that cosine is exactly the derivative of the sine, ready for a substitution.

Now the substitution. The expression four minus x squared looks like the identity one minus the sine squared equals the cosine squared, scaled by four. So let x equal two times the sine of an angle theta. Then four minus x squared becomes four minus four times the sine squared of theta, which is four times the cosine squared of theta, and its square root is simply two times the cosine of theta. The square root is gone.

Here is the worked case: the integral from zero to two of the square root of the quantity four minus x squared, d x.

Step one: substitute. Let x be two times the sine of theta. As found above, the square root becomes two times the cosine of theta. For theta between zero and pi over two the cosine is positive, so no sign is lost.

Step two: convert d x. The derivative of two sine theta is two cosine theta, so d x equals two cosine theta, d theta.

Step three: convert the limits. When x is zero, the sine of theta is zero, so theta is zero. When x is two, the sine of theta is one, so theta is pi over two.

Step four: assemble. The integrand becomes two cosine theta times two cosine theta, d theta, which is four times the cosine squared of theta, d theta, from zero to pi over two.

Step five: lower the power. By the identity, four times the cosine squared of theta equals two plus two times the cosine of two theta. An antiderivative is two theta plus the sine of two theta.

Step six: evaluate and check. At pi over two this is pi, plus the sine of pi, which is zero, so the value is pi. At zero it is zero. The area is pi. A quarter of a circle of radius two should have area one quarter of pi times four, which is pi. Run the same steps with a general radius r, and they give one quarter of pi times r squared. Archimedes' result now follows from calculus.

The usual mistake is to integrate the cosine squared as if it were x squared, writing the cosine cubed over three. Differentiate that guess and the chain rule brings in a factor of negative sine: the result is negative cosine squared times sine, not cosine squared. Powers of trigonometric functions need an identity, never a bare power rule. A second slip is to forget to convert d x, keeping d x while the integrand is written in theta.

The other square roots follow the same pattern. The square root of four plus x squared calls for x equal to two times the tangent of theta, because one plus the tangent squared is the secant squared. The square root of x squared minus four calls for x equal to two times the secant of theta. In each case an identity turns a sum or difference of squares into a single square.

Your turn. What is the integral from zero to pi over two of the cosine cubed of x, d x? Peel off one factor of cosine. Answer before going on.

Write the cosine cubed as the cosine squared times the cosine, and the cosine squared as one minus the sine squared. Let u be the sine of x, so d u is the cosine of x, d x. As x runs from zero to pi over two, u runs from zero to one. The integral becomes the integral from zero to one of one minus u squared, d u, which is one minus one third, or two thirds.

You can now integrate powers of sine and cosine, odd or even, and remove a square root of four minus x squared by trigonometric substitution.

## Key ideas

- Even powers of cosine and sine are lowered by the identity cosine squared of theta equals one half of the quantity one plus the cosine of two theta, and its partner for sine.
- Odd powers are handled by peeling off one factor, converting the rest with the Pythagorean identity and substituting.
- The substitution x equals two times the sine of theta turns the square root of four minus x squared into two times the cosine of theta.
- The integral from zero to two of the square root of four minus x squared is pi, a quarter of a circle of radius two, confirming pi times the radius squared.
- The cosine squared does not integrate to the cosine cubed over three, because the chain rule would add a factor of negative sine.
