# Implicit Differentiation

In 1638 René Descartes challenged Pierre de Fermat to find tangent lines to a curve now called the folium of Descartes, folium being Latin for leaf. Fermat, who had a tangent method of his own, met the challenge. With one choice of size, the curve's equation is x cubed plus y cubed equals six x y. Nobody can easily write y as a formula in x here, because the equation is a cubic in y. This lesson finds the slope of such a curve anyway, without ever solving for y.

First, the curve in words. Part of it is a closed loop in the upper right quarter of the plane, shaped like a leaf, with its stem at the origin and its tip at the point three comma three. The tip is on the curve: three cubed plus three cubed is fifty-four, and six times three times three is also fifty-four. The curve is symmetric across the line y equals x, because swapping x and y leaves the equation unchanged.

The method is called implicit differentiation. An equation in x and y defines y implicitly: near most points of the curve, y behaves as some function of x, even when we cannot write its formula. So differentiate both sides of the equation with respect to x, treating y as that unknown function of x. Wherever y appears, the chain rule applies. The derivative of y cubed with respect to x is three y squared, times d y over d x, because y cubed is the cube of an inner function, y. Then solve the resulting equation for d y over d x.

Here is the worked case: the slope of the folium at its tip.

Step one: differentiate the left side. The derivative of x cubed is three x squared. The derivative of y cubed is three y squared times d y over d x.

Step two: differentiate the right side, six x y, with the product rule. The derivative of x is one, which gives one part, six y. The derivative of y is d y over d x, which gives the other part, six x times d y over d x.

Step three: set the two sides equal. Three x squared, plus three y squared times d y over d x, equals six y, plus six x times d y over d x.

Step four: gather the terms with d y over d x on one side. The quantity three y squared minus six x, times d y over d x, equals six y minus three x squared.

Step five: divide, and cancel the common factor of three. The slope d y over d x is two y minus x squared, over y squared minus two x.

Step six: substitute the tip, three comma three. The top is six minus nine, which is negative three. The bottom is nine minus six, which is three. The slope is negative one.

Step seven: check by symmetry. The leaf is symmetric across the line y equals x, which has slope one, and the tip sits on that line. A tangent at the tip of a symmetric leaf must cross the mirror line at a right angle, and a line of slope negative one does exactly that.

Notice that the slope formula involves both x and y. That is natural. One x can belong to several points of the curve, and the slope depends on which point you mean. Where the bottom of the formula is zero and the top is not, the tangent is vertical. At the origin both are zero, which marks the stem, where the curve crosses itself and has no single slope.

The usual mistake is to differentiate y as if it were a constant, or as if it were x. Writing three y squared for the derivative of y cubed drops the factor d y over d x, and the six x y term then gives only six y. With that error the equation cannot be solved for d y over d x at all, because it never appears. Every term containing y picks up a d y over d x, just as every inner function picks up its derivative in the chain rule.

Your turn. The curve x times y equals six passes through the point two comma three. What is its slope there by implicit differentiation, and does solving for y agree? Answer before going on.

The product rule on x y gives y, plus x times d y over d x, and the derivative of six is zero. So d y over d x is negative y over x, which at two comma three is negative three halves. Solving instead, y is six over x, or six x to the negative one, with derivative negative six over x squared. At two that is negative six over four, negative three halves again.

The method also keeps a promise from the lesson on the power rule. If y is x to the one third, then y cubed is x. Differentiating, three y squared times d y over d x is one, so d y over d x is one over three y squared. That is one third times x to the negative two thirds, exactly what the power rule says. The same argument works for any fractional power.

You can now find slopes on curves given by equations not solved for y, by differentiating both sides with respect to x and solving for d y over d x.

## Key ideas

- Implicit differentiation finds d y over d x by differentiating both sides of an equation in x and y with respect to x, then solving for d y over d x.
- Every term containing y needs the chain rule, so the derivative of y cubed is three y squared times d y over d x.
- For the folium of Descartes, x cubed plus y cubed equals six x y, the slope is two y minus x squared, over y squared minus two x, which is negative one at its tip, three comma three.
- An implicit slope formula usually involves both x and y, because one x can belong to several points of the curve.
- Applied to y cubed equals x, the method gives the derivative of x to the one third as one third times x to the negative two thirds, confirming the power rule.
