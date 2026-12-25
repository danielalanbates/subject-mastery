# Inverse Functions and Inverse Trigonometry

A cube that holds exactly one liter has edges ten centimeters long, since ten cubed is one thousand cubic centimeters. Add one cubic centimeter of volume. How much longer must each edge become? The answer, about one three-hundredth of a centimeter, comes from a single division, and the reason behind it is a rule for the derivative of any inverse function.

An inverse function undoes another. If f sends x to y, its inverse sends y back to x. Here the volume function, s cubed, sends an edge to a volume, and its inverse, the cube root, sends a volume back to an edge. The graph of an inverse is the graph of the original reflected across the line y equals x, which swaps the coordinates of each point. The reflection also swaps rise and run along every tangent line. A tangent that climbs three units for every one unit across becomes, in the mirror, a line that climbs one unit for every three across. So the slopes of an inverse are reciprocals of the original slopes, taken at matching points.

The formula comes from the chain rule. Call the inverse g. Then f of g of x is x, for every x in the range of f. Differentiate both sides: f prime of g of x, times g prime of x, equals one. So g prime of x is one over f prime of g of x. The derivative of the inverse at x is one over the derivative of the original at the matching input, g of x. This requires f prime there not to be zero. Where the original graph is level, its mirror image is vertical and has no slope.

Here is the worked case: the slope of the cube root at one thousand.

Step one: find the matching input. The cube root of one thousand is ten, so the matching point on the volume function is an edge of ten.

Step two: differentiate the original. The derivative of s cubed is three s squared, which at ten is three hundred. Near an edge of ten centimeters, volume grows by about three hundred cubic centimeters per centimeter of edge.

Step three: take the reciprocal. The slope of the cube root at one thousand is one over three hundred. Each added cubic centimeter lengthens the edge by about one three-hundredth of a centimeter.

Step four: check another way. The power rule applied to volume to the one third gives one third times volume to the negative two thirds. At one thousand, volume to the two thirds is one hundred, so the slope is one over three hundred again. The exact cube root of one thousand and one is about ten point zero zero three three three, which agrees.

The same reasoning gives the inverse trigonometric functions. The inverse sine of x is the angle between negative pi over two and pi over two whose sine is x, defined for x from negative one to one. Let y be the inverse sine of x, so the sine of y is x. Differentiating, the cosine of y times d y over d x is one, so d y over d x is one over the cosine of y. On that range of angles the cosine is never negative, and cosine squared plus sine squared is one, so the cosine of y is the square root of one minus x squared. The derivative of the inverse sine of x is one over the square root of the quantity one minus x squared. The inverse cosine, whose graph falls, has the same derivative with a minus sign.

Now the inverse tangent. Let y be the inverse tangent of x, an angle strictly between negative pi over two and pi over two, so the tangent of y is x. Differentiating, secant squared of y times d y over d x is one. Secant squared is one plus tangent squared, which is one plus x squared. So the derivative of the inverse tangent of x is one over the quantity one plus x squared. That slope is one at zero and shrinks toward zero as x grows in either direction, matching a graph that levels off toward the heights negative pi over two and pi over two.

The usual mistake is to take the reciprocal at the wrong point. The slope of the cube root at one thousand is not one over the derivative of s cubed at one thousand, which would be one over three million. The original's derivative must be taken at the matching input, an edge of ten. Inputs and outputs trade places in an inverse, and so does the point. The natural logarithm from the last lesson fits the rule: e to the x has slope equal to its height, so at the matching point the logarithm's slope is one over x.

Your turn. What is the slope of the inverse tangent at x equal to one, and does the reciprocal rule agree? Answer before going on.

The formula gives one over the quantity one plus one, which is one half. For the check, the inverse tangent of one is pi over four, since the tangent of pi over four is one. The slope of the tangent function at pi over four is secant squared there, which is the square root of two, squared, or two. Its reciprocal is one half.

You can now find the derivative of an inverse function from the original's slope at the matching point, and differentiate the inverse sine, inverse cosine and inverse tangent.

## Key ideas

- The derivative of an inverse function g at x is one over f prime of g of x, the reciprocal of the original's slope at the matching input.
- Reflecting a graph across the line y equals x swaps rise and run, which is why the slopes of an inverse are reciprocals.
- The cube root's slope at one thousand is one over three hundred, because the slope of s cubed at an edge of ten is three hundred.
- The derivative of the inverse sine of x is one over the square root of the quantity one minus x squared, and the inverse cosine's is the same with a minus sign.
- The derivative of the inverse tangent of x is one over the quantity one plus x squared, which is one half at x equal to one.
