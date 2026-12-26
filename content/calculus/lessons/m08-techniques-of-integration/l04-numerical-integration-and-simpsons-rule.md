# Numerical Integration and Simpson's Rule

A ship floats because the water it pushes aside weighs as much as the ship, as Archimedes' principle says. So a designer needs the volume of the hull below the waterline. No formula describes a hull. What the designer has are measurements: the area of the hull's cross section at evenly spaced stations from bow to stern. Naval architects have long combined those numbers with weights in the pattern one, four, two, four, two, and so on, ending four, one, a recipe known in shipyards as Simpson's rule. How can a handful of samples give an accurate integral, and why those weights?

Two simpler rules come first. Cut the interval into strips of equal width, call it h. The midpoint rule builds a rectangle on each strip, as tall as the curve at the strip's middle, and adds their areas. The trapezoidal rule joins the curve's values at the two ends of each strip with a straight line, making a trapezoid, and adds those. In the trapezoid total every inside value is shared by two neighboring strips, so the rule comes out as h times the sum of all the values, with the first and last counted only half.

Both rules make errors, and the errors have a pattern. Try one strip on the parabola y equals x squared, from negative one to one, where the exact area is two thirds. The midpoint rule uses the height at zero, which is zero, so it gives zero, too low by two thirds. The trapezoidal rule averages the end heights, one and one, over a width of two, so it gives two, too high by four thirds. The trapezoid's error is twice the midpoint's, and opposite in sign. Over a short enough strip, any smooth curve looks like a parabola, so the same two-to-one pattern holds approximately for every smooth function.

That pattern is the secret of Simpson's rule. On each strip, take two parts midpoint and one part trapezoid, and divide by three. The errors, two to one and opposite, cancel. On x squared that gives two times zero, plus two, over three: two thirds, exactly right. The result equals fitting a parabola through the curve's values at the start, middle and end of the strip. Counting in half-strips of width h, the weights are one, four, one, times h over three. Laid end to end, the strips give the shipyard pattern: one, four, two, four, and so on, to four, one. The twos are where neighbors meet.

Here is the worked case: the integral from zero to one of four over the quantity one plus x squared, d x. Its exact value is four times the inverse tangent of one, which is pi.

Step one: sample the ends and middle. At zero the function is four. At one half it is four divided by one and a quarter, which is three point two. At one it is two.

Step two: the trapezoidal rule with two strips of width one half. Half of four, plus three point two, plus half of two, makes six point two. Times one half, that is three point one.

Step three: the midpoint rule with the same two strips. At one quarter the function is about three point seven six five, and at three quarters it is two point five six. Their sum times one half is about three point one six two.

Step four: compare with pi, about three point one four one six. The trapezoid is low by about four hundredths, and the midpoint is high by about two hundredths: half the size, opposite in sign, as predicted.

Step five: combine. Two times three point one six two, plus three point one, divided by three, is about three point one four one six. The error is now about two in a hundred thousand, from five values of the function.

Thomas Simpson, a self-taught English mathematician, published it in 1743, but it was known long before. Kepler used the single-parabola version in 1615, for the volumes of barrels, and James Gregory published the rule in 1668.

The errors also shrink at very different speeds. Each time the strips are halved, the trapezoidal error falls by a factor of about four. For the integral above, it goes from about four hundredths to one hundredth, then to about a quarter of a hundredth. For most smooth functions Simpson's error falls by a factor of about sixteen, and for this one even faster.

The usual mistake is to use Simpson's rule with an odd number of strips. The rule works on pairs, one parabola per pair, so with five strips the last strip has no partner. Use an even number. And the weights never put a two at either end.

Your turn. Apply Simpson's rule with two strips to x cubed, from zero to two, and compare with the exact area. Answer before going on.

The strip width is one. The values are zero, one and eight, with weights one, four, one, so the weighted sum is zero plus four plus eight, which is twelve. Times one third, that is four. The exact integral is two to the fourth over four, also four. Simpson's rule is exact here, though it fits only parabolas: the part of the cubic that the parabola misses is positive on one side of the middle and negative on the other, and cancels.

You can now approximate an integral by the midpoint, trapezoidal and Simpson's rules, explain why Simpson's weights cancel the errors of the other two, and judge how fast each improves.

## Key ideas

- The midpoint rule uses heights at strip middles, and the trapezoidal rule joins end values with straight lines, counting the first and last values half.
- On a short strip the trapezoidal error is about twice the midpoint error and opposite in sign, as one strip on x squared from negative one to one shows exactly.
- Simpson's rule is two parts midpoint plus one part trapezoid, over three, which equals fitting parabolas with weights one, four, two, four, and so on, to four, one.
- With five values of four over the quantity one plus x squared, Simpson's rule gives pi to about two parts in a hundred thousand.
- Simpson's rule needs an even number of strips, and halving the strips usually cuts its error by about sixteen, against four for the trapezoidal rule.
