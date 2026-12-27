# Inductance and Magnetic Field Energy

A large coil of copper wire wound on an iron core reads two ohms on an ohmmeter. Connect it to a twelve-volt battery and Ohm's law predicts six amperes at once. A meter in the circuit disagrees: the current starts at zero and creeps up over a second or more before it settles near six amperes. The wire's resistance has not changed. Something other than resistance is holding the current back, and it is the effect promised when we first compared circuits to water: circuits resist sudden changes in current because of magnetic fields.

In 1820 the Danish physicist Hans Christian Oersted noticed that a wire carrying current deflects a nearby compass needle. Every current is surrounded by a magnetic field, and the field grows in step with the current. Wind the wire into a coil and the fields of all the turns add together inside it, so a coil makes a strong field that passes through every one of its own turns.

The second fact came from Michael Faraday in 1831. A changing magnetic field passing through a loop of wire produces a voltage in that loop. Only change matters; a steady field produces nothing. And the induced voltage always pushes in the direction that opposes the change causing it, a rule known as Lenz's law. If it pushed the other way, any small rise in current would drive itself higher, creating energy from nothing.

Put the two facts together. A coil's current makes a field through its own turns. When the current changes, that field changes, and the coil induces a voltage in itself that opposes the change. Push the current up and the coil pushes back against the rise. Let the current fall and the coil pushes to keep it flowing. This property is called inductance, and a component built to have it is an inductor. The induced voltage equals the inductance times the rate at which the current changes. Inductance is measured in henries, after the American physicist Joseph Henry: one henry produces one volt when the current changes by one ampere every second. Engineers count that voltage as a voltage across the coil's two ends, which keeps Kirchhoff's voltage law usable.

Now the opening puzzle resolves. Suppose the coil has an inductance of one henry. At the instant of connection the current is zero, so the resistance drops nothing, and all twelve volts appear across the inductance. Twelve volts across one henry means the current can rise only at twelve amperes per second. It must start from zero and build; how the climb then slows comes next.

What sets the inductance? More turns help twice over: doubling the turns roughly doubles the field and doubles the number of turns that field passes through, so the inductance rises about fourfold. A wider coil holds more field, and a longer coil, with the same turns spread out, holds less. The core matters most. Iron or a ceramic magnetic material called ferrite concentrates the field, raising the inductance by hundreds of times or more over an empty coil.

Here is a worked case. A fifty-millihenry inductor, fifty thousandths of a henry, carries a current that rises steadily from zero to two amperes in ten milliseconds. Step one: the rate of change is two amperes per hundredth of a second, which is two hundred amperes per second. Step two: the induced voltage is fifty thousandths times two hundred, which is ten volts, opposing the rise. Step three: the source must push against those ten volts the whole time, so it does work. The current averaged one ampere over the ten milliseconds, and ten volts times one ampere for one hundredth of a second is one tenth of a joule.

That tenth of a joule went into the magnetic field. In general, the energy stored in an inductor equals one half times the inductance times the current squared. Check it: one half times fifty thousandths times two squared is one tenth of a joule, the same as the work just computed.

Now predict two things before going on. First, the current is held steady at two amperes. What voltage appears across this ideal coil? Second, the current then falls steadily to zero over twenty milliseconds. What voltage appears, and which way does it push? Steady current means no change and no induced voltage, so the answer to the first is zero volts, and an ideal inductor carrying steady current behaves like a plain wire. For the second, the rate is two amperes per fiftieth of a second, one hundred amperes per second, so the voltage is fifty thousandths times one hundred, five volts. It now pushes in the direction that keeps the current flowing, and as the current dies, the field gives back its tenth of a joule.

That prediction exposes the usual mistake, which is to treat an inductor as a kind of resistor that opposes current. It opposes change in current. An ideal inductor with steady current drops no voltage and turns no energy into heat; a real coil drops only what its wire's resistance demands.

The behavior matches inertia. A mass resists changes in its velocity and stores energy as one half its mass times velocity squared. An inductor resists changes in current and stores one half its inductance times current squared. Here the inertia belongs to the magnetic field, not to the electrons, whose own mass hardly matters.

You can now explain why a coil opposes changes in current, calculate the voltage that a given rate of change induces, predict how turns and core affect inductance, and compute the energy stored in the field.

## Key ideas

- Current in a coil makes a magnetic field through its own turns, and a changing current changes that field, which induces a voltage in the coil opposing the change.
- The induced voltage equals the inductance times the rate of change of current, and one henry gives one volt for a change of one ampere per second.
- An ideal inductor carrying steady current drops no voltage, because it opposes changes in current, not current itself.
- Inductance rises about fourfold when the turns double, and an iron or ferrite core raises it by hundreds of times or more.
- Stored energy equals one half times inductance times current squared, so fifty millihenries at two amperes holds one tenth of a joule.
