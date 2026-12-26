# Divergence and Integral Tests

Stack four identical books at the edge of a table, each pushed out as far as it will go, and the top book can sit entirely beyond the edge. With enough books, the top one can reach as far out as you like. The top book can jut out half a book length past the one beneath it, the second a quarter past the third, the third a sixth, the fourth an eighth past the table. In general the k-th book from the top juts out one over two k, because the balance point of the k books above each level must sit over the edge below. So the overhang of n books is half of one plus one half plus one third, up to one over n. Four books give twenty-five twenty-fourths of a length. Why does this sum grow without bound, and how do we tell which infinite series stay finite?

Most series have no formula for their partial sums, so we need tests that decide convergence without finding the sum. The first is the divergence test. If the terms of a series do not approach zero, the series diverges. The n-th term is the n-th partial sum minus the one before it. If the partial sums approached a sum S, that difference would approach S minus S, which is zero. So the series whose terms are n over the quantity two n plus one diverges: its terms approach one half.

The test only works in one direction, and that is the usual mistake. Terms that shrink to zero do not make a series converge. The harmonic series, one plus one half plus one third and so on, has shrinking terms, yet it diverges. Nicole Oresme proved this around 1350 by grouping. One third plus one quarter is more than two quarters, which is one half. The next four terms, one fifth to one eighth, are each at least one eighth, so together more than one half. The next eight are more than one half again. The sum holds infinitely many halves.

The second test, the integral test, compares a sum with an area. Suppose the terms are the values at whole numbers of a positive, decreasing, continuous function, f of x. Over each stretch from n to n plus one, stand a bar of width one and height f of n. Because f is decreasing, the bar is at least as tall as the curve on that stretch, so the bars hold more area than the region under the curve. Slide each bar one unit to the left, onto the stretch from n minus one to n, and now it fits under the curve. The sum is trapped between areas, so the series and the integral from one to infinity of f of x, d x, either both converge or both diverge. The integral of one over x to the p converges exactly when p is greater than one, as the module on techniques of integration showed. So does the series of one over n to the p, called a p series.

Here is the worked case: how many books give an overhang of three book lengths? We need the harmonic partial sum to reach six.

Step one: bound the sum from below. The standing bars show that the sum of the first n terms is more than the integral of one over x from one to n plus one, which is the natural logarithm of n plus one.

Step two: bound it from above. The slid bars show that the terms after the first add up to less than the integral from one to n, which is the natural logarithm of n. So the whole sum is less than one plus the natural logarithm of n.

Step three: test the target. The lower bound passes six once n plus one reaches e to the sixth, about four hundred three, so four hundred three books are surely enough. The upper bound stays below six while n is below e to the fifth, about one hundred forty-eight, so that many books are surely too few. A computer's count settles it: two hundred twenty-seven books.

Step four: check the bounds on four books. The sum, about two point zero eight, sits between the natural logarithm of five, about one point six one, and one plus the natural logarithm of four, about two point three nine.

Step five: go further. An overhang of ten book lengths needs the sum to reach twenty, which takes about two hundred seventy-two million books. The harmonic series diverges, but only as fast as a logarithm.

The test decides convergence, not the sum. Step two's reasoning puts the series of one over n squared below one plus the integral from one to infinity of one over x squared, which is two. Its exact value, pi squared over six, about one point six four five, was found by Leonhard Euler in the mid 1730s.

Your turn. Does the series whose terms are n over the quantity n squared plus one converge? Answer before going on.

The terms shrink to zero, so the divergence test says nothing. Use the integral test. The function x over the quantity x squared plus one is positive and decreasing from x equal to one onward. By substitution, its integral is one half the natural logarithm of the quantity x squared plus one, which grows without bound. The series diverges.

You can now rule out series whose terms do not shrink, compare a series with an integral, and use p series as yardsticks.

## Key ideas

- If the terms of a series do not approach zero, the series diverges, because each term is a difference of consecutive partial sums.
- Terms approaching zero do not guarantee convergence: the harmonic series diverges, as Oresme showed around 1350 by grouping terms into halves.
- For positive decreasing terms, a series and the matching improper integral converge or diverge together, so the series of one over n to the p converges exactly when p is greater than one.
- The sum of the first n terms of the harmonic series lies between the natural logarithm of n plus one and one plus the natural logarithm of n.
- Stacked books can overhang by half the harmonic sum, so three book lengths take two hundred twenty-seven books and ten lengths about two hundred seventy-two million.
