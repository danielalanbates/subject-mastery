# Peak Amplitude and RMS Voltage

Many American doorbells run from a small transformer whose label says sixteen volts. Connect an oscilloscope, an instrument that draws a voltage against time, to its output, and the trace swings up to about twenty-three volts, down to about minus twenty-three, and back, sixty times a second. A multimeter on the same two wires reads sixteen. Neither instrument is wrong. They report different measures of the same wave. Which measure should a single number for an alternating voltage give, and why did engineers settle on the one the label uses?

Start with the measures that come straight off the wave. The peak amplitude, or simply the peak, is the largest value the wave reaches, measured from zero: about twenty-three volts here. The peak-to-peak value is the distance from the lowest point to the highest, twice the peak for a sine wave, about forty-six volts. The peak matters for stress. Insulation, capacitors and diodes must survive the highest voltage they ever see, so their ratings are checked against the peak.

The peak is a poor guide to how much work a wave does, because the wave spends almost no time there. The plain average is worse. Over a full cycle a sine wave spends equal time above and below zero, so its average is zero, yet it heats a resistor perfectly well. We need a measure that answers a practical question: what steady direct voltage would heat the same resistor at the same rate?

Here is how to build that measure. Recall that a resistor's power is the voltage squared divided by the resistance, so the heating at each instant follows the square of the voltage. To find the average heating, average the square of the voltage over a cycle. Then ask which steady voltage has that same square, which means taking the square root of the average. Square, then mean, then root. The result is called the root-mean-square value, abbreviated RMS. It is the effective voltage: the direct voltage that would deliver the same average power to a resistor.

For a sine wave the answer comes out cleanly. The square of a sine wave swings between zero and the peak squared, and over a full cycle it averages exactly half the peak squared. One way to see why: the square of a sine and the square of the matching cosine always add to one, and over a cycle the two have the same average, so each averages one half. The mean square is half the peak squared, so the RMS value is the peak divided by the square root of two. That is about seventy-one percent of the peak. Going the other way, the peak is about one point four one times the RMS value.

Now check the doorbell. Sixteen volts RMS times one point four one four is about twenty-two point six volts, the twenty-three on the oscilloscope. The label and the multimeter give the RMS value, and the oscilloscope shows the peak. The same holds for a wall outlet. Its nominal one hundred twenty volts is an RMS value, so its peak is about one hundred seventy volts, and the voltage swings through about three hundred forty volts from bottom to top in every cycle.

Here is a worked case. Many home heating systems run their thermostat wiring from twenty-four volts RMS. Suppose that supply drives a forty-eight-ohm resistor. Step one: the average power is the RMS voltage squared over the resistance. Twenty-four squared is five hundred seventy-six, and five hundred seventy-six divided by forty-eight is twelve watts. Step two: the peak voltage is twenty-four times one point four one four, about thirty-three point nine volts, and the peak current is that divided by forty-eight, about seventy-one hundredths of an ampere. Step three: at the instant of the peak, the power is thirty-three point nine squared over forty-eight, which is twenty-four watts. Twice per cycle the power rises to twenty-four watts, and twice it falls to zero, averaging twelve. A twenty-four-volt battery across the same resistor would give a steady twelve watts. That equality is what RMS promises.

Your turn. Much of Europe supplies two hundred thirty volts RMS. What is the peak? Multiply by one point four one four to get about three hundred twenty-five volts.

The usual mistake comes in two forms. The first is putting the peak into a power formula. Using thirty-three point nine volts in the worked case predicts twenty-four watts, double the truth, because it treats the wave as if it sat at its peak all the time. The second is thinking that RMS is just an average. The average height of one half of a sine wave is about sixty-four percent of the peak, not seventy-one. Squaring counts the tall parts of the wave for more than the low parts, and heating does the same, so the plain average comes out too small.

One caution about the square root of two: it holds only for sine waves. A square wave that jumps between plus and minus ten volts sits at its peak all the time, so its RMS value is ten volts. Many inexpensive meters measure an average and scale it as if the wave were a sine, so they misread other shapes. Meters labeled true RMS compute the real thing.

You can now read an alternating voltage rating, convert between peak and RMS for a sine wave, find the average and peak power in a resistor, and explain why RMS predicts heating.

## Key ideas

- The peak is the largest value a wave reaches, and components must be rated to withstand it.
- The RMS value, found by squaring, averaging and taking the square root, is the steady direct voltage that would heat a resistor at the same average rate.
- For a sine wave the RMS value is the peak divided by the square root of two, about seventy-one percent of the peak, so a one-hundred-twenty-volt outlet peaks near one hundred seventy volts.
- Twenty-four volts RMS across forty-eight ohms averages twelve watts, while the power swings between zero and twenty-four watts every half cycle.
- Putting the peak into a power formula doubles the predicted power for a sine wave, and the root-two rule fails for other wave shapes.
