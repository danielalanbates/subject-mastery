# Alternating Current and Basic Components

In the electrical rooms of many factories stands a cabinet full of capacitors. It drives no machine, lights no lamp and consumes almost no energy. Yet engineers install such cabinets on purpose. What job can a part do if it delivers no energy at all?

The answer lies in how alternating current behaves. A generator's voltage swings smoothly back and forth in a sine wave, sixty cycles a second in the United States and fifty in most of Europe, and the current it drives reverses with it. Because the voltage keeps changing, engineers quote its root mean square value, the steady voltage that would heat a resistor equally. For a sine wave, that is the peak divided by the square root of two. So a two-hundred-thirty-volt European supply actually peaks at about three hundred twenty-five volts, and a one-hundred-twenty-volt American supply at about one hundred seventy.

Two components respond to that changing voltage in special ways. A capacitor is two conductors separated by an insulator. It stores charge in proportion to the voltage across it, so as the voltage rises and falls, charge flows on and off its plates and current flows in the wires, though none crosses the gap. That current peaks a quarter cycle before the voltage. An inductor is a coil of wire. It stores energy in a magnetic field and opposes any change in its current, so its current peaks a quarter cycle after the voltage. The opposition of each to alternating current is called reactance and is measured in ohms. A capacitor's reactance falls as frequency rises, and an inductor's rises. The Electronics lesson Introduction to Reactance and Impedance derives both.

Here is what matters for the cabinet. Neither part turns energy into heat or work on average. Each stores energy for a quarter cycle and hands it back in the next.

Electric motors need a magnetic field to work, so part of their current behaves like an inductor's. A motor's current therefore has two parts: one in step with the voltage, which does the work, and one lagging a quarter cycle behind, which only shuttles energy into the field and back. The two parts peak at different moments, so they combine like the two short sides of a right triangle, and the total is the long side. The ratio of the in-step part to the total is called the power factor.

Here is the worked case. A made-up workshop runs on two hundred thirty volts at fifty hertz, treated as a single-phase supply for simplicity. Its motors draw sixty amperes in step with the voltage and thirty-two amperes lagging.

Step one, the total current. Sixty squared is three thousand six hundred, and thirty-two squared is one thousand twenty-four. Their sum is four thousand six hundred twenty-four, whose square root is sixty-eight amperes, not ninety-two.

Step two, the power. The useful power is two hundred thirty volts times the in-step sixty amperes, thirteen thousand eight hundred watts. But the cables and transformer must carry sixty-eight amperes. The power factor is sixty over sixty-eight, about eighty-eight hundredths.

Step three, the capacitor. A capacitor draws a leading current, the mirror image of the motors' lagging part. To draw thirty-two amperes at two hundred thirty volts it needs a reactance of two hundred thirty divided by thirty-two, about seven point two ohms. At fifty hertz that takes about four hundred forty microfarads.

Step four, the result. At every instant the capacitor's leading current cancels the motors' lagging current, and the energy that sloshed between the motors and the distant generator now sloshes between the motors and the nearby capacitor. The supply carries only sixty amperes and still delivers thirteen thousand eight hundred watts. Cable heating goes with the current squared, so sixty over sixty-eight, squared, about seventy-eight hundredths, means about twenty-two percent less heat in every cable and transformer upstream. The same cables can now carry about thirteen percent more useful load.

Step five, the hazard. That capacitor charges to the peak voltage, about three hundred twenty-five volts, and holds about twenty-three joules, enough for a dangerous shock. It can stay charged after the power is off, which is why capacitor banks carry discharge resistors and why technicians prove them discharged before touching them.

Here is the usual mistake. People conclude that the lagging current costs nothing, since the energy meter does not count it. It is real current in real copper, and it heats every cable and transformer between the generator and the motor and uses up their capacity. That is why utilities commonly charge large customers for a low power factor, and why the cabinet pays its way.

Now a check. An overeager contractor fits capacitors drawing sixty-four amperes instead of thirty-two. What current does the supply now carry? Answer before going on. The capacitors cancel the motors' thirty-two lagging amperes and add thirty-two leading amperes of their own. The total is again the square root of sixty squared plus thirty-two squared, sixty-eight amperes. Overcorrection is as wasteful as no correction, which is why large banks switch in steps to match the load.

Household and higher voltages can kill, and work on them follows the local electrical code and is done or inspected by a licensed electrician.

You can now relate peak and root mean square voltage, describe how capacitors and inductors store and return energy each cycle, and size a capacitor to correct a lagging power factor.

## Key ideas
- A sine-wave supply's root mean square voltage is its peak divided by the square root of two, so two hundred thirty volts peaks at about three hundred twenty-five.
- A capacitor's current leads its voltage by a quarter cycle and an inductor's lags by a quarter cycle, and neither converts energy on average.
- In-step and quarter-cycle currents combine like the sides of a right triangle, so sixty amperes in step and thirty-two lagging make sixty-eight in total.
- Power factor is the in-step current divided by the total, and capacitors correct a lagging power factor by supplying the reactive current locally.
- Lagging current delivers no energy but still heats cables and transformers, and capacitor banks stay charged after shutdown unless discharged.
