# The Chain Rule

In the standard atmosphere that pilots and engineers use, air temperature falls by about six point five degrees Celsius for each kilometer of height, up to about eleven kilometers. An aircraft climbing at a made-up steady half a kilometer per minute therefore sees the outside temperature drop at six point five times one half, about three point two five degrees per minute. Temperature depends on height, height depends on time, and the two rates multiply. This lesson shows that the same holds for any function built inside another, and why.

A composite function feeds the output of one function into another. In the square root of the quantity x squared plus nine, an inner function takes x to x squared plus nine, and an outer function takes the square root of the result. Name the inner output u. Then u depends on x, and the final output, y, depends on u, just as temperature depends on height and height on time.

The chain rule says that the derivative of y with respect to x is the derivative of y with respect to u, times the derivative of u with respect to x. In Leibniz's notation that is d y over d u, times d u over d x, which looks like fractions cancelling. In function notation, the derivative of f of g of x is f prime of g of x, times g prime of x. The outer derivative is taken at the inner value, and then multiplied by the inner derivative.

Why multiply? Nudge x by a small amount h. The inner function changes by about g prime of x times h, since g prime is its rate. That change in u then passes through the outer function, which multiplies it by about f prime, taken at the current value of u. So the output changes by about f prime times g prime times h. Divide by h and let h shrink, and the rule appears. Near a point, each function acts as a magnifier of small changes, and magnifications applied one after another multiply. A careful proof must handle the case where the inner change is zero, but the idea is this one.

Here is the worked case: the slope of the square root of the quantity x squared plus nine, at x equal to four.

Step one: split the function. The inner function is u, equal to x squared plus nine. The outer function is the square root of u.

Step two: differentiate the outer function with respect to u. The lesson on the derivative as a function showed that the derivative of the square root of u is one over two times the square root of u.

Step three: differentiate the inner function. The derivative of x squared plus nine is two x.

Step four: multiply, with the outer derivative taken at u equal to x squared plus nine. The product is two x over two times the square root of the quantity x squared plus nine. The twos cancel, leaving x over the square root of the quantity x squared plus nine.

Step five: evaluate at four. The inner value is sixteen plus nine, which is twenty-five, and its square root is five. The slope is four fifths.

Step six: check with numbers. At four point zero one the function is about five point zero zero eight, up eight thousandths from five over a step of one hundredth. The difference quotient is about zero point eight, matching four fifths.

The rule also explains a speed-up. The sine of three x runs through its cycle three times as fast as the sine of x, so its slopes should be three times as steep. The chain rule agrees: the outer derivative is the cosine of three x, the inner derivative is three, and the derivative is three times the cosine of three x.

The usual mistake is to drop the inner derivative, or to put it in the wrong place. Take the sine of x squared. Its derivative is not the cosine of x squared, which forgets the inner derivative. Nor is it the cosine of two x, which feeds the inner derivative into the outer one. It is two x times the cosine of x squared. At x equal to one that is about one point zero eight, and a difference quotient confirms it. The cosine of two would give about negative zero point four two, which even has the wrong sign.

Your turn. What is the derivative of the quantity x squared plus one, all cubed, at x equal to one? Answer before going on.

The outer function is the cube, whose derivative is three times the square of the inside. The inner function is x squared plus one, with derivative two x. So the derivative is three times the quantity x squared plus one, squared, times two x. At one that is three times four times two, which is twenty-four. To check, expand the cube: x to the sixth, plus three x to the fourth, plus three x squared, plus one. Its derivative is six x to the fifth, plus twelve x cubed, plus six x, which at one is also twenty-four.

You can now split a function into outer and inner parts, multiply their rates, and explain why rates in a chain multiply.

## Key ideas

- The derivative of f of g of x is f prime of g of x times g prime of x: the outer derivative at the inner value, times the inner derivative.
- In Leibniz's notation the rule reads d y over d x equals d y over d u times d u over d x, and rates in a chain multiply.
- The derivative of the square root of the quantity x squared plus nine is x over the square root of the quantity x squared plus nine, which is four fifths at x equal to four.
- The derivative of the sine of three x is three times the cosine of three x, because the inner function runs three times as fast.
- The derivative of the sine of x squared is two x times the cosine of x squared, not the cosine of x squared and not the cosine of two x.
