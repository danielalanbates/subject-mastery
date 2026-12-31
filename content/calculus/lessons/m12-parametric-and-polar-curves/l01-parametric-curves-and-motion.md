# Parametric Curves and Motion

In 1857 the French physicist Jules Antoine Lissajous fixed a small mirror to each of two tuning forks, one vibrating side to side and the other up and down, and bounced a beam of light off both onto a screen. When one fork vibrates at twice the frequency of the other, with suitable timing, the spot traces a figure eight lying on its side. No function y of x draws that curve, because at the crossing point it passes through the same place heading two different ways. How do we describe such a path, and find its slope?

The answer is to give each coordinate its own rule. A parametric curve is a pair of functions, x of t and y of t, of a third variable t called the parameter, often time. As t runs through its values, the point with coordinates x of t and y of t moves and traces the curve. The curve then carries more than a shape: it has a direction of travel and a timing.

The tuning-fork figure eight is the curve with x of t equal to the sine of t and y of t equal to the sine of two t, as t runs from zero to two pi. Trace it in words. At t equal to zero the point is at the origin. As t grows to pi over four, x rises to about zero point seven one and y reaches its top value, one. By pi over two, x reaches one, its largest value, and y is back to zero: the point has drawn the upper half of the right-hand loop. From pi over two to pi, x shrinks back to zero while y dips to negative one and returns, drawing the lower half and coming back through the origin. From pi to two pi the same happens on the left. So the curve has two loops, each one unit wide and two units tall, meeting at the origin.

Removing the parameter with the double-angle formula gives y squared equals four x squared times the quantity one minus x squared. That equation is not a function: most values of x give two values of y.

Now the slope. In a short time, the point moves sideways by about the derivative of x with respect to t times the time, and up by about the derivative of y with respect to t times the time. Slope is rise over run, and the time cancels. So the derivative of y with respect to x equals the derivative of y with respect to t, divided by the derivative of x with respect to t, wherever that denominator is not zero. This is the chain rule read backward.

Here is the worked case: the slopes of the figure eight.

Step one: differentiate each coordinate. The derivative of x with respect to t is the cosine of t. The derivative of y with respect to t is two times the cosine of two t, by the chain rule.

Step two: form the slope. The derivative of y with respect to x is two cosine of two t, over cosine of t.

Step three: find the slope at the start. At t equal to zero both cosines are one, so the slope is two. The point leaves the origin climbing steeply to the right.

Step four: find the slope on the second pass. The point returns to the origin at t equal to pi. There the cosine of two pi is one and the cosine of pi is negative one, so the slope is negative two. The curve crosses itself like a steep letter X, with slopes two and negative two. A single function could never have two slopes at one point.

Step five: find the vertical tangents. Where the rate of x is zero but the rate of y is not, the point moves straight up or down. That happens at t equal to pi over two, at the far right tip of the right loop, where the point is moving straight down.

The velocity of the point is the pair of rates, the derivative of x and the derivative of y with respect to t. By the Pythagorean theorem, its speed is the square root of the sum of their squares. At the origin at t equal to zero, the rates are one and two, so the speed is the square root of five, about two point two four. Slope tells you the direction of travel; speed tells you how fast.

The usual mistake is to divide the wrong way, the rate of x over the rate of y. At the crossing that gives one half instead of two, and the X becomes far too flat. Keep the picture of rise over run: the change in y goes on top, whatever the parameter is called.

Your turn. Where on the figure eight is the tangent horizontal? Answer before going on.

The tangent is horizontal where the rate of y is zero and the rate of x is not. The cosine of two t is zero at t equal to pi over four, three pi over four, five pi over four and seven pi over four, and the cosine of t is not zero at any of them. These are the top and bottom of each loop, at heights one and negative one, about zero point seven one from the middle.

You can now trace a parametric curve in words, find its slope as a ratio of rates, locate its horizontal and vertical tangents, and find its speed.

## Key ideas

- A parametric curve gives x and y as separate functions of a parameter t, so it can cross itself and carries a direction and timing.
- The slope is the derivative of y with respect to t divided by the derivative of x with respect to t, because the elapsed time cancels from rise over run.
- The figure eight with x equal to sine t and y equal to sine two t crosses itself at the origin with slopes two and negative two.
- A tangent is vertical where the rate of x is zero and the rate of y is not, and horizontal where the rate of y is zero and the rate of x is not.
- The speed is the square root of the sum of the squared rates, about two point two four at the figure eight's crossing.
