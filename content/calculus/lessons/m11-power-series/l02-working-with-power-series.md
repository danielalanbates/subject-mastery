# Working with Power Series

In February 1671 the Scottish mathematician James Gregory sent John Collins in London an endless sum for the inverse tangent: x, minus x cubed over three, plus x to the fifth over five, and so on. Mathematicians of the Kerala school in southern India had recorded the same series long before, crediting it to Madhava, who worked around 1400. How can anyone find an infinite polynomial for a function like that? The answer is that a power series can be differentiated and integrated one term at a time, like an ordinary polynomial.

Here is the rule. Inside its radius of convergence, a power series can be differentiated term by term, and the result represents the derivative of the function. It can be integrated term by term, and the result represents an antiderivative, up to a constant. Both new series have the same radius as the old one. The reason is that differentiating the term with x to the n multiplies its coefficient by n, and integrating divides by n plus one. In the ratio test, such a factor contributes a ratio like n plus one over n, which approaches one and leaves the limit unchanged. What can change is the behavior at the endpoints, where the ratio test is silent. Proving that the new series converges to the derivative itself belongs to a later course, real analysis.

Here is the worked case: Gregory's series, built from the geometric series.

Step one: start from what we know. One over the quantity one minus u equals one plus u plus u squared plus u cubed, and so on, whenever u is between negative one and one.

Step two: substitute. Replace u by negative t squared. The left side becomes one over the quantity one plus t squared. The right side becomes one, minus t squared, plus t to the fourth, minus t to the sixth, and so on. This holds when t squared is less than one, so for t between negative one and one.

Step three: integrate both sides from zero to x. On the left, the derivative of the inverse tangent is one over the quantity one plus x squared, as the module on differentiation rules showed, so the integral is the inverse tangent of x. On the right, one gives x, t squared gives x cubed over three, t to the fourth gives x to the fifth over five. That is Gregory's series, valid for x between negative one and one. Because both sides were integrated from zero, no constant is left over.

Step four: choose a useful x. The tangent of thirty degrees, which is pi over six radians, is one over root three. So the inverse tangent of one over root three is pi over six. Each odd power of one over root three is one over root three times a power of one third. Multiply through by six, and pi equals two root three times the sum one, minus one ninth, plus one forty-fifth, minus one over one hundred eighty-nine, and so on.

Step five: compute and check. The partial sums are about three point four six four, three point zero seven nine, three point one five six, three point one three eight, and three point one four three. Five terms land within about a thousandth of pi, and each term is roughly a third of the one before. The Kerala tradition credits this faster series to Madhava as well.

Now look at the endpoint, x equal to one. There the series in step two becomes one, minus one, plus one, minus one, and so on: Grandi's series, which diverges. But the integrated series at one is Leibniz's series for pi over four, which converges, though so slowly that a thousand terms gave pi as only about three point one four zero six. Integration supplied the shrinking factors that made the endpoint converge. The radius stayed at one; the endpoint changed.

The usual mistake is to substitute and keep the old radius. Replace u by three x in the geometric series, and one over the quantity one minus three x equals one plus three x plus nine x squared, and so on. The old condition now says three x is between negative one and one, so the radius is one third, not one. At x equal to one half, the function is negative two, but the series is one, plus one and a half, plus two and a quarter, growing without bound.

Differentiation works the same way. Differentiating the geometric series term by term gives one plus two x plus three x squared, and so on, as the series for one over the square of the quantity one minus x, still with radius one. Multiplying by x then puts n in front of x to the n: x over the square of the quantity one minus x equals x plus two x squared plus three x cubed, and so on.

Your turn. The lesson on the ratio test stated that the sum of n over two to the n is exactly two. Use this last series to confirm it. Answer before going on.

Put x equal to one half, which is inside the radius. The series becomes one half plus two quarters plus three eighths, and so on, which is the sum of n over two to the n. The function gives one half divided by one quarter, which is two.

You can now build new power series from old ones by substituting, differentiating and integrating, and say what happens to the radius and the endpoints.

## Key ideas

- Inside its radius of convergence, a power series can be differentiated or integrated term by term, giving series for the derivative and an antiderivative.
- Differentiating or integrating keeps the radius, because factors like n leave the ratio test's limit unchanged, but the endpoints can change.
- Substituting negative t squared into the geometric series and integrating from zero gives Gregory's series for the inverse tangent, x minus x cubed over three plus x to the fifth over five, and so on.
- At one over root three, the inverse tangent series gives pi as two root three times one minus one ninth plus one forty-fifth, and so on.
- Substituting three x into the geometric series gives radius one third, not one.
- Differentiating the geometric series and multiplying by x shows that the sum of n over two to the n is exactly two.
