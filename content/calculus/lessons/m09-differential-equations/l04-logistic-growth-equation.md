# The Logistic Growth Equation

A hundred fruit flies in a jar, tripling every day, would number about thirteen billion after seventeen days, more flies than there are people on Earth. No jar holds that many. Real populations grow in proportion to their size at first, then level off as food and space run short. What differential equation produces both behaviors, and what does its solution look like?

In 1798 Thomas Malthus argued that a population left unchecked grows geometrically. In 1838 the Belgian mathematician Pierre-François Verhulst proposed a correction in which crowding slows the growth, and he later named the curve logistic. His work was forgotten until Raymond Pearl and Lowell Reed rediscovered the same equation in 1920, while fitting the census counts of the United States.

Let P be the population at time t, let r be a positive rate constant, and let K be the carrying capacity, the largest population the surroundings can sustain. The logistic equation says that the derivative of P equals r times P, times the quantity one minus P over K. Each factor has a reason. The factor r times P is the proportional growth of the exponential law: twice the flies, twice the births. The factor one minus P over K is the fraction of the capacity still unused. When the population is tiny, that fraction is nearly one and growth is nearly exponential. As P approaches K, the fraction shrinks toward zero and brakes the growth.

Two constant populations make the derivative zero: P equal to zero, and P equal to K. Between them the derivative is positive, so the population rises. Above K the factor one minus P over K is negative, so a population that starts above capacity falls back toward it.

Here is the worked case, with made-up numbers. A jar can support four hundred flies, so K is four hundred. The jar starts with one hundred. The rate constant r is the natural logarithm of three per day, which means that a nearly empty jar would see its flies triple each day.

Step one: separate the variables, as in the previous lesson. One over the quantity P times one minus P over K, times the derivative of P, equals r.

Step two: split the fraction, by partial fractions from the module on techniques of integration. One over P times one minus P over K equals one over P plus one over the quantity K minus P. You can check this by adding the two fractions.

Step three: integrate. The left side gives the natural logarithm of P minus the natural logarithm of the quantity K minus P, which is the natural logarithm of P over the quantity K minus P. The right side gives r t plus a constant. Undoing the logarithm, the ratio P over the quantity K minus P equals its starting value times e to the r t. With r equal to the natural logarithm of three, e to the r t is three to the t. In words: the ratio of flies to vacant places triples every day.

Step four: compute. At the start the ratio is one hundred over three hundred, one third. After one day it is one, so the flies equal the vacant places: two hundred flies. After two days the ratio is three: three hundred flies. After three days it is nine: three hundred sixty flies. After four days it is twenty-seven: about three hundred eighty-six. The exponential law would have given three hundred, then nine hundred, then two thousand seven hundred.

Step five: check against the equation. At day one, with two hundred flies, the equation gives the natural logarithm of three, about one point one, times two hundred times one half, which is about one hundred ten flies per day. Over the first two days the population rose from one hundred to three hundred, an average of one hundred per day, so a peak rate a little above that, in the middle, fits.

The general solution, written out, is K divided by the quantity one plus c times e to the negative r t, where c is the room left at the start divided by the starting population. Here c is three. Its graph is the S-shaped logistic curve: slow, then steep, then flattening toward K. The steepest point is always at half the capacity. The growth rate is r over K times P times the quantity K minus P, and two numbers with a fixed sum, P and K minus P, have their largest product when they are equal.

The usual mistake is to think the population reaches the carrying capacity at some definite day. It never does. The ratio of flies to vacant places triples every day, so the vacant places keep shrinking by a factor of about three, but the ratio stays finite and P stays below K.

Your turn. In the same jar, is the population growing faster when it holds one hundred flies or when it holds three hundred? Answer before going on.

Neither: the rates are equal. At one hundred flies the growth is r times one hundred times three quarters, which is seventy-five r. At three hundred it is r times three hundred times one quarter, also seventy-five r, about eighty-two flies per day. The logistic curve is symmetric about its midpoint, so a quarter full and three quarters full grow at the same speed.

You can now write the logistic equation from its two factors, solve it by separating and splitting, and read off its equilibria, its midpoint and its limit.

## Key ideas

- The logistic equation says the derivative of P equals r P times the quantity one minus P over K, combining proportional growth with the unused fraction of the capacity K.
- Its constant solutions are zero and K; populations between them rise toward K, and populations above K fall back to it.
- Solving by separation and partial fractions shows that the ratio of P to the quantity K minus P grows exponentially, as e to the r t.
- With capacity four hundred, one hundred at the start, and flies that would triple when scarce, the counts are two hundred, three hundred and three hundred sixty after one, two and three days.
- Growth is fastest at half the capacity, a quarter full and three quarters full grow at equal rates, and the population approaches K without ever reaching it.
