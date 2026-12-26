# Comparison and Alternating Series

In the 1670s Gottfried Leibniz found that one minus one third plus one fifth minus one seventh, and so on through the odd numbers, adds up to pi over four. Mathematicians of the Kerala school in southern India had found the same series earlier, in work credited to Madhava around 1400. Strip away the minus signs, though, and one plus one third plus one fifth plus one seventh grows without bound. How can alternating signs turn an endless sum finite, and how do we decide such questions without computing the sum?

Start with series whose terms are all positive. Their partial sums only rise, so by the monotone convergence theorem from the lesson on sequences, they converge exactly when they stay below some ceiling. That gives the direct comparison test. Suppose every term of our series is at most the matching term of a series known to converge. Then our partial sums stay below that series' sum, so ours converges too. Suppose instead every term is at least the matching term of a positive series known to diverge. Then our partial sums are dragged up without bound, so ours diverges.

Two examples. The series of one over the quantity n squared plus n has each term smaller than one over n squared, a convergent p series, so it converges. In fact its sum is exactly one, since each term splits by partial fractions into one over n minus one over n plus one, and almost everything cancels. Now the odd reciprocals, Leibniz's series without its signs. Each term, one over the quantity two n minus one, is bigger than one over two n, and the series of one over two n is half the harmonic series, which diverges. So the odd reciprocals diverge.

The usual mistake is comparing in the wrong direction. Being smaller than a divergent series proves nothing: one over n squared is smaller than one over n, and it converges. Being bigger than a convergent series proves nothing either. Take one over the quantity n squared minus n plus one. Each term from n equal to two on is bigger than one over n squared, so direct comparison with one over n squared fails. Here the limit comparison test helps. Divide the terms of the two positive series and let n grow. If the ratio approaches a positive, finite number, the two series converge or diverge together, because far out each term is roughly a fixed multiple of the other. Here the ratio is n squared over the quantity n squared minus n plus one, which approaches one. So this series converges, just as one over n squared does.

Now let the signs alternate. The alternating series test says that if the terms alternate in sign, their sizes keep decreasing, and the sizes approach zero, the series converges. Leibniz stated this test, and the reason can be heard. Walk along the partial sums: forward one, back one third, forward one fifth, back one seventh. Each step is shorter than the last and points the other way. So the partial sums after an odd number of terms keep falling, the partial sums after an even number keep rising, and every one of the first kind stays above every one of the second. The gap between neighbors is the latest step, which shrinks to zero. The two families close in on a single number, and the true sum always lies between any two consecutive partial sums.

Here is the worked case: Leibniz's series.

Step one: check the conditions. The signs alternate. The sizes, one, one third, one fifth, keep decreasing and approach zero. The series converges.

Step two: watch it. The partial sums are one, about zero point six six seven, zero point eight six seven, zero point seven two four, and zero point eight three five. Pi over four is about zero point seven eight five, and the partial sums land alternately above and below it.

Step three: bound the error. Because the sum lies between consecutive partial sums, the error after n terms is less than the next term, one over the quantity two n plus one. After one thousand terms, four times the partial sum gives pi as about three point one four zero six, off by one thousandth. The series converges, but slowly.

Step four: compare with the absolute values. Leibniz's series converges, while the series of its absolute values, the odd reciprocals, diverges. A series is absolutely convergent when the series of absolute values converges, and conditionally convergent when it converges only thanks to its signs. Absolute convergence always implies convergence. Conditional convergence is fragile: Bernhard Riemann proved that the terms of a conditionally convergent series can be reordered to add up to any number at all.

The alternating test needs all three conditions. Grandi's series, one minus one plus one minus one, alternates, but its sizes never shrink, and it diverges.

Your turn. Does the series of negative one to the n plus one, over the square root of n, converge? If so, absolutely or only conditionally? Answer before going on.

The signs alternate, and one over the square root of n decreases to zero, so the series converges. Its absolute values form the p series with p equal to one half, which is not greater than one, so they diverge. The series converges conditionally.

You can now compare a positive series with a known one in the right direction, use the limit of a ratio when inequalities are awkward, and test, bound and classify an alternating series.

## Key ideas

- A positive series converges if its terms are at most those of a convergent series, and diverges if they are at least those of a divergent positive series.
- If the ratio of the terms of two positive series approaches a positive finite number, the two series converge or diverge together.
- An alternating series whose term sizes decrease to zero converges, and its sum lies between any two consecutive partial sums, so the error is less than the next term.
- Leibniz's series, one minus one third plus one fifth and so on, converges to pi over four, but the odd reciprocals diverge, so it converges only conditionally.
- Comparing in the wrong direction proves nothing: being smaller than a divergent series or bigger than a convergent one settles nothing.
