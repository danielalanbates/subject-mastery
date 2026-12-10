# The Binomial Theorem

If you multiply out the quantity x plus y squared, you get x squared plus two x y plus y squared. Expanding the quantity x plus y cubed gives x cubed plus three x squared y plus three x y squared plus y cubed. As the exponent grows, expanding these powers by hand becomes tedious. Yet the numbers in front of each term are not random. They form a symmetric pattern that connects directly to combinations.

To calculate these coefficients directly, we use the combination formula. The number of ways to choose k items from a set of n items, written as n choose k, is defined using factorials. Specifically, n choose k equals n factorial divided by the quantity k factorial times the quantity n minus k factorial. Here, n factorial is the product of all positive integers from one to n, with zero factorial defined as one.

To see why combinations appear in algebraic expansions, consider raising the quantity x plus y to the fifth power. This is the product of five identical factors of x plus y. To form a single term in the expansion, you select either x or y from each factor. Selecting y from three factors and x from two yields x squared times y cubed. The number of ways to pick three factors out of five to contribute y is five choose three. By our formula, five choose three is ten, so the term ten x squared y cubed appears in the expansion.

Arranging these combination numbers in rows forms Pascal’s triangle. The Binomial Theorem holds for all non-negative integers n, starting at n equals zero. When n equals zero, the expression x plus y to the zeroth power is an empty product, which equals one. Row zero thus contains just the number one, representing zero choose zero. Row one contains one and one. Row two contains one, two, and one. Row three contains one, three, three, and one. Each interior entry is the sum of the two numbers directly above it, reflecting Pascal's identity: n choose k equals the quantity n minus one choose k minus one, plus the quantity n minus one choose k.

Row n lists the number of ways to choose subsets of every possible size from an n-element set. Summing all entries in row n gives two to the power of n. For instance, in row three, one plus three plus three plus one equals eight, which is two to the third power. This holds because building a subset requires a binary decision for each element: include it or exclude it. Making two choices for each of the n elements produces two to the power of n total subsets.

The Binomial Theorem formalizes this structure. For any non-negative integer n, the expanded form of the quantity x plus y to the power of n is the sum of terms of the form n choose k, times x to the power of n minus k, times y to the power of k, as k goes from zero to n. The exponents of x and y in every term add to n, and the coefficients are symmetric because n choose k equals n choose n minus k.

We can use the Binomial Theorem to find specific terms without expanding an entire expression. Suppose we want the term containing x squared in the expansion of the quantity two x plus three to the fourth power. Here, the first term is two x, the second term is three, and n is four. To obtain x squared, two x must be squared. Because the exponents must sum to four, the second term, three, must also be squared. This corresponds to setting k equal to two.

The general formula gives four choose two, times the quantity two x squared, times three squared. Let us compute each part. Four choose two equals six. The quantity two x squared equals four x squared. Three squared equals nine. Multiplying the constants together, six times four is twenty-four, and twenty-four times nine is two hundred sixteen. Thus, the complete term is two hundred sixteen x squared.

The Binomial Theorem bridges algebra and combinatorics. Setting x equal to one and y equal to negative one makes the expansion equal zero for any positive exponent. This shows that the alternating sum of combination numbers in any row equals zero, proving that any non-empty finite set has equal numbers of even-sized and odd-sized subsets.

Now that we have seen how algebraic expansions systematically count selections, we are ready to examine guarantees about structure when exact counting is impossible. In our next lesson, we will explore the Pigeonhole Principle.

## Key ideas

- The combination number n choose k equals n factorial divided by the quantity k factorial times the quantity n minus k factorial.
- The Binomial Theorem holds for all non-negative integers n, including n equals zero, where the expanded quantity equals the empty product of one.
- Each entry in Pascal's triangle represents a combination number, and each interior entry is the sum of the two numbers directly above it.
- The sum of all coefficients in row n of Pascal's triangle equals two to the power of n, representing the total number of subsets of an n-element set.
- Individual terms in a binomial expansion can be evaluated directly using combination numbers without expanding the full polynomial.
