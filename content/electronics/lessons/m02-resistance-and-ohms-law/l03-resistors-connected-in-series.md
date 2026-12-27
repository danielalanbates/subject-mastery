# Resistors Connected in Series

A designer has a nine-volt battery and a sensor circuit that needs a steady three-volt reference, a fixed voltage it compares its readings against. There is no three-volt battery on hand, and none is needed. Two resistors connected one after the other across the battery will split the nine volts into six and three. How does a single chain of resistors divide a voltage, and how do you choose the parts to get exactly the split you want?

Resistors are in series when they lie along one path, end to end, so that charge leaving one has nowhere to go except into the next. The first consequence comes from conservation of charge. In a steady circuit, charge cannot keep piling up between two resistors, because any build-up would push back against the charge arriving behind it. So every coulomb that passes through the first resistor must pass through the second. The current is the same at every point along a series path.

The second consequence concerns voltage. Recall that voltage is energy per coulomb. Each coulomb gains nine joules crossing the battery, and by the time it returns to the battery it must have given all nine joules up, since it ends where it began. It gives some up in the first resistor and the rest in the second. The voltage across each resistor is called its voltage drop, and the drops along a series path add up to the source voltage.

How is the voltage shared? Apply Ohm's law to each resistor separately. Each drop equals the shared current times that resistor's own resistance. Because the current is the same for both, the drops stand in the same ratio as the resistances. A resistor with twice the resistance takes twice the voltage.

The same reasoning gives the total resistance. The battery's voltage equals the first drop plus the second, which is the current times the first resistance plus the current times the second. That is the current times the sum of the two resistances. So the pair behaves like a single resistor whose value is their sum. In series, resistances simply add. This matches what you learned about wires: putting two resistors end to end is like making a wire longer.

Now the worked case, the designer's problem. Put a two-thousand-ohm resistor at the top, connected to the battery's positive terminal, and a one-thousand-ohm resistor below it, connected to the negative terminal, which we take as ground. Step one: the total resistance is two thousand plus one thousand, which is three thousand ohms. Step two: the current is nine volts divided by three thousand ohms, which is three thousandths of an ampere, or three milliamps. Step three: the drop across the two-thousand-ohm resistor is three milliamps times two thousand ohms, which is six volts. Step four: the drop across the one-thousand-ohm resistor is three milliamps times one thousand ohms, which is three volts. Check: six plus three is nine, matching the battery. The point between the two resistors sits three volts above ground, exactly the reference the sensor needs.

An arrangement like this is called a voltage divider, and it has a shortcut. The voltage at the midpoint equals the source voltage times the bottom resistance divided by the total resistance. Here that is nine volts times one thousand over three thousand, which is one third of nine, or three volts.

Your turn. Keep the nine-volt battery, but use ten thousand ohms on top and twenty thousand ohms below. What voltage appears at the midpoint, and what current does the battery supply? The bottom resistor is twenty thousand out of a total of thirty thousand, which is two thirds, and two thirds of nine is six volts. The current is nine volts divided by thirty thousand ohms, three tenths of a milliamp. Notice what the scale of the values does. Only the ratio sets the split, so a designer can pick large resistances and draw far less current from the battery, here one tenth of the earlier three milliamps.

Now the usual mistake. Many beginners picture the first resistor as using up some of the current, so that less reaches the second. It cannot, for the reason already given: charge does not vanish or pile up between them. What the first resistor takes is energy, which is why the voltage beyond it is lower. A related error is thinking the resistor nearer the positive terminal gets a larger share because it comes first. Swap the two resistors in the worked case and the two-thousand-ohm resistor still drops six volts and the one-thousand-ohm resistor still drops three. Only the voltage at the midpoint changes, because a different resistor now sits between it and ground.

One caution about the divider. The calculation assumes the sensor draws very little current from the midpoint compared with the current through the resistors. Connecting a load there adds a second path for charge, and how current shares between paths is a different arrangement with its own rules.

You can now find the current and every voltage drop in a series chain, explain why the current is shared and the voltage divided, and choose two resistors to produce a wanted fraction of a source voltage.

## Key ideas

- Resistors in series share a single path, so the same current flows through each of them.
- The total resistance of a series chain is the sum of the individual resistances, just as joining wires end to end makes a longer wire.
- The voltage drops across series resistors add up to the source voltage, and each drop is proportional to that resistor's resistance.
- A voltage divider's midpoint voltage equals the source voltage times the bottom resistance over the total, so two thousand and one thousand ohms split nine volts into six and three.
- Swapping the order of series resistors leaves each drop unchanged, and scaling all values up keeps the split while reducing the current.
