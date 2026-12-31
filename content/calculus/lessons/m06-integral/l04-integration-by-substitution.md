# Integration by Substitution

The function e to the negative x squared has a bell-shaped graph, the shape behind the normal distribution of statistics. Yet it has no antiderivative that can be written with the usual functions: powers, roots, exponentials, logarithms, sines and their relatives. Work begun by Joseph Liouville in the nineteenth century proved impossibilities of this kind. Multiply the same function by x, though, and an antiderivative takes one line: negative one half times e to the negative x squared. What does the extra x do? It is, apart from a constant, the derivative of the inside, x squared. Integration by substitution is the method that spots this and uses it.

The method is the chain rule run backward. The chain rule says that the derivative of F of g of x is F prime of g of x, times g prime of x. Read in reverse: an antiderivative of f of g of x, times g prime of x, is F of g of x, where F is an antiderivative of f. The integrand has two parts, a function of an inner expression, and the derivative of that inner expression standing alongside as a factor.

Leibniz's notation makes the bookkeeping easy. Name the inner expression u, so u equals g of x. Then d u over d x is g prime of x, and in the language of differentials from the start of the last module, d u equals g prime of x times d x. Everything in the integral can now be rewritten in terms of u. The awkward integral of f of g of x, times g prime of x, d x, becomes the plain integral of f of u, d u. Find that antiderivative, then put g of x back in place of u.

Try it on the opening. Let u be negative x squared, so d u is negative two x, d x. Then x times d x is negative one half of d u, and the integral becomes negative one half times the integral of e to the u, d u. Since e to the u is its own derivative, the result is negative one half e to the u, plus c, which is negative one half e to the negative x squared, plus c. Differentiating checks it: the chain rule brings down negative two x, and negative one half times negative two x is x.

Here is the worked case, a definite integral: the integral from zero to one of three x squared times the quantity x cubed plus one, squared, d x.

Step one: choose u. The squared quantity, x cubed plus one, is the inner expression, and its derivative, three x squared, stands right there as a factor. So let u be x cubed plus one.

Step two: rewrite the differential. The derivative of u is three x squared, so d u equals three x squared, d x. The whole integrand becomes u squared, d u, with no x left over.

Step three: change the limits. The limits zero and one are values of x, but the new integral runs over values of u. When x is zero, u is one. When x is one, u is two.

Step four: integrate. The integral from one to two of u squared, d u, is u cubed over three, evaluated from one to two. That is eight thirds minus one third, which is seven thirds.

Step five: check another way. Expanding gives three x to the eighth, plus six x to the fifth, plus three x squared. An antiderivative is x to the ninth over three, plus x to the sixth, plus x cubed. At one that is one third, plus one, plus one, which is seven thirds, and at zero it is zero.

Expanding worked only because the power was small. With a tenth power, substitution would take the same five steps.

The usual mistake is to substitute when the derivative of the inside is missing. Take the integral of the quantity x cubed plus one, squared, d x, with no three x squared in front. Setting u equal to x cubed plus one and writing the answer as u cubed over three looks tempting. But differentiate the quantity x cubed plus one, cubed, over three, and the chain rule produces an extra three x squared. That is not the function we started with. Substitution needs the derivative of the inside to be present, up to a constant factor, so that every x disappears. When it is not, expand or try another method. A second slip is mixing variables: keeping the old x limits on a new u integral.

Your turn. Find the indefinite integral of x times the quantity x squared plus one, cubed, d x. The chain rule lesson differentiated that cubed quantity. Answer before going on.

Let u be x squared plus one, so d u is two x, d x, and x times d x is one half of d u. The integral becomes one half of the integral of u cubed, d u, which is u to the fourth over eight, plus c. Substituting back gives the quantity x squared plus one, to the fourth, over eight, plus c. Differentiating gives four times the cube of the quantity, times two x, over eight, which is x times the quantity x squared plus one, cubed.

You can now recognize an inner expression whose derivative is present, carry out a substitution, change the limits of a definite integral, and check the result.

## Key ideas

- Integration by substitution reverses the chain rule: an antiderivative of f of g of x times g prime of x is F of g of x.
- Setting u equal to the inner expression and d u equal to g prime of x times d x turns the integral into a plain integral in u.
- In a definite integral the limits must be changed to values of u, as when x from zero to one becomes u from one to two.
- The integral from zero to one of three x squared times the quantity x cubed plus one, squared, is seven thirds.
- Substitution works only when the derivative of the inside is present up to a constant factor, as the extra x supplies it in x times e to the negative x squared.
