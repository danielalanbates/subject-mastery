# Current, Resistance and Ohm's Law

On 8 April 1911, in Heike Kamerlingh Onnes's laboratory at Leiden, a thread of frozen mercury was cooled with liquid helium. Near four point two kelvins, a little above absolute zero, its electrical resistance did not just shrink. It vanished, dropping too low to measure. This was superconductivity, and it turns the usual question around. If resistance can disappear, what causes it in the first place, and why does an ordinary wire resist the flow of charge at all?

Start with what flows. Electric current is the rate at which charge passes a point: the charge crossing a section of wire divided by the time taken. Its unit, the ampere, is one coulomb per second. The charges that actually move are called charge carriers. In a metal they are the free electrons met in the lesson on electric charge and fields. In salt water, and in the fluids of the human body, they are ions, atoms carrying a net charge. By an old convention, the direction of current is the direction positive charge would move. In a metal wire the electrons drift the opposite way, but the convention gives the same answers.

Why does current need a voltage to keep it going? Connect a battery across a wire, and the voltage sets up an electric field inside the metal, as the previous lesson described between plates. The field pushes on every free electron. Unhindered, each electron would speed up without limit. Instead, each electron gains a little speed and then collides with the metal's ions, which are jiggling with thermal motion, or with impurities and flaws in the crystal. Each collision scatters it in a random direction and passes its gained energy to the metal as heat. The result is a slow average drift along the wire, superimposed on fast random motion. A stronger field gives a proportionally faster drift, and so a proportionally larger current.

Resistance measures how much a piece of material holds back the current. It is defined as the voltage across the piece divided by the current through it, and its unit is the ohm, one volt per ampere. For a uniform wire, resistance equals a property of the material called resistivity times the length, divided by the cross-sectional area. The reasons are direct. A longer wire makes each carrier run a longer gauntlet of collisions. A thicker wire offers more paths side by side. Copper's resistivity is about one point seven times ten to the negative eighth ohm meters, among the lowest of any metal.

Georg Simon Ohm reported in 1827 that, for metal conductors held at a steady temperature, the current is proportional to the voltage. In other words, the resistance stays constant whatever voltage is applied. This is Ohm's law: the current through such a conductor equals the voltage across it divided by its resistance.

The collision picture predicts one more thing. Heat a metal and its ions jiggle harder, so collisions come more often and resistance rises. For copper near room temperature, resistance climbs by about zero point three nine percent for each degree Celsius. Engineers use this to find how hot a motor's buried copper winding runs, without a thermometer inside it.

Here is a worked case with made-up figures. A small motor's winding is tested at twenty degrees Celsius, then again just after a long run.

Step one: cold, a steady six volts across the winding drives one and a half amperes. The resistance is six divided by one and a half, four ohms.

Step two: hot, the same six volts drives only one point two amperes. The resistance is six divided by one point two, five ohms.

Step three: the resistance rose by one ohm out of four, an increase of twenty-five percent.

Step four: at zero point three nine percent per degree, a twenty-five percent rise means twenty-five divided by zero point three nine, about sixty-four degrees of warming.

Step five: so the winding was running at about twenty plus sixty-four, roughly eighty-four degrees Celsius, hot but within what common winding insulation tolerates.

Superconductivity lies outside this picture. Below a critical temperature, the carriers in a superconductor move together in a coordinated quantum state that the collisions cannot disrupt. A full explanation came only in 1957, from John Bardeen, Leon Cooper and Robert Schrieffer.

Here is the usual mistake: treating Ohm's law as a law of nature that every conductor obeys. It is a description of many materials under steady conditions. The definition of resistance, voltage divided by current, applies to anything, but for many devices the result changes with the voltage. A lamp filament's resistance climbs steeply as it heats from cold to glowing, and a diode, met in the Electronics course of this library, conducts readily one way and hardly at all the other. Ohm's law holds only where the ratio stays fixed.

Now a check. Take a copper wire, then a second copper wire twice as long with twice the cross-sectional area, both at the same temperature. Which has the greater resistance? Answer before going on.

Doubling the length doubles the resistance, and doubling the area halves it. The two effects cancel, so the wires have the same resistance and carry the same current at the same voltage.

You can now describe current as the motion of charge carriers, explain resistance through collisions, compute resistance from voltage and current or from a wire's dimensions, and say when Ohm's law applies.

## Key ideas

- Current is the rate of charge flow, measured in amperes, where one ampere is one coulomb per second, and its conventional direction is that of positive charge.
- Resistance arises because carriers pushed by the field keep colliding with vibrating ions and flaws, giving up energy as heat and drifting slowly.
- Resistance is voltage divided by current, and for a uniform wire it equals resistivity times length divided by cross-sectional area.
- Ohm's law says current is proportional to voltage for many conductors at constant temperature, but filaments and diodes do not obey it.
- A metal's resistance rises with temperature, about zero point three nine percent per degree for copper, so a winding that goes from four to five ohms has warmed by about sixty-four degrees.
