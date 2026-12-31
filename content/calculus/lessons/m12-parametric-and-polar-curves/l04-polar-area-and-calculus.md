# Polar Area and Calculus

In 1694 Jacob Bernoulli described a curve shaped like a figure eight lying on its side and named it the lemniscus, Latin for a ribbon. In polar coordinates, the version whose loops reach one unit from the pole has the equation r squared equals the cosine of two theta. Its two curved loops enclose a total area of exactly one, the area of a square with sides of one unit, with no pi anywhere. Where does such a tidy answer come from? From adding up thin wedges instead of thin rectangles.

Rectangles suit graphs of y against x. A polar curve is given by distance from the pole at each angle, so the natural strip is a thin wedge fanning out from the pole. Start with an exact wedge of a circle. A wedge of radius r and angle theta, in radians, is the fraction theta over two pi of the whole circle, whose area is pi r squared. So the wedge's area is one half times r squared times theta.

Why r squared? A thin wedge is nearly a triangle. Its height is r, and its far edge, an arc, has length r times the angle. Half the base times the height gives one half times r times r times the angle.

Now let r change with theta. Cut the sweep of angles into many thin slices. Over one slice, r hardly changes, so that piece of the region is nearly a circular wedge, with area about one half times r squared times the small angle. Adding the wedges gives a Riemann sum, and as the slices thin, it becomes an integral. The area swept as theta runs from a starting angle to a final angle is the integral, over that range, of one half times r squared, d theta.

Here is the worked case: the area of Bernoulli's lemniscate.

Step one: find where the curve exists. Since r squared cannot be negative, the cosine of two theta must be at least zero. That holds when two theta is between negative pi over two and pi over two, so theta is between negative pi over four and pi over four, and again for theta within pi over four of pi. At the other angles there is no curve at all.

Step two: describe the right-hand loop. At theta equal to negative pi over four, r is zero, so the loop starts at the pole. At theta zero, r is one, the loop's far tip one unit to the right. At pi over four, r is back to zero. One sweep across that quarter turn draws the whole loop once. The two loops cross at the pole at right angles, along the lines at forty-five degrees, unlike the steeper tuning-fork figure eight.

Step three: set up the integral. The area of the right loop is the integral from negative pi over four to pi over four of one half times the cosine of two theta, d theta. Here r squared is given directly, so there is nothing to square.

Step four: evaluate. An antiderivative of the cosine of two theta is one half the sine of two theta, as the chain rule confirms. At pi over four that is one half the sine of pi over two, which is one half. At negative pi over four it is negative one half. The difference is one, and the factor of one half in front makes the loop's area one half.

Step five: finish and check. The left loop is a mirror image, so it also has area one half, and the total is one. As a check, the right loop lies inside the quarter of the unit disk between those same angles, because r never exceeds one. That quarter has area pi over four, about zero point seven nine, and the loop's one half is smaller, as it must be.

The usual mistake is to integrate over a full turn without asking where the curve exists. Take one half the cosine of two theta from zero to two pi, and you get zero, because the angles where the cosine is negative cancel the rest. Those stretches belong to no part of the curve. Before integrating, find the angles that sweep each piece of the region exactly once.

For a region between two polar curves, subtract wedges. If the region lies between an inner curve and an outer curve over some range of angles, its area is the integral of one half times the outer r squared minus the inner r squared. For the ring between the circles r equals one and r equals two, that is one half times four minus one, times two pi, which is three pi. That matches the larger disk's four pi minus the smaller disk's pi.

Your turn. Archimedes' spiral, r equals theta, sweeps out a region during its first full turn, from theta zero to two pi. What fraction is that region of the circle whose radius is the spiral's final distance, two pi? Answer before going on.

The area is the integral from zero to two pi of one half theta squared, which is theta cubed over six, evaluated at two pi: eight pi cubed over six, or four thirds pi cubed. The circle of radius two pi has area pi times four pi squared, which is four pi cubed. The fraction is one third, as Archimedes proved in his book on spirals without calculus.

You can now find areas enclosed by polar curves, choosing the angles from where each curve exists.

## Key ideas

- A thin wedge from the pole has area about one half times r squared times its angle, because it is nearly a triangle with height r and base r times the angle.
- The area swept by a polar curve is the integral of one half r squared with respect to theta over the angles that trace it.
- Each loop of the lemniscate r squared equals cosine two theta has area one half, found by integrating from negative pi over four to pi over four.
- Integrating over a full turn without checking where the curve exists can give nonsense, such as zero for the lemniscate.
- The area between two polar curves is the integral of one half the outer r squared minus the inner r squared.
