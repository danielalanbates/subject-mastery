# Direct Current Circuit Basics

A made-up off-grid cabin feeds its inverter from a battery bank through two identical cables run side by side, because one cable of the needed size was hard to bend into the cabinet. After a winter of heavy use, the insulation on one cable is browned and brittle while the other looks new. The only difference between them is that the browned one is a meter shorter. Why should a shorter cable suffer more?

The answer takes two rules and two ways of connecting parts. The rules were set out by the German physicist Gustav Kirchhoff in 1845. Kirchhoff's current law says that the current flowing into any junction equals the current flowing out. It is conservation of charge: charge cannot pile up at a point or vanish from it. Kirchhoff's voltage law says that around any closed loop, the voltage rises equal the voltage drops. It is conservation of energy: a coulomb that goes once around a loop and returns to where it started must end with the energy it began with.

In a series connection, parts are joined end to end, so there is only one path. By the current law, the same current flows through every part. By the voltage law, the drops across the parts add up to the source voltage, so the total resistance is the sum of the resistances. A battery driving direct current, which flows steadily one way, through a load and its cables is a series loop: the load receives the battery voltage minus the drops in the cable going out and the cable coming back.

In a parallel connection, parts are joined across the same two points. Both ends of every branch are tied together, so every branch has the same voltage across it. The current law then says the branch currents add up to the total. Because each branch has the same voltage, Ohm's law gives each branch a current equal to that voltage divided by its own resistance. Current divides in inverse proportion to resistance: the lower-resistance branch carries more. The combined resistance of two branches is their product divided by their sum, always less than the smaller one.

Now the cabin. Here is the worked case, with made-up but plausible values. The inverter draws one hundred twenty amperes. The shorter cable, with its lugs and bolted ends, has a resistance of two thousandths of an ohm, and the longer one three thousandths. Each cable, as installed, is rated for seventy amperes.

Step one, the combined resistance. Two times three is six, two plus three is five, so the pair acts like one point two thousandths of an ohm.

Step two, the voltage across the pair. One hundred twenty amperes times one point two thousandths of an ohm is about one hundred forty-four thousandths of a volt. Both cables share this same drop, because both ends are tied together.

Step three, the branch currents. The short cable carries one hundred forty-four thousandths divided by two thousandths, which is seventy-two amperes. The long cable carries one hundred forty-four thousandths divided by three thousandths, forty-eight amperes.

Step four, the checks. By the current law, seventy-two plus forty-eight is one hundred twenty. By the voltage law, go out along one cable and back along the other. Seventy-two amperes times two thousandths is a drop of one hundred forty-four thousandths of a volt, and forty-eight amperes times three thousandths is the same, so the loop sums to zero.

Step five, the consequence. The short cable carries seventy-two amperes against a rating of seventy. Heat in a cable grows with the current squared, so compared with an even split of sixty amperes each, it makes seventy-two over sixty, squared, about one point four four times the heat. That is the browned insulation. Cut to equal length, each cable would carry sixty amperes, comfortably inside its rating.

This is why wiring codes, the United States National Electrical Code among them, require cables run in parallel to match in length, material and size, so that they share the current evenly.

Here is the usual mistake. People assume that identical-looking parallel paths share current equally, or they guess that the longer, harder path carries more because it must work harder. Parallel branches share voltage, not current. The current goes in inverse proportion to resistance, so even a small difference in length, a corroded lug or a loose bolt shifts current toward the easier path.

Now a check. Two cables in parallel carry ninety amperes in total. One has a resistance of two thousandths of an ohm and the other four thousandths. How much does each carry? Answer before going on. The combined resistance is eight over six, about one point three three thousandths of an ohm, so the shared drop is ninety times that, twelve hundredths of a volt. The first cable carries twelve hundredths divided by two thousandths, sixty amperes, and the second thirty. The cable with half the resistance carries twice the current.

Buildings wire outlets in parallel for the same reason: each appliance sees the full supply voltage, and their currents add in the cable back to the panel. Wiring at household voltage follows the local electrical code and is done or inspected by a licensed electrician, because those voltages can kill.

You can now apply Kirchhoff's two laws to series and parallel connections, find how current divides between parallel paths, and judge when an uneven split will overload one of them.

## Key ideas
- Kirchhoff's current law, from conservation of charge, says current into a junction equals current out, and his voltage law, from conservation of energy, says drops around a loop equal rises.
- In series the same current flows through every part and resistances add, so a load receives the source voltage minus the drops along the way.
- In parallel every branch has the same voltage, the currents add, and current divides in inverse proportion to branch resistance.
- Two parallel cables of two and three thousandths of an ohm carrying one hundred twenty amperes split it seventy-two and forty-eight, overloading the shorter one.
- Parallel conductors must match in length, material and size, because small differences in resistance shift current toward the easier path.
