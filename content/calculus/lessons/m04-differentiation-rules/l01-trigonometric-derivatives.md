# Trigonometric Derivatives

At mid-northern latitudes, the length of the day changes by a few minutes from one day to the next around the equinoxes in March and September, but by only seconds around the solstices in June and December. Day length changes fastest when it is closest to average, and hardly at all when it is longest or shortest. Over a year it follows a curve close to a sine wave. This lesson shows why the slope of a sine wave behaves exactly that way: the derivative of the sine is the cosine.

Trace the sine curve in words, with x in radians. It starts at zero, climbs to one at pi over two, falls back through zero at pi, reaches negative one at three pi over two, and returns to zero at two pi. It is steepest where it crosses its middle line, at zero and at pi, and flat at its peak and its trough. So its slopes run: steep upward at zero, level at pi over two, steep downward at pi, level again at three pi over two. A function that is largest at zero, zero at pi over two, most negative at pi and zero at three pi over two is the cosine. The slope of the sine should be the cosine. The limit definition proves it.

Here is the worked case: the derivative of the sine of x, from the definition.

Step one: write the difference quotient. It is the sine of the quantity x plus h, minus the sine of x, all over h.

Step two: expand with the sum formula. The sine of x plus h is the sine of x times the cosine of h, plus the cosine of x times the sine of h.

Step three: regroup. The quotient becomes the sine of x, times the quantity cosine of h minus one, over h, plus the cosine of x, times the sine of h over h. The parts with x stay fixed; only the parts with h change as h shrinks.

Step four: use two limits. The lesson on the squeeze theorem proved that the sine of h over h approaches one. The other piece, cosine of h minus one, over h, approaches zero. To see why, multiply its top and bottom by cosine of h plus one. The top becomes cosine squared of h minus one, which is negative sine squared of h. So the piece equals negative sine of h over h, times sine of h over the quantity cosine of h plus one. The first factor approaches negative one, the second approaches zero over two, and the product approaches zero.

Step five: assemble. The quotient approaches the sine of x times zero, plus the cosine of x times one. The derivative of the sine of x is the cosine of x.

Step six: check with numbers. At pi over three the cosine is one half. The difference quotient of the sine there, with h equal to one thousandth, is about zero point four nine nine six, just under one half.

The same steps with the sum formula for cosine give the derivative of the cosine of x: it is negative the sine of x. The minus sign makes sense. The cosine starts at its peak at zero and then heads down, so its slope just after zero is negative, and negative sine is negative there.

Tangent follows from the quotient rule, because the tangent of x is the sine over the cosine. Bottom times derivative of top is cosine times cosine. Top times derivative of bottom is sine times negative sine. Subtracting gives cosine squared plus sine squared, which is one, all over cosine squared. One over cosine squared is secant squared, so the derivative of the tangent of x is the secant of x, squared. A square is never negative, which fits a graph that rises across every one of its branches.

The usual mistake is a lost minus sign. Students remember that sine and cosine trade places and forget that the derivative of cosine carries a minus. Going round the cycle settles it. The derivative of sine is cosine, of cosine is negative sine, of negative sine is negative cosine, and of negative cosine is sine again. The formulas also hold only in radians, for the reason the squeeze theorem lesson gave.

Your turn. The secant of x is one over the cosine of x. What is its derivative, by the quotient rule? Answer before going on.

The top is one, with derivative zero, and the bottom is the cosine, with derivative negative sine. Bottom times derivative of top is zero. Top times derivative of bottom is negative sine of x. Zero minus negative sine of x is the sine of x, so the derivative is the sine of x over cosine squared of x. Split it as one over cosine of x, times sine of x over cosine of x: the derivative of the secant of x is the secant of x times the tangent of x. At pi over four that is the square root of two times one, about one point four one four.

Back to the days. If day length is roughly a sine function of the date, its rate of change is roughly a cosine. That rate is greatest at the equinoxes, where the sine crosses its middle line, and zero at the solstices, at the peak and the trough.

You can now differentiate sine, cosine, tangent and secant, prove the first from the limit definition, and predict where a wave changes fastest.

## Key ideas

- The derivative of the sine of x is the cosine of x, proved from the sum formula and the limits of sine of h over h, which is one, and cosine of h minus one, over h, which is zero.
- The derivative of the cosine of x is negative the sine of x, negative just after zero, where the cosine starts falling from its peak.
- By the quotient rule, the derivative of the tangent of x is the secant of x squared, and the derivative of the secant of x is the secant of x times the tangent of x.
- A sine wave is steepest where it crosses its middle line and level at its peaks and troughs, which is why day length changes fastest near the equinoxes.
- These derivative formulas hold only when angles are measured in radians.
