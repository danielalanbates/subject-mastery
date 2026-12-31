# Limit Laws and Algebraic Evaluation

As x approaches zero, the fraction five x over x approaches five. The fraction x squared over x approaches zero. And the fraction x over x squared grows without bound and has no limit at all. Put zero into any of the three and you get zero over zero. So zero over zero cannot be an answer: the same form hides five, zero and no limit. This lesson shows how to compute limits by algebra, quickly when plugging in works, and by factoring when plugging in gives zero over zero.

Tables estimate limits; the limit laws compute them. Suppose f of x has limit L and g of x has limit M as x approaches c. Then f plus g has limit L plus M, and f minus g has limit L minus M. The product of f and g has limit L times M, and a constant times f has limit that constant times L. The quotient f over g has limit L over M, provided M is not zero. Powers follow from products.

Why do these hold? Take the sum. If f of x is within a tiny amount of L, and g of x is within a tiny amount of M, then their sum is within those two tiny amounts added together of L plus M, which is still tiny. Products work the same way with more bookkeeping. The quotient law needs M to be nonzero because dividing by a number near zero can magnify small errors without bound.

Two starting facts complete the kit. The limit of a constant is that constant, and the limit of x itself as x approaches c is c. Building up from these with the laws shows that for any polynomial, the limit as x approaches c is simply the polynomial's value at c. The same holds for a fraction of polynomials whenever its denominator is not zero at c. This shortcut is called direct substitution. For example, the limit as x approaches one of two x squared plus three, over x plus four, is five over five, which is one.

Direct substitution fails exactly when the denominator approaches zero. If the numerator approaches some number other than zero, the fraction blows up and there is no finite limit, as with one over x at zero. If both approach zero, the form is called indeterminate: it tells you nothing yet, and more work is needed. Factoring is the commonest way to do that work.

Here is the worked case: the limit as x approaches two of x squared minus five x plus six, over x squared minus four.

Step one: try substitution. The numerator is four minus ten plus six, which is zero. The denominator is four minus four, also zero. The form is zero over zero, so we factor.

Step two: factor the numerator. We need two numbers that multiply to six and add to negative five, which are negative two and negative three. So the numerator is the quantity x minus two, times the quantity x minus three.

Step three: factor the denominator, a difference of squares. It is the quantity x minus two, times the quantity x plus two.

Step four: cancel the shared factor, x minus two. This is legitimate because the limit never uses x equal to two, and at every other input that factor is a nonzero number. What remains is x minus three, over x plus two, which agrees with the original fraction at every input except two.

Step five: substitute into what remains. Two minus three is negative one, and two plus two is four. The limit is negative one quarter.

Check with a table. At one point nine nine the original fraction is about negative zero point two five three, and at two point zero one it is about negative zero point two four seven. Both sides close in on negative zero point two five.

The reason step four works deserves one more sentence. Two functions that agree at every input near c, except possibly at c itself, have the same limit at c, because a limit is built only from inputs near c. The original fraction and the simplified one are such a pair; they differ only in that the original is undefined at two.

The usual mistake is to treat zero over zero as a result. Some students write that the limit is zero, some that it is one, and some that it does not exist because the function is undefined at the point. The opening showed that each of these guesses can be wrong. Zero over zero is a signal to keep working, never an answer.

Your turn. Find the limit as x approaches negative one of x squared minus one, over x squared plus three x plus two. Answer before going on.

Substitution gives one minus one, which is zero, over one minus three plus two, also zero, so factor. The numerator is the quantity x minus one, times the quantity x plus one. The denominator is the quantity x plus one, times the quantity x plus two. Cancel x plus one, leaving x minus one, over x plus two. At negative one that is negative two over one, so the limit is negative two.

You can now compute a limit by substitution when the laws allow it, recognize zero over zero as indeterminate, and remove it by factoring and cancelling.

## Key ideas

- The limit of a sum, difference, product or constant multiple is the sum, difference, product or multiple of the limits, and a quotient's limit is the quotient of the limits when the denominator's limit is not zero.
- For a polynomial, or a fraction of polynomials whose denominator is not zero at c, the limit as x approaches c is found by direct substitution.
- Zero over zero is an indeterminate form: five x over x, x squared over x and x over x squared all give it at zero, yet their limits are five, zero and none.
- Cancelling a shared factor such as x minus two is valid in a limit because functions that agree everywhere near c except at c have the same limit there.
- The limit as x approaches two of x squared minus five x plus six, over x squared minus four, is negative one quarter.
