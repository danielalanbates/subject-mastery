# Limits at Infinity and Asymptotes

A skydiver falling belly down gains speed quickly at first, then more and more slowly. After a dozen seconds or so the speed is close to about one hundred twenty miles per hour, and it levels off there, because air resistance has grown until it balances gravity. The speed approaches a ceiling without passing it. This lesson gives that kind of long-run behavior a precise meaning and a way to compute it.

The limit of f of x as x approaches infinity is L if the outputs can be made as close to L as we like by taking x large enough. Infinity here is not a number we reach; the phrase is shorthand for x growing past every bound. The limit as x approaches negative infinity means the same thing for x heading far to the left. If either limit is a number L, the horizontal line at height L is called a horizontal asymptote: far out, the graph runs alongside it.

The basic case is one over x. As x grows, one over x shrinks: it is one thousandth at one thousand, and one millionth at a million. So its limit as x approaches infinity is zero, and the same is true of one over x squared, or of any fixed number divided by a growing power of x. That single fact, a fixed number over a growing quantity approaches zero, drives every calculation below.

Here is the worked case. A large tank holds one hundred liters of pure water. Salt water carrying thirty grams of salt per liter flows in at one liter per minute and mixes evenly, and nothing flows out. After t minutes the tank holds thirty t grams of salt in one hundred plus t liters of liquid. So the concentration, in grams per liter, is thirty t, over the quantity one hundred plus t. What does it approach in the long run?

Step one: sample a few times. After one hundred minutes the concentration is three thousand over two hundred, which is fifteen. After nine hundred minutes it is 27,000 over 1,000, which is twenty-seven. After 9,900 minutes it is twenty-nine point seven. It is climbing, and the climb is slowing.

Step two: divide the top and the bottom by t, the highest power of t in the denominator. Dividing both by the same nonzero number leaves the fraction unchanged. The numerator becomes thirty. The denominator becomes one hundred over t, plus one.

Step three: take the limit. As t grows, one hundred over t approaches zero, so the denominator approaches one, and the concentration approaches thirty over one, which is thirty.

Step four: interpret. The concentration has a horizontal asymptote at thirty grams per liter, the concentration of the incoming salt water. That makes sense, because in the long run the original one hundred liters become a tiny share of the tank. The concentration gets ever closer to thirty but never reaches it, since some of the original fresh water is always there.

The same division works for any fraction of polynomials, and it gives three rules. The degree of a polynomial is its highest power. If the denominator has the higher degree, the limit at infinity is zero, because after dividing, every term on top is a fixed number over a growing power. If the degrees are equal, the limit is the ratio of the leading coefficients, the numbers in front of the highest powers, as thirty over one was here. If the numerator has the higher degree, the fraction grows without bound and there is no horizontal asymptote. In each case the highest powers decide, because far out they dwarf everything else.

Limits at infinity pair with the vertical asymptotes from the lesson on one-sided limits. There, a function blowing up near one input ran alongside a vertical line. Here, a function settling far out runs alongside a horizontal one. A function can also have a horizontal asymptote on one side only. Two to the x approaches zero as x heads to negative infinity, but it grows without bound as x heads to the right.

The usual mistake is to think that infinity over infinity equals one. Both thirty t and one hundred plus t grow without bound, yet their ratio approaches thirty, not one. Two x squared over x grows without bound, and x over x squared approaches zero. Like zero over zero in the lesson on limit laws, infinity over infinity is indeterminate: what matters is how fast each part grows.

Your turn. What is the limit as x approaches infinity of two x squared minus seven, over five x squared plus x? Answer before going on.

The degrees are equal, both two, so the limit is the ratio of the leading coefficients, two over five, or two fifths. Dividing top and bottom by x squared shows why: the fraction becomes two minus seven over x squared, all over five plus one over x, and the small pieces vanish, leaving two over five. At x equal to one thousand the fraction is already about zero point three nine nine nine, very near two fifths, which is zero point four.

You can now find a horizontal asymptote by dividing through by the highest power in the denominator and letting each fixed number over a growing power fall away.

## Key ideas

- The limit as x approaches infinity is L when the outputs can be made as close to L as we like by taking x large enough, and the line at height L is then a horizontal asymptote.
- A fixed number divided by a growing power of x approaches zero, which is the fact behind every limit at infinity of a fraction of polynomials.
- Dividing top and bottom by t shows that the concentration thirty t, over the quantity one hundred plus t, approaches thirty in the long run.
- For a fraction of polynomials, the limit at infinity is zero if the denominator has the higher degree, the ratio of leading coefficients if the degrees are equal, and does not exist if the numerator has the higher degree.
- Infinity over infinity is indeterminate, so the limit depends on how fast the numerator and denominator grow.
