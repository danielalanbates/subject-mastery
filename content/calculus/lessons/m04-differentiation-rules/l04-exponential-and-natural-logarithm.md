# Exponential and Natural Logarithm Derivatives

The graph of two to the x crosses the vertical axis with a slope of about zero point six nine three, as the table in the first module showed. The graph of three to the x crosses it with a slope of about one point zero nine nine. Somewhere between two and three lies a base whose graph crosses with slope exactly one. That base is e, about two point seven one eight, the number Leonhard Euler denoted by that letter. The exponential with base e turns out to be its own derivative, and its inverse, the natural logarithm, has one of the simplest derivatives there is.

Start with any positive base b. The difference quotient of b to the x is b to the quantity x plus h, minus b to the x, all over h. By the laws of exponents, b to the quantity x plus h is b to the x times b to the h, so b to the x factors out. What remains is b to the x, times the quantity b to the h minus one, over h. As h approaches zero, that last fraction approaches a fixed number that does not depend on x at all: it is the slope of the graph at zero. So the derivative of b to the x is b to the x times its own slope at zero. An exponential always changes at a rate proportional to its current value, which is the mathematical form of growth that feeds on itself.

The number e is the base for which that slope at zero is exactly one. For base e the constant disappears, and the derivative of e to the x is e to the x. At every point, the height of the curve equals its slope. At zero both are one; at one both are about two point seven one eight.

The natural logarithm of x is the inverse of e to the x: the power to which e must be raised to give x. It is defined for positive x. Its derivative comes from implicit differentiation. Let y be the natural logarithm of x, so that e to the y equals x. Differentiate both sides with respect to x. The chain rule gives e to the y times d y over d x on the left, and the right gives one. So d y over d x is one over e to the y, which is one over x. The derivative of the natural logarithm of x is one over x.

This also identifies the constant for other bases. Since b is e to the natural logarithm of b, b to the x is e to the power x times the natural logarithm of b. The chain rule then gives the derivative of b to the x as the natural logarithm of b, times b to the x. For base two that constant is the natural logarithm of two, about zero point six nine three, the very number from the first module's table.

Here is the worked case: where does x times e to the negative x reach its highest point, for x zero and up?

Step one: name the factors. The first is x, with derivative one. The second is e to the negative x.

Step two: differentiate the second factor by the chain rule. The outer function, e to the u, is its own derivative, and the inner function, negative x, has derivative negative one. So the derivative is negative e to the negative x.

Step three: apply the product rule. The derivative is one times e to the negative x, plus x times negative e to the negative x.

Step four: factor. The derivative is e to the negative x, times the quantity one minus x.

Step five: read the sign. The exponential factor is always positive, so the sign is the sign of one minus x. The function rises while x is below one, levels off at one, and falls after that. Its highest value is one times e to the negative one, which is one over e, about zero point three six eight.

Step six: check. At zero the formula gives a slope of one, and indeed the graph leaves the origin along the line y equals x. At two it gives negative e to the negative two, about negative zero point one three five, and a difference quotient agrees.

The usual mistake is to apply the power rule to e to the x, writing x times e to the x minus one. The power rule is for a variable base raised to a fixed exponent, like x cubed. In e to the x the base is fixed and the exponent varies. A quick test exposes the error: at zero the wrong formula gives a slope of zero, but by the definition of e the graph crosses the axis with slope one.

Your turn. What is the derivative of the natural logarithm of five x? Answer before going on.

By the chain rule it is one over five x, times five, which is one over x. The laws of logarithms give the same answer another way. The natural logarithm of five x is the natural logarithm of five plus the natural logarithm of x, and the first part is a constant, with derivative zero. Multiplying the input by five lifts the logarithm's graph by a fixed amount without changing any slope.

You can now differentiate exponentials and logarithms, explain why e is the natural base for calculus, and combine these derivatives with the product and chain rules.

## Key ideas

- The derivative of b to the x is b to the x times the slope of its graph at zero, so every exponential changes at a rate proportional to its value.
- The number e, about two point seven one eight, is the base whose graph has slope exactly one at zero, and the derivative of e to the x is e to the x.
- The derivative of the natural logarithm of x is one over x, found by differentiating e to the y equals x implicitly.
- The derivative of b to the x is the natural logarithm of b times b to the x, and for base two that constant is about zero point six nine three.
- The function x times e to the negative x has derivative e to the negative x times the quantity one minus x, so it peaks at x equal to one with value one over e.
