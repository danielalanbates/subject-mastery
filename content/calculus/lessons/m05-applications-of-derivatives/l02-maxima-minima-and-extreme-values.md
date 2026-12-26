# Maxima, Minima and Extreme Values

Earth is closest to the Sun in early January, about one hundred forty-seven million kilometers away, and farthest in early July, about one hundred fifty-two million. Around those two dates the distance changes most slowly, and for one moment at each, Earth is moving neither toward the Sun nor away from it. At the highest or lowest point of any smoothly changing quantity, its rate of change is zero. This lesson turns that fact into a method for finding the largest and smallest values of a function, and says when such values are sure to exist.

A function's absolute maximum on a set of inputs is its largest value anywhere in that set, and its absolute minimum is its smallest. A local maximum is a value at least as large as every value at nearby inputs, even if larger values occur farther away. A local minimum is defined the same way with smallest in place of largest. All of these are called extreme values, or extrema.

Why is the slope zero at a local maximum? Suppose f has a local maximum at an input c inside its domain, and f has a derivative there. Step a small distance h to the right. The value cannot rise, so the change in f is zero or negative, and so is the change divided by h. Step to the left instead. The change is still zero or negative, but now h is negative, so the quotient is zero or positive. The derivative is the limit of both quotients, so it is at most zero and at least zero. It must be zero. The same argument works at a local minimum. Pierre de Fermat located maxima with a related idea in the 1630s, before calculus had a name, and the result is named Fermat's theorem after him.

That argument needed a derivative to exist. The absolute value of x has its lowest point at zero, at a sharp corner with no derivative. So the candidates for local extrema are the critical numbers: inputs inside the domain where the derivative is zero or does not exist. The theorem works in one direction only. Every local extreme inside an interval sits at a critical number, but not every critical number is an extreme. The function x cubed is flat at zero and keeps rising on both sides.

What guarantees an absolute maximum at all? The extreme value theorem says that a function continuous on a closed interval, one that includes both endpoints, reaches an absolute maximum and an absolute minimum on it. Both conditions matter. On the interval from zero to one with the endpoints left out, the function x has no largest value: whatever input you name, one closer to one gives more. And a jump can skip the top. A function equal to x below one but dropping to zero at one never reaches its highest level. The proof is beyond this course, but the conditions are easy to check. Earth's distance from the Sun changes continuously through a closed span of one year, so a nearest and a farthest moment are guaranteed.

Put the pieces together and the search is short. On a closed interval, the absolute extremes can only be at critical numbers inside the interval or at the two endpoints. Evaluate the function at those few inputs and compare.

Here is the worked case: the function two x cubed minus three x squared minus twelve x, on the interval from negative two to four.

Step one: differentiate. The derivative is six x squared minus six x minus twelve, which factors as six times the quantity x minus two, times the quantity x plus one.

Step two: find the critical numbers. The derivative is zero at two and at negative one, both inside the interval, and it exists everywhere.

Step three: evaluate at the endpoints. At negative two the function is negative sixteen, minus twelve, plus twenty-four, which is negative four. At four it is one hundred twenty-eight, minus forty-eight, minus forty-eight, which is thirty-two.

Step four: evaluate at the critical numbers. At negative one the function is negative two, minus three, plus twelve, which is seven. At two it is sixteen, minus twelve, minus twenty-four, which is negative twenty.

Step five: compare the four values. The absolute maximum is thirty-two, at the right endpoint four. The absolute minimum is negative twenty, at two.

Step six: describe the shape. The curve climbs to seven at negative one, falls to negative twenty at two, then climbs steeply to thirty-two. Seven is a local maximum, not the absolute one.

The usual mistake is to stop after step two and forget the endpoints. Here that would name seven as the largest value, while the function actually reaches thirty-two at the edge of the interval.

Your turn. Find the absolute maximum and minimum of x cubed minus twelve x on the interval from zero to three. Answer before going on.

The derivative is three x squared minus twelve, which is zero at two and at negative two. Negative two lies outside the interval, so it is discarded. The values are zero at zero, negative sixteen at two, and negative nine at three. The absolute maximum is zero, at the endpoint zero, and the absolute minimum is negative sixteen, at two.

You can now explain why the derivative vanishes at a smooth local maximum or minimum, say when a largest and smallest value must exist, and find them on a closed interval.

## Key ideas

- At a local maximum or minimum inside the domain, the derivative is zero if it exists, because difference quotients from the right and left have opposite signs.
- Critical numbers are inputs inside the domain where the derivative is zero or does not exist, and not every critical number is an extreme, as x cubed at zero shows.
- The extreme value theorem guarantees an absolute maximum and minimum for a function continuous on a closed interval, and both conditions are needed.
- On a closed interval, absolute extremes are found by comparing the function's values at the critical numbers inside and at the two endpoints.
- For two x cubed minus three x squared minus twelve x from negative two to four, the absolute maximum is thirty-two at the endpoint four, while seven at negative one is only a local maximum.
