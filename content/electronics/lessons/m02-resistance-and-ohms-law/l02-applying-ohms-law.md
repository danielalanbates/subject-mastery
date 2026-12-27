# Applying Ohm's Law

A technician tests a small heating element on an adjustable bench supply. At two volts, the meter shows one hundred milliamps. At four volts, two hundred milliamps. At six volts, three hundred milliamps. Before reading on, predict the current at ten volts. If you said five hundred milliamps, you have just used Ohm's law. The current rose in exact step with the voltage, and the ratio between them never changed. That fixed ratio is the element's resistance, and once you know it, any one of the three quantities can be found from the other two.

Georg Ohm published this relationship in 1827, after experiments with wires of different lengths. In plain words, Ohm's law says that for many materials held at a steady temperature, the current through a conductor is proportional to the voltage across it. The resistance sets the proportion. Voltage equals current times resistance. Rearranged, current equals voltage divided by resistance, and resistance equals voltage divided by current. All three are the same statement, solved for a different unknown.

Why should current be proportional to voltage? Recall that electrons in a metal are sped up by the electric field, scattered by the lattice, and settle into a steady drift. Double the voltage across the same wire and you double the field, so each electron gains twice as much speed between collisions. The drift speed doubles. The number of free electrons in the wire has not changed, so with each one drifting twice as fast, twice as much charge passes each second, and the current doubles too. As long as the scattering itself does not change, which mainly means the temperature stays the same, the proportion holds.

Apply this to the bench data. Two volts divided by one tenth of an ampere gives twenty ohms. Four volts divided by two tenths of an ampere also gives twenty ohms, and so does six volts divided by three tenths. The element's resistance is twenty ohms. Now use that number in each of the law's three forms.

First, finding a current. Put twelve volts across the twenty-ohm element. Current is voltage divided by resistance, and twelve divided by twenty is six tenths of an ampere, or six hundred milliamps.

Second, finding a voltage. Suppose the element must carry a quarter of an ampere to reach its working temperature. Voltage is current times resistance, and a quarter times twenty is five volts.

Third, finding a resistance. A different part carries forty milliamps when nine volts is across it. Before dividing, convert the current to amperes: forty milliamps is four hundredths of an ampere. Nine divided by four hundredths is two hundred twenty-five ohms.

That conversion step is where most arithmetic errors begin. Volts divided by amperes gives ohms. Volts divided by milliamps does not. Nine divided by forty is two hundred twenty-five thousandths, a number that is correct only if you read it in thousands of ohms. Read as ohms, it would be wrong by a factor of one thousand, and a resistor chosen from it would let through a thousand times too much current. The reliable habit is to convert everything to volts, amperes and ohms before calculating. There is also a useful pairing worth learning: volts divided by thousands of ohms gives milliamps directly.

Your turn. A one-thousand-ohm resistor is connected across a five-volt supply. What is the current? Five divided by one thousand is five thousandths of an ampere, which is five milliamps. Using the pairing, five volts over one thousand ohms is five milliamps in a single step.

Now the usual mistake, which is to assume that every component has a fixed resistance. Ohm's law is not a law of nature in the way that conservation of charge is. It describes how certain materials behave, chiefly metals and carbon at steady temperature, and parts that follow it are called ohmic. Plenty of parts are not ohmic. A lamp filament heats up as current rises, and its resistance climbs with it, so the current at full brightness is much smaller than you would predict from the filament's resistance when cold. A diode, the subject of a later module, passes almost nothing below a certain voltage and then a great deal. For such parts you can still divide voltage by current at any one moment, but the answer changes as the operating point changes.

Here is a second check, this time a classification. A small lamp draws two tenths of an ampere at three volts and three tenths of an ampere at six volts. Is it ohmic? Work out both ratios first. Three divided by two tenths is fifteen ohms. Six divided by three tenths is twenty ohms. The ratio changed, so the lamp is not ohmic over this range. Its filament ran hotter at six volts and resisted more. The quick test is simple: if doubling the voltage does not double the current, the resistance is changing.

You can now find any of voltage, current and resistance from the other two, explain the proportion from the drift of electrons, guard against unit errors, and judge from a pair of measurements whether a part obeys Ohm's law at all.

## Key ideas

- Ohm's law states that voltage equals current times resistance, so any one of the three can be found from the other two.
- Current is proportional to voltage in an ohmic conductor because doubling the voltage doubles the field and the electrons' drift speed, provided the temperature stays steady.
- Dividing a measured voltage by its current gives resistance, and a twenty-ohm part carries six hundred milliamps at twelve volts.
- Convert to volts, amperes and ohms before calculating, or use the pairing that volts divided by thousands of ohms gives milliamps.
- Lamp filaments and diodes are not ohmic; if doubling the voltage does not double the current, the resistance is changing.
