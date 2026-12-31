# Fluid Flow and Conservation of Mass

Lift a ceiling tile in an office building and follow the supply duct from the air handler toward the far end of the floor. It starts large and steps down in size after every branch, until the last stretch is a fraction of the first. Larger ducts cost more metal and more ceiling space, so the shrinking saves money. But how does the designer know how small each piece can be?

The rule behind every duct and pipe is conservation of mass. Matter is not created or destroyed in a duct, so in steady flow the mass entering any stretch each second must equal the mass leaving it. If more went in than came out, mass would pile up inside, and in a rigid pipe full of liquid there is nowhere for it to go.

To use that rule, engineers need two measures of flow. The volume flow rate is the volume of fluid passing a section each second, in cubic meters per second. The average velocity is how fast the fluid moves along the conduit, in meters per second. They are linked by the conduit's cross-sectional area. In one second, the fluid that passes a section forms a slug as long as the velocity and as wide as the area, so the volume flow equals the area times the average velocity. The word average matters: fluid drags against the walls and moves fastest in the center, and the average velocity is the one that, times the area, gives the true volume flow.

For a liquid, and for air at the modest speeds and pressures in a building, the density barely changes, so conserving mass means conserving volume. Two results follow. Along a single pipe or duct, area times velocity stays the same: where the area shrinks, the velocity rises in proportion. And at a junction, the volume flow coming in equals the total going out, which is called a mass balance.

Here is the worked case, a made-up office supply duct. The air handler sends one point two cubic meters of air per second into a main duct sixty centimeters wide and forty centimeters high. To keep noise and friction down, the designer limits the air velocity to five meters per second everywhere.

Step one, check the main duct. Its area is six tenths times four tenths, twenty-four hundredths of a square meter. One point two divided by twenty-four hundredths is five meters per second, right at the limit.

Step two, a branch takes four tenths of a cubic meter per second to the first group of offices. By the mass balance, one point two minus four tenths, eight tenths of a cubic meter per second, must continue.

Step three, size the next stretch. At five meters per second, eight tenths of a cubic meter per second needs an area of eight tenths divided by five, sixteen hundredths of a square meter. Keeping the forty-centimeter height, the duct can narrow to forty centimeters wide.

Step four, another branch takes four tenths more, leaving four tenths. That needs eight hundredths of a square meter, a duct twenty centimeters wide. The duct has stepped down from sixty centimeters to forty to twenty, which is the pattern above the ceiling tiles.

Step five, find the mass flow at the start. Air near room conditions has a density of about one point two kilograms per cubic meter, so one point two cubic meters per second carry about one point four four kilograms per second.

That last step matters when the density does change. Suppose the air passes through a heating coil and warms from fifteen to forty-five degrees Celsius, which is from about two hundred eighty-eight to three hundred eighteen kelvins. At the same pressure its density falls in proportion to the absolute temperature, so the same mass flow now occupies about ten percent more volume each second. The mass flow is conserved, but the volume flow is not, and a duct after the coil must be sized for the warmer, larger volume. For gases, always balance mass.

Here is the usual mistake. People think a narrower pipe carries less flow, picturing a pinched hose. Continuity says the opposite at a given flow: whatever goes into a narrower section comes out of it, only faster. A pinch can reduce the flow in a real system, but for a different reason. The faster water loses more energy to friction, and the pump or fan may then be unable to push as much through. That is a question of energy, not of mass, and it belongs to Pipe Friction and Basic Pump Concepts.

Now a check. A pipe with an inside area of two thousandths of a square meter carries water at one and a half meters per second into an empty six-hundred-liter tank. How long does the tank take to fill? Answer before going on. The volume flow is two thousandths times one and a half, three thousandths of a cubic meter per second, which is three liters per second. Six hundred liters at three liters per second take two hundred seconds, a little over three minutes.

You can now relate flow rate, area and velocity, apply a mass balance at a junction, and size a duct or pipe to a velocity limit.

## Key ideas
- In steady flow, the mass entering any stretch of a conduit each second equals the mass leaving it.
- Volume flow rate equals cross-sectional area times average velocity, where the average accounts for slower flow near the walls.
- For liquids and low-speed air, area times velocity stays constant along a conduit, and inflow equals total outflow at a junction.
- Holding a five meter per second limit, a duct carrying one point two cubic meters per second steps down from twenty-four to sixteen to eight hundredths of a square meter as branches take flow away.
- For gases whose temperature or pressure changes, mass flow is conserved but volume flow is not, so air warmed from two hundred eighty-eight to three hundred eighteen kelvins needs about ten percent more volume.
