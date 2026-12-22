# Combinational Logic Networks

The And, Or, and Not gates from the last lesson can express any logical decision, but real chips are rarely built from them directly. Designers lean on three other gates: Nand, Nor, and Exclusive Or. Two of them have a surprising property: either one alone is enough to build every other gate, and therefore any digital circuit at all. This lesson introduces them and shows how gates combine into networks that make richer decisions.

The Nand gate is short for not and. It behaves like an And gate followed immediately by a Not gate. Its output is zero only when every input is one; in every other case its output is one. With two inputs, zero and zero gives one, zero and one gives one, one and zero gives one, and one and one gives zero. The Nor gate is short for not or. It is an Or gate followed by a Not gate, so its output is one only when every input is zero. With two inputs, zero and zero gives one, and every other combination gives zero.

Why bother with these inverted gates? Partly because they are cheaper. As the last lesson hinted, a transistor switch naturally inverts its input, so a Nand or Nor gate takes fewer transistors and switches faster than an And or Or gate, which needs an extra inverting stage at the end. But the deeper reason is universality.

Watch how the Nand gate builds everything. Tie both inputs of a Nand gate together and feed them one signal. If the signal is one, both inputs are one and the output is zero. If the signal is zero, the output is one. You have made a Not gate. Follow one Nand gate with that homemade inverter, and the double inversion gives you back an And gate. For Or, invert each input with its own Nand inverter, then feed both into a third Nand gate. That arrangement relies on a pair of rules discovered in the nineteenth century by the mathematician Augustus De Morgan. In words, the first rule says that inverting the result of an And of two signals gives the same answer as inverting each signal first and then combining them with Or. The second rule says that inverting the result of an Or gives the same answer as inverting each signal first and then combining them with And. Put plainly, inverting the inputs and the output of a gate swaps And for Or.

Since Nand gates can make Not, And, and Or, they can make anything. The Nor gate is universal in the same way. This was not just a classroom trick. The guidance computer that flew the Apollo missions to the Moon was built almost entirely from one type of chip, each holding Nor gates, because using a single, thoroughly tested part simplified manufacturing and improved reliability.

The third new gate is the Exclusive Or gate, often shortened in speech to ex or. Its output is one when its two inputs are different, and zero when they are the same. Zero and zero gives zero, zero and one gives one, one and zero gives one, and one and one gives zero. Compare that with the ordinary Or gate, which gives one for one and one. The Exclusive Or matches the everyday meaning of or as one or the other, but not both.

A familiar example is a stairway light with a switch at the bottom and another at the top. Flipping either switch changes the state of the light, no matter where the other switch sits. The light is on when the switches disagree and off when they agree, which is exactly the Exclusive Or rule. The Exclusive Or also acts as a difference detector, and with an inverter added it becomes an equality checker, the Exclusive Nor gate, whose output is one when its inputs match. Comparing two numbers bit by bit for equality is just a row of these.

A circuit whose output depends only on its present inputs, with no memory of the past, is called combinational logic. Designing one usually follows a routine. First, state the requirement precisely. Second, write the truth table, listing every input combination and the required output. Third, turn the table into a logical expression. Fourth, simplify the expression with Boolean algebra so it needs fewer gates.

Here is a worked example. A safety system has three temperature sensors, and any one of them might fail. To avoid false alarms, the system should act only when at least two of the three agree. This is a majority vote. The truth table has eight rows, and the output is one in four of them: whenever two sensors read one, or all three do. The simplified expression in words is: the first and the second, or the first and the third, or the second and the third. That needs three two-input And gates feeding one three-input Or gate. Using De Morgan's rules, the same circuit can be built from four Nand gates, three with two inputs and one with three.

Real gates are not instant. Each takes a few billionths of a second, called its propagation delay, to respond to a change. In a network, signals that travel through different numbers of gates arrive at slightly different times, and the output can briefly show a wrong value, called a glitch, before settling. For decisions that only need to be right once the inputs are steady, glitches do no harm, but they matter in circuits that must remember things, which is where this module is heading.

With universal gates and a design routine, any fixed decision can be wired up. Next, we use these gates for one of the most important decisions of all: adding numbers.

## Key ideas

- A Nand gate outputs zero only when every input is one, and a Nor gate outputs one only when every input is zero.
- Nand and Nor gates are each universal, so any digital circuit can be built from just one of these types.
- De Morgan's rules state that inverting the inputs and the output of a gate swaps And for Or.
- An Exclusive Or gate outputs one when its two inputs differ, matching a two-switch stairway light.
- Combinational logic depends only on present inputs, is designed from a truth table, and suffers brief glitches because of propagation delay.
