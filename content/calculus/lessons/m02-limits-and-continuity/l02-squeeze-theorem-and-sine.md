# The Squeeze Theorem and Sine

Set a calculator to radians and ask for the sine of one hundredth. The answer falls short of one hundredth by less than two ten-millionths. Ask for the sine of one tenth and you get about zero point zero nine nine eight, again very close to the angle itself. For small angles measured in radians, the sine of the angle and the angle are nearly equal, so their ratio, sine of x over x, ought to approach one as x approaches zero. Substitution gives zero over zero, and no factoring can cancel an x out of a sine. This lesson proves the limit is one with a new tool.

The tool is the squeeze theorem. Suppose that near c, except perhaps at c itself, a function f always lies at or above a lower function g and at or below an upper function h. If g and h have the same limit L as x approaches c, then f has limit L too. The reason is that f is trapped. Once x is close enough to c that both g and h lie within any small distance you choose of L, f, which lies between them, lies within that distance too.

Here is the worked case, the proof for sine of x over x. It uses a circle of radius one centered at the origin, and an angle x, in radians, measured from the positive horizontal axis, with x between zero and a quarter turn.

Step one: describe three regions, each inside the next. The angle's ray meets the circle at the point whose coordinates are cosine x and sine x. The small region is the triangle with corners at the center, at the point one comma zero, and at that point on the circle. The middle region is the wedge of the disk between the horizontal axis and the ray. The large region is the triangle with corners at the center, at one comma zero, and at the point where the ray meets the vertical line through one comma zero.

Step two: find their areas. The small triangle has base one and height sine x, so its area is half of sine x. The wedge is the fraction x over two pi of the whole disk, whose area is pi, so its area is half of x. This is where radians matter: in degrees, the wedge's area would not be half the angle. The large triangle has base one and height tangent x, so its area is half of tangent x.

Step three: compare. Because each region sits inside the next, half of sine x is less than half of x, which is less than half of tangent x. Multiply through by two, then divide by sine x, which is positive. The result: one is less than x over sine x, which is less than one over cosine x.

Step four: flip each part. Taking reciprocals of positive numbers reverses their order, so cosine x is less than sine x over x, which is less than one. For a negative angle, both cosine x and sine x over x take the same values as at the matching positive angle, so the same holds on both sides of zero.

Step five: squeeze. As x approaches zero, the point on the circle slides to one comma zero, so cosine x approaches one. The upper function is the constant one. Both bounds approach one, so sine of x over x approaches one.

Check with numbers. At x equal to one half, cosine x is about zero point eight seven eight, and sine x over x is about zero point nine five nine, which lies between that and one, as promised. At one hundredth the ratio is about zero point nine nine nine nine eight.

The same idea tames wild oscillation. The function x squared times sine of one over x swings up and down faster and faster as x nears zero. But the sine of anything lies between negative one and one, so the function lies between negative x squared and x squared, and both of those approach zero. So its limit at zero is zero, even though it never settles into a steady pattern.

The usual mistake is to forget that the result needs radians. In degrees, the sine of one degree is about zero point zero one seven five, so the ratio of sine to angle approaches about zero point zero one seven five, which is pi over one hundred eighty, not one. The limit of one is a property of radian measure, and it is a main reason calculus measures angles in radians.

Your turn. What is the limit as x approaches zero of sine of three x, over x? Answer before going on.

The limit is three. Write the fraction as three times the quantity sine of three x, over three x. As x approaches zero, three x approaches zero too, so sine of three x over three x approaches one, and three times one is three. At x equal to one hundredth, the original fraction is about two point nine nine nine five, close to three.

This limit is the key fact behind the derivatives of sine and cosine later in the course. You can now trap a hard function between two easy ones, and you can explain, from three areas in a circle, why sine of x over x approaches one.

## Key ideas

- If a function lies between a lower and an upper function near c, and both of those approach the same limit, the function is squeezed to that limit too.
- In a circle of radius one, the small triangle, the wedge and the large triangle for an angle x have areas half of sine x, half of x and half of tangent x, in increasing order.
- Those areas give cosine x less than sine x over x less than one near zero, and since cosine x approaches one, sine of x over x approaches one.
- The limit of sine of x over x is one only when x is in radians; in degrees the ratio approaches pi over one hundred eighty.
- Because sine always lies between negative one and one, x squared times sine of one over x is squeezed between negative x squared and x squared, so its limit at zero is zero.
