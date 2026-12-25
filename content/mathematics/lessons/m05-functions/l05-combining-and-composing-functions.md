# Combining and Composing Functions

A shop offers a coupon for ten dollars off and also takes twenty percent off everything. On a fifty dollar jacket, does the order matter? Take the ten dollars off first and you pay eighty percent of forty, which is thirty-two dollars. Take twenty percent off first and you pay forty minus ten, which is thirty dollars. Two dollars hang on the order in which two simple rules are applied. That order is what composition is about, the main idea of this lesson, which also covers the simpler ways of combining functions.

Start with the simpler ways. Two functions with the same inputs can be added, subtracted, multiplied or divided by doing that arithmetic on their outputs, one input at a time. Suppose a workshop sells birdhouses for twelve dollars each, so its revenue from x birdhouses is R of x equals twelve x. Its cost is C of x equals five x plus seventy: five dollars of wood per birdhouse plus seventy dollars of rent. The profit function is the difference, R minus C. Its value at x is twelve x minus the quantity five x plus seventy, which simplifies to seven x minus seventy. At twenty birdhouses, revenue is two hundred forty dollars, cost is one hundred seventy, and profit is seventy, which the formula confirms: seven times twenty, minus seventy, is seventy.

Division needs one extra care. The average cost per birdhouse is C of x divided by x, which is five plus seventy over x. At ten birdhouses it is twelve dollars, and at twenty it is eight dollars fifty. But x equal to zero must be excluded, because the denominator would be zero. The domain of a sum, difference or product is every input that both functions accept. The domain of a quotient also drops every input where the bottom function is zero.

Composition is different in kind. Instead of combining two outputs, it feeds the output of one function into the other as its input. Write the discount as D of x equals four fifths of x, since paying eighty percent means multiplying by four fifths. Write the coupon as K of x equals x minus ten. "D of K of x" means: apply K first, then apply D to the result. Read it from the inside out, because the innermost function is the one that touches x.

Here is a worked case, the jacket for every price at once. Step one: compute D of K of x. K of x is x minus ten, so D of K of x is four fifths of the quantity x minus ten, which is four fifths of x, minus eight. Step two: compute K of D of x. D of x is four fifths of x, and K subtracts ten, giving four fifths of x, minus ten. Step three: compare. The two formulas differ only in the number subtracted, eight versus ten. Step four: interpret. Whatever the price, using the coupon first costs you two dollars more, because the discount then shrinks the coupon's ten dollars to eight. Step five: check at fifty. Four fifths of fifty is forty. Forty minus eight is thirty-two, and forty minus ten is thirty, the numbers from the opening.

The domain of a composition needs two checks. The input must be allowed in the inner function, and the inner function's output must be allowed in the outer one. Let the inner function be four minus x and the outer function the square root. Every number is allowed in four minus x, but the square root then needs four minus x to be zero or more, which means x is at most four. So the domain of the composition is every number up to and including four, even though the inner function accepts every number. Five, for example, passes the first function and then fails the second, because four minus five is negative one.

Composition also runs in reverse, which is called taking a function apart, or decomposing it. The quantity two x minus five, cubed, is a composition. The inner function is two x minus five, and the outer function cubes whatever it receives. Seeing a complicated formula as a chain of simple steps makes it easier to evaluate, to graph, and later to undo.

The usual mistake is to apply the outer function first because its name is said first. In D of K of x, the letter D comes first in speech, but K acts first. A second mistake is to treat composition as multiplication. D of K of x is not D of x times K of x. At fifty dollars that product would be forty times forty, which is one thousand six hundred, a meaningless price.

Your turn. Let f of x equal two x plus one, and let g of x equal x squared. Find f of g of three and g of f of three. Answer before going on.

For f of g of three, apply g first: three squared is nine. Then f of nine is two times nine plus one, which is nineteen. For g of f of three, apply f first: two times three plus one is seven. Then g of seven is forty-nine. Nineteen and forty-nine: as with the jacket, the order of composition changes the answer.

You can now combine functions through their outputs, find the domains of the results, compose functions from the inside out, and break a formula into an inner step and an outer step.

## Key ideas

- The sum, difference, product and quotient of two functions are found by doing that arithmetic on their outputs at each input.
- A quotient's domain also excludes every input where the bottom function is zero, so five plus seventy over x excludes zero.
- In a composition such as D of K of x, the inner function K acts first, and its output becomes the input of D.
- With twenty percent off and ten dollars off, the coupon first gives four fifths of x minus eight and the discount first gives four fifths of x minus ten, so the order changes the price by two dollars.
- The domain of a composition keeps only inputs allowed in the inner function whose outputs are then allowed in the outer one.
