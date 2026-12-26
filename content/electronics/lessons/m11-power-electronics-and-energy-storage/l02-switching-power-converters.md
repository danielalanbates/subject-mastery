# Switching Power Converters

A power bank holds a lithium-ion cell at about three point seven volts, yet its USB port delivers five. A resistor divider gives only a fraction of its input, and a linear regulator only drops voltage. Somewhere inside the power bank, energy is collected at a low voltage and delivered at a higher one, with little lost as heat. How?

The trick rests on two earlier ideas. A transistor that is fully on or fully off dissipates almost nothing. And an inductor resists any change in its current, so its current keeps flowing for a while after its source lets go. A switching converter combines them. A transistor switch turns on and off hundreds of thousands of times a second, an inductor carries energy from one part of each cycle to the next, and a capacitor smooths what comes out. The fraction of each cycle that the switch spends on is the duty cycle, the same quantity that set the average of a pulse-width-modulated signal in the lesson on digital-to-analog reconstruction.

Start with stepping down, in the buck converter. The switch connects the input to one end of an inductor, whose other end feeds the output capacitor and the load. A diode, or a second transistor, runs from the switch end of the inductor to ground. While the switch is on, the inductor sees the input voltage minus the output voltage, and its current ramps up. While the switch is off, the inductor's current carries on through the diode, the output voltage now pushes against it, and its current ramps down. In steady operation the current must end each cycle where it began, so the rise and the fall must balance: the voltage across the inductor times the time it lasts has to match in the two parts of the cycle. Work that through and the output voltage comes out as the input voltage times the duty cycle. A feedback loop holds the output steady by adjusting the duty cycle.

Here is a worked case. A buck converter turns twelve volts into five volts for a load drawing two amperes, switching at five hundred kilohertz. Step one: the duty cycle is five twelfths, about forty-two percent, so in each two-microsecond cycle the switch is on for about eight tenths of a microsecond. Step two: the load receives five volts times two amperes, ten watts. Step three: at a typical ninety percent efficiency, the converter takes about eleven point one watts from the input, which at twelve volts is a little under one ampere. Two amperes out, less than one ampere in. Step four: the loss is about one point one watts, against fourteen watts for a linear regulator doing the same job.

Step three is the heart of it. Apart from its losses, a switching converter conserves power, not current, trading voltage for current as a transformer does.

Now rearrange the parts to step up, in the boost converter. The inductor runs from the input to the switch, and the switch runs to ground. While the switch is on, the full input voltage sits across the inductor and its current builds. When the switch opens, that current must keep flowing, so the voltage at the switch end rises above the input until it can push the current through a diode into the output capacitor. Balancing the rise and the fall again gives an output equal to the input divided by one minus the duty cycle. For the power bank, raising three point seven volts to five needs a duty cycle of one minus three point seven over five, about twenty-six percent.

Now a check. The power bank delivers five volts at one ampere with ninety percent efficiency, from its cell at three point seven volts. How much current does the cell supply? Answer before going on. The output is five watts, so the cell must provide five divided by nine tenths, about five and a half watts. At three point seven volts that is about one and a half amperes.

The usual mistake comes from forgetting that. A power bank labeled ten thousand milliamp-hours counts charge at the cell's voltage, not at five volts. Times three point seven volts, the cell holds thirty-seven watt-hours. After a ninety percent efficient boost to five volts, that is about six thousand seven hundred milliamp-hours at the port. Nothing is missing; current was spent to buy voltage.

Why switch so fast? In each cycle the inductor's current swings up and down, and the swing shrinks as the cycle gets shorter. In the worked case, a ten-microhenry inductor would swing by a little under six tenths of an ampere at five hundred kilohertz, and by half that at one megahertz. Faster switching therefore allows smaller inductors and capacitors. The costs are a little energy lost at every switching edge, and electrical noise: sharp edges put ripple on the output and radiate interference. Designers keep the high-current loop small, add filtering, and often follow a switching converter with a low-dropout linear regulator when a sensor needs a quiet supply.

Wall chargers switch rectified mains through a small transformer that also keeps the mains separated from the cable you touch. Their capacitors can stay charged to well over a hundred volts after unplugging, so they are not for opening.

You can now explain how a switch, an inductor and a capacitor move energy between voltages, find the duty cycle of a buck or boost converter, and work out its input current from power.

## Key ideas

- A switching converter moves energy with a transistor that is fully on or fully off, an inductor that carries current through each cycle, and a capacitor that smooths the output.
- Because the inductor's current must rise and fall by equal amounts each cycle, an ideal buck converter gives the input times the duty cycle, and an ideal boost converter gives the input divided by one minus the duty cycle.
- A switching converter conserves power rather than current, so delivering ten watts at five volts from twelve volts at ninety percent efficiency draws a little under one ampere.
- A power bank's milliamp-hour rating counts charge at the cell's voltage, so after boosting to five volts it delivers fewer milliamp-hours at the port.
- Faster switching shrinks the inductor's current swing and so the parts, at the cost of switching losses and electrical noise.
