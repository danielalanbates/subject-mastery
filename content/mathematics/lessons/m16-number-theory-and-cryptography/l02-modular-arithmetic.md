# Modular Arithmetic

Since 2007, every new book has carried a thirteen-digit International Standard Book Number, or ISBN, and the last digit is chosen by nobody. It is computed from the other twelve so that a scanner can catch a misread digit. The rule uses only remainders, and seeing why it works means learning to compute, and even divide, with remainders.

Fix a positive whole number n, called the modulus. Two integers are congruent modulo n when n divides their difference. Thirty-one is congruent to six modulo five, because thirty-one minus six is twenty-five, a multiple of five. Using the remainder convention from the last lesson, this is the same as saying the two numbers leave the same remainder: thirty-one and six both leave one. Weekdays, from the lesson on equivalence relations, are congruence modulo seven. Negative numbers fit too: nine is congruent to negative one modulo ten, since their difference is ten.

The key fact is that congruence respects addition and multiplication. Suppose x is congruent to u, and y is congruent to v. Then x plus y, minus the quantity u plus v, is the sum of two multiples of n, so the sums are congruent. For products, x times y minus u times v can be rewritten as x times the quantity y minus v, plus v times the quantity x minus u. Both pieces are multiples of n, so the products are congruent.

The payoff is that you may reduce first and compute afterwards. What is the last digit of 2,027 times 3,049? The last digit is the remainder modulo ten. The factors are congruent to seven and nine, and seven times nine is sixty-three, so the last digit is three. The full product, 6,180,323, agrees. However large the numbers, arithmetic modulo ten lives inside a table of only ten rows and ten columns.

Now the book number. Its digits are weighted alternately one and three, starting with one, and the check digit is chosen so that the weighted total is a multiple of ten. Here is a shorter code with the same rule.

The first five digits are four, zero, two, seven and five. Find the check digit, which we call c. Step one: weight the known digits. Four times one, zero times three, two times one, seven times three and five times one give four, zero, two, twenty-one and five, which total thirty-two. Step two: the check digit sits in a weight-three position, so we need thirty-two plus three c to be congruent to zero modulo ten. Thirty-two is congruent to two, so three c must be congruent to negative two, which is congruent to eight. Step three: undo the multiplication by three. Three times seven is twenty-one, which is congruent to one, so multiplying by seven undoes multiplying by three. Seven times eight is fifty-six, so c is congruent to six. Step four: check. Thirty-two plus three times six is fifty, a multiple of ten. The full code is four, zero, two, seven, five, six.

That seven is called the inverse of three modulo ten: a number whose product with three is congruent to one. With inverses we can solve congruences the way we solve equations, multiplying both sides instead of dividing. Not every number has one. Two has no inverse modulo ten, because two times anything is even, and an even number cannot be one more than a multiple of ten. The next lesson proves the rule: a number has an inverse modulo n exactly when it shares no factor greater than one with n.

The inverse also explains why the code catches every single wrong digit. If a digit in a weight-one position changes, the total changes by the difference of two digits, which is never a multiple of ten. In a weight-three position the total changes by three times that difference. If that were a multiple of ten, multiplying by seven would make the difference itself congruent to zero, which is impossible for two different digits. Misreading the seven as a one, for example, gives a total of thirty-two, and the code is rejected.

The usual mistake is to cancel a common factor from both sides of a congruence as if it were an equation. Two times one and two times six are both congruent to two modulo ten, yet one is not congruent to six. Cancelling two is not allowed, because two has no inverse modulo ten.

The code has a known blind spot. Swap two neighbouring digits x and y, and one moves from weight one to weight three while the other moves the opposite way. The total changes by two times the difference of x and y.

Your turn. Which swap of neighbouring digits would the scanner miss: two and nine, or three and eight? Answer before going on.

Two and nine differ by seven, so the total changes by fourteen, not a multiple of ten, and the swap is caught. Three and eight differ by five, so the total changes by ten, and the swap slips through. The older ten-digit ISBN avoided this by working modulo eleven. Eleven is prime, so every number from one to ten has an inverse, and every swap of neighbours is caught. The price was an eleventh symbol, the letter X, standing for a check digit of ten.

You can now reduce before computing, find inverses, solve a simple congruence, and explain what a check digit catches and misses.

## Key ideas

- Two integers are congruent modulo n when n divides their difference, which is the same as leaving the same remainder on division by n.
- Congruence respects addition and multiplication, so numbers can be reduced before computing, and 2,027 times 3,049 ends in three because seven times nine does.
- An inverse of x modulo n is a number whose product with x is congruent to one, as seven is for three modulo ten, and two has none modulo ten.
- To solve three c congruent to eight modulo ten, multiply both sides by seven, giving c congruent to six.
- A common factor may be cancelled from a congruence only when it has an inverse, since two times one and two times six are congruent modulo ten.
