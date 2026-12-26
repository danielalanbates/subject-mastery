# Slope Fields and Euler's Method

In 1758 Alexis Clairaut, working with Joseph Lalande and Nicole-Reine Lepaute, spent months computing by hand how the pulls of Jupiter and Saturn would delay the return of Halley's comet. No formula gave the comet's path. They built it up piece by piece, and their predicted date came within about a month of the true one, in March 1759. Most differential equations are like that comet: they state the rule of change exactly, yet no formula solves them. How can we see the shape of a solution without a formula, and how can we compute it?

Start with a first order equation in which the derivative of y equals some expression in x and y. Even unsolved, it does something useful. At every point of the plane, it tells you the slope that a solution passing through that point must have. Choose a grid of points, and at each one draw a short dash tilted at that slope. The collection of dashes is called a slope field. A solution curve is then any curve that runs along the dashes everywhere it goes, the way a stream follows the tilt of the ground.

Take the equation y prime equals x minus y, and describe its slope field in words. Along the diagonal line where y equals x, the slope is zero, so every dash there is flat. Above that line, where y is bigger than x, the slopes are negative, steeper the farther up you go. Below it, they are positive. Now look along the line y equals x minus one, which runs parallel to the diagonal, one unit below it. There the slope is x minus the quantity x minus one, which is one, and the line's own slope is one. The dashes lie exactly along this line, so the line is itself a solution. Every other solution is drawn toward it. A curve that starts high falls, flattens as it crosses the diagonal, then climbs and hugs the line y equals x minus one ever more closely. A curve that starts below it rises steeply and closes in from underneath. Without solving anything, we see where solutions rise, turn and settle.

To get numbers, follow the dashes in small steps. This is Euler's method, which Leonhard Euler set out in 1768 in his textbook on integral calculus. Stand at a known point. Compute the slope there from the equation. Move a short distance h to the right along the tangent line, so that y changes by h times the slope. At the new point, compute a new slope and repeat. Each step is the linear approximation from the module on applications of derivatives: over a short stretch, a curve is close to its tangent line.

Here is the worked case. Start at x equal to zero with y equal to one, and estimate y at x equal to one, using steps of one half.

Step one: find the first slope. At the start, x minus y is zero minus one, so the slope is negative one.

Step two: take the step. Over one half, y changes by one half times negative one, so y drops to one half. The new point has x equal to one half and y equal to one half.

Step three: find the new slope. At the new point, x minus y is one half minus one half, which is zero.

Step four: take the second step. With slope zero, y stays at one half. Euler's estimate of y at x equal to one is one half.

Step five: check it. By substitution, as in the previous lesson, you can confirm that y equals x minus one plus two e to the negative x solves the equation and equals one at x equal to zero. At x equal to one it gives two over e, about zero point seven three six. The estimate is short by about zero point two four.

Smaller steps do better. With steps of one quarter the estimate is about zero point six three three, short by about zero point one. With steps of one hundredth it is about zero point seven three two, short by under four thousandths. With steps of one thousandth the error is under four ten thousandths. Each tenfold cut in the step cuts the error about tenfold. That is why Euler's method is called a first order method: its error shrinks in proportion to the step.

The usual mistake is to compute the slope once and keep using it. That just draws one straight line: from the start, slope negative one carried all the way gives zero at x equal to one, far worse than one half. The slope must be recomputed at every new point, from the new x and the new y. And remember that errors travel: each step starts from a slightly wrong point and carries that error forward.

Your turn. All of these estimates came out too low. Can you explain why from the shape of the solution? Answer before going on.

The true solution bends upward: its second derivative, two e to the negative x, is positive, so it is concave up. A tangent line to a curve that bends upward lies below the curve. Every step therefore lands a little under the solution through its starting point, and the next step begins from that low point. For a solution that bends downward, Euler's method overshoots instead.

You can now read a slope field to see how solutions behave, run Euler's method by hand, and judge both its error and its direction.

## Key ideas

- A first order equation gives the slope of a solution at every point, and a slope field draws those slopes as short dashes that solution curves must follow.
- In the slope field of y prime equals x minus y, dashes are flat along y equals x, and the line y equals x minus one is itself a solution that all others approach.
- Euler's method steps along the tangent line, changing y by the step size times the slope, and recomputes the slope at each new point.
- From y equal to one at zero, two steps of one half estimate one half at x equal to one, against the true value two over e, about zero point seven three six.
- Euler's error shrinks in proportion to the step size, and the estimate falls short when the solution is concave up because tangent lines lie below it.
