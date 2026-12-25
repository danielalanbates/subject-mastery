# The Precise Epsilon Delta Definition

In 1734 the philosopher and bishop George Berkeley published The Analyst, an attack on the logic of calculus. Newton's reasoning, he argued, treated a small increase as nonzero when dividing by it, then as zero when convenient afterwards. Berkeley mocked these vanishing increments as "the ghosts of departed quantities". He had a point. The answers of calculus were right, but nobody could say exactly what approaching a value meant. This lesson gives the definition that finally answered him.

The answer came slowly. Augustin-Louis Cauchy's textbook of 1821, the Cours d'analyse, defined limits in words about variables approaching values. Karl Weierstrass, teaching in Berlin from the late 1850s, recast the idea as inequalities with no motion in them at all, and his form is the one used today.

Start from the informal statement. The limit of f of x as x approaches c is L if f of x can be made as close to L as we like. We do it by taking x close enough to c, but not equal to c. The phrases "as close as we like" and "close enough" are the vague parts. The precise definition replaces them with two numbers. Epsilon, a Greek letter, names how close to L the outputs are required to be. Delta, another Greek letter, names how close to c the inputs must be.

Here is the definition. The limit of f of x as x approaches c is L if, for every positive number epsilon, there is a positive number delta with one property. Whenever x is within delta of c, but not equal to c, f of x is within epsilon of L.

It helps to hear it as a game. A skeptic names a tolerance, epsilon, as small as they please. You must reply with a delta, so that every input within delta of c, except c itself, gives an output within epsilon of L. If you have a reply for every possible challenge, the limit is L. If even one challenge has no reply, it is not. Notice what has disappeared: nothing moves, and nothing is infinitely small. Everything is stated with ordinary positive numbers and distances.

Here is the worked case: proving that the limit of three x minus one, as x approaches two, is five.

Step one: write the distance between an output and the claimed limit. Three x minus one, minus five, is three x minus six, which is three times the quantity x minus two. So the distance from the output to five is always three times the distance from x to two.

Step two: read off the reply. To make the output distance less than epsilon, it is enough to make three times the input distance less than epsilon, that is, to make the input distance less than epsilon over three. So the reply is delta equal to epsilon over three.

Step three: test it on a challenge. If the skeptic demands outputs within three tenths of five, the reply is one tenth. Inputs between one point nine and two point one give outputs between four point seven and five point three, all within three tenths of five, as required.

Step four: conclude. The reply epsilon over three works for every positive epsilon, so the limit is five, proved without any talk of motion.

For curved functions the reply takes more care, but the game is the same. For x squared near three, two point nine nine squared is eight point nine four zero one, and three point zero one squared is nine point zero six zero one. So every input within one hundredth of three gives an output within about six hundredths of nine, and a challenge of seven hundredths is met with a delta of one hundredth.

The definition also shows when a limit fails. Take the parking fee from the lesson on one-sided limits, ten dollars just before two hours and fifteen just after. Claim any limit L, and challenge with epsilon equal to two dollars. Every delta, however small, lets in times on both sides of two, with fees of ten and fifteen. Those fees are five dollars apart, so no single number is within two dollars of both. That challenge has no reply, and the limit does not exist.

The usual mistake is to reverse the order of the game. The definition does not ask for one delta that works for every epsilon. Delta comes after epsilon and may depend on it, as epsilon over three did: a smaller tolerance demands a smaller delta. A related worry is unnecessary. You need not find the largest delta that works; any delta that works will do, and any smaller one works as well.

Your turn. For the same function, three x minus one near two, the skeptic demands outputs within six hundredths of five. What delta do you reply with? Answer before going on.

Reply with two hundredths, which is epsilon over three. Inputs between one point nine eight and two point zero two give outputs between four point nine four and five point zero six, all within six hundredths of five.

Every later definition in calculus rests on this one, including the derivative, which is a limit of secant slopes. You can now state the definition, prove a limit for a straight-line function by finding delta in terms of epsilon, and show that a limit fails by finding a challenge with no reply.

## Key ideas

- The limit of f of x as x approaches c is L if, for every positive epsilon, there is a positive delta such that every x within delta of c, other than c, gives f of x within epsilon of L.
- Epsilon is the tolerance demanded of the outputs and delta is the closeness required of the inputs, and delta is chosen after epsilon and may depend on it.
- For three x minus one near two, the output's distance from five is three times the input's distance from two, so delta equal to epsilon over three proves the limit is five.
- A limit fails when some epsilon has no delta, as with a fee that jumps from ten to fifteen dollars, where an epsilon of two dollars has no reply.
- The definition answered Berkeley's 1734 objection by replacing vanishing quantities with inequalities, in the form Weierstrass gave after Cauchy's 1821 work.
