# Power and Constant Multiple Rules

Three results won from the limit definition look unrelated. The slope of x squared at any x is two x. The slope of one over x at two is negative one quarter. The slope of the square root of x is one over two times the square root of x. One short rule produces all three, and two more rules extend it to every polynomial.

The power rule says that the derivative of x to the power n is n times x to the power n minus one. Bring the exponent down as a multiplier, then lower the exponent by one. It holds for every real exponent n. Test it on the last two results. One over x is x to the negative one, so the rule gives negative one times x to the negative two, which is negative one over x squared, and at two that is negative one quarter. The square root is x to the one half, so the rule gives one half times x to the negative one half, which is one over two times the square root of x. Both agree, as does two x for x squared.

Why does it work? Take n equal to three. The cube of the quantity x plus h is a product of three equal factors, each x plus h. When they are multiplied out, every term picks either x or h from each factor. Picking x every time gives x cubed. Picking h from exactly one factor and x from the other two gives x squared times h, and there are three ways to choose which factor supplies the h, so those terms add up to three x squared h. Every remaining term picks h at least twice, so it carries h squared or a higher power.

Now run the definition. Subtracting x cubed removes the first term. Dividing by h turns three x squared h into three x squared, and every remaining term still has at least one factor of h. As h approaches zero, those terms go to zero, and three x squared is left. For x to the n the count is the same: there are n ways to take h from one factor, which gives n times x to the n minus one. Fractional exponents need another argument, which the lesson on implicit differentiation supplies.

Two simpler rules let the power rule handle any polynomial. The constant multiple rule says that the derivative of a constant c times f of x is c times f prime of x. The reason is in the difference quotient: the c multiplies every difference, so it factors out of the quotient and out of the limit. Stretching a graph vertically by five makes every slope five times as steep. The sum rule says that the derivative of a sum is the sum of the derivatives, because the difference quotient of a sum splits into two quotients, and the limit of a sum is the sum of the limits. A constant alone has derivative zero, since its graph is level.

Here is the worked case. Let p of x be x to the fourth, minus four x cubed, plus ten. Where is its graph level?

Step one: differentiate x to the fourth by the power rule, which gives four x cubed.

Step two: differentiate negative four x cubed. The constant multiple rule keeps the negative four, and the power rule turns x cubed into three x squared, so this term gives negative twelve x squared.

Step three: the ten is a constant, so its derivative is zero.

Step four: add the pieces by the sum rule. The derivative, p prime of x, is four x cubed minus twelve x squared.

Step five: find where the slope is zero. Factoring out four x squared leaves four x squared times the quantity x minus three. That product is zero when x is zero and when x is three, so the graph has a horizontal tangent at those two inputs. At three the height is eighty-one minus one hundred eight plus ten, which is negative seventeen, the floor of a valley.

Step six: check one value. At x equal to one, the formula gives four minus twelve, which is negative eight. A difference quotient at one with a tiny h agrees.

The usual mistake comes with negative exponents. One over x squared is x to the negative two. Lowering negative two by one gives negative three, not negative one, so the derivative is negative two times x to the negative three, which is negative two over x cubed. Writing negative two over x moves the exponent the wrong way, toward zero. At x equal to two the correct slope is negative one quarter, the wrong formula gives negative one, and a difference quotient at two settles it in favor of negative one quarter.

Your turn. Find the derivative of three x squared, minus one over x, and evaluate it at x equal to one. Answer before going on.

Write one over x as x to the negative one. The first term gives six x. For the second term, the power rule turns x to the negative one into negative x to the negative two, and the minus sign in front makes it positive, so it gives one over x squared. The derivative is six x plus one over x squared, and at one it is six plus one, which is seven.

You can now differentiate any polynomial term by term, handle negative and fractional powers, and explain why bringing the exponent down works.

## Key ideas

- The derivative of x to the n is n times x to the n minus one, which matches the limit results for x squared, one over x and the square root of x.
- For a whole number n, expanding the quantity x plus h to the n gives n terms with a single h, which is why n times x to the n minus one survives the limit.
- A constant multiplier passes through a derivative unchanged, sums are differentiated term by term, and a lone constant has derivative zero.
- The derivative of x to the fourth minus four x cubed plus ten is four x cubed minus twelve x squared, which is zero at x equal to zero and at x equal to three.
- With a negative exponent, subtracting one moves it away from zero, so one over x squared has derivative negative two over x cubed.
