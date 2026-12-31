# Electrical Power Dissipation

A car fuse is a short strip of metal with one job: to get hot and melt when too much current flows through it, opening the circuit before the wiring overheats. The fuse turns electrical energy into heat on purpose. Every resistor does the same thing, on a smaller scale, all the time. Where does that heat come from, how fast is it produced, and how do engineers keep it within safe limits?

Start with where the heat comes from. Recall that free electrons in a resistor are sped up by the electric field and then scattered by the vibrating, imperfect lattice. At each scattering, an electron hands the energy it just gained to the lattice, which vibrates harder. Harder vibration of the lattice is what we feel as a rise in temperature. So every coulomb that crosses a resistor gives up energy equal to the voltage across it, in joules, and in a plain resistor all of that energy becomes heat. This steady conversion of electrical energy into heat is called power dissipation.

Next, how fast. Power is the rate at which energy is converted, measured in watts, where one watt is one joule per second. The rule for electrical power follows from the units alone. Voltage is joules per coulomb. Current is coulombs per second. Multiply them and the coulombs cancel, leaving joules per second. So the power dissipated in a component equals the voltage across it times the current through it.

Ohm's law gives two more forms. Since voltage equals current times resistance, power also equals the current squared times the resistance. And since current equals voltage divided by resistance, power also equals the voltage squared divided by the resistance. Why a square? Double the current through a fixed resistor and twice as many coulombs cross it each second. The voltage across it doubles too, so each coulomb gives up twice the energy. Twice the coulombs, each carrying twice the energy, means four times the power.

Here is a worked case. Small resistors are commonly sold with a power rating of a quarter of a watt, the most heat the part can shed continuously without damage. Put a one-hundred-ohm resistor of that kind across a five-volt supply. Step one: the current is five volts divided by one hundred ohms, which is five hundredths of an ampere, or fifty milliamps. Step two: the power is five volts times five hundredths of an ampere, which is a quarter of a watt. Check with another form: five squared is twenty-five, and twenty-five divided by one hundred is again a quarter of a watt. The resistor is running at exactly its limit. Designers avoid that, and a common habit is to choose a part rated for about twice the expected dissipation, here a half-watt resistor.

Your turn. Raise the supply to ten volts across the same one-hundred-ohm resistor. Predict the power before working it out. The current doubles to one hundred milliamps, and ten volts times a tenth of an ampere is one watt. Doubling the voltage quadrupled the power, to four times the part's rating. The resistor would overheat, darken and could burn open.

The square law also explains the fuse. Suppose a fuse strip has a resistance of one hundredth of an ohm. At its normal current of ten amperes, the heat it produces is ten squared, one hundred, times one hundredth of an ohm, which is one watt, easily shed. Now suppose a fault drives thirty amperes through it. Thirty squared is nine hundred, and nine hundred times one hundredth is nine watts, nine times the heat in the same tiny strip. It cannot shed heat that fast, its temperature climbs, and it melts.

What sets a part's power rating? When a resistor starts carrying current, its temperature rises until the heat it loses to the air and the circuit board matches the heat it produces. A bigger part has more surface and loses heat faster, so it settles at a lower temperature for the same power. That is why power resistors are physically large and why some parts are bolted to metal heat sinks.

Now the usual mistake: assuming that a larger resistance always means more heat. The answer depends on what the resistors share. In series, every resistor carries the same current, so the power, current squared times resistance, is largest in the largest resistor. In parallel, every resistor has the same voltage, so the power, voltage squared divided by resistance, is largest in the smallest resistor. Before deciding which part runs hottest, ask whether current or voltage is the shared quantity.

Dissipation is not always waste. A space heater, a soldering iron and a car's rear-window defroster are resistors designed to turn electrical energy into heat as their whole purpose. In a phone or a computer, by contrast, the same heat is a cost, and managing it shapes the design.

You can now explain why current through a resistor produces heat, calculate the power three ways, check a part against its rating, and say which resistor in a series or parallel group runs hottest.

## Key ideas

- A resistor turns electrical energy into heat because drifting electrons hand the energy they gain from the field to the vibrating lattice.
- Power, measured in watts or joules per second, equals voltage times current, because joules per coulomb times coulombs per second gives joules per second.
- Power also equals current squared times resistance, or voltage squared divided by resistance, so doubling the current through a fixed resistor quadruples the heat.
- One hundred ohms across five volts dissipates a quarter of a watt, the full rating of a common quarter-watt resistor, so a larger rating is the safer choice.
- In series the largest resistor runs hottest, while in parallel the smallest one does, because series parts share current and parallel parts share voltage.
- A fuse uses deliberate heating, which grows with the square of the current, to melt and open a circuit when current climbs too high.
