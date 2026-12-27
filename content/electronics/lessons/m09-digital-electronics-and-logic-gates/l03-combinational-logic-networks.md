# Combinational Logic Networks

The computer that guided the Apollo spacecraft to the Moon had its logic built from thousands of chips of a single type, each holding Nor gates with three inputs. Its designers needed no separate And, Or and Not gates at all. How can one kind of gate replace all three, and how do engineers turn a requirement written in words into a working network of gates?

Start with two inverted gates. The Nand gate, short for not and, behaves like an And gate followed by a Not gate. Its output is zero only when every input is one. With two inputs, zero and zero give one, zero and one give one, one and zero give one, and one and one give zero. The Nor gate, short for not or, is an Or gate followed by a Not gate, so its output is one only when every input is zero. Zero and zero give one, and every other combination gives zero.

These inverted gates are not a curiosity. A transistor switch inverts naturally, as the last lesson showed, so a Nand or Nor gate needs fewer transistors than an And or Or gate, which must add an inverter at the end. That makes them smaller and faster. The deeper reason they matter is that each one is universal: a supply of Nand gates alone, or of Nor gates alone, can build any digital circuit.

Here is the proof for Nand, one gate at a time. Step one, Not: join both inputs of a Nand gate and feed them one signal. A one makes both inputs one, so the output is zero, and a zero gives one. That is an inverter. Step two, And: follow a Nand gate with that inverter, and the second inversion undoes the first. Step three, Or: put an inverter on each of two signals, then feed both into a third Nand gate. Check it row by row. If both signals are zero, the inverters give one and one, and the Nand gate outputs zero. If either signal is one, at least one inverter outputs zero, and a Nand gate with any zero input outputs one. That is exactly the Or table. Since And, Or and Not can express any decision, and Nand can make all three, Nand can make anything.

Step three relied on a pair of rules named after the nineteenth-century mathematician Augustus De Morgan. The first says that an And of two signals, inverted, equals an Or of the two signals each inverted first. The second says that an Or, inverted, equals an And of the inverted signals. Put simply, inverting all the inputs and the output of a gate swaps And for Or.

That rule exposes the usual mistake. Many students assume that a Nand gate is an And gate with its inputs inverted. It is not. An And gate with both inputs inverted gives one only when both signals are zero, which is the Nor table. A Nand gate inverts the output, not the inputs.

Now a check that uses the same rule. Which gate do you get from an Or gate with both inputs inverted? Answer before going on. It gives zero only when both signals are one, and one otherwise. That is the Nand table, which is exactly how step three worked in reverse.

The third gate in this lesson is the Exclusive Or gate. It outputs one when its two inputs differ and zero when they match: zero and zero give zero, zero and one give one, one and zero give one, one and one give zero. This is the strict or of everyday speech that the last lesson set aside. A stairway light with a switch at the top and another at the bottom behaves this way. Flipping either switch changes the light, whatever the other switch is doing, because the light follows whether the two switches differ.

Exclusive Or also tests single bits for equality. Its output is zero exactly when its inputs match, so a row of Exclusive Or gates can check whether two binary numbers are the same: if every gate outputs zero, they are identical.

A circuit whose output depends only on its present inputs, with no memory of earlier ones, is called combinational logic. Designing one follows a routine. First, state the requirement precisely. Second, write the truth table. Third, read an expression from the rows whose output is one. Fourth, simplify it and choose gates. Apply the routine to the Exclusive Or itself. Its output is one in two rows: the first signal is one and the second zero, or the first is zero and the second one. So the expression is the first and not the second, or not the first and the second. That needs two Not gates, two And gates and one Or gate. It can also be built from four Nand gates alone, a reminder that universality is practical, not just possible.

Real gates take a few billionths of a second to respond. Signals that pass through different numbers of gates arrive at slightly different moments, so a network's output may flicker briefly before it settles. That does no harm as long as the output is read after the inputs have been steady for a moment.

You can now state the Nand, Nor and Exclusive Or tables, build any gate from Nand gates alone, use De Morgan's rules to recognize a gate in disguise, and design a network from its truth table.

## Key ideas

- A Nand gate outputs zero only when all its inputs are one, and a Nor gate outputs one only when all its inputs are zero.
- Nand and Nor are each universal, because a Nand gate with its inputs joined is an inverter, and inverters plus Nand gates give And and Or.
- De Morgan's rules say that inverting all the inputs and the output of a gate swaps And for Or, so an And gate with inverted inputs is a Nor gate.
- An Exclusive Or gate outputs one when its two inputs differ, like a stairway light controlled by two switches.
- Combinational logic depends only on present inputs and is designed by writing the truth table, reading an expression from its rows of one, and simplifying.
