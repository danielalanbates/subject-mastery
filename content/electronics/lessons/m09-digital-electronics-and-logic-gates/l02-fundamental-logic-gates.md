# Fundamental Logic Gates

A large hydraulic press in a factory will not make its stroke when the operator presses one button. It waits until two buttons, mounted well apart, are both held down, so that neither hand can be under the ram when it falls. The press is making a decision about two signals, and the decision has a precise form: this one and that one. Three such forms, and, or and not, are enough to describe every decision a digital circuit makes. How can three tiny rules carry that much weight, and how are they built?

The mathematics came first. In 1854 the English mathematician George Boole published an algebra for statements that are either true or false. In 1937 Claude Shannon showed, in his master's thesis, that circuits of switches and relays obey exactly that algebra, with a closed switch or a high voltage standing for true. Circuits could then be designed on paper before anyone built them.

A circuit that carries out one of these rules is called a logic gate. To keep the names clear when spoken, this course writes them with a capital letter: the And gate, the Or gate and the Not gate. Each is described by a truth table, which lists every possible combination of inputs together with the output each one produces. A gate with two inputs, each zero or one, has four combinations.

The And gate outputs one only when all its inputs are one. Zero and zero give zero, zero and one give zero, one and zero give zero, and only one and one give one. To see why the rule is natural, put two switches in series between a battery and a lamp. Current reaches the lamp only if the first switch and the second switch are both closed. The press controller makes an And decision.

The Or gate outputs one when at least one input is one. Zero and zero give zero, and every other combination gives one. Put two switches in parallel instead, and closing either one, or both, lights the lamp. A car's dome light that comes on when any door opens follows the Or rule.

The Not gate has one input and reverses it: zero in gives one out, and one in gives zero out. It is also called an inverter, and you already know how to build one. Take the transistor switch from the transistor module, connect a resistor from its collector to the positive supply, and take the output at the collector. A high input drives the transistor into saturation, which pulls the output down near ground. A low input leaves it in cutoff, and the resistor pulls the output up to the supply. A single transistor switch inverts by its nature.

Real chips build gates from pairs of complementary MOSFETs, the field-effect transistors from that same module. In each pair one transistor links the output to the supply and the other links it to ground, and the input turns one on as it turns the other off. In a steady state there is no path straight from supply to ground, so a gate draws almost no current except while it switches.

Now a worked case with all three gates. A garden irrigation valve should open when the soil is dry and it is not raining, or whenever someone presses a manual override. Each sensor gives one for yes. The rain signal goes through a Not gate. Its output and the dry signal feed an And gate. The And output and the override feed an Or gate, whose output drives the valve. Take dry soil, rain falling and no override. Step one: the Not gate turns the rain signal's one into zero. Step two: the And gate sees one and zero, so it outputs zero. Step three: the Or gate sees zero and zero, so the valve stays shut, which is right, since watering in the rain wastes water. Now take dry soil, no rain and no override. The Not gate outputs one, the And gate sees one and one and outputs one, and the Or gate passes that one to open the valve.

Now a check. The soil is wet, it is not raining, and someone presses the override. Does the valve open? Answer before going on. The Not gate outputs one, but the And gate sees zero from the soil sensor, so it outputs zero. The Or gate sees zero and one, and outputs one. The valve opens, because the override alone is enough.

The usual mistake is with the Or gate. In everyday speech, tea or coffee often means one or the other but not both. The Or gate means at least one, so one and one gives one. The stricter version, true when exactly one input is one, is a separate gate in the next lesson, and confusing the two is a common source of design errors.

Gates can have more than two inputs. A three-input And gate gives one in only one of its eight combinations, when all three inputs are one. A four-input Or gate gives zero in only one of its sixteen, when all four are zero. Every added input doubles the number of rows in the truth table, because each earlier combination now appears once with the new input at zero and once with it at one. The irrigation controller, with three inputs, has eight rows to check.

You can now write the truth table of an And, Or or Not gate, explain each one by switches or transistors, and trace a network of gates through any set of inputs.

## Key ideas

- An And gate outputs one only when every input is one, which matches switches in series.
- An Or gate outputs one when at least one input is one, including when all are one, which matches switches in parallel.
- A Not gate reverses its single input, which is what a transistor switch with a resistor to the supply does naturally.
- A truth table lists every input combination, and each added input doubles the number of rows, so three inputs give eight rows.
- Gates combine into networks, such as a Not and an And feeding an Or, that can make any precisely stated true or false decision.
- George Boole published the algebra of true and false in 1854, and Claude Shannon showed in 1937 that switching circuits follow it.
