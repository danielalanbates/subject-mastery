# The Derivative as a Function

In 1797 Joseph-Louis Lagrange published a treatise on calculus in which the slope of a function was itself treated as a function, which he called the derived function, in French the fonction dérivée. Our word derivative descends from that name, and the notation f prime of x is his. His point of view is the one this lesson takes: a slope is not only one number at one point, but a new function built from the old one, with its own formula and its own graph.

The last lesson found the derivative at one point, c, as a limit of difference quotients. Now let the point vary. For each input x, take the limit, as h approaches zero, of f of the quantity x plus h, minus f of x, all over h. Wherever that limit exists, it is a number that depends on x. Collecting those numbers gives a new function, f prime, whose output at x is the slope of the original graph at x. Its domain is the set of inputs where f is differentiable, and that set can be smaller than the domain of f. In Leibniz's notation the same function is d y over d x.

Here is the worked case. Let f of x be the square root of x, defined for x zero and up, and find f prime of x for every positive x at once.

Step one: write the difference quotient. It is the square root of the quantity x plus h, minus the square root of x, all over h. Setting h to zero gives zero over zero, so the quotient must be simplified first.

Step two: multiply the top and the bottom by the sum of the same two square roots, the square root of the quantity x plus h, plus the square root of x. That leaves the value unchanged.

Step three: simplify the top. A difference times the matching sum gives the difference of the squares, so the top becomes the quantity x plus h, minus x, which is just h.

Step four: cancel. The h on top cancels the h below, leaving one over the sum of the two square roots.

Step five: take the limit. As h approaches zero, the square root of the quantity x plus h approaches the square root of x, so the sum approaches two times the square root of x. Therefore f prime of x is one over two times the square root of x.

One calculation has produced every slope at once. At x equal to one the slope is one half. At four it is one quarter, and at nine it is one sixth. A direct check at four: with h equal to one hundredth, the difference quotient is about zero point two four nine eight, very near one quarter.

Now read the new function against the old one. The graph of the square root starts at the origin and rises forever, but more and more gently. Its derivative says the same in numbers. It is positive at every positive input, so the curve is always rising, and it shrinks toward zero as x grows, so the rise keeps flattening. In general, where f prime is positive, f is increasing; where f prime is negative, f is decreasing; and where f prime is zero, the tangent line is horizontal. The size of f prime says how steeply.

Near zero, though, the derivative grows without bound. The square root leaves the origin heading straight up, with a vertical tangent, and a vertical line has no slope. So zero belongs to the domain of f but not to the domain of f prime. This is the first of two common ways a function with an unbroken graph can fail to have a derivative.

The second way is a corner, and it is the source of the usual mistake: thinking that any graph without a break has a derivative everywhere. Take the absolute value of x, a V shape with its point at the origin. To the right of zero the graph is the line y equals x, so every secant from the origin has slope one. To the left it is the line y equals negative x, so every secant has slope negative one. The one-sided limits are one and negative one. They disagree, so there is no derivative at zero, though the function is continuous there. The reverse does hold: a function differentiable at a point is continuous there. The reason is short. The change in f is the difference quotient times h. If the quotient approaches a number while h approaches zero, their product approaches zero, so the outputs close in on f of x.

Your turn. Using the derivative just found, what is the slope of the square root graph at x equal to twenty-five? And is the graph steeper there or at x equal to one hundred? Answer before going on.

At twenty-five the slope is one over two times five, which is one tenth. At one hundred it is one over two times ten, which is one twentieth. So the graph is steeper at twenty-five, and half as steep at one hundred, as a curve that keeps flattening should be.

You can now build a derivative function from the limit definition, read from its sign where the original function rises, falls or levels off, and recognize the vertical tangents and corners where a derivative fails to exist.

## Key ideas

- The derivative function f prime gives, at each input x, the limit of the difference quotient at x, which is the slope of f at x.
- For the square root of x, multiplying the difference quotient by the sum of the two square roots gives f prime of x equal to one over two times the square root of x.
- Where f prime is positive the function rises, where it is negative the function falls, and where it is zero the tangent line is horizontal.
- The domain of f prime can be smaller than that of f: the square root is defined at zero but has a vertical tangent and no derivative there.
- A continuous function need not be differentiable, as the corner of the absolute value at zero shows, but a differentiable function is always continuous.
- Lagrange named the derived function in 1797 and introduced the notation f prime of x.
