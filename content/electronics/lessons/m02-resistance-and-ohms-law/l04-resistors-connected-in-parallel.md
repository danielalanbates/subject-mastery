# Resistors Connected in Parallel

Add a resistor to a circuit and the total resistance can go down. That sounds backward, since every resistor opposes current. Yet connect a second resistor alongside an existing one, instead of after it, and the battery must supply more current than before, not less. Why does adding a part make the whole circuit easier to drive, and how much current does each part carry?

Resistors are in parallel when each one connects across the same two points. Charge arriving at the first point can take any one of several branches, and the branches rejoin at the second point. Because every branch joins the same two points, and the connecting wires lose almost no voltage, every branch has the same voltage across it: the full voltage between those two points. That is the defining fact of a parallel connection. It mirrors the series case, where every part shares the same current.

The second fact concerns current. Charge is conserved, so the current arriving at the split must equal the sum of the currents in the branches, and the branches recombine into that same total on the far side. Meanwhile, each branch behaves as if the others were not there. It has its own resistance and the same voltage as every other branch, so Ohm's law gives its current directly, with no need to know what the other branches are doing.

The checkout lanes of a supermarket behave this way. Each open lane serves its own line, and the store's total rate of customers leaving is the sum of the lanes' rates. Open another lane, even a slow one, and the total rate goes up, never down. A parallel branch is a new lane for charge.

Here is the worked case. A twelve-volt battery drives a six-ohm resistor and a twelve-ohm resistor connected in parallel. Step one: each resistor has the full twelve volts across it. Step two: the current in the six-ohm branch is twelve divided by six, which is two amperes. Step three: the current in the twelve-ohm branch is twelve divided by twelve, which is one ampere. Step four: the battery supplies the sum, three amperes. Step five: what single resistor would draw three amperes from twelve volts? Twelve divided by three is four ohms. That is the equivalent resistance of the pair, and it is smaller than either resistor alone.

Look at how the current split. The six-ohm branch carried twice the current of the twelve-ohm branch, because it has half the resistance and the same voltage. In parallel, current divides in inverse proportion to resistance: the easier path carries more.

A general rule falls out of this. The reciprocal of a resistance, one divided by it, is called conductance, and it measures how easily a branch passes current. Its unit is the siemens. In parallel, conductances add, just as checkout rates add. The six-ohm branch has a conductance of one sixth of a siemens and the twelve-ohm branch one twelfth. One sixth plus one twelfth is three twelfths, which is one quarter of a siemens. Turn that back into a resistance by taking the reciprocal again: one divided by one quarter is four ohms, the same answer as before. For exactly two resistors there is a shortcut: multiply the two values and divide by their sum. Six times twelve is seventy-two, six plus twelve is eighteen, and seventy-two divided by eighteen is four.

Now a prediction for you. Connect a third resistor, another twelve ohms, in parallel with the first two. What does the battery now supply, and what is the new equivalent resistance? Work it out before going on. The new branch has twelve volts across it, so it draws one ampere. The first two branches are unchanged at two amperes and one ampere, assuming the battery holds its voltage. The total is four amperes, and twelve volts divided by four amperes is three ohms. By conductances: one sixth plus one twelfth plus one twelfth is four twelfths, one third of a siemens, which turns back into three ohms. Every added branch lowers the equivalent resistance further.

Now the usual mistakes, of which there are two. The first is adding parallel resistances as if they were in series, which gives eighteen ohms for the pair instead of four. The second is adding the reciprocals correctly and then forgetting to turn the sum back into a resistance, which leaves the answer as one quarter, a conductance, not an ohm value at all. One sanity check catches both. The equivalent resistance of a parallel group is always smaller than its smallest member, because the group contains that member plus extra paths. A ten-ohm resistor in parallel with a thousand-ohm resistor comes to about nine point nine ohms, just under the smaller value, since the large resistor adds only a thin extra path.

This independence of branches is why the two headlamps of a car are each connected across the battery: if one burns out, the other keeps its full voltage and stays lit. It also explains the caution about voltage dividers. A sensor connected across the lower resistor of a divider is a new parallel branch, and it lowers the resistance of that part of the circuit, which shifts the voltage at the midpoint.

You can now find the branch currents, the total current and the equivalent resistance of a parallel group, explain why adding branches lowers resistance, and check your answer against the smallest resistor.

## Key ideas

- Resistors in parallel connect across the same two points, so each one has the full voltage between those points across it.
- Each branch current follows from Ohm's law on its own, and the total current is the sum of the branch currents.
- Current divides in inverse proportion to resistance, so a six-ohm branch carries twice the current of a twelve-ohm branch at the same voltage.
- Conductances add in parallel, so the equivalent resistance is the reciprocal of the sum of the reciprocals; six and twelve ohms combine to four ohms.
- The equivalent resistance of a parallel group is always less than its smallest resistor, and each added branch lowers it further.
