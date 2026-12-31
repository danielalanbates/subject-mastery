# Resistance and Ohm's Law

On a long, low-voltage cable run, the cable an engineer must buy is often several sizes thicker than one that would merely stay cool. The thinner cable would carry the current without overheating, yet the motor at the far end would start sluggishly, or the electronics would reset whenever the load came on. The reason is resistance, and the tool for handling it is Ohm's law.

Resistance is a conductor's opposition to current, measured in ohms. When a voltage is applied along a wire, the free electrons drift, and they keep losing the energy they gain by scattering off the vibrating, imperfect lattice of the metal. In metals, the steady drift speed is proportional to the push, so the current is proportional to the voltage. Ohm's law states that proportion. The voltage across a conductor equals the current through it times its resistance. One ohm passes one ampere when one volt is applied. Knowing any two of the three gives the third.

Ohm's law describes metals and the parts called resistors very well at a steady temperature, but it is not universal. A diode passes current freely one way and almost not at all the other, and a lamp filament's resistance climbs steeply as it heats. Devices that follow the law are called ohmic. For cable design, copper is ohmic enough.

A wire's resistance comes from three things. It grows in proportion to length, because the charge must push through more metal. It falls in proportion to cross-sectional area, because a thicker wire offers more paths side by side. And it depends on the material, through a property called resistivity, measured in ohm meters. The resistance equals the resistivity times the length, divided by the area. Copper's resistivity is about one point seven times ten to the minus eighth ohm meters, which is why it fills most wiring.

Now the engineering use. Every ampere flowing through a cable's resistance takes some voltage with it, so the load at the far end receives less than the source supplies. That loss is called voltage drop. Designers set a limit on it, often a few percent of the supply, chosen so the load works properly. On short runs at household voltage, the limit rarely bites. On long runs at low voltage, it usually decides the cable.

Here is the worked case. A made-up twenty-four-volt pump draws ten amperes and sits thirty meters from its battery. The designer allows three percent voltage drop.

Step one, the allowed drop. Three percent of twenty-four volts is seventy-two hundredths of a volt.

Step two, the allowed resistance. By Ohm's law, resistance is voltage divided by current: seventy-two hundredths of a volt divided by ten amperes is seventy-two thousandths of an ohm.

Step three, the length. The current flows out along one conductor and back along the other, so the path is sixty meters, not thirty.

Step four, the area. Rearranging, the area is resistivity times length divided by resistance. One point seven times ten to the minus eighth, times sixty, divided by seventy-two thousandths, is about fourteen millionths of a square meter, fourteen square millimeters.

Step five, the choice. Standard metric cable sizes step from ten to sixteen square millimeters, so the designer takes sixteen. Its resistance over sixty meters is about sixty-four thousandths of an ohm, and the drop at ten amperes is about sixty-four hundredths of a volt, under three percent. The heat in the whole cable is the current times the drop, about six watts spread over sixty meters, roughly a tenth of a watt per meter. Heating would never have demanded so thick a cable. Voltage drop did.

Here is the usual mistake. People use the one-way distance. With thirty meters instead of sixty, the arithmetic asks for about seven square millimeters, and the designer might pick ten. Over the real sixty-meter loop, ten square millimeters has about a tenth of an ohm, so the drop at ten amperes is about one volt, more than four percent. The pump runs short of voltage, and at start-up, when it draws several times its running current, the drop is several times worse.

Now a check. The same pump power is available as a forty-eight-volt model, which draws five amperes. Keeping the three percent limit and the same route, how does the cable size change? Answer before going on. The allowed drop doubles to one point four four volts, and the current halves, so the allowed resistance is one point four four divided by five, about two hundred eighty-eight thousandths of an ohm, four times as much. The required area falls to a quarter, about three and a half square millimeters. Doubling the voltage cut the copper fourfold, which is why long low-voltage systems are often moved to a higher voltage.

Two cautions belong with any cable calculation. Copper's resistance rises as it warms, by roughly four tenths of a percent per degree, so a hot cable drops more than a cold one. And voltage drop is only one test. The cable must also be rated for its current where it is installed, which the electrical code sets out. Real installations follow the local electrical code and are done or inspected by a licensed electrician, and household and higher voltages can kill.

You can now apply Ohm's law in all three forms, find a wire's resistance from its material and size, and choose a cable by voltage drop as well as by heating.

## Key ideas
- Ohm's law says the voltage across a conductor equals the current times its resistance, and it holds well for metals at steady temperature but not for diodes or filaments.
- A wire's resistance equals the resistivity times the length divided by the cross-sectional area, with copper about one point seven times ten to the minus eighth ohm meters.
- Voltage drop in a cable is the current times the resistance of the full out-and-back path, and on long low-voltage runs it usually sets the cable size.
- A twenty-four-volt, ten-ampere load thirty meters away needs about fourteen square millimeters of copper to keep the drop within three percent.
- Doubling the system voltage for the same power halves the current and allows four times the resistance, cutting the copper needed to a quarter.
