# Intuitive Limits and Tables

A colony of bacteria doubles every hour, and right now it holds one million cells. How fast is it growing at this instant, in millions of cells per hour? Over the first full hour it gains one million, so its average rate over that hour is one. But the colony speeds up as it grows, so at the start it must be growing more slowly than that. No rearranging of formulas gives the answer directly. A table of values does, and this lesson shows how.

After h hours the colony holds two to the h million cells. Over those h hours it gains two to the h, minus one, million cells, so its average growth rate is the quantity two to the h minus one, divided by h. Call this the rate function. The rate at the instant we want is what happens when h is zero, and that is exactly where the rate function fails: putting in zero gives zero over zero, which is not a number. This is the tangent problem from the previous lesson in a new setting.

So we ask a different question: what number do the outputs approach as h gets close to zero? That number, if there is one, is called the limit of the function as h approaches zero. In general, the limit of f of x as x approaches c is L if the outputs f of x can be made as close to L as we like by taking x close enough to c, but not equal to c. That last clause matters. A limit is about the approach, and the value at c itself, if there is one, is ignored.

Here is the worked case, a table for the rate function.

Step one: approach from the right, with h equal to one tenth. Two to the power one tenth is about one point zero seven one eight. Subtract one and divide by one tenth, and the rate is about zero point seven one eight.

Step two: shrink h. At one hundredth the rate is about zero point six nine five six, and at one thousandth it is about zero point six nine three four. The outputs are falling and settling.

Step three: approach from the left, since inputs just below zero count too. At h equal to negative one tenth the rate is about zero point six seven zero. At negative one hundredth it is about zero point six nine zero eight, and at negative one thousandth about zero point six nine two nine. These outputs are rising.

Step four: compare. From the right the outputs come down toward the neighborhood of zero point six nine three, and from the left they come up toward the same neighborhood. For this function it can be shown that the right-hand entries always lie a little above the limit and the left-hand entries a little below it. So at one thousandth the limit is trapped between zero point six nine two nine and zero point six nine three four, and the best estimate is about zero point six nine three.

So at the start the colony is growing at about six hundred ninety-three thousand cells per hour, well below the average of one million per hour over the first hour. The number has a name, the natural logarithm of two. It is also the reason behind the rule of seventy for doubling times, from the Mathematics course: seventy is one hundred times zero point six nine three, rounded.

Tables have two weaknesses. First, a table suggests a limit but does not prove it. It checks only a handful of inputs, and a function could misbehave between them. Second, pushing too close fails in practice. A typical programming language, working to about sixteen significant digits, gives zero point six nine three for h equal to one millionth. At one quadrillionth it gives about zero point six six seven, and at ten to the negative sixteen it gives exactly zero, because two to that tiny power rounds to exactly one. A sensible table takes a few small steps on each side and looks for agreement.

The usual mistake is to treat the limit as the value of the function at the point. Here the rate function has no value at zero, yet its limit is about zero point six nine three. The reverse also happens: a function can have a value at c that differs from its limit there, because the limit never looks at c.

Your turn. A function equals x plus one for every input except two, and at two it is defined to equal ten. What is its limit as x approaches two? Answer before going on.

The limit is three. Inputs near two, from either side, give outputs near three, such as two point nine nine at one point nine nine and three point zero one at two point zero one. The value ten at two itself plays no part.

You can now estimate a limit by tabulating outputs from both sides, judging how many digits the two sides agree on, and keeping the value at the point out of it. When the two sides of a table refuse to agree, the question becomes one of one-sided limits, which the following lesson takes up.

## Key ideas

- The limit of f of x as x approaches c is the number the outputs can be made as close to as we like by taking inputs close enough to c, but not equal to c.
- A table estimates a limit by listing outputs for inputs approaching c from both sides and finding the value on which the two sides agree.
- For the doubling rate, two to the h minus one, over h, the table gives about zero point six nine three as h approaches zero, so a colony doubling hourly first grows at about sixty-nine percent of its size per hour.
- A table suggests a limit without proving it, and inputs too close to c can give nonsense because of rounding.
- The value of a function at c, or the lack of one, has no effect on its limit as x approaches c.
