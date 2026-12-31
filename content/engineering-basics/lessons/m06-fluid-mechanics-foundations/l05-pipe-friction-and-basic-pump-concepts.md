# Pipe Friction and Basic Pump Concepts

Engineers laying a long water line often choose a pipe one size larger than the flow seems to need. The larger pipe costs more to buy and to bury. Why pay extra on the first day for something the water would fit through anyway?

The answer is friction, and the energy a pump must spend every hour for decades to overcome it. To follow it, engineers measure the energy in a liquid as head: a height of liquid column. A pressure divided by the density times gravity gives the height of liquid it could support, as in Fluid Density and Static Pressure. For water, ten meters of head is about ninety-eight kilopascals. Head lets an engineer add lifts, pressures and losses in one unit, meters of water.

Water flowing in a pipe drags against the wall, and the water nearer the center drags against the slower water near the wall. That internal rubbing turns some of the flow's energy into heat, a tiny warming of the water, and the energy shows up as a falling pressure along the pipe. The loss, expressed as head, is described by the Darcy-Weisbach relation. In words, the head lost equals a friction factor, times the pipe's length divided by its diameter, times the velocity squared divided by twice gravity. The friction factor depends on the pipe's roughness and on how turbulent the flow is, and for ordinary turbulent water flow it is typically a few hundredths. Engineers read it, or the loss itself, from charts and tables.

Two features of that relation drive pipe design. First, in turbulent flow the loss rises roughly with the velocity squared, so doubling the flow in a given pipe roughly quadruples the friction loss. Second, for a fixed flow, a wider pipe slows the water. The velocity falls with the square of the diameter, so the velocity squared falls with its fourth power, and the length over diameter term adds one more. The friction loss therefore falls roughly with the fifth power of the diameter. A pipe about a third wider cuts the loss to roughly a quarter.

A pump supplies the head the system needs. It must lift the water through any rise in height, called the static head, and it must make up the friction loss at the design flow. The power it delivers to the water is the pressure rise times the volume flow, the formula met in Detecting Errors Through Dimensional Analysis. The motor must supply more, because pumps and motors waste some energy: the electrical power is the water power divided by the efficiency.

Here is the worked case. A made-up farm must pump fifteen liters of water per second from a river to a tank twenty meters higher, through five hundred meters of pipe. For the pipe first proposed, tables give a friction loss of four meters of head per hundred meters at this flow. Assume a combined pump and motor efficiency of seventy percent.

Step one, the static head is twenty meters.

Step two, the friction head is four meters per hundred times five hundred meters, twenty meters.

Step three, the total head is forty meters, so the pump must raise the pressure by forty times nine point eight one, about three hundred ninety-two kilopascals.

Step four, the water power is three hundred ninety-two kilopascals times fifteen thousandths of a cubic meter per second, about five point nine kilowatts. Divided by seventy percent, the motor draws about eight point four kilowatts.

Step five, try a pipe about a third wider. Its friction loss is roughly a quarter, about five meters. The total head falls to about twenty-five meters, and the motor draws about five point three kilowatts.

The wider pipe saves about three kilowatts for as long as the pump runs. Running all year, that is roughly twenty-seven thousand kilowatt hours, every year the line is in service. That is the answer to the opening question: the extra cost of the pipe is paid once, while the friction is paid continuously.

A pump does not deliver a fixed flow. Its head falls as its flow rises, a relation the maker publishes as a pump curve. The system's own needs, static head plus a friction loss growing with flow squared, form a system curve. The pump settles where the two curves cross, and choosing a pump means making that crossing land at the flow you need.

Here is the usual mistake. People size the pump for the lift alone. A pump chosen for twenty meters of head would meet the forty-meter system curve far below fifteen liters per second, and the farm would get much less water than it planned for. The friction head can equal or exceed the static head on long lines. A second mistake is forgetting efficiency, which leaves the motor too small.

Now a check. In the original pipe, the farm doubles the flow to thirty liters per second. What are the new total head and the motor power? Answer before going on. Friction rises about fourfold, from twenty meters to eighty, so the total head is about one hundred meters. The water power is one hundred times nine point eight one kilopascals times thirty thousandths, about twenty-nine kilowatts, and the motor draws about forty-two kilowatts. Doubling the flow took five times the power, which is why flows are planned before pipes are bought.

You can now express pressure as head, estimate how friction loss changes with flow and diameter, and work out the head and power a pump must supply.

## Key ideas
- Head expresses pressure as a height of liquid, with ten meters of water equal to about ninety-eight kilopascals.
- The Darcy-Weisbach relation gives friction head as a friction factor times length over diameter times velocity squared over twice gravity.
- In turbulent flow friction loss rises roughly with velocity squared, and at fixed flow it falls roughly with the fifth power of diameter.
- A pump must supply static head plus friction head, and the motor power is the pressure rise times flow divided by efficiency.
- Pumping fifteen liters per second up twenty meters through a pipe losing twenty meters needs about eight point four kilowatts at seventy percent efficiency, and a wider pipe cuts it to about five point three.
