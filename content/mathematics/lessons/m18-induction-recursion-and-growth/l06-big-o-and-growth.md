# Big-O and Growth

Sort a million names. Selection sort, a simple method, makes as many comparisons as there are pairs of names: a million times one less than a million, halved, which is about half a trillion. Merge sort, a cleverer method, never needs more than twenty million. At a billion comparisons a second, the first takes over eight minutes and the second about two hundredths of a second. What matters is how the work grows with the input, and Big-O notation is the honest way to say that.

Write n for the size of the input and f of n for the work done. Two details are deliberately ignored. Constant factors are ignored, because they depend on the machine and on how steps are counted. Small inputs are ignored, because any method is fast on them. What remains is the shape of growth.

The definitions are quantifier statements, read as in the lesson on predicates. F of n is Big-O of g of n when there exist a constant C and a starting point N such that, for every n from N on, f of n is at most C times g of n. Big-O is an upper bound: eventually f grows no faster than some multiple of g. F of n is Big-Omega of g of n when, from some point on, f of n is at least some positive constant times g of n, a lower bound. F of n is Big-Theta of g of n when it is both, so that from some point on it is trapped between two multiples of g. The letter O was introduced by the German number theorist Paul Bachmann in 1894, Edmund Landau spread it from 1909, and in 1976 Donald Knuth argued for Big-Omega and Big-Theta in the senses computer scientists now use.

Here is the worked case. Let f of n be three n squared plus ten n plus fifty. Step one: find an upper bound. Once n is at least ten, n times n is at least ten times n, so ten n is at most n squared. Also n squared is then at least one hundred, so fifty is at most n squared. So f of n is at most three n squared plus n squared plus n squared, which is five n squared. That makes f Big-O of n squared, with C equal to five and N equal to ten. Step two: check the bound at ten. F of ten is three hundred plus one hundred plus fifty, which is four hundred fifty, and five times one hundred is five hundred. Step three: find a lower bound. Ten n and fifty are positive, so f of n is always at least three n squared. That makes f Big-Omega of n squared. Step four: combine. F is Big-Theta of n squared. The terms ten n and fifty changed the constants and nothing else.

Why does the fastest-growing term always win? Compare ten n with n squared. Their ratio is ten over n, which shrinks as n grows: at n equal to one thousand, ten n is a hundredth of n squared. Any slower term becomes a smaller and smaller fraction of the leading one, so the leading term alone decides the growth rate.

The common rates form a ladder: constant, then the logarithm of n, then n, then n times the logarithm of n, then n squared, n cubed, two to the n, and n factorial. Hear them at n equal to one thousand. The logarithm in base two is about ten. N times that logarithm is about ten thousand. N squared is a million, and n cubed a billion. Two to the thousandth is a number with three hundred two digits. Each rung eventually outruns any constant multiple of the rung below. A hundred n beats n squared only until n passes one hundred. A million times n beats two to the n only until n reaches twenty-five, where two to the n is about thirty-three million against twenty-five million. The Ackermann function from the lesson on recursive definitions sits far above the whole ladder.

The usual mistake is to read Big-O as "grows at exactly this rate". It is only an upper bound. N is Big-O of n squared, and so is the constant seven. Saying that a method is Big-O of n squared does not say it is slow; it says it is no worse than that. To claim the rate itself, say Big-Theta. Many writers use Big-O loosely to mean Big-Theta, so check which is meant.

Your turn. Is two to the quantity n plus one Big-O of two to the n? Is four to the n Big-O of two to the n? Answer before going on.

The first is. Two to the quantity n plus one is exactly two times two to the n, so the constant two works from the very start, and in fact it is Big-Theta. The second is not. Four to the n is two to the n times two to the n, so its ratio to two to the n is itself two to the n. That ratio passes any constant you choose, so no constant works. Changing the exponent by adding a number is harmless, but multiplying it changes the growth rate.

You can now state Big-O, Big-Omega and Big-Theta precisely, prove a bound with an explicit constant and starting point, and place a function on the ladder of growth rates.

## Key ideas

- F of n is Big-O of g of n when, from some starting point on, f of n is at most a fixed constant times g of n.
- Big-Omega is the matching lower bound, and Big-Theta means both, so f is trapped between two multiples of g.
- Three n squared plus ten n plus fifty is at most five n squared from n equal to ten on, and at least three n squared always, so it is Big-Theta of n squared.
- The ladder runs constant, logarithm, n, n times the logarithm of n, n squared, n cubed, two to the n and n factorial.
- Two to the quantity n plus one is Big-Theta of two to the n, but four to the n is not Big-O of two to the n.
