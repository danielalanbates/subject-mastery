# Dividing Polynomials and the Factor Theorem

Without doing any division, you can know that the quantity x minus one goes evenly into x to the hundredth power, minus one. Dividing by hand would take a hundred rounds; one substitution settles it. Put one in for x, and one to the hundredth power, minus one, is zero. This lesson explains why a substitution can stand in for a division, and to see why, you first need the division itself.

Polynomial long division follows the same rhythm as long division of whole numbers: divide the leading parts, multiply back, subtract, bring down, and repeat. Here is a worked case: divide x cubed minus five x plus one by x minus two.

Step one: set up the dividend with every power present. It has no x squared term, so write it as x cubed plus zero x squared minus five x plus one. The zero holds the place, just as the zero in four hundred five holds the tens place. Step two: divide the leading term, x cubed, by the leading term of the divisor, x. That gives x squared, the first term of the quotient. Step three: multiply x squared by x minus two, giving x cubed minus two x squared, and subtract it from the first two terms. X cubed minus x cubed is nothing, and zero x squared minus negative two x squared is two x squared. Step four: bring down the next term, so the working line is two x squared minus five x. Step five: divide two x squared by x, giving two x, the next quotient term. Multiply two x by x minus two to get two x squared minus four x. Subtract: the two x squared cancels, and negative five x minus negative four x is negative x. Bring down the one, so the working line is negative x plus one. Step six: negative x divided by x is negative one. Multiply negative one by x minus two to get negative x plus two. Subtract: the negative x cancels, and one minus two is negative one. Step seven: stop. Negative one has degree zero, less than the divisor's degree of one, so nothing more can be divided. The quotient is x squared plus two x minus one, and the remainder is negative one.

The result says that x cubed minus five x plus one equals the quantity x minus two times the quantity x squared plus two x minus one, plus the remainder, negative one. Check it at x equal to one. The left side is one minus five plus one, which is negative three. On the right, x minus two is negative one, and the quotient is one plus two minus one, which is two. Negative one times two is negative two, and adding the remainder gives negative three. They agree.

Now look at that same equation at x equal to two. The factor x minus two becomes zero, so the whole product vanishes, and only the remainder is left. So the polynomial's value at two must equal the remainder. Check directly: two cubed is eight, minus ten, plus one, is negative one. This is the remainder theorem: when a polynomial is divided by x minus some number r, the remainder equals the polynomial's value at r. The reason is the one just seen. Dividing by x minus r always writes the polynomial as the quantity x minus r times a quotient, plus a constant remainder. Put r in for x, and the first part is zero times something.

The factor theorem follows at once. The quantity x minus r is a factor exactly when the remainder is zero, which by the remainder theorem is exactly when the polynomial's value at r is zero. Zeros and factors carry the same information. That settles the opening: one is a zero of x to the hundredth power minus one, so x minus one is a factor. Negative one is also a zero, since negative one to an even power is one, so x plus one is a factor too.

The factor theorem also limits how many zeros a polynomial can have. Each zero r splits off a factor x minus r and leaves a quotient one degree lower. A polynomial of degree n can lose at most n such factors before only a constant is left, so it has at most n zeros. That is the fact behind the limit on turning points in the lesson on polynomial graphs.

The usual mistake is skipping a missing power. Leave out the zero placeholder in x cubed minus five x plus one, and the three numbers one, negative five and one get worked as if the polynomial were x squared minus five x plus one, one degree too low. The work then gives a quotient of x minus three and a remainder of negative five, both wrong. The remainder theorem catches the error at once, because the value at two is negative one, not negative five.

Your turn. What is the remainder when x cubed plus two x squared minus five is divided by x plus two? Answer before going on.

Dividing by x plus two is dividing by x minus negative two, so substitute negative two. Negative two cubed is negative eight. Two times negative two squared is two times four, which is eight. Negative eight plus eight minus five is negative five, so the remainder is negative five. Substituting positive two would wrongly give eleven.

You can now divide one polynomial by another step by step, find a remainder by substitution alone, and test whether a linear expression is a factor.

## Key ideas

- Polynomial long division repeats four moves, dividing the leading terms, multiplying back, subtracting and bringing down, until the remainder's degree is below the divisor's.
- Dividing x cubed minus five x plus one by x minus two gives the quotient x squared plus two x minus one and the remainder negative one.
- The remainder theorem says the remainder on dividing by x minus r is the polynomial's value at r, because the product with x minus r is zero there.
- The factor theorem says x minus r is a factor exactly when the polynomial's value at r is zero, so a polynomial of degree n has at most n zeros.
- A missing power must be held by a zero coefficient during division, or every later term lands in the wrong column.
