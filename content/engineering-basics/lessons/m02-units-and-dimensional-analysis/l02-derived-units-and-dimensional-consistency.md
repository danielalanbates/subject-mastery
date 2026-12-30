# Derived Units and Dimensional Consistency

Structural engineers who work in metric units write the strength of steel and concrete in megapascals, and they rely on a handy fact: one megapascal is exactly one newton per square millimeter. A steel with a yield strength of two hundred fifty megapascals carries two hundred fifty newtons on every square millimeter of its cross-section before it starts to give. Why is that equality exact, and what are newtons and pascals made of in the first place?

They are derived units, built by multiplying and dividing base units. Once you can take any derived unit apart into meters, kilograms and seconds, you can check a formula, convert without a table, and catch errors before they reach a drawing.

Start with force. Newton's second law says force equals mass times acceleration. Acceleration is a change of velocity each second, so its unit is meters per second, per second, which is meters per second squared. A force is therefore measured in kilogram meters per second squared. That combination is used so often that it has its own name, the newton. One newton gives a one-kilogram mass an acceleration of one meter per second squared.

Pressure, and the internal stress in a material, is force spread over area: newtons per square meter. That combination is named the pascal. Taken all the way down, a pascal is a kilogram per meter per second squared. A pascal is small, roughly the pressure of a sheet of paper lying flat on a table, which is why engineers mostly speak of kilopascals and megapascals.

Work and energy are force times distance: newton meters, named the joule. In base units a joule is a kilogram meter squared per second squared. Power is energy per second, joules per second, named the watt.

Now the megapascal fact. A square meter is a thousand millimeters by a thousand millimeters, which is a million square millimeters. So one newton on each square millimeter is a million newtons on each square meter, a million pascals, one megapascal. The equality is exact because the prefix mega, a million, exactly matches the million square millimeters in a square meter.

Here is a worked case from everyday building design. A steel column carries four hundred kilonewtons down to a concrete footing. It stands on a steel base plate four hundred millimeters square. What pressure does the plate put on the concrete?

Step one, decide the unit of the answer before computing. Force divided by area gives newtons per square meter, which is pascals.

Step two, find the area in square meters. Four hundred millimeters is zero point four meters, and zero point four times zero point four is zero point one six square meters.

Step three, divide. Four hundred thousand newtons divided by zero point one six square meters is two million five hundred thousand pascals, two point five megapascals.

Step four, check by the other route. In millimeters the plate covers four hundred times four hundred, one hundred sixty thousand square millimeters. Four hundred thousand newtons over one hundred sixty thousand square millimeters is two point five newtons per square millimeter, which is two point five megapascals. Two routes, one answer.

Step five, compare. Concrete used in footings typically has a compressive strength of twenty to forty megapascals, so two point five is a modest fraction. The real bearing check follows the governing code, which allows only part of the concrete's strength and accounts for how stiff the plate is, and a qualified engineer makes it. The units have already shown the scale.

Here is the usual mistake. Loads are often stated as masses, a forty-metric-ton machine or a two-thousand-kilogram tank, because that is how things are weighed. Divide forty thousand kilograms by zero point one six square meters and you get two hundred fifty thousand kilograms per square meter. That is not a pressure. Its unit is mass over area, and no conversion turns it into pascals. To get a force you must multiply the mass by the acceleration of gravity, about nine point eight one meters per second squared, which gives about three hundred ninety-two kilonewtons and about two point four five megapascals. Forget that step and the answer is wrong by a factor of nearly ten, and the unit on the result is the only alarm.

The general rule is called dimensional consistency. Every term added to another, and the two sides of every equation, must reduce to the same combination of base units. Meters can be added to meters, never to seconds. A formula whose sides reduce to different base units is wrong, however plausible its numbers look.

Now a check. A compressed air tank holds half a cubic meter of air at a pressure of one megapascal above the atmosphere. Multiply the pressure by the volume. What kind of quantity is the result, and what is its size? Answer before going on. A pascal is a newton per square meter, and a cubic meter divided by a square meter leaves one meter, so pascals times cubic meters are newton meters, which are joules. The product is energy: one million times one half, five hundred thousand joules. That product sets the scale of the energy a pressurized gas can release if its vessel fails, which is one reason pressure vessels are designed and inspected under their own strict codes.

You can now take newtons, pascals, joules and watts apart into base units, explain why a megapascal equals a newton per square millimeter, and use the unit of a result as a check on how it was computed.

## Key ideas
- A newton is a kilogram meter per second squared, a pascal is a newton per square meter, a joule is a newton meter, and a watt is a joule per second.
- One megapascal is exactly one newton per square millimeter, because a square meter contains exactly a million square millimeters.
- Four hundred kilonewtons on a plate four hundred millimeters square gives two point five megapascals, by either the square-meter route or the square-millimeter route.
- A load given as a mass must be multiplied by about nine point eight one meters per second squared to become a force, and mass over area is never a pressure.
- Dimensional consistency requires every added term and both sides of every equation to reduce to the same base units, so pressure times volume must be an energy.
