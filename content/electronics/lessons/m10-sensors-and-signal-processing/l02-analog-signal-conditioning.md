# Analog Signal Conditioning

A load cell, the bending metal beam inside many electronic scales, is commonly rated at two millivolts per volt. Feed its strain gauges five volts, and at full load its output changes by just ten millivolts. The converter that will read it into a microcontroller spans zero to three point three volts. Connected directly, the scale's full load would use about a third of one percent of the converter's range, and hum picked up on the wires could be larger than the signal. What has to happen between the sensor and the converter?

That work is called signal conditioning: the analog circuits that scale, shift, clean and protect a sensor's signal. It has one aim. The signal should fill the converter's input range, and nothing should reach the converter except the signal.

Start with scaling. A load cell's four strain gauges form a bridge, two voltage dividers side by side, and the signal is the small difference between their two midpoints. With five volts across the bridge, both midpoints sit near two and a half volts, and the load moves them apart by at most ten millivolts. Here is the worked case. Step one: the full-scale signal is two millivolts per volt times five volts, ten millivolts. Step two: to make full load read about three volts, leaving a little headroom under three point three, the gain must be three volts divided by ten millivolts, three hundred. Step three: with that gain, a load that moves the bridge by four millivolts produces one point two volts.

The usual mistake is to feed one bridge midpoint into an ordinary non-inverting amplifier with a gain of three hundred, measured against ground. That amplifier multiplies the whole voltage on its input, two and a half volts plus the tiny signal, and calls for about seven hundred fifty volts. The output simply slams against its supply. What must be amplified is the difference between the two midpoints, while the two and a half volts they share is ignored. That is the job of the difference amplifier from the op-amp module. The refined version used for sensors, the instrumentation amplifier, adds a buffer at each input so the bridge is not loaded, and sets its gain with a single resistor. It also rejects hum that the two wires pick up equally, as a balanced microphone line does.

Shifting is the second task. Some sensors swing above and below zero volts, such as a microphone producing an alternating signal of a few millivolts. A converter on a single three-point-three-volt supply cannot read negative voltages. The fix is to add a steady offset of half the supply, about one point six five volts, so the signal swings around the middle of the range.

Filtering is the third task. A filter passes some frequencies and reduces others. The simplest low-pass filter is one resistor followed by a capacitor to ground, with the output taken across the capacitor. At low frequencies the capacitor's reactance is large, so it takes little of the signal. At high frequencies its reactance is small, and it shunts the signal to ground. The frequency where the reactance equals the resistance is called the cutoff frequency, and it equals one divided by two pi times the resistance times the capacitance. At the cutoff the output has fallen to about seventy-one percent of the input. Well above it, the fraction that gets through is roughly the cutoff divided by the frequency.

Apply it to the scale. A weight settles within a fraction of a second, so the signal changes slowly, but hum from household wiring arrives at sixty hertz in North America. Choose one hundred kilohms and one microfarad. Step one: the resistance times the capacitance is a tenth of a second, so the cutoff is one divided by two pi times a tenth, about one point six hertz. Step two: sixty hertz is about thirty-eight times the cutoff, so the hum falls to about one thirty-eighth of its strength, under three percent. An active filter adds an op-amp, which buffers the output and allows a sharper response. A common two-stage design reduces a signal with the square of the frequency ratio, so the same hum drops to less than a thousandth.

Now a check. Suppose a designer, wanting the scale to respond faster, raises the cutoff to six hundred hertz. What happens to the sixty-hertz hum? Answer before going on. Sixty hertz is now one tenth of the cutoff, well inside the band the filter passes, so the hum comes through at more than ninety-nine percent of its strength. The cutoff has to sit above the fastest change you care about and below the interference you want removed.

Filtering has one more duty for every converter. A part of the signal that changes too fast for the converter to sample properly does not simply vanish; it is misread as a slower signal. A low-pass filter in front of the converter, called an anti-aliasing filter, removes those fast components, and the lesson on sampling rate explains why it is needed.

The last task is protection. A series resistor and small diodes that steer stray spikes into the supply keep a static discharge on a sensor wire from destroying the converter.

You can now choose a gain that fills a converter's range, explain why a bridge needs a difference amplifier, and place a filter's cutoff so it removes hum and keeps the signal.

## Key ideas

- Signal conditioning scales, shifts, filters and protects a sensor signal so that it fills the converter's range and carries nothing else.
- A load cell rated at two millivolts per volt on five volts gives ten millivolts at full load, so a gain of three hundred brings it to three volts.
- A bridge signal must be amplified as the difference between its two midpoints, by an instrumentation amplifier, because amplifying one midpoint against ground also multiplies the voltage they share.
- The cutoff of a resistor and capacitor low-pass filter is one divided by two pi times the resistance times the capacitance, so one hundred kilohms and one microfarad give about one point six hertz.
- Well above the cutoff, one resistor and capacitor stage passes about the cutoff divided by the frequency, while a two-stage active filter passes about the square of that.
