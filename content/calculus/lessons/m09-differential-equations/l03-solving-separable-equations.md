# Solving Separable Equations

Radiocarbon never quite runs out: each half-life removes half of what is left, forever. Open a drain at the bottom of a tank of water, and the level falls fast at first and then more slowly, which looks like the same kind of fading. Does the tank also empty only in the limit, or does it run dry at a definite moment?

First, the physics. In the 1640s Evangelista Torricelli found that water leaves a small hole at the speed it would have if it had fallen freely from the height of the surface. A freely falling object's speed grows with the square root of the distance fallen, so the outflow, and with it the rate at which the level drops, is proportional to the square root of the depth. For a small hole this is a good approximation.

A first order equation is called separable when the derivative of y equals a function of x alone times a function of y alone. To solve it, divide by the y part, so the left side holds only y and its derivative and the right side holds only x. Then integrate both sides, the left with respect to y and the right with respect to x, and add a single constant of integration.

Why is that legal? Suppose g of y times the derivative of y equals h of x, and let capital G be an antiderivative of g. By the chain rule, the derivative of capital G of y, with respect to x, is g of y times the derivative of y, which is exactly the left side. So the left side is the derivative of capital G of y, and integrating both sides with respect to x gives capital G of y equals an antiderivative of h, plus a constant.

Here is the worked case, a made-up tank with small numbers. Let h be the depth in meters and t the time in hours. The rate at which the level falls, in meters per hour, equals the square root of the depth. The tank starts nine meters deep.

Step one: write the equation. The derivative of h equals negative the square root of h.

Step two: separate. Divide both sides by the square root of h. One over the square root of h, times the derivative of h, equals negative one.

Step three: integrate. An antiderivative of h to the negative one half is two times the square root of h. On the right, the antiderivative of negative one is negative t. So two times the square root of h equals negative t plus a constant c.

Step four: use the start. At time zero the depth is nine, whose square root is three, so c equals six. Dividing by two, the square root of h equals three minus one half t, and the depth is the square of that quantity.

Step five: check. Differentiate the square of three minus one half t. The chain rule gives two times the quantity three minus one half t, times negative one half, which is negative the quantity three minus one half t. That is negative the square root of h, as required.

After two hours the depth is four meters; after four hours, one meter; after six hours, zero. The first five meters drain in two hours, and the last meter alone takes two hours. But the tank does run dry, at exactly six hours. The reason lies in the square root. When the depth is one hundredth of a meter, its square root is one tenth, ten times bigger. Near the bottom, the outflow does not shrink in proportion to the depth, as decay does, so the last drops still leave in finite time.

Two warnings follow. First, the formula, the square of three minus one half t, starts rising again after six hours, which would mean the tank refilling itself. The formula holds only while three minus one half t is positive. After that, the depth stays at zero, and the constant function zero is also a solution of the equation. Dividing by the square root of h hid that solution. Whenever you divide by the y part, check which constant values make it zero, since those constant solutions are lost by the division.

Second, the usual mistake: leaving out the constant at the integration step and adding it at the very end. Without it, two times the square root of h equals negative t gives h equals one quarter t squared, and a constant tacked on afterward gives one quarter t squared plus nine. That formula says the tank fills up. Its derivative, one half t, is positive, so it fails the check. The constant belongs where the integration happens, before any squaring, dividing or exponentiating, because those steps change how the constant enters.

Your turn. Solve the equation in which the derivative of y equals y squared, with y equal to one when x is zero. What is y when x is one half? Answer before going on.

Separate: one over y squared, times the derivative of y, equals one. Integrate: negative one over y equals x plus c. At the start, negative one equals c. So one over y equals one minus x, and y equals one over the quantity one minus x. At one half, y equals two. As x approaches one, y grows without bound: another solution that ends at a definite moment.

You can now spot a separable equation, separate and integrate it with one constant, fix that constant from the start, and check for solutions lost by division.

## Key ideas

- A first order equation is separable when the derivative of y is a function of x times a function of y, and it is solved by dividing by the y part and integrating both sides.
- The method is justified by the chain rule: g of y times the derivative of y is the derivative of an antiderivative of g, evaluated at y.
- For a tank whose level falls at the square root of the depth, starting at nine meters, the square root of the depth is three minus one half t, so the tank is empty at six hours.
- The single constant of integration must be added when integrating, before any squaring or exponentiating, or the result fails the check.
- Dividing by the y part can lose constant solutions, such as the empty tank, so check the values that make that part zero.
