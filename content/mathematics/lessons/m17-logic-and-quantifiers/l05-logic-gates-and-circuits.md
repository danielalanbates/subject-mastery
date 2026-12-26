# Logic Gates and Circuits

In 1937 Claude Shannon, a twenty-one-year-old student at the Massachusetts Institute of Technology, finished a master's thesis titled A Symbolic Analysis of Relay and Switching Circuits. Relays are the electromagnetic switches that filled telephone exchanges. Shannon showed that switches wired in series behave like "and", switches wired in parallel behave like "or", and so the algebra Boole had built for logic could describe any such circuit. The link runs both ways: circuits can carry out logic, and with the right wiring they can do arithmetic. How does a handful of truth functions add numbers?

A gate is a circuit that computes one truth function on inputs of zero or one. "And", "or" and "not" gates compute those connectives. An exclusive or gate, usually called XOR, outputs one when exactly one of its two inputs is one, so it says whether the inputs differ. How gates are built from transistors belongs to the Electronics course; here a gate is simply its truth table.

Adding two binary digits gives zero, one or two, and two in binary is written one zero: a zero in this column and a carry of one into the next. So the sum digit is one exactly when the inputs differ, which is XOR, and the carry is one exactly when both inputs are one, which is "and". A half adder is that pair, an XOR gate and an "and" gate fed the same two inputs.

A column in the middle of a long addition has three inputs, the two digits and a carry from the column to its right. A full adder handles it with two half adders and an "or" gate. The first half adder adds the two digits, the second adds that sum digit to the incoming carry, and the "or" gate combines the two carries. Why does it work? The final sum digit should be one when an odd number of the three inputs are one, and two XORs in a row give exactly that. The carry out should be one when at least two inputs are one. If both digits are one, the first half adder carries. If exactly one digit is one and the incoming carry is one, the second half adder carries. The two carries are never both one, so "or" passes on whichever happened.

Here is the worked case: three plus three. Step one: three is one two plus one one, so in binary it is one one, with the ones column on the right. Step two: the ones column has inputs one and one, so it goes into a half adder. The XOR gives zero, since the inputs are equal, and the "and" gives one. So the ones digit is zero, with a carry of one. Step three: the twos column goes into a full adder with inputs one, one and the incoming carry, one. Its first half adder takes the two ones and gives sum zero and carry one. Step four: the second half adder takes that zero and the incoming carry one, and gives sum one and carry zero. Step five: the "or" gate takes the carries, one and zero, and gives one. So the twos digit is one, and one is carried into the fours column. Step six: read the answer from the left: one, one, zero. That is four plus two, which is six. Three plus three is indeed six. Chain sixty-four full adders, each passing its carry left, and they add sixty-four-digit binary numbers.

Adders are not special: any truth table can be built from "and", "or" and "not". For each row whose output is one, build an "and" of the inputs, putting a "not" on each input that is zero in that row. That "and" is one in its own row and nowhere else. Join all these with "or", and the result is one exactly on the chosen rows. In fact a NAND gate, "not and", is enough on its own. Feed one input to both legs and it acts as "not". Follow a NAND with that "not" and you have "and". Put a "not" on each input of a NAND and, by De Morgan's laws, you have "or".

How many different gates are possible? Here the usual mistake is to confuse rows with functions. A gate with three inputs has eight rows, so people say there are eight three-input functions. But a function is a whole column of outputs, and choosing a column means choosing zero or one separately for each of the eight rows. That gives two to the eighth, which is two hundred fifty-six, functions. In general, n inputs give two to the n rows, and two multiplied by itself once for every row counts the functions. Two inputs give four rows and sixteen functions, the sixteen connectives of the first lesson in this module. Four inputs give 65,536.

Your turn. What does a full adder output when its digits are one and zero and its incoming carry is one? Answer before going on.

The first half adder gives sum one and carry zero. The second adds that one to the incoming one, giving sum zero and carry one. The "or" of zero and one is one. So the sum digit is zero and the carry is one, which is binary one zero, or two, and one plus zero plus one is indeed two.

You can now build adders from gates, turn any truth table into a circuit, and count the possible gates. A computer is this logic made physical, with switches standing in for zero and one.

## Key ideas

- A half adder is an XOR gate for the sum digit and an "and" gate for the carry, since one plus one is binary one zero.
- A full adder joins two half adders and an "or" gate, giving a sum digit of one for an odd number of ones among its three inputs and a carry for at least two.
- Adding three and three, written one one in binary, gives one one zero, which is six.
- Any truth table can be built from "and", "or" and "not", and NAND gates alone are enough.
- A gate with n inputs has two to the n rows, so there are sixteen possible two-input gates and two hundred fifty-six three-input gates.
