# Binary Arithmetic Circuits

Add one to seven in a four-bit circuit and every bit changes. Seven is zero one one one, and eight is one zero zero zero. The one added at the right made a carry, which made another carry, and another, until it reached the leftmost column. A circuit built from gates that know nothing about numbers has to get this right every time. How do gates add?

Begin with addition on paper. Binary addition uses the column method you learned for decimal numbers, with fewer rules. Zero plus zero is zero. Zero plus one is one. One plus one is two, which in binary is one zero: write zero in this column and carry one to the next. When a carry arrives in a column where both digits are already one, the total is three, which is one one: write one and carry one.

Take the simplest job, adding two single bits with no carry coming in. The answer needs two outputs, a sum bit for this column and a carry bit for the next. The sum bit is one when exactly one input is one, and zero when the inputs match. That is the Exclusive Or gate from the last lesson. The carry bit is one only when both inputs are one, which is the And gate. One Exclusive Or and one And side by side make a circuit called a half adder.

The usual mistake belongs here. Many people reach for an Or gate to make the sum, because adding feels like combining. But an Or gate gives one for one plus one, while the sum bit for one plus one must be zero, with the one moving into the carry. The sum is an Exclusive Or, never an ordinary Or.

The half adder has no input for a carry from the column to its right, so it can serve only the rightmost column. Every other column adds three bits: one from each number and the incoming carry. A circuit that does this is called a full adder. Its sum bit is one when an odd number of the three inputs are one, which two Exclusive Or gates in a row produce: the first combines the two number bits, and the second combines that result with the carry. Its carry output is one when at least two of the three inputs are one. A common way to build it is from two half adders, with an Or gate joining their two carry outputs.

To add longer numbers, line up one full adder per column and wire the carry output of each to the carry input of the column on its left. This is called a ripple-carry adder, because the carry ripples from right to left just as it does on paper.

Here is a worked case: six plus seven in four bits. Six is zero one one zero, and seven is zero one one one. Step one, the rightmost column: zero plus one gives a sum of one and no carry. Step two, the next column: one plus one gives a sum of zero and a carry. Step three, the third column: one plus one plus the carry gives three, so the sum is one and the carry is one again. Step four, the leftmost column: zero plus zero plus the carry gives a sum of one and no carry. The result is one one zero one. Check it with place values: eight plus four plus zero plus one is thirteen, and six plus seven is thirteen.

Speed is the price of rippling. Every gate takes a short time to respond after its inputs change, called its propagation delay, usually somewhere between a fraction of a billionth of a second and a few billionths. A full adder cannot settle until the carry from its neighbor has arrived, and in the worst case, like seven plus one, the carry must pass through every column in turn. If each column took one billionth of a second, a sixty-four-bit ripple adder could need sixty-four billionths of a second. Processors avoid this with carry-lookahead adders, which use extra gates to work out every column's carry directly from the input bits. They spend gates to save time, a common bargain in digital design.

A fixed number of bits holds only so much, and four bits reach fifteen at most. Now a check. A four-bit adder adds nine and seven. What do its four sum bits show, and what comes out of the leftmost column? Answer before going on. Nine is one zero zero one and seven is zero one one one. The true total, sixteen, is one zero zero zero zero, five bits long. The four sum bits show zero zero zero zero, and a carry of one spills out on the left. This is called overflow. For numbers without a sign, that final carry is the warning, and processors store it in a flag so software can notice instead of quietly using zero.

The adder sits at the center of a larger block. Add gates that choose among adding, And, Or and other operations, and you have the arithmetic logic unit inside every processor. The same adder can subtract as well, using a way of coding negative numbers that later courses take up.

You can now add binary numbers column by column, build a half adder and a full adder from gates, explain why a ripple-carry adder slows as it widens, and recognize an overflow.

## Key ideas

- In binary addition, one plus one gives a sum of zero and a carry of one, and one plus one plus a carry gives a sum of one and a carry of one.
- A half adder uses an Exclusive Or gate for the sum and an And gate for the carry, and an Or gate would give the wrong sum for one plus one.
- A full adder adds two bits and an incoming carry, giving a sum of one when an odd number of inputs are one and a carry when at least two are.
- A ripple-carry adder chains full adders, so its worst-case delay grows with the number of bits, which carry-lookahead adders avoid.
- When the true sum needs more bits than the adder has, a carry spills out of the leftmost column, which signals overflow.
