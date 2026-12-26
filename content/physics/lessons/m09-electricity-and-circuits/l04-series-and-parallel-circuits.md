# Series and Parallel Circuits

The electric street lights of the late 1870s were arc lamps, and they were commonly wired in series, one after another on a single loop of wire, like beads on a string. Thomas Edison, planning to light whole districts of homes, wanted the opposite: every lamp connected on its own between two supply lines, so that any lamp could be switched off without darkening the rest. That choice forced a surprising design decision. His lamps had to have a high resistance, not a low one. Why should the way lamps are connected decide how they must be built?

The answer lies in two rules for combining resistances, and both follow from things already established. Charge is conserved, as the lesson on electric charge and fields put it. And voltage is a difference in potential between two points, as the lesson on electric potential defined it. The Electronics course in this library develops these into Kirchhoff's laws for any network.

In a series connection, components sit one after another on a single path. Every charge that passes through the first must pass through the second, because charge cannot pile up or vanish along the way. So the current is the same through every component in series. Meanwhile each coulomb gives up some energy in each component, and the energy it gives up in total must equal what the source supplied. So the voltages across the components add up to the source voltage. Since each voltage is the current times that component's resistance, and the current is shared, the total resistance in series is the sum of the individual resistances.

In a parallel connection, each component connects directly between the same two points. Potential belongs to points, so every branch has the same voltage across it, the full voltage between those points. At the junction where the wires divide, the current splits among the branches, and by conservation of charge the branch currents add up to the total. Each branch current is the voltage divided by that branch's resistance. Put these together and the rule appears: the reciprocal of the total resistance equals the sum of the reciprocals of the branch resistances. Every new branch is another path for charge, so adding a branch always lowers the total, and the total is less than the smallest branch.

Here is a worked case with made-up figures, using a supply of one hundred ten volts, close to what Edison's early systems provided, and ten lamps of two hundred twenty ohms each.

Step one: connect the ten lamps in parallel. Each has the full one hundred ten volts across it, so each carries one hundred ten divided by two hundred twenty, half an ampere.

Step two: the supply provides the sum of the branch currents, ten times half an ampere, five amperes.

Step three: check the reciprocal rule. Ten equal branches of two hundred twenty ohms give a reciprocal total of ten over two hundred twenty, so the total resistance is twenty-two ohms. One hundred ten volts divided by twenty-two ohms is five amperes, matching step two.

Step four: now connect the same ten lamps in series instead. The total resistance is ten times two hundred twenty, two thousand two hundred ohms. The current is one hundred ten divided by two thousand two hundred, one twentieth of an ampere, the same through every lamp.

Step five: each lamp now has only one tenth of the supply voltage, eleven volts, across it. The lamps glow dimly, and if one filament breaks, the single path is cut and all ten go dark.

Now Edison's problem. In parallel, every lamp draws its own current from the supply lines, and those currents add. A district with thousands of lamps sums thousands of currents, and the copper mains must carry the total. At half an ampere per lamp, a thousand lamps already need five hundred amperes. Lamps with a tenth of the resistance would each draw ten times the current, and the mains would have to carry five thousand amperes, an impossible amount of copper. Parallel wiring at a fixed voltage keeps the total current manageable only if each lamp has a high resistance. That is why Edison searched for a filament that was thin and long, and why lamps and appliances are still connected in parallel today.

Here is the usual mistake: thinking that current gets used up as it passes through components in series, so the first lamp on the path glows brighter than the last. The current is the same at every point on a single path, because charge is conserved. What the lamps use up is energy, the voltage across each one. Identical lamps in series glow equally, wherever they sit.

Now a check. Add an eleventh identical lamp in parallel with the ten. What happens to the total resistance, to the supply current, and to the brightness of the original lamps? Answer before going on.

The total resistance falls, to two hundred twenty divided by eleven, twenty ohms. The supply current rises to five and a half amperes. The original lamps are unchanged, because each still has the full one hundred ten volts across it and still carries half an ampere. That assumes an ideal supply. Real supply wires have a little resistance, so a large added load lowers the voltage at the lamps slightly.

You can now combine resistances in series and in parallel, find the currents and voltages in each arrangement, and explain why homes are wired in parallel.

## Key ideas

- In series, the current is the same through every component, the voltages add up to the source voltage, and the total resistance is the sum of the resistances.
- In parallel, every branch has the same voltage, the branch currents add up to the total, and the reciprocal of the total resistance is the sum of the reciprocals.
- Adding a component in series raises the total resistance, while adding a branch in parallel lowers it below the smallest branch.
- Ten two-hundred-twenty-ohm lamps on one hundred ten volts draw five amperes in parallel, with half an ampere each, but only one twentieth of an ampere in series.
- Current is not used up along a series path, and parallel wiring at fixed voltage needs high-resistance lamps to keep the total current small.
