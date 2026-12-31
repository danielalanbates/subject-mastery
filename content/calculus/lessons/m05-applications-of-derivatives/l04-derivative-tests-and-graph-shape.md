# Derivative Tests and Graph Shape

In the spring of 2020, as the coronavirus spread, news reports watched closely for the day when new cases per day would stop rising. On a graph of total cases, that day has a name. Before it, the curve bends upward, each day adding more cases than the day before. After it, the curve still rises but bends downward, each day adding fewer. The point where the bending changes is an inflection point. This lesson shows how the first and second derivatives locate it, and how they sort critical numbers into peaks and valleys.

Start with the first derivative. The mean value theorem showed that a function with a positive derivative throughout an interval is increasing there, and one with a negative derivative is decreasing. That gives the first derivative test. At a critical number, if the derivative changes from positive to negative, the function rises and then falls, so it has a local maximum. If the derivative changes from negative to positive, it has a local minimum. If the sign does not change, as with x cubed at zero, there is neither.

Now the second derivative, which measures how fast the slope itself changes. A graph is concave up on an interval when its slope is increasing there, so the curve bends upward and lies above its tangent lines. It is concave down when its slope is decreasing, so it bends downward and lies below them. Applying the mean value theorem's consequence to the derivative, a positive second derivative means the slope is increasing, so the graph is concave up, and a negative second derivative means it is concave down. An inflection point is a point on the graph where the concavity changes.

The second derivative also gives a quick test for critical numbers. Suppose the derivative is zero at c. If the second derivative at c is positive, the slope is increasing as it passes through zero, so it goes from negative to positive, and c is a local minimum. If the second derivative at c is negative, c is a local maximum. If the second derivative at c is zero, this test says nothing.

Here is the worked case, a made-up model of an outbreak. On day t, for t from zero to twenty, the total number of cases is thirty t squared minus t cubed.

Step one: find the rate. The derivative, which is new cases per day, is sixty t minus three t squared, or three t times the quantity twenty minus t. Between day zero and day twenty both factors are positive, so the total rises the whole time.

Step two: find the second derivative. It is sixty minus six t, which is zero on day ten. Before day ten it is positive, so the total is concave up, and the outbreak is accelerating. After day ten it is negative, so the total is concave down.

Step three: name the inflection point. On day ten the total is three thousand minus one thousand, which is two thousand cases. New cases that day are six hundred minus three hundred, or three hundred.

Step four: confirm that day ten is the peak of new cases. Apply the first derivative test to the rate itself. The rate's derivative is the second derivative, which changes from positive to negative at day ten, so the rate has a local maximum there.

Step five: look at day twenty. The rate is zero and the second derivative is negative sixty, so the second derivative test marks a local maximum of the total: four thousand cases. The model is made up and stops at day twenty, since a real total can never fall.

The lesson of the case is that the inflection point of the total is the peak of the rate. A headline saying new cases have peaked is announcing an inflection point.

The usual mistake is to call every point where the second derivative is zero an inflection point. Take x to the fourth. Its second derivative is twelve x squared, which is zero at zero but positive on both sides. The graph is concave up throughout, with no inflection point at all. An inflection point needs the second derivative to change sign, not merely touch zero. The same function shows the second derivative test failing: at zero both derivatives are zero, yet the first derivative test finds a minimum, because the slope goes from negative to positive.

Your turn. For x cubed minus six x squared, which critical number gives a maximum and which a minimum, by the second derivative test? Where is the inflection point? Answer before going on.

The derivative is three x squared minus twelve x, or three x times the quantity x minus four, so the critical numbers are zero and four. The second derivative is six x minus twelve. At zero it is negative twelve, so zero gives a local maximum, with value zero. At four it is positive twelve, so four gives a local minimum, with value sixty-four minus ninety-six, which is negative thirty-two. The second derivative changes sign at two, so the inflection point is at two, with value eight minus twenty-four, or negative sixteen, exactly midway between the peak and the valley.

You can now read where a function rises and falls, where it bends up or down, and where its bending changes, from the signs of its first two derivatives.

## Key ideas

- The first derivative test finds a local maximum where the derivative changes from positive to negative and a local minimum where it changes from negative to positive.
- A positive second derivative means the slope is increasing and the graph is concave up, and a negative one means concave down.
- An inflection point is where concavity changes, which needs the second derivative to change sign, not merely be zero, as x to the fourth shows.
- At a critical number, a positive second derivative signals a local minimum, a negative one a local maximum, and zero gives no verdict.
- In the made-up outbreak with total thirty t squared minus t cubed, the inflection point on day ten is exactly where new cases per day peak, at three hundred.
