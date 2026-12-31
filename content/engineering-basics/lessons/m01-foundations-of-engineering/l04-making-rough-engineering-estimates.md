# Making Rough Engineering Estimates

A small wind turbine one meter across, made for a rooftop, is offered as a way to power a house. Should a buyer believe it? An engineer can settle the question in about two minutes, without seeing the product, its blades or its electronics. The trick is not to estimate what this turbine will do. It is to estimate the most that any turbine of that size could possibly do, and compare that ceiling with what the house needs.

That is what a rough engineering estimate is for. It is often called a back-of-the-envelope calculation. You keep the physics that cannot be avoided, round every number boldly, and aim for an answer within a factor of two or three. Then you compare. If the best case the physics allows falls far short of the need, no clever detail can rescue the idea, and you have saved weeks of work. If the best case clears the need easily, the idea deserves a closer look. Only when the two are close does precision start to matter.

Start with the physics. Wind carries energy because moving air has mass. Picture the circle swept by the blades. Each second, a column of air passes through it, as long as the wind speed and as wide as the circle. Its mass is the air's density times the circle's area times the speed. Each kilogram of that air carries kinetic energy of one half times the speed squared. Multiply the two, and the power in the wind is one half times the density times the area times the speed cubed. The speed appears three times: once because faster wind brings more air each second, and twice because each kilogram carries energy that grows with the square of its speed.

No turbine can catch all of that power. If it stopped the air completely, the air would pile up and nothing more would flow through. The best possible fraction is sixteen twenty-sevenths, about fifty-nine percent, a limit published in 1920 and usually named for the German engineer Albert Betz. Real turbines do worse, especially small ones.

Here is the worked case. Assume a fairly windy rooftop averaging five meters per second, which is generous for many houses, and air with a density of one point two kilograms per cubic meter.

Step one, the area. A circle one meter across has a radius of half a meter, so its area is pi times a quarter, about zero point seven nine square meters.

Step two, the mass of air each second. One point two times zero point seven nine times five gives about four point seven kilograms per second.

Step three, the power in that air. Half of five squared is twelve and a half joules per kilogram, and four point seven kilograms each second times twelve and a half joules is about fifty-nine watts.

Step four, the ceiling. Fifty-nine percent of fifty-nine watts is about thirty-five watts. That is the most any one-meter turbine could deliver in that wind.

Step five, the need. An average American home uses roughly ten thousand kilowatt hours of electricity a year. A kilowatt hour is a thousand watts for one hour, and a year has about eight thousand seven hundred sixty hours, so the home draws a little over a thousand watts on average, day and night.

Step six, compare. Thirty-five watts against about a thousand watts is a shortfall of roughly thirty times. The idea fails by more than an order of magnitude, a factor of ten, so no improvement in blades or electronics can save it. The turbine might trickle-charge a battery for a light. It cannot run the house.

Could gusts change the verdict? Because power goes with the cube of speed, a gusty wind delivers more power than its average speed suggests, typically about twice as much for the usual spread of wind speeds. Twice thirty-five watts is still a fifteenth of the need. A rough estimate earns its keep by surviving honest corrections like that one.

Here is the usual mistake. People estimate with the number on the box. Small turbines are often rated at a strong wind, perhaps twelve meters per second. Because power goes with the cube of speed, twelve meters per second gives about fourteen times the power of five, so a rating at that speed can look ample while describing weather the roof rarely sees. The cure is to do the estimate from physics and typical conditions, and treat ratings as claims to be checked.

A second mistake is to spend effort on the wrong digits. Whether the air density is one point one or one point three changes the answer by a few percent. The cube of the wind speed changes it by factors. Find the number that dominates and be careful with that one.

Now a check. Suppose the same rooftop gets a turbine two meters across. Without redoing everything, what is the new ceiling, and does it change the verdict? Answer before going on. Doubling the diameter quadruples the area, so the ceiling rises about four times, to roughly one hundred forty watts. That is still only about an eighth of the home's average need, so the verdict stands, though the larger machine might be worth a closer look for a cabin with small loads.

You can now set a physical ceiling on an idea, round boldly without losing the physics, and judge plausibility by comparing the ceiling with the need.

## Key ideas
- A rough engineering estimate keeps the unavoidable physics, rounds boldly, and compares the best case the physics allows with what the design must deliver.
- The power carried by wind through a circle is one half times the air density times the area times the speed cubed, because faster air brings more mass and more energy per kilogram.
- No turbine can capture more than sixteen twenty-sevenths of that power, about fifty-nine percent, the limit named for Albert Betz.
- A one-meter turbine in a five meters per second wind can deliver at most about thirty-five watts, roughly a thirtieth of the thousand or so watts an average American home uses.
- When the ceiling falls short by more than a factor of ten, no detail can rescue the idea, and only close comparisons call for precise analysis.
