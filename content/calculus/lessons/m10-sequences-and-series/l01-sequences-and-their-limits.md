# Sequences and Their Limits

In 1593 François Viète published a formula for pi that never ends. It is built from a list of numbers. The first is the square root of two. The next is the square root of two plus the square root of two, and each later one is the square root of two plus the one before. No one can compute them all. Does such a list settle on a definite number, and how could anyone tell without knowing that number in advance?

A sequence is an endless list of numbers, one for each whole number one, two, three and onward. We write the n-th term as b sub n. A sequence can be given by a formula, such as b sub n equals n squared over two to the n, or by a rule that builds each term from the one before, as Viète's does.

A sequence converges to a number L when its terms eventually stay as close to L as anyone demands. Precisely: for every tolerance, however small, there is a point in the list beyond which every term lies within that tolerance of L. This is the epsilon and delta idea from the module on limits, with a cutoff in the list doing the job that delta did. A sequence that converges to no number diverges, either by growing without bound or by wandering forever, like negative one to the n, which flips between negative one and one.

For a sequence given by a formula, the tools for limits at infinity apply. If the function of a real variable x approaches L as x grows, then the sequence, which samples that function at whole numbers, approaches L too. For n squared over two to the n, two rounds of l'Hôpital's rule turn the quotient into a constant over a growing exponential, so the limit is zero. The terms agree: about zero point one at n equal to ten, under four ten thousandths at twenty. The converse fails, though. Sine of pi n is zero at every whole number, so that sequence converges to zero, while sine of pi x keeps oscillating and has no limit.

For a sequence built by a rule there is often no formula to take a limit of. The tool then is the monotone convergence theorem. A sequence is monotone if it only rises or only falls, and bounded if some fixed number stays above all its terms and some fixed number below. The theorem says that every bounded monotone sequence converges. The reason is a basic property of the real numbers, called completeness: a rising sequence below a ceiling crowds toward the smallest number above all its terms.

Here is the worked case: Viète's list. Start with the square root of two, and get each new term as the square root of two plus the previous term.

Step one: compute. The terms are about one point four one four, one point eight four eight, one point nine six two, one point nine nine zero, and one point nine nine eight. A good guess is two. The gap to two shrinks by a factor of about four each time.

Step two: find a ceiling. If a term is less than two, then two plus it is less than four, and the square root is less than two. The first term is below two, so every term is.

Step three: show the terms rise. For a term t between zero and two, the next term is bigger than t exactly when two plus t is bigger than t squared. That is, when t squared minus t minus two is negative. This factors as the quantity t minus two times the quantity t plus one, a negative number times a positive one, so it is negative. Each term beats the last.

Step four: conclude. The sequence rises and stays below two, so by the monotone convergence theorem it has a limit. Call it L.

Step five: find L. As n grows, both sides of the rule approach their limits, so L equals the square root of two plus L. Squaring gives L squared equals L plus two, whose solutions are two and negative one. The terms are positive, so L is two.

Viète's formula divides each of these numbers by two and multiplies the results; the factors approach one, and their product approaches two over pi. Taking just three factors already gives pi as about three point one two.

The usual mistake is to jump to step five without steps two to four. Take the sequence that starts at one and doubles each time. The same move gives L equals two L, so L is zero. But the terms are one, two, four, eight, and they grow without bound. The equation for L only says what the limit must be if a limit exists. Proving that it exists comes first.

Your turn. A sequence starts at one, and each new term is half the previous term plus three. Does it converge, and to what? Answer before going on.

The terms are one, three and a half, four and three quarters, five and three eighths, rising. If a term is below six, half of it plus three is below six, so six is a ceiling. The sequence rises and is bounded, so it converges, and its limit satisfies L equals one half L plus three, so L is six.

You can now say precisely what it means for a sequence to converge, find limits of sequences given by formulas, and prove convergence for sequences built by rules.

## Key ideas

- A sequence converges to L when, for every tolerance, all terms beyond some point lie within that tolerance of L.
- If a function of a real variable approaches L, its values at whole numbers do too, though sine of pi n shows the converse fails.
- Every bounded monotone sequence converges, by the completeness of the real numbers.
- The sequence built by taking the square root of two plus the previous term, starting from the square root of two, rises, stays below two, and converges to two.
- Solving the limit equation is valid only after convergence is proved: doubling from one gives L equals two L, yet the terms grow without bound.
