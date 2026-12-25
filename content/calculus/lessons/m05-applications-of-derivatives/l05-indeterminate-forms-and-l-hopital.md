# Indeterminate Forms and L'Hôpital's Rule

In 1696 a French nobleman, the Marquis de l'Hôpital, published the first textbook of differential calculus. Its title translates roughly as Analysis of the Infinitely Small, for the Understanding of Curved Lines. One of its results, a rule for limits that come out as zero over zero, has carried his name ever since. The rule was not his. In 1694 he had agreed to pay the Swiss mathematician Johann Bernoulli a regular sum in return for Bernoulli's discoveries, and this was one of them. Bernoulli claimed it after l'Hôpital died in 1704, and their letters, published in the twentieth century, support his claim. What does the rule say, and why does it work?

A limit is called an indeterminate form when substituting gives zero over zero, because that form alone does not determine the answer. Module two showed that zero over zero can turn out to be five, zero, or no limit at all. Factoring settled the polynomial cases there. But take the limit as x approaches zero of e to the x, minus one, minus x, all over x squared. Top and bottom both go to zero, and there is nothing to factor.

L'Hôpital's rule says this. Suppose f of x and g of x both approach zero as x approaches p, both have derivatives near p, and g prime is not zero near p, except perhaps at p itself. Then the limit of f over g equals the limit of f prime over g prime, provided that second limit exists. The same holds when both functions grow without bound, and for limits as x itself grows without bound.

Why should derivatives decide a ratio of values? Use linear approximation from the start of this module. Take the case where f and g are both zero at p. Near p, f of x is about f prime of p times the quantity x minus p, because the tangent line starts at zero. Likewise g of x is about g prime of p times the same quantity. In the ratio, the shared factor x minus p cancels, leaving f prime of p over g prime of p. Both functions are shrinking to zero, and their ratio is set by how fast each one shrinks. A full proof uses a version of the mean value theorem for two functions, due to Augustin-Louis Cauchy.

Here is the worked case: the limit as x approaches zero of e to the x, minus one, minus x, all over x squared.

Step one: check the form. At zero the top is one, minus one, minus zero, which is zero, and the bottom is zero. It is zero over zero, so the rule applies.

Step two: differentiate the top and the bottom separately. The top becomes e to the x minus one. The bottom becomes two x.

Step three: try the new limit. At zero the new top is one minus one, which is zero, and the new bottom is zero. Still zero over zero, so apply the rule again.

Step four: differentiate once more. The top becomes e to the x and the bottom becomes two. At zero that is one half. The limit is one half.

Step five: check with numbers. At one tenth the original ratio is about zero point five one seven. At one hundredth it is about zero point five zero one seven. Both are closing in on one half.

The answer has a meaning. Near zero, e to the x sits above its tangent line, one plus x, by about half of x squared.

The rule also handles infinity over infinity. As x grows without bound, the natural logarithm of x and x itself both grow without bound. Their derivatives are one over x and one, whose ratio is one over x, which goes to zero. So the logarithm, though it never stops growing, grows far more slowly than x. At x equal to one thousand the ratio is already below seven thousandths. Other indeterminate forms, such as zero times infinity, are first rearranged into a quotient and then handled the same way.

The usual mistake is to apply the rule without checking the form. Take the limit as x approaches zero of x plus one, over x plus two. Substitution gives one half, and that is the answer. Differentiating top and bottom anyway gives one over one, which is one, and wrong. The rule's argument needed both values to be zero; without that, the shared factor that cancelled is not there. A second slip is to use the quotient rule. L'Hôpital's rule differentiates the top and the bottom separately, never the fraction as a whole.

Your turn. Find the limit as x approaches one of the natural logarithm of x, over x minus one. Answer before going on.

First check the form. The natural logarithm of one is zero, and one minus one is zero, so it is zero over zero. The derivatives are one over x and one. At x equal to one their ratio is one, so the limit is one. As a check, at one point zero one the original ratio is about zero point nine nine five.

You can now recognize an indeterminate form, apply l'Hôpital's rule, repeat it when the form survives, and explain through linear approximation why the derivatives decide the limit.

## Key ideas

- An indeterminate form such as zero over zero gives no answer by itself, since the true limit depends on how fast the top and bottom shrink.
- L'Hôpital's rule says that if f and g both approach zero, or both grow without bound, the limit of f over g equals the limit of f prime over g prime, when that exists.
- The rule works because near the point each function is close to its tangent line, and the shared factor x minus p cancels in the ratio.
- The limit of e to the x, minus one, minus x, over x squared, as x approaches zero, is one half, found by applying the rule twice.
- The rule must not be used when the form is not indeterminate: for x plus one over x plus two at zero it would wrongly give one instead of one half.
- The rule appeared in l'Hôpital's textbook of 1696, but it came from Johann Bernoulli, whom l'Hôpital paid for his discoveries.
