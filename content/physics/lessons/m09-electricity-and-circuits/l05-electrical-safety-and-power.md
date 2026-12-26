# Electrical Safety and Power

In its 2023 edition, the National Electrical Code, the model code adopted across most of the United States, requires a new kitchen to have at least two twenty-ampere circuits feeding the countertop outlets. It also ties each circuit's breaker to the thickness of its wire: copper wire of the common size called fourteen gauge may be protected by no more than fifteen amperes, and the thicker twelve gauge by no more than twenty. Why should a rule book care about the thickness of wires hidden in walls, and what is a breaker actually protecting?

The answer starts with power. The lesson on nonconservative forces and power defined power as the rate of energy transfer, in watts, and the kilowatt-hour as an amount of energy. In a circuit, power follows from two earlier ideas. Voltage is energy per coulomb, and current is coulombs per second. Multiply them and the coulombs cancel, leaving joules per second. So the electrical power delivered to a device equals the current through it times the voltage across it.

For anything with resistance, Ohm's law turns this into two other forms. Replace the voltage with current times resistance, and the power equals the current squared times the resistance. Replace the current with voltage divided by resistance, and the power equals the voltage squared divided by the resistance. Heating by current in a resistance is called Joule heating, after the James Joule whose paddles warmed water. Wanted in a kettle, it is waste in the wires feeding it.

Here is a worked case with made-up but typical figures for a North American kitchen, where outlets supply about one hundred twenty volts. A one-thousand-five-hundred-watt kettle and a one-thousand-two-hundred-watt toaster are plugged into the same twenty-ampere circuit, fifteen meters of twelve-gauge copper wire from the panel.

Step one: find each current. The kettle draws one thousand five hundred divided by one hundred twenty, which is twelve and a half amperes. The toaster draws one thousand two hundred divided by one hundred twenty, ten amperes.

Step two: the outlets are in parallel, as in the previous lesson, so the currents add. The circuit carries twenty-two and a half amperes, more than its twenty-ampere rating.

Step three: find the wire's resistance. Twelve-gauge copper has about five point two thousandths of an ohm per meter, and the current travels fifteen meters out and fifteen back. Thirty meters gives about zero point one six ohms.

Step four: find the heat in the wire. The current squared times the resistance is twenty-two and a half squared, about five hundred six, times zero point one six. That is about eighty watts, roughly two and a half watts in every meter.

Step five: double the current. Heat grows with the current squared, so forty-five amperes would put about three hundred twenty watts into the same wire. That is how overloaded wiring damages its insulation and starts fires.

So the breaker protects the wire. A thinner wire has more resistance per meter, so it heats more for the same current and must be cut off sooner. Hence the code's pairing of fifteen amperes with fourteen gauge and twenty with twelve. A fuse does the job with a short metal link that melts when too much current flows, and it must then be replaced. In a circuit breaker, a strip of two bonded metals bends as the current heats it, because one metal expands more than the other, and after a modest overload lasts long enough it releases a spring-loaded switch. That slow response roughly tracks how a wire heats, so the kitchen overload trips the breaker after a while, not instantly. A small electromagnet in the same breaker trips it at once on the surge of hundreds of amperes from a short circuit.

Metal-cased appliances connect their cases to a ground wire. If a loose live wire touches the case, a large current rushes through the low-resistance ground wire and the breaker trips.

Here is the usual mistake: believing that a circuit breaker protects people from electric shock. What harms the body is current through it. About one thousandth of an ampere can be felt. Around ten thousandths can lock the muscles so a person cannot let go. A current on the order of a tenth of an ampere through the chest for about a second, or less for longer, can throw the heart into ventricular fibrillation, a quivering that stops it pumping. A twenty-ampere breaker allows about two hundred times that. Protection for people comes from a ground-fault circuit interrupter. It compares the current going out on one wire with the current coming back on the other, and cuts the power within a fraction of a second when roughly five thousandths of an ampere goes missing. The Electronics course in this library treats shock hazards in more depth.

Now a check. A one-thousand-eight-hundred-watt hair dryer runs on one hundred twenty volts. What current does it draw, and what is the resistance of its heating element while running? Answer before going on.

The current is one thousand eight hundred divided by one hundred twenty, which is fifteen amperes. The resistance is the voltage squared divided by the power, fourteen thousand four hundred divided by one thousand eight hundred, which is eight ohms.

You can now compute electrical power in three forms, add the loads on a circuit, explain why wire size and breaker rating are paired, and say what protects wiring and what protects people.

## Key ideas

- Electrical power equals current times voltage, because voltage is energy per coulomb and current is coulombs per second.
- For a resistance, power also equals current squared times resistance, or voltage squared divided by resistance.
- Heat in a wire grows with the square of the current, so doubling an overload of twenty-two and a half amperes on twelve-gauge wire raises the wire's heating from about eighty watts to about three hundred twenty.
- Fuses and circuit breakers cut off current that would overheat the wiring, so breaker ratings are matched to wire size.
- A breaker does not protect people from shock, since about a tenth of an ampere through the chest can be fatal, while a ground-fault circuit interrupter trips at about five thousandths of an ampere of leakage.
