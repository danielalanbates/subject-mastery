# Fundamental Logic Gates

A car's seatbelt reminder makes a simple decision. It chimes when the ignition is on and the driver's belt is not fastened. A porch light turns on when a motion sensor detects someone or a button is pressed. Decisions like these, built from the words and, or, and not, are the raw material of every digital device. In electronics, the circuits that make them are called logic gates.

The mathematics behind gates is older than electronics. In 1854, the English mathematician George Boole published a system for reasoning with statements that are either true or false, using operations he treated like algebra. For decades it was a curiosity of logic. Then, in 1937, the American engineer Claude Shannon showed in his master's thesis that networks of switches and relays obey exactly the same rules. True could be a closed switch or a high voltage; false could be an open switch or a low voltage. That insight made it possible to design computers on paper with algebra before building them.

There are three fundamental gates. To keep them clear when spoken, this lesson names them with a capital letter: the And gate, the Or gate, and the Not gate. Each is described by a truth table, a list of every possible combination of inputs and the output that each produces. With two inputs, each either zero or one, there are four combinations to check.

The And gate produces a one only when all of its inputs are one. With two inputs, zero and zero gives zero, zero and one gives zero, one and zero gives zero, and only one and one gives one. You can picture it as two switches in series between a battery and a lamp. Current reaches the lamp only if the first switch and the second switch are both closed. The seatbelt chime is an And decision: ignition on, and belt unfastened.

The Or gate produces a one when at least one input is one. Zero and zero gives zero, and every other combination, zero and one, one and zero, or one and one, gives one. Picture two switches in parallel feeding a lamp. Closing either switch, or both, lights the lamp. A car's interior light that turns on when any door opens is an Or decision. Notice that this Or includes the case where both inputs are one. Everyday speech sometimes uses or to mean one or the other but not both; that stricter version is a different gate we will meet next lesson.

The Not gate has a single input and simply flips it. A zero in gives a one out, and a one in gives a zero out. It is also called an inverter. You have already met the parts for one. Take the transistor switch from the module on transistors and put a resistor from its output to the positive supply: a high input turns the transistor on, which pulls the output low, while a low input leaves the transistor off and lets the resistor pull the output high. Inversion is the natural behavior of a single transistor switch.

Gates are not limited to two inputs. A three-input And gate outputs one only when all three inputs are one, which happens in just one of its eight possible combinations. A four-input Or gate outputs zero only when all four inputs are zero. In general, a gate with some number of inputs has two raised to that number of combinations, so a truth table with four inputs has sixteen rows.

Gates combine naturally. The seatbelt reminder needs the ignition signal and the inverse of the belt signal, so it is a Not gate feeding one input of an And gate. A burglar alarm might sound when the system is armed and any one of three doors is open: an Or gate collects the doors, and an And gate combines that result with the armed signal. Any decision that can be stated precisely in terms of true and false, no matter how complicated, can be built from these three gates. Engineers simplify such combinations with Boolean algebra, using rules such as the fact that anything combined with zero through an And gate gives zero, and anything combined with one through an Or gate gives one.

How are real gates built? Modern chips use pairs of complementary field-effect transistors. In each pair, one kind of transistor connects the output toward the positive supply and the other kind connects it toward ground, and the input turns one on while turning the other off. In a steady state, one path is always open, so almost no current flows except during the brief moment of switching. That is why a processor with billions of transistors can run from a small battery. Interestingly, the simplest gates to build this way are inverted ones, which is a hint about why the next lesson's gates matter so much.

Gates also come as small, inexpensive chips for hobby and repair work. A typical package has fourteen pins and holds four separate two-input gates, plus two pins for power and ground. Like every chip, it needs a small capacitor, often one tenth of a microfarad, connected across its power pins close to the chip to absorb the sudden gulps of current that switching causes.

These three gates, And, Or, and Not, are the alphabet of digital logic. Next, we put them together into networks that make richer decisions.

## Key ideas

- Logic gates make decisions on signals that are either zero or one, following rules first written down by George Boole and connected to switching circuits by Claude Shannon.
- An And gate outputs one only when every input is one, like switches in series.
- An Or gate outputs one when at least one input is one, like switches in parallel.
- A Not gate, or inverter, flips its single input, which is what a single transistor switch naturally does.
- A gate with some number of inputs has two raised to that number of input combinations, and any precisely stated true or false decision can be built from these gates.
