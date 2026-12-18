# Voltage Followers and Signal Buffering

At first glance, an amplifier with a gain of exactly one sounds pointless. The output voltage equals the input voltage, so what has been gained? The answer is current, and with it the ability to keep a fragile signal intact when something hungry is connected to it. The circuit that does this is the voltage follower, also called a unity-gain buffer, and it may be the single most common op-amp circuit in existence.

To see why it matters, we need the idea of loading. Every real signal source behaves as if it had a resistance hidden inside it, called its source resistance or source impedance. When you connect a load, the source resistance and the load form a voltage divider, and some of the signal is lost across the source's own internal resistance. If the load is much larger than the source resistance, little is lost. If the load is comparable to or smaller than the source resistance, most of the signal can vanish.

Here is a concrete case. Suppose you build a five volt reference from a ten volt supply using two ten kilohm resistors in series, taking the output from the middle. With nothing connected, the middle sits at exactly five volts. Now connect a one kilohm load from the middle to ground. That load is in parallel with the lower ten kilohm resistor, and the combination is only about nine hundred nine ohms. The divider is now ten kilohms on top and nine hundred nine ohms on the bottom, so the output falls to about zero point eight three volts. Your five volt reference has collapsed to less than one volt, simply because something drew current from it.

Or picture a sensor that produces two volts but has an internal resistance of one hundred kilohms. Connect it to a one kilohm load and the load receives two volts times one kilohm divided by one hundred one kilohms, a mere twenty millivolts. Almost the whole signal is lost inside the sensor.

The voltage follower fixes both problems. Its wiring could hardly be simpler. The signal goes into the non-inverting input, the plus input. The output connects straight back to the inverting input, the minus input, with no resistors at all. That direct wire is one hundred percent negative feedback. You can think of it as a non-inverting amplifier whose feedback resistor is zero and whose ground resistor is missing entirely, so the gain formula of one plus zero gives exactly one.

Apply the two rules from earlier in this module. Feedback forces the minus input to equal the plus input. The minus input is wired to the output, so the output equals the input. Meanwhile the plus input draws almost no current, so the source sees an input resistance that may be many megohms, or far more for op-amps with field-effect transistor inputs. The source barely notices it is connected to anything, so it keeps its full voltage.

On the other side, the op-amp's output stage supplies whatever current the load needs, drawing that current from the power supply rather than from the signal source. Returning to the sensor, the follower reads the full two volts and delivers two volts to the one kilohm load, which means pushing two milliamps of current. The sensor itself supplies essentially nothing. The voltage gain is one, but the current gain, and therefore the power gain, is very large. In the reference example, a follower placed after the divider holds the load at five volts while the divider resistors see no extra load at all.

A useful way to say this is that the buffer converts a high-impedance signal into a low-impedance one. Engineers often follow a rule of thumb that a load should be at least ten times the source impedance. A buffer makes that rule easy to satisfy, because its input impedance is enormous and its output impedance, thanks to feedback, is a small fraction of an ohm.

Buffers appear all over real designs. They sit between a sensor and a cable, so the cable's capacitance and resistance do not drag down the signal. They sit between stages of a filter, so one stage does not change the behavior of the next. They follow voltage references and potentiometers, so turning a knob gives a steady control voltage regardless of what is connected downstream. They hold the voltage on a small capacitor steady while a converter measures it, an arrangement you will meet when we study analog to digital conversion.

A buffer has limits like any circuit. The op-amp can supply only so much current, typically a few tens of milliamps, and many parts protect themselves by limiting the current if the output is shorted. If you need amperes, a follower can drive a power transistor that does the heavy lifting. The unity-gain connection is also the most demanding case for stability, because all of the output is fed back, so only op-amps described as unity-gain stable should be used this way, and large capacitive loads deserve caution. Finally, the input and output must stay within the range the op-amp can handle. Many older op-amps cannot swing all the way to their supply voltages, while parts described as rail-to-rail come within a few millivolts of them, which matters greatly when the supply is only three point three or five volts.

A single transistor from the last module can do a rougher version of the same job in a circuit called an emitter follower, whose output trails its input by about seven tenths of a volt. The op-amp version does it with an almost perfect gain of one and with none of the bias calculations.

## Key ideas

- Every source has an internal resistance, and connecting a heavy load forms a voltage divider that can make most of the signal disappear.
- A voltage follower connects the output directly to the inverting input, giving a voltage gain of exactly one.
- The follower draws almost no current from the source and supplies the load from the power supply, so its current and power gain are large.
- Buffers isolate sensors, references, cables, and filter stages from the loads that follow them.
- A buffer is limited by its output current, by stability with capacitive loads, and by how close its input and output can come to the supply voltages.
