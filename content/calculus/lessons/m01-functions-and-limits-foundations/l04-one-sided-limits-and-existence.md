# One Sided Limits and Existence

Liquid water just above zero degrees Celsius has a density just under one thousand kilograms per cubic meter. Ice just below zero has a density of about nine hundred seventeen, which is why ice floats. Treat density as a function of temperature and ask for its limit as the temperature approaches zero. Coming up from below, the values close in on about nine hundred seventeen. Coming down from above, they close in on almost one thousand. So what is the limit? This lesson answers with a rule for deciding when a limit exists.

The tool is the one-sided limit. The left-hand limit of f of x as x approaches c is the number the outputs approach when x comes toward c through inputs smaller than c only. The right-hand limit uses inputs larger than c only. The ordinary limit from the lesson on tables, which uses both sides at once, is called the two-sided limit when the distinction matters.

The rule is this: the two-sided limit at c exists exactly when both one-sided limits exist and are equal, and then it equals their shared value. The reason comes from what a limit promises. A two-sided limit L says that every input close enough to c, on either side, gives an output close to L. If the left side settles near one number and the right side near another, no single L can be close to both, and the promise fails. For the density, the left-hand limit at zero is about nine hundred seventeen and the right-hand limit is almost one thousand, so the two-sided limit does not exist. At exactly zero, ice and water exist together, and the density has no single value at all.

Here is the worked case. A parking garage charges five dollars for each hour or part of an hour. Treat the fee as a function of the time parked, in hours, and ask about its limit at two hours.

Step one: the left side. Parking for one point nine hours, or one point nine nine, falls within the second hour, so the fee is ten dollars. Every time a little under two gives ten, so the left-hand limit is ten.

Step two: the right side. Parking for two point zero one hours starts a third hour, so the fee is fifteen. Every time a little over two gives fifteen, so the right-hand limit is fifteen.

Step three: compare. Ten and fifteen differ, so the fee has no two-sided limit at two hours. Its graph is a staircase, flat at ten up to and including two hours, then flat at fifteen.

Step four: notice the value at the point. Parking for exactly two hours costs ten dollars, the same as the left side. The fee has a value at two, and that value even matches one side, yet the limit still does not exist. The value at the point never settles the question.

Step five: test a point in the middle of a step. At two and a half hours, inputs on both sides give fifteen, so both one-sided limits are fifteen, and the two-sided limit exists and equals fifteen.

A jump is one way for a limit to fail, and there are two others. A function can grow without bound, like one over x near zero. From the right the outputs become huge and positive, and from the left huge and negative. We say the right-hand limit is infinity and the left-hand limit is negative infinity, but infinity is not a number, so these phrases describe how the limit fails rather than giving one. Even one over x squared, which is huge and positive on both sides, has no limit that is a number; writing that its limit is infinity only names the way it grows. Near such an input the graph runs up or down alongside a vertical line called a vertical asymptote. Finally, a function can swing up and down faster and faster near c, settling on nothing from either side.

The usual mistake is to check only one side. It is natural to test inputs like two point one, two point zero one and two point zero zero one, all from the right, and stop. For the garage those all give fifteen, and suggest a limit of fifteen that does not exist. Every limit question needs both sides, unless c is an end of the domain, where only one side is available.

Your turn. A function g equals x squared for inputs less than three, and two x plus three for inputs of three or more. Does g have a limit as x approaches three, and if so, what is it? Answer before going on.

From the left, x squared approaches nine. From the right, two x plus three approaches six plus three, which is also nine. The one-sided limits agree, so the limit exists and equals nine. The two formulas meet at the same height, and the graph has no break there.

You can now decide whether a limit exists by finding each one-sided limit and comparing them, and you can name the three ways a limit fails: a jump, unbounded growth and endless oscillation.

## Key ideas

- A left-hand limit uses only inputs below c, and a right-hand limit uses only inputs above c.
- The two-sided limit at c exists exactly when both one-sided limits exist and are equal, and it then equals their shared value.
- A garage charging five dollars per hour or part of an hour has a left-hand limit of ten and a right-hand limit of fifteen at two hours, so its fee has no limit there, even though the fee at exactly two hours is ten.
- A limit fails to exist at a jump, where the function grows without bound, or where it oscillates without settling.
- Checking only one side can suggest a limit that does not exist, so both sides must be tested except at an end of the domain.
