# Analyzing Multi-Loop Circuit Networks

With a car's engine running, the alternator and the battery are both connected to the headlights. Is the battery helping to light them, or is the alternator charging the battery while it also runs the lights? Neither of the methods so far can say. With two sources there is no single equivalent resistance to collapse, and with three branches there is no single loop to walk. The answer needs several equations solved together, and building those equations from Kirchhoff's two laws is the method of this lesson.

Take a stand-in circuit with small numbers. A ten-volt supply with one ohm of internal resistance, and a six-volt rechargeable battery with two ohms of internal resistance, are both connected across an eight-ohm load. All three branches run between the same two nodes, a top node and a bottom node. Each branch carries its own current, so there are three unknowns: the supply current, the battery current and the load current.

Step one: give each branch current a name and a guessed arrow. Draw the supply current and the battery current flowing up into the top node, and the load current flowing down out of it. The guesses need not be right; a negative answer will simply reverse an arrow.

Step two: write the current law at the nodes. At the top node, the supply current plus the battery current equals the load current. The bottom node gives the same statement in reverse, so it adds no new information. The general rule is to write the current law at every node but one.

Step three: write the voltage law around loops. How many? The count of independent loops is the number of branches minus the number of nodes plus one, here three minus two plus one, which is two. For a circuit drawn flat on a page, that matches a simple picture: one loop for each window, the open space enclosed by wires. The left window holds the supply and the load. Walking it in the direction of the arrows, the supply gives a rise of ten, its internal resistance a drop of one times the supply current, and the load a drop of eight times the load current. So ten minus the supply current minus eight times the load current equals zero. The right window holds the battery and the load. Six minus two times the battery current minus eight times the load current equals zero.

Before solving, make a prediction. Is the six-volt battery delivering current to the load, or receiving it? Commit to an answer.

Step four: solve the three equations together. Substitution works well with small systems. The left loop gives the supply current as ten minus eight times the load current. The right loop gives the battery current as three minus four times the load current, after dividing through by two. Put both into the node equation: ten minus eight times the load current, plus three minus four times the load current, equals the load current. That says thirteen equals thirteen times the load current, so the load current is one ampere. Then the supply current is ten minus eight, two amperes, and the battery current is three minus four, minus one ampere.

The minus sign is the answer to the prediction. The battery current flows opposite to its arrow, one ampere down into the battery's positive terminal. The battery is not helping the load. The supply is driving two amperes into the top node, one ampere through the load and one ampere into the battery, charging it.

Check it. The load's voltage is one ampere times eight ohms, eight volts. Along the supply branch, ten volts minus two amperes times one ohm also gives eight volts. Along the battery branch, charging current raises the terminal voltage above the battery's own six volts: six plus one ampere times two ohms is eight volts. All three branches agree on the voltage between the two nodes, as the voltage law requires. The outer loop, running through the supply and the battery, offers one more check: ten, minus two across the supply's resistance, minus two across the battery's resistance, minus six across the battery, comes to zero.

The usual mistake is writing too many equations and believing they are all new. The outer loop is true, but it is the sum of the two window loops, so it carries no fresh information. The bottom node's equation repeats the top node's. Students who use them in place of independent equations end up short of information, and the system will not solve. Count first: nodes minus one current equations, and one voltage equation per window.

There is a shortcut called the mesh current method. Instead of a current for each branch, assign one current circulating around each window, and let a shared branch carry the difference of the two circulating currents. The current law is then satisfied automatically, so this circuit needs only two unknowns. Here the left mesh current is two amperes clockwise and the right is one ampere clockwise, and the load between them carries their difference, one ampere.

Back to the car. A running alternator is regulated to a voltage somewhat above the battery's, so it normally plays the part of the ten-volt supply, lighting the headlights and charging the battery at once.

You can now count the unknowns in a multi-loop circuit, write exactly enough independent node and loop equations, solve them by substitution, and read the signs of the answers as directions of real current.

## Key ideas

- A circuit with several sources or loops is solved by naming each branch current, writing Kirchhoff's laws, and solving the resulting equations together.
- The current law is written at every node but one, and the voltage law around as many loops as branches minus nodes plus one, one per window for a flat circuit.
- A ten-volt supply with one ohm and a six-volt battery with two ohms across an eight-ohm load give a supply current of two amperes, one ampere into the battery and one ampere through the load.
- A negative branch current means current flows against its arrow, which here shows the battery being charged rather than supplying the load.
- Extra loops or nodes repeat information, and mesh currents satisfy the current law automatically, so fewer unknowns are needed.
