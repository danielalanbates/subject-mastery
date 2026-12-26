# Analyzing a Single-Loop Circuit

Load a three-cell flashlight with one cell turned backward and the bulb still lights, but only faintly. How faint, exactly, and what is happening inside the cell that faces the wrong way? A single loop like this can be solved completely by a fixed procedure built from Kirchhoff's voltage law and Ohm's law.

First, one new idea about real cells. A real cell behaves like an ideal source of fixed voltage in series with a small resistance inside the cell itself, called its internal resistance. When current flows, some voltage is lost across that internal resistance, so the voltage at the cell's terminals falls below its rated value. For this lesson, suppose each flashlight cell is rated at one and a half volts with an internal resistance of half an ohm. Treat the bulb as a fixed three-ohm resistor, remembering that a real filament's resistance changes as it heats.

Here is the procedure, in five steps. Step one: mark one assumed direction for the current. A single loop has only one current, the same at every point, because charge cannot pile up anywhere along the path. Step two: using that assumed direction, mark each resistor's polarity, with the plus sign at the end where current enters. Step three: walk once around the loop in the direction of the assumed current. Write each source as a rise or a drop according to which terminal you meet first, and write each resistor as a drop equal to the current times its resistance. Step four: set the sum to zero, as the voltage law demands, and solve for the current. Step five: find each voltage from Ohm's law and check the result.

Start with the flashlight loaded correctly. Walking with the current, you cross each of the three cells from minus to plus, a rise of one and a half volts each, four and a half volts in all. You pass three internal resistances of half an ohm and the three-ohm bulb, a total of four and a half ohms, each a drop of the current times its resistance. The equation reads four and a half minus four and a half times the current equals zero, so the current is one ampere. The bulb drops three volts. Each internal resistance drops half a volt, so each cell delivers only one volt at its terminals while the current flows.

Check the answer two ways. Around the loop, the bulb's three volts plus the internal resistances' one and a half equal the cells' four and a half, so the voltage law balances. For energy, the cells supply four and a half volts times one ampere, which is four and a half watts. The bulb dissipates three watts, and the internal resistances turn the remaining one and a half watts into heat inside the cells. Every watt is accounted for.

Now turn one cell around, and work out the new current before going on. Nothing about the resistances has changed, so the total is still four and a half ohms. Walking the same way, two cells give rises of one and a half volts, but the reversed cell is met at its plus end first, a drop of one and a half. The sources now total one and a half volts. One and a half minus four and a half times the current equals zero, so the current is one third of an ampere. The bulb drops one volt and dissipates one third of a watt, one ninth of its normal power. That is the faint glow.

The reversed cell deserves a closer look. Current enters it at its positive terminal, so the other two cells are driving it backward. It absorbs one and a half volts times one third of an ampere, half a watt, which forces its chemistry to run in a direction it was not built for. That can make a cell heat up or leak, which is why battery holders mark each cell's direction. The energy balance still holds: the two forward cells supply one watt, and the bulb, the reversed cell and the three internal resistances together absorb exactly one watt.

What if you had guessed the current's direction the other way? The same procedure gives minus one third of an ampere. The size is right, and the minus sign says the current runs opposite to the arrow. You never need to know the direction in advance.

The same loop equation will give any single unknown, not only the current. Suppose a meter showed four tenths of an ampere in the reversed-cell flashlight instead of one third. One and a half volts divided by four tenths of an ampere is three and three quarter ohms in total. Take away the one and a half ohms inside the cells, and the bulb must be two and a quarter ohms, less than three because its filament runs cooler at low current.

The usual mistake is adding source voltages as plain numbers, without regard to which way each faces. Three cells of one and a half volts make four and a half volts only if they all point the same way. Otherwise the opposing cell subtracts. The walk around the loop, with each terminal noted as you meet it, prevents this error automatically.

You can now solve any single loop for its current, every voltage drop and every terminal voltage, including loops with opposing sources and internal resistance, and check the answer with both the voltage law and an energy balance.

## Key ideas

- A single loop has one current, found by walking the loop once, adding each source as a rise or drop and each resistor as current times resistance, and setting the sum to zero.
- A real cell acts like an ideal source in series with an internal resistance, so its terminal voltage falls below its rating whenever current flows.
- Three one-and-a-half-volt cells with half an ohm each, driving a three-ohm bulb, give one ampere, three volts across the bulb and one volt at each cell's terminals.
- Reversing one cell leaves one and a half volts of net source voltage, cutting the current to one third of an ampere and the bulb's power to one ninth.
- A negative answer means the current flows opposite to the assumed direction, and every solution can be checked by both the voltage law and an energy balance.
