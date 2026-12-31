# Climate Modeling and Future Projections

In 1967 Syukuro Manabe and Richard Wetherald, at a United States government laboratory, published a calculation for a single column of air, built from the physics of radiation and rising air. It predicted that doubling carbon dioxide would warm the surface by about two point three degrees Celsius and would cool the stratosphere high above. Decades later satellites saw the stratosphere cooling, and in 2021 Manabe shared the Nobel Prize in Physics. How does a computer turn physics into a picture of the year 2100, and why should anyone trust it?

A global climate model divides the atmosphere and ocean into boxes and applies the laws of physics to each one: conservation of mass, of energy and of water, and Newton's laws of motion for moving air and water. At every time step the model computes how sunlight and infrared, as in the lesson on greenhouse physics, heat or cool each box, and how air, water and heat flow between neighbors. Then it repeats, step after step, for centuries of simulated time.

Now the worked case: what it costs to run a model, and what that cost leaves out.

Step one, the columns. Earth's surface is about five hundred ten million square kilometers. Boxes one hundred kilometers on a side give about fifty-one thousand columns.

Step two, the layers. Stack about fifty layers in each column, and the atmosphere alone has about two and a half million boxes.

Step three, the clock. With a time step of twenty minutes, one simulated year takes about twenty-six thousand steps. A century means nearly seven million million box updates, each needing thousands of arithmetic operations, before the ocean is even counted.

Step four, sharpen the picture. Halve the box width to fifty kilometers, and there are four times as many columns. The time step must also be halved, so that moving air does not skip past a whole box in one step. The cost rises about eightfold. Going from one hundred kilometers to one kilometer would multiply it about a million times.

Step five, what falls through the grid. A thunderstorm's updraft is a few kilometers wide, and a low sheet of cloud is shallower still, so a box a hundred kilometers wide cannot contain them. Models represent clouds by parameterization, a rule that estimates the clouds and rain in a box from its average temperature, humidity and winds. Different modeling centers write different rules, and clouds are the main reason their models disagree.

How can a model that cannot say whether it will rain on a given day next month say anything about 2100? Weather forecasting depends on knowing today's atmosphere exactly, and small errors grow until forecasts fail after about two weeks. Climate is the statistics of weather, its averages and extremes over decades. Those statistics are set by the energy flowing in and out, so a model can project them without knowing any particular day.

Models are tested against the past. Started in the nineteenth century and given the real history of greenhouse gases, volcanic eruptions and the sun, they must reproduce the observed warming, including the dips after large eruptions. They are also tested against their own old forecasts. In 2020 Zeke Hausfather and colleagues examined seventeen model projections published between 1970 and 2007. Fourteen matched the warming that followed, once differences between the emissions they assumed and the emissions that happened were taken into account. Dozens of models from around the world now run shared experiments for comparison.

A model cannot know what people will do, so scientists give it scenarios, standard stories of population, economic growth, technology and policy, each with its own path of emissions. The 2021 assessment of the Intergovernmental Panel on Climate Change used five main ones. For the last twenty years of this century, its best estimates of warming run from about one point four degrees in the lowest scenario to about four point four in the highest. In the lowest, carbon dioxide emissions reach net zero around 2050. The middle scenario gives about two point seven. Many researchers now consider the highest scenario unlikely, given how energy has changed. Assessments published in 2025 found that policies then in place pointed to roughly two and a half to nearly three degrees by 2100.

Here is the usual mistake: reading the spread of projections for 2100 as a measure of how unsure the models are. Over the next twenty years, most of the spread comes from natural ups and downs and from differences between models. By the end of the century, a 2009 analysis by Ed Hawkins and Rowan Sutton showed, the largest source of spread in global temperature is the choice of scenario. The biggest unknown is human behavior, not physics.

Now a check. A model cannot tell you whether 1 July 2060 will be rainy in Chicago. Can it still project whether Chicago's summers in the 2060s will average warmer than today's? Answer before going on.

Yes. The particular day depends on the exact state of the atmosphere decades ahead, which no one can know. The average of many summers depends on how much energy the climate system holds, which the scenario sets.

The lowest scenarios also assume that large amounts of carbon dioxide are later drawn back out of the air, a technology whose feasibility the next module weighs. You can now explain how a climate model works, why its resolution forces it to approximate clouds, how models are tested, and why the scenario matters most for the end of the century.

## Key ideas
- A climate model divides air and ocean into boxes, applies conservation of mass, energy and water and the laws of motion, and steps forward in time.
- With boxes one hundred kilometers wide, the atmosphere alone has about two and a half million boxes, and halving the width multiplies the cost about eightfold.
- Clouds are smaller than a box, so models represent them by parameterization, which is the main cause of disagreement between models.
- Climate projections depend on the energy entering and leaving the system rather than on the exact weather today, and fourteen of seventeen past projections matched later warming.
- The 2021 assessment projected about one point four to four point four degrees of warming by late this century depending on the scenario, and by 2100 the scenario dominates the uncertainty.
