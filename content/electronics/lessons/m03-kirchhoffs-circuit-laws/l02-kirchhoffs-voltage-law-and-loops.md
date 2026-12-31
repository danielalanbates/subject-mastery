# Kirchhoff's Voltage Law and Loops

On a workbench, a six-volt battery, a lamp and a switch are wired in a single loop, and the switch is off. Put a voltmeter across the lamp and it reads zero. Put the meter across the open switch and it reads six volts, the whole battery voltage. No current flows anywhere in the loop, yet all of the voltage sits across a gap where nothing moves. Why there, and why all of it? The answer is a rule that holds around every closed path.

You saw a version of it in series circuits: each coulomb gains energy crossing the battery and gives all of it back before returning, so the drops along the path add up to the source voltage. Kirchhoff's voltage law states the general rule. Around any closed loop in a circuit, the voltage rises and drops add up to zero. A loop here means any path that leaves a node and comes back to it, and it may pass through batteries, resistors, open switches, or several branches of a larger network. It does not have to follow the path the current takes.

Why must the sum be zero? Remember that voltage is a difference between two points, measured from a chosen reference called ground. Once a reference is chosen, every node has a definite voltage, called its potential. Now walk around a loop one component at a time. Each step changes the potential by the difference between the node you reach and the node you left. Add up all the steps and every node in the middle appears twice, once added on arrival and once subtracted on departure. All that survives is the potential at the end minus the potential at the start. You ended where you started, so the total is zero.

The same fact can be read as energy. A charge carried around a loop returns with the same potential energy it started with. If the rises and drops did not cancel, charge sent around that loop again and again would collect energy from nothing.

Using the law takes a sign convention. Choose a direction to walk around the loop. Crossing a component from its lower-potential end to its higher, such as through a battery from minus to plus, is a rise and counts positive. Crossing from higher to lower is a drop and counts negative. For a resistor, recall that charge loses energy passing through it, so the end where current enters is the higher end. Walking through a resistor in the direction of its current is a drop. Walking against the current is a rise.

Here is a worked case with two sources. A loop contains a nine-volt battery, a first resistor, a six-volt battery and a second resistor, in that order. The six-volt battery is turned so that it opposes the nine-volt one. Walk clockwise. Step one: you cross the nine-volt battery from minus to plus, a rise of nine. Step two: you pass through the first resistor in the direction of its current, and a meter shows two volts across it, so write minus two. Step three: you meet the six-volt battery at its plus end and leave at its minus end, a drop, so write minus six. Step four: you pass through the second resistor, whose voltage is unknown, so write minus the unknown. The four terms must total zero. Nine minus two minus six leaves one, so the second resistor has one volt across it.

Check by walking counterclockwise. Now the second resistor becomes a rise of the unknown, the six-volt battery a rise of six, the first resistor a rise of two, and the nine-volt battery a drop of nine. The unknown plus eight minus nine equals zero, so the unknown is again one volt. The direction of the walk is free; only consistency matters.

This gives a useful restatement. The voltage between any two nodes is the same whichever route you add it up along. Two routes between the same pair of nodes together make a loop, and the loop must total zero, so the two routes must agree.

Now return to the workbench, and predict the answer before going on. The loop runs through the battery, the lamp and the open switch. With the switch open, no current flows, so by Ohm's law the lamp's voltage is zero current times its resistance, which is zero. The battery supplies a rise of six volts, and the loop must total zero, so the switch must account for a drop of six volts. The open gap takes the whole battery voltage. Close the switch and the readings trade places: the switch becomes a plain wire with nearly zero volts, and the lamp takes the six.

That case also exposes the usual mistake, which is believing that where there is no current there can be no voltage. Voltage is a difference in energy per coulomb between two points, and it exists whether or not charge is moving between them. A dead circuit can still have the full source voltage across one break, which is exactly how technicians find the break.

One limit: the law assumes no changing magnetic field passes through the loop. Coils, met in a later module, create such fields, and engineers keep the law usable by counting a coil's effect as a voltage across its ends.

You can now write the voltage law around any loop with consistent signs, find an unknown voltage from the others, explain why the sum must vanish, and say where the voltage in a broken circuit will appear.

## Key ideas

- Kirchhoff's voltage law states that around any closed loop in a circuit, the voltage rises and drops add up to zero.
- The law holds because every node has a definite potential, so the changes around a loop cancel, and charge returning to its start has the same energy.
- Walking a loop, a crossing from minus to plus or against a resistor's current is a rise, and a crossing from plus to minus or with the current is a drop.
- In a loop with a nine-volt source, an opposing six-volt source and a two-volt drop, the remaining resistor must have one volt across it, whichever direction you walk.
- An open switch in a battery circuit carries no current yet holds the full battery voltage, because the loop must still total zero.
