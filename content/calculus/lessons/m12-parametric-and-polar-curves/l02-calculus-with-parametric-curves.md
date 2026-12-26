# Calculus with Parametric Curves

In 1658 Christopher Wren, later the architect of Saint Paul's Cathedral, found the length of the cycloid, the curve traced by a point on the rim of a rolling wheel. One arch, from the moment the point touches the ground until it touches again, is exactly eight times the wheel's radius. The curve is made by a circle, yet its length has no pi in it. How can a length like that be measured, and how much area lies under the arch?

First, the curve as a pair of rules. Let a wheel of radius one meter roll to the right along the ground, and follow the point on its rim that starts at the ground. After the wheel turns through an angle t, in radians, it has rolled t meters, so its center sits t meters along and one meter up. The point sits one meter from the center, turned through the angle t from straight below it. That gives x of t equal to t minus the sine of t, and y of t equal to one minus the cosine of t. As t runs from zero to two pi, the point rises from the ground, reaches height two at x equal to pi, and comes back down to the ground at x equal to two pi. Where it lands, the curve comes straight down to a sharp point, called a cusp.

The module on applications of integration found the length of a graph by applying the Pythagorean theorem to tiny pieces. For a parametric curve the idea is more direct. In a short time the point travels about its speed times the time, where the speed, as the previous lesson showed, is the square root of the sum of the squared rates of x and y. So length is the integral of speed with respect to t, just as a car's distance is.

Here is the worked case: the length of one arch.

Step one: differentiate. The rate of x is one minus the cosine of t. The rate of y is the sine of t.

Step two: square and add. The square of one minus cosine t is one, minus two cosine t, plus cosine squared t. Adding sine squared t, and using the fact that sine squared plus cosine squared is one, the sum is two minus two cosine t.

Step three: take the square root. The half-angle identity says one minus cosine t equals two times the square of the sine of t over two. So two minus two cosine t is four times that square, and its square root is two times the sine of t over two. That is never negative while t runs from zero to two pi.

Step four: integrate. An antiderivative of two sine of t over two is negative four times the cosine of t over two. At two pi it is negative four times the cosine of pi, which is four. At zero it is negative four. The difference is eight. One arch is eight meters long, eight times the radius, as Wren found.

Step five: check. Differentiating negative four cosine of t over two gives back two sine of t over two, by the chain rule. And the size is sensible: the straight path from one cusp up to the top and down to the next is about seven point four five meters, and the curving arch must be longer.

Area comes next. The area under a curve is the integral of the height y with respect to x. When both depend on t, substitution turns each small horizontal width into the rate of x times a small change in t. So the area is the integral of y of t times the rate of x, with respect to t. For the arch, both factors are one minus cosine t, so the area is the integral from zero to two pi of the square of one minus cosine t. Expanded, that is one, minus two cosine t, plus cosine squared t. Over a full turn the one gives two pi, the cosine term gives zero, and cosine squared, whose average is one half, gives pi. The total is three pi, exactly three times the area of the wheel. Gilles de Roberval found this in the 1630s.

The usual mistake is to leave out the rate of x and integrate y with respect to t. For the arch that gives two pi, two wheels' worth instead of three. The parameter t is not horizontal distance. Near the cusps the point hardly moves sideways as t advances; near the top it moves sideways twice as fast as the center. The rate of x converts steps in t into widths.

Your turn. Suppose the wheel turns one radian per second, so its center moves at one meter per second. How fast is the point on the rim moving at the top of the arch, and at the moment it touches the ground? Answer before going on.

The speed is two times the sine of t over two. At the top, t is pi, so the speed is two meters per second, twice the center's. At the ground, t is zero or two pi, so the speed is zero. The rim point touching the road is momentarily at rest, which is what rolling without slipping means. That is also why, in one turn, the center moves two pi meters, about six point two eight, while the rim point travels eight.

You can now find the area under a parametric curve and its length, and explain both formulas.

## Key ideas

- The cycloid traced by a rim point of a wheel of radius one is given by x equal to t minus sine t and y equal to one minus cosine t.
- Arc length of a parametric curve is the integral of the speed, the square root of the sum of the squared rates of x and y, with respect to the parameter.
- One arch of the cycloid has length eight times the radius, because the speed simplifies to two times the sine of t over two.
- Area under a parametric curve is the integral of y times the rate of x with respect to the parameter, and for the cycloid it is three times the wheel's area.
- Integrating y alone with respect to the parameter gives the wrong area, two pi instead of three pi for the cycloid.
