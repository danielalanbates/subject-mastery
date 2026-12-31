# Heat Transfer by Conduction and Convection

Air-cooled engines, like those on many motorcycles and light aircraft, are covered in rows of thin metal fins. The fins add weight and cost, and the metal under them already carries heat away from the cylinder well. So why are they there, and why does a car engine of similar power need a water jacket and a radiator instead?

The answer is that heat leaving a hot part makes two journeys in a row, and the slower one decides everything. First it travels through solid metal, by conduction. Then it passes from the metal surface into the moving air, by convection.

Conduction is heat flowing through a material without the material moving. Faster-vibrating atoms jostle their slower neighbors, and in metals free electrons carry energy rapidly as well, which is why metals conduct heat so much better than other solids. The rate is given by Fourier's law: the heat flow equals the material's thermal conductivity, times the area, times the temperature difference, divided by the thickness. Thermal conductivity is measured in watts per meter per kelvin, and typical values span a huge range: copper about four hundred, aluminum about two hundred, steel about fifty, concrete and glass about one, and mineral wool insulation about four hundredths.

Convection is heat carried away by a moving fluid. The thin layer of fluid touching the hot surface warms by conduction, and the flow sweeps that warmed fluid away and brings cooler fluid in. If the flow comes only from warm fluid rising, it is natural convection. If a fan or pump drives it, it is forced convection. Engineers describe the rate with Newton's law of cooling: the heat flow equals a heat transfer coefficient, times the surface area, times the difference between the surface and the fluid temperatures. The coefficient, in watts per square meter per kelvin, bundles up everything about the flow. For still air it is typically only around five to ten; a fan raises it several times; flowing water raises it far more.

It helps to think of each journey as a resistance to heat flow, the temperature difference needed per watt. For conduction the resistance is the thickness divided by the conductivity times the area. For convection it is one divided by the coefficient times the area. Resistances in a row add, and the largest one governs.

Here is the worked case, a made-up power transistor that must shed fifty watts. It sits on a copper spreader five millimeters thick, and the heat enters through a contact area of ten square centimeters, a thousandth of a square meter. The spreader is attached to a finned sink cooled by air.

Step one, find the temperature drop across the copper. Fifty watts times five thousandths of a meter, divided by four hundred times a thousandth, is about six tenths of a degree.

Step two, compare other metals. Aluminum, at half copper's conductivity, would need about one and a quarter degrees. Steel would need about five.

Step three, size the sink for natural convection. Suppose the coefficient is ten and the sink may run forty degrees above the room air. The area needed is fifty divided by ten times forty, an eighth of a square meter, about the area of a square thirty-five centimeters on a side.

Step four, add a fan. Suppose it raises the coefficient to fifty. The area needed falls to fifty divided by fifty times forty, a fortieth of a square meter, a fifth as much.

Step five, compare the two resistances. The copper's is about one eightieth of a degree per watt. The natural-convection surface's is about eight tenths, some sixty-four times larger. The air side controls the temperature almost entirely.

That is why the engine has fins. Conduction through the metal is easy; convection into air is hard, because air's coefficient is small. The only remedies are more area, which fins supply in a compact space, or a higher coefficient, which comes from faster air or a better fluid. A car engine makes the hard step easy with water, whose coefficient is many times air's, then moves the problem to a radiator, which is itself mostly fins.

Here is the usual mistake. Designers try to improve the part that is already good. Swapping an aluminum spreader for copper saves about six tenths of a degree out of a forty-degree rise, while doubling the air-side area would save twenty. Find the largest resistance first and work on it. A related mistake is assuming that a material feels cold because it is colder. A steel rail and a wooden bench in the same shade are at the same temperature; the steel feels colder because its higher conductivity draws heat from your hand faster.

Now a check. The transistor's load doubles to one hundred watts, and the natural-convection sink of an eighth of a square meter stays the same. How hot does the sink run above the room? Answer before going on. One hundred divided by ten times an eighth is eighty degrees, twice the allowed forty. The design needs a fan, a larger sink or a lower power. Real electronic and engine cooling is checked against the maker's temperature limits by testing.

You can now calculate conduction through a solid and convection from a surface, combine them as resistances, and find which one limits a design.

## Key ideas
- Conduction carries heat through a material at a rate equal to conductivity times area times temperature difference divided by thickness.
- Typical conductivities are about four hundred watts per meter per kelvin for copper, fifty for steel, one for concrete and glass, and four hundredths for mineral wool.
- Convection carries heat into a moving fluid at a rate equal to a heat transfer coefficient times area times temperature difference, and the coefficient for still air is small.
- Thermal resistances in a row add, and the largest one controls the temperature, which is usually the convection to air.
- Shedding fifty watts at forty degrees above room air needs about an eighth of a square meter with natural convection and a fifth of that with a fan, which is why air-cooled parts carry fins.
