# Measuring Electrical Quantities

A student sets a multimeter to measure current, touches its two probes to the ends of a nine-volt battery to find out how much current the battery holds, and the meter goes dead. Inside, a small fuse has blown. Nothing was faulty except the plan. The student asked the battery the wrong question and connected the meter the wrong way to ask it. Seeing why takes two things: knowing exactly what the units of charge, current and voltage mean, and knowing how a meter must join a circuit without changing what it measures.

The units first. Scientists worldwide use the International System of Units, called SI after its French name. Its base unit for electricity is the ampere, the unit of current. Since 2019, the ampere has been defined by fixing the elementary charge, the charge of one proton, at an exact value of about one point six times ten to the minus nineteen coulombs. Everything else follows from that. The coulomb is a derived unit: one coulomb is the charge carried past a point by one ampere in one second. The volt is derived too: one volt is one joule of energy per coulomb. So current is coulombs per second, and voltage is joules per coulomb.

Real circuits seldom produce tidy values of one, so engineers attach prefixes. Milli means one thousandth, micro means one millionth, and kilo means one thousand. A current of two hundred fifty milliamps is a quarter of an ampere. A sensor signal of forty microvolts is forty millionths of a volt.

Now the meters. A multimeter can measure several quantities, but each needs its own way of connecting. Voltage is the easy case. Voltage is a difference between two points, so a meter set to measure voltage, called a voltmeter, simply touches those two points without breaking anything. This is called connecting in parallel, meaning side by side with the part being measured. To read the voltage across a lamp in a battery circuit, you rest one probe on each lamp terminal while the circuit runs.

Current is different. Current is a flow along a path, and a meter can count only the flow that passes through it. So a meter set to measure current, called an ammeter, must be connected in series. You open the circuit at one point and let the ammeter close the gap, so that every bit of charge in that path passes through the meter.

Here is the central idea of this lesson: every meter disturbs the circuit a little, and a good meter is built to make that disturbance tiny. A voltmeter placed across a lamp offers charge a second path around the lamp, so it must draw almost no current. An ammeter placed in the path takes a small share of the voltage for itself, called its burden voltage, so it must take as little as possible. The next module gives these properties a name, resistance, and says it precisely: a good voltmeter has very high resistance, and a good ammeter very low.

Work through an example. A lamp runs from a three-volt battery and draws one hundred milliamps. You insert an ammeter whose burden at this current is two tenths of a volt. That leaves the lamp with about two point eight volts instead of three. Two tenths out of three is about seven percent of the push, so the lamp draws a little less current while it is being measured, and that slightly smaller current is what the meter shows. Now put a voltmeter across the same lamp, and suppose it draws one microamp. The lamp carries one hundred milliamps, which is one hundred thousand microamps. The voltmeter's share is one part in one hundred thousand, a thousandth of a percent. It barely disturbs the circuit at all.

Now return to the student, and answer this before I do: why did the fuse blow? Set to measure current, the meter is built to let charge pass with almost no opposition. Placed straight across the battery, it gave charge an almost unobstructed path from one terminal to the other. That is a short circuit. A large current flowed until the fuse melted, which is exactly what the fuse is there for.

The deeper error was the question itself, and it is the usual mistake in this topic. A battery does not hold a current. It provides a voltage, and the current that flows depends on what the battery is connected to: a small lamp draws a little, a short circuit draws a great deal. You can measure a battery's voltage on its own, with the meter set to volts and placed across the terminals. You can measure a current only when there is a working circuit for the meter to sit inside, in series.

Two practical habits follow. On most multimeters, the probe lead must plug into a separate socket for current. After measuring current, move it back before measuring voltage, or the next voltage reading will repeat the student's short circuit. And meters carry safety ratings for a reason. Measurements on household wiring or other high-voltage equipment are work for qualified professionals, not part of this course.

You can now state how the ampere, coulomb and volt are defined and related, connect a voltmeter or an ammeter correctly, and estimate how much a meter disturbs what it measures.

## Key ideas

- The ampere is the SI base unit for electricity, defined since 2019 by fixing the elementary charge; a coulomb is one ampere for one second, and a volt is one joule per coulomb.
- A voltmeter connects in parallel across two points and must draw almost no current, so it is built with very high resistance.
- An ammeter connects in series so the current passes through it, and it must take almost no voltage, so it is built with very low resistance.
- Every meter disturbs the circuit slightly: a burden of two tenths of a volt in a three-volt circuit takes about seven percent of the voltage.
- A battery supplies a voltage, not a fixed current, and an ammeter placed straight across it creates a short circuit, which is why meters carry fuses.
