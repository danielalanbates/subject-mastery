# Boolean Logic and Logic Gates

In November 1937 George Stibitz, a mathematician at Bell Telephone Laboratories, took a few spare telephone relays home and built a device on his kitchen table that added two binary digits. A relay is a switch flipped by an electromagnet. Two switches he pressed supplied the inputs, and two small bulbs lit to show the answer in binary. The device came to be called the Model K, for kitchen. How can switches, which only open and close, do arithmetic?

The bridge is logic. George Boole showed in the 1840s and 1850s, as an earlier lesson described, that reasoning with statements that are either true or false can be done as algebra. Call true one and false zero, and a switch that is closed or open, or a voltage that is high or low, can stand for a truth value. Three operations are enough to build all the rest.

The not operation takes one input and gives the opposite: not true is false, and not false is true. The and operation takes two inputs and gives true only when both are true. Of the four possible input pairs, false and false, false and true, true and false, and true and true, only the last gives true. The or operation gives true when at least one input is true, so only false and false gives false. A table listing the output for every combination of inputs is called a truth table, and two inputs always need four rows.

A logic gate is a small circuit that carries out one of these operations on voltages. In modern chips each gate is built from a few transistors used as switches, and Electronics shows how. The point here is that once gates exist, they can be wired together, the output of one feeding the input of another, to compute any truth table at all.

Before addition, one combined operation is needed. Exclusive or gives true when exactly one input is true, but not when both are. It can be built from the three basic gates. Take the or of the two inputs. Take the and of the two inputs and put it through a not. Then take the and of those two results. In words: at least one is true, and not both are true.

Now addition. Adding two single bits gives four cases. Zero plus zero is zero. Zero plus one, or one plus zero, is one. One plus one is two, written one, zero in binary: a sum bit of zero and a carry of one. Look at the sum bit across the four cases. It is one exactly when one input is one, which is exclusive or. The carry is one only when both inputs are one, which is and. So an exclusive or gate and an and gate side by side form a half adder, which adds two bits. To add longer numbers, every column after the first must also take in a carry from the column to its right. A full adder handles three input bits, the two digits and the carry in, and gives a sum bit and a carry out, using the same kinds of gates.

Here is the worked case: add two and three, written one, zero and one, one, using a half adder for the first column and a full adder for the second.

Step one: the ones column. The inputs are zero and one. Exclusive or gives a sum bit of one, and and gives a carry of zero.

Step two: the twos column. The inputs are one and one, plus the carry of zero from step one. The two digits give a sum of zero and a carry of one, and the incoming zero changes nothing. So this column's sum bit is zero, and its carry out is one.

Step three: the carry out of the last column becomes the leading digit. Reading from the left, the answer is one, zero, one.

Step four: check it. One, zero, one is four plus one, which is five, and two plus three is five.

A sixty-four-bit adder is simply sixty-four such columns in a row, each passing its carry to the next.

Your turn. A full adder receives one, one, and a carry in of one. What are its sum bit and its carry out? Answer before going on.

Three ones add up to three, which is one, one in binary, so the sum bit is one and the carry out is one.

The usual mistake is to translate everyday English straight into logic. Asked for a list of customers in Ohio and Texas, a beginner takes the and of lives in Ohio and lives in Texas, and gets nobody, because no customer lives in both. The request means anyone in either state, which is the or. The English word and often joins two groups to be collected together, while logical and demands that a single item pass both tests. When a search, a query or a circuit returns nothing at all or everything at once, check this first.

So two values, three operations and the gates that perform them are enough to build arithmetic. Stibitz's relays clicked slowly. A modern processor holds billions of transistor switches doing the same kind of work billions of times a second.

You can now state the and, or and not operations by their truth tables, build exclusive or from them, and trace an addition through half and full adders.

## Key ideas

- Boolean logic works with two values, true and false, written as one and zero, which a switch or a voltage can represent.
- The not operation reverses its input, the and operation is true only when both inputs are true, and the or operation is true when at least one is.
- Logic gates built from transistor switches carry out these operations, and wiring gates together can compute any truth table.
- A half adder uses exclusive or for the sum bit and and for the carry, and a full adder also takes in a carry from the column to its right.
- Adding one, zero and one, one column by column gives one, zero, one, which is five.
- Everyday and often means logical or, as in customers in Ohio and Texas, who are the customers in either state.
