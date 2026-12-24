# Kirchhoff's Current Law and Junctions

Many kitchen and bathroom outlets in American homes carry two small buttons marked test and reset. Behind them sits a ground-fault circuit interrupter, a device that cuts the power within a fraction of a second when it detects a difference of only a few milliamps, around five, between the currents in two wires. It never measures current through a person directly. It measures the current going out to an appliance and the current coming back, and it relies on a law of circuits to say what any difference means. That law, and why it cannot fail, is the subject here.

You have already met the idea in two special cases. Charge cannot pile up between two resistors in series, and the current arriving where parallel branches split equals the sum of the branch currents. The German physicist Gustav Kirchhoff stated the general rule in 1845, while still a student, and it now carries his name. Kirchhoff's current law says that at any node, at every instant, the total current flowing in equals the total current flowing out.

A node needs a careful definition. A node is a connection point together with all the plain wire joined to it. Two dots on a circuit diagram linked by a bare wire are one node, not two, because a wire with negligible resistance leaves no voltage difference between its ends. A node where three or more branches meet is often called a junction, and junctions are where the law does its useful work.

Why must the balance hold at every instant, and not merely on average? A node is a piece of metal with almost no room for extra charge. Suppose more current flowed in than out, even briefly. Charge would collect on the node, and its voltage would climb steeply. That higher voltage would push charge out through the other branches faster and slow the charge arriving, until the imbalance disappeared. In ordinary circuits this correction happens so quickly that the balance holds at all times. The law is simply conservation of charge applied to a place that cannot store charge.

There is a second way to write the law, and it is the form engineers use in calculations. Give every current at a node a sign: positive if it enters, negative if it leaves. Then the currents at the node add up to zero. The two forms say exactly the same thing.

Here is a worked case. On the power board of a small robot, four wires meet at one junction. The battery wire brings three amperes in. A solar panel wire brings one ampere in. The motor wire carries three amperes out. The fourth wire runs to the control electronics, and its current is unknown. Step one: the total coming in is three plus one, which is four amperes. Step two: the known current going out is three amperes. Step three: the remaining one ampere must leave through the fourth wire. Check with the signed form: plus three, plus one, minus three, minus one gives zero.

Often you do not know which way a current flows before you calculate it. You do not need to. Draw an arrow in a guessed direction, write the law using that guess, and solve. If the answer comes out negative, the current flows opposite to your arrow, with the size you found. Try one. Three wires meet at a node, and you draw all three arrows pointing into it. The first wire carries two amperes into the node. The second carries five amperes out of it, so on your inward arrow it reads minus five. What does the third wire carry? Settle on an answer first. The signed currents must total zero, so two, minus five, plus the unknown gives zero, and the unknown is plus three. The third wire carries three amperes into the node, the way your arrow points.

The usual mistake is in that sign bookkeeping. Students add up every current at a node as if all of them were entering, or they record a current as negative on one line and positive on the next. The cure is mechanical. Draw every arrow before writing anything, attach each sign to an arrow, and never change an arrow halfway through a problem.

The law reaches further than a single point. Draw an imaginary closed boundary around any part of a circuit: one resistor, a whole circuit board, an appliance at the end of its cord. Charge cannot pile up inside that boundary any more than it can on a node, so the total current crossing inward equals the total crossing outward.

Now return to the outlet. Draw the boundary around the appliance. Two wires cross it, one carrying current out and one bringing it back, so normally those two currents are equal. Suppose eight amperes go out but only seven point nine nine five amperes come back. The boundary law says the missing five thousandths of an ampere must be leaving by some other route, perhaps through a person to the ground. The device compares the two currents, finds the gap, and opens the circuit. Wiring such an outlet is work for a licensed electrician, but the principle inside it is the law you have just learned.

You can now identify the nodes of a circuit, write the current law at each one with consistent signs, find an unknown current from the others, and apply the same balance to any closed boundary.

## Key ideas

- Kirchhoff's current law states that at any node, at every instant, the total current flowing in equals the total current flowing out.
- The law holds because charge is conserved and a node cannot store charge; any imbalance would raise the node's voltage and quickly correct itself.
- A node includes all the plain wire joined to a connection point, so two points linked by a bare wire count as one node.
- With entering currents counted positive and leaving currents negative, the currents at a node add to zero, and a negative answer means the current flows opposite to the guessed arrow.
- The same balance applies to any closed boundary, which is how a ground-fault circuit interrupter detects a few milliamps leaking out of a circuit by another path.
