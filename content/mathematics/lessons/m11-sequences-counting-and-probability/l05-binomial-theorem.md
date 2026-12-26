# The Binomial Theorem

Eleven squared is one hundred twenty-one. Eleven cubed is 1,331. Eleven to the fourth is 14,641. Their digits read one, two, one; then one, three, three, one; then one, four, six, four, one. Each is a row of a famous triangle of numbers. Then eleven to the fifth is 161,051, and the pattern seems to break. The reason it works, and the reason it seems to break, is the binomial theorem, the rule for multiplying out a power of a sum.

A binomial is a sum of two terms, like x plus y. Eleven is a binomial in disguise, ten plus one. To expand the quantity x plus y, to the n-th power, means to multiply out n copies of x plus y and collect like terms. Distributing, the square is x squared plus two x y plus y squared. The cube is x cubed plus three x squared y plus three x y squared plus y cubed. In each term the exponents add up to the power, the power of x falling by one from term to term as the power of y rises. The real question is the coefficients: one, two, one, and then one, three, three, one.

Multiplying out the quantity x plus y, cubed, means choosing either the x or the y from each of the three copies and multiplying the choices together. To get x squared y, you must take y from exactly one copy and x from the other two. Which copy supplies the y? Any of the three, so x squared y turns up three times. To get y cubed you must take y from all three copies, which can happen in only one way. In general, the coefficient of the term with y to the k is the number of ways to pick which k of the n copies supply a y. That is n choose k, from the previous lesson. So the binomial theorem says: the quantity x plus y, to the n, is the sum, as k runs from zero to n, of n choose k, times x to the quantity n minus k, times y to the k. The numbers n choose k are called binomial coefficients.

Arranged in rows, they form Pascal's triangle. Row zero is a single one. Row one is one, one. Row two is one, two, one. Row three is one, three, three, one. Row four is one, four, six, four, one. Row five is one, five, ten, ten, five, one. Each row starts and ends with one, and each inside number is the sum of the two numbers just above it, to its left and right. Why does adding work? To choose k objects from n, single out one object. Either it is chosen, and you pick the other k minus one from the remaining n minus one, or it is left out, and you pick all k from the remaining n minus one. The two cases do not overlap, so their counts add. The triangle is named for Blaise Pascal, who wrote a treatise on it in 1654, but it was known centuries earlier in China, where it is called Yang Hui's triangle, and in India and Persia.

Back to the elevens. Let x be ten and y be one. Then the quantity ten plus one, to the fourth, is one ten thousand, four thousands, six hundreds, four tens and one, so its digits are row four. At the fifth power the row is one, five, ten, ten, five, one. A ten cannot fit in one digit, so it carries into the place to its left, and 161,051 is what the carrying produces. The pattern never broke. The digits ran out of room.

Now a worked case: find the term with x to the fourth in the expansion of the quantity x plus two, to the sixth. Step one: the power is six, the first term x and the second term two. Step two: x to the fourth means x comes from four of the six copies, so two comes from the other two copies. Step three: count the ways to pick those two copies. Six choose two is six times five over two, which is fifteen. Step four: multiply in what was picked. That is x to the fourth times two squared, and two squared is four. Step five: combine. Fifteen times four is sixty, so the term is sixty x to the fourth. As a check, row six of the triangle, made by adding neighboring pairs in row five, is one, six, fifteen, twenty, fifteen, six, one, and fifteen sits in the place for two picks.

The usual mistake is to stop at the binomial coefficient and write fifteen x to the fourth. The coefficient counts the ways of choosing. It does not include the numbers chosen. The second term must be raised to its power, and a negative sign goes with it.

Your turn. What is the term with x to the first power in the expansion of the quantity x minus one, to the fourth? Answer before going on.

The x comes from one of the four copies, which can happen in four choose one, or four, ways. The other three copies each supply negative one, and negative one cubed is negative one. Four times negative one is negative four, so the term is negative four x.

You can now expand a power of a sum, read its coefficients from Pascal's triangle or as n choose k, and pick out a single term without expanding the rest.

## Key ideas

- Expanding the quantity x plus y, to the n, means choosing x or y from each of n copies, so the term with y to the k appears n choose k times.
- In every term of the expansion the exponents of x and y add up to n.
- Each inside entry of Pascal's triangle is the sum of the two above it, because a selection either includes one particular object or leaves it out.
- To find one term, choose the exponents, multiply the binomial coefficient by both terms raised to their powers, and keep the signs.
- The term with x to the fourth in the quantity x plus two, to the sixth, is sixty x to the fourth.
