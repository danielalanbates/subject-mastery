# Ratio and Root Tests

Add up ten over one factorial, ten squared over two factorial, ten cubed over three factorial, and so on, where n factorial is the product of the whole numbers from one to n. The terms climb at first: ten, fifty, about one hundred sixty-seven, about four hundred seventeen. They peak at about two thousand seven hundred fifty-six, at the ninth and tenth terms, which are equal, and only then begin to fall. Does the whole endless sum stay finite? The tests that settle it compare a series with itself.

The idea comes from geometric series. In a geometric series each term is the previous one times a fixed ratio r, and the series converges when r lies strictly between negative one and one. Many series are not geometric, but far out they behave as if they were. The ratio test measures that behavior. Take the absolute value of each term divided by the one before, and find the limit of that ratio as n grows; call it L. If L is less than one, the series converges absolutely. If L is greater than one, or the ratios grow without bound, the series diverges. If L equals one, the test gives no answer. Jean d'Alembert published a version of this test in 1768.

Here is why it works. Suppose L is less than one, and pick any number r between L and one. Because the ratios approach L, from some term on each ratio is below r, so each term is less than r times the one before. From that point the terms are smaller than those of a geometric series with ratio r, which converges, so by direct comparison our series converges. If L is greater than one, the terms eventually grow, so they cannot approach zero, and the divergence test finishes the job.

Here is the worked case: the series of ten to the n over n factorial.

Step one: write the next term. Replace n with n plus one: ten to the quantity n plus one, over the quantity n plus one, factorial.

Step two: divide by the current term. Ten to the n plus one divided by ten to the n is ten. The quantity n plus one, factorial, is n plus one times n factorial, so dividing n factorial by it leaves one over n plus one. The ratio is ten over the quantity n plus one.

Step three: take the limit. As n grows, ten over n plus one approaches zero, which is less than one. The series converges.

Step four: see it in the numbers. The ratio ten over n plus one is bigger than one while n is less than nine, which is why the terms climb. At n equal to nine the ratio is exactly one, which is why the ninth and tenth terms tie. After that the ratio drops below one, and from the twentieth term on it is at most one half, so each term is at most half the one before. The twentieth term is about forty-one, so everything from there on adds up to at most about eighty-two.

Step five: check. A computer gives the sum as about twenty-two thousand twenty-five, which the module on power series will identify as e to the tenth, minus one.

The root test, which Augustin-Louis Cauchy gave in his 1821 course on analysis, asks a related question. Take the n-th root of the absolute value of the n-th term, and find its limit L. The verdicts are the same: less than one converges absolutely, greater than one diverges, one gives no answer. The reason is even more direct. If the n-th root of the n-th term stays below r, then the n-th term itself stays below r to the n, a geometric term. The root test suits terms that are something raised to the power n. Take one over the quantity natural logarithm of n, all raised to the power n, starting at n equal to two. The ratio of neighbors is messy. But the n-th root is just one over the natural logarithm of n, which approaches zero. The series converges. Concretely, once n reaches eight, the natural logarithm of n is more than two, so each term is less than one half to the n.

The usual mistake is to read a limit of one as a verdict. Try the harmonic series, one over n. The ratio of neighbors is n over the quantity n plus one, which approaches one. Now try one over n squared. The ratio is the square of n over the quantity n plus one, which also approaches one. The first series diverges and the second converges. A limit of one means only that the series is not behaving like any geometric series, and another test, such as the integral test or a comparison, must decide.

Your turn. Does the series of n over two to the n converge? Answer before going on.

The next term over the current one is the quantity n plus one over two to the n plus one, times two to the n over n. That simplifies to n plus one over two n, which approaches one half. One half is less than one, so the series converges. Its sum turns out to be exactly two.

You can now apply the ratio and root tests, explain both by comparison with a geometric series, and recognize when their answer of one sends you to another test.

## Key ideas

- The ratio test takes the limit of the absolute value of each term over the one before; below one the series converges absolutely, above one it diverges, and one decides nothing.
- Both tests work because, far out, the terms are bounded by a convergent geometric series or else fail to shrink.
- For ten to the n over n factorial, the ratio is ten over the quantity n plus one, which approaches zero, so the series converges although its early terms climb.
- The root test takes the limit of the n-th root of the absolute value of the n-th term, and it suits terms raised to the power n, such as one over the natural logarithm of n, to the n.
- The series of one over n and of one over n squared both give a limit of one, yet the first diverges and the second converges.
