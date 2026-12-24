# Phase Differences and Waveform Alignment

Connect a pair of stereo speakers with the two wires to one of them swapped, and the music still plays. Voices and cymbals sound much as before, but the bass grows thin, especially for a listener sitting midway between the speakers. Nothing is broken. The two speakers are simply pushing the air at opposite times. How can two signals of the same size and frequency fight each other, and how do we describe their timing precisely?

Start with a way to name a moment within a cycle. Recall that a sine wave traces the height of a point on a turning wheel. One full turn is one cycle, so any moment can be named by the angle the wheel has turned. At zero degrees the wave is at zero and rising. At ninety degrees it reaches its positive peak. At one hundred eighty it is back at zero heading down, at two hundred seventy it reaches its negative peak, and at three hundred sixty the cycle ends and the next begins. That angle is called the phase. Degrees have one advantage over seconds: a quarter cycle is ninety degrees at any frequency.

Now take two sine waves of the same frequency. If they cross zero going upward at the same moment, they are in phase. If one does everything a little earlier than the other, there is a phase difference, the angle between matching points on the two waves. The wave that reaches its peak first is said to lead, and the other is said to lag. To turn a time offset into a phase difference, divide the offset by the period and multiply by three hundred sixty degrees. A phase difference has a fixed value only for waves of the same frequency; waves of different frequencies drift continually in and out of step.

What does the phase difference decide? When two signals of the same frequency add, as they do in the air between two speakers or where two currents meet at a junction, the result is another sine wave of that frequency, and its size depends on the phase difference. In phase, the peaks coincide and the sizes add, so two waves of one volt peak give two volts peak. At one hundred eighty degrees, one wave's positive peak meets the other's negative peak, and equal waves cancel completely. At ninety degrees, two one-volt waves give about one point four one volts peak, not two, because whenever one is at its peak the other is passing through zero.

Swapping a speaker's wires turns its signal upside down, which for a sine wave is the same as a shift of one hundred eighty degrees. That is half of the speaker puzzle. The other half needs a worked case.

Suppose one of two equal signals arrives half a millisecond after the other, perhaps because it traveled through extra cable or extra air. Step one: at one hundred hertz the period is ten milliseconds, so the delay is one twentieth of a period, and one twentieth of three hundred sixty degrees is eighteen degrees. The waves add almost fully. Step two: at five hundred hertz the period is two milliseconds, so the delay is a quarter period, ninety degrees, and the sum is about one point four one times either wave. Step three: at one thousand hertz the period is one millisecond, the delay is half a period, one hundred eighty degrees, and the waves cancel. One fixed delay gave three different phase differences, because phase measures a delay against each frequency's own period.

Predict one more before going on. What happens to the same half-millisecond delay at two thousand hertz? The period is now half a millisecond, so the delay is one full period, three hundred sixty degrees, and the waves are back in step and reinforce.

Now the speakers make sense. A bass note has a long period, so the small difference in distance from the two speakers to your ears is a tiny fraction of a cycle, and the flipped speaker cancels the other almost exactly. For high notes, the same small distance is a large and varying share of a cycle, so cancellation at some pitches is balanced by reinforcement at others, and the treble survives.

That worked case also exposes the usual mistake, which is to treat a phase difference as a fixed time delay. A time delay is fixed in seconds; a phase difference is that delay compared with the period, so the same delay means different things at different frequencies.

Phase differences also appear between the voltage across a single part and the current through it. In a resistor, Ohm's law holds at every instant, so voltage and current peak together. A capacitor is different. Its charge follows its voltage, and current is the rate at which that charge flows, so the current is largest when the voltage is changing fastest, as it crosses zero. When the voltage sits at its peak, it is momentarily not changing, so the current is zero. The current therefore peaks a quarter cycle before the voltage: in a capacitor, current leads voltage by ninety degrees. In an inductor, the voltage equals the inductance times the rate of change of current, so the voltage peaks as the current crosses zero: voltage leads current by ninety degrees.

You can now convert a time offset into degrees at any frequency, predict whether two equal waves reinforce or cancel, and say which way voltage and current are offset in a resistor, a capacitor and an inductor.

## Key ideas

- Phase names a moment within a cycle as an angle, with one full cycle equal to three hundred sixty degrees.
- The phase difference between two waves of the same frequency is the time offset divided by the period, times three hundred sixty degrees, and the earlier wave leads.
- Equal waves add to double size in phase, cancel at one hundred eighty degrees, and give about one point four one times either wave at ninety degrees.
- A delay of half a millisecond is eighteen degrees at one hundred hertz but one hundred eighty degrees at one thousand hertz, so a fixed delay is not a fixed phase difference.
- Voltage and current are in phase in a resistor, current leads voltage by ninety degrees in a capacitor, and voltage leads current by ninety degrees in an inductor.
