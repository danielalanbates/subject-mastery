# Thermal Efficiency and the Second Law

The surface of the tropical ocean is about twenty degrees Celsius warmer than the water a kilometer below it, and there is an almost unlimited amount of both. Engineers have long proposed running heat engines on that difference, a scheme called ocean thermal energy conversion, and small test plants have been built. Yet no large one supplies a grid. The heat is free and endless. What stands in the way?

The obstacle is the second law of thermodynamics. One engineering form of it says that no engine working in a cycle can take in heat from a single source and turn all of it into work. Some heat must always be rejected to something colder.

A heat engine is any device that runs in a repeating cycle, taking in heat from a hot source, doing work, and rejecting the rest to a cold sink. Steam turbines, car engines and ocean plants all fit this pattern. Its thermal efficiency is the net work out divided by the heat taken in. By the first law, from The First Law of Thermodynamics, the work equals the heat in minus the heat rejected, so efficiency would be one hundred percent only if nothing were rejected.

Why must something be rejected? The reason is entropy, a property that measures how spread out a system's energy is. When heat flows into a body at some absolute temperature, it carries entropy equal to the heat divided by that temperature. The working fluid in an engine returns to exactly the same state at the end of every cycle, so its entropy must return to the same value. The entropy brought in with the hot heat has to leave, and the only way out is with rejected heat. The second law says the total entropy can never fall. So the rejected heat divided by the cold temperature must be at least the input heat divided by the hot temperature.

Rearrange that, and the rejected heat is at least the input heat times the cold temperature over the hot temperature. The best possible efficiency, reached only by an ideal engine with no friction and no temperature gaps, is one minus the cold absolute temperature over the hot absolute temperature. It is called the Carnot efficiency. Real engines fall short of it, because real heat exchangers need temperature differences to drive heat through them, and friction and turbulence create entropy of their own.

Here is the worked case, an ocean plant with warm surface water at twenty-five degrees Celsius and deep water at five degrees.

Step one, convert to kelvins: about two hundred ninety-eight and two hundred seventy-eight.

Step two, find the Carnot limit. Two hundred seventy-eight over two hundred ninety-eight is about ninety-three hundredths, so the limit is about seven percent, more precisely six point seven.

Step three, see what that means for a plant delivering one megawatt of net work. Even at the Carnot limit it must take in about fifteen megawatts of heat and reject about fourteen.

Step four, be realistic. Heat exchangers need temperature differences, so suppose the plant reaches about half its Carnot limit, around three and a third percent. It now needs about thirty megawatts of heat for each megawatt of work.

Step five, find the water. If each kilogram of warm water is cooled by three degrees as it passes through, it gives up about four thousand one hundred eighty times three, roughly twelve and a half thousand joules. Thirty million joules each second then require about two thousand four hundred kilograms of warm water per second, about two point four cubic meters, and a similar flow of cold water pumped up from a kilometer down. The pumps for those flows consume a large part of the megawatt the plant makes.

That is the answer to the opening question. The heat is free, but a twenty-degree difference allows only a few percent of it to become work, so the plant must move enormous volumes of water to earn a little power. The same reasoning explains why power stations burn fuel at high temperatures: the hotter the source, the larger the Carnot limit. Their hottest parts are limited by what turbine materials can withstand, so materials science sets a ceiling on efficiency.

Here is the usual mistake. People put Celsius temperatures into the Carnot formula. With five and twenty-five, one minus five over twenty-five gives eighty percent, more than ten times the true limit. The formula comes from entropy, heat divided by absolute temperature, so it only works in kelvins. A second mistake is to think a better design could beat the Carnot limit. It cannot. Good engineering can only bring a real engine closer to it.

Now a check. A geothermal plant draws heat from water at one hundred fifty degrees Celsius and rejects heat at thirty. What is its Carnot limit? Answer before going on. In kelvins, the temperatures are about four hundred twenty-three and three hundred three. Three hundred three over four hundred twenty-three is about seventy-two hundredths, so the limit is about twenty-eight percent. That is four times the ocean plant's limit, which is why hot geothermal sources are worth developing and lukewarm ones rarely are.

You can now state the second law as an engineer uses it, compute a Carnot limit in kelvins, and judge whether a heat source can drive a worthwhile engine.

## Key ideas
- A heat engine's thermal efficiency is its net work divided by the heat it takes in, and the second law says some heat must always be rejected.
- Heat entering at an absolute temperature brings entropy equal to the heat divided by that temperature, and a cycle must reject at least that much entropy as heat.
- The Carnot efficiency, one minus the cold absolute temperature over the hot, is the best any engine between two temperatures can do.
- An ocean plant working between twenty-five and five degrees Celsius has a Carnot limit of only about seven percent, so it must move huge water flows for little work.
- Using Celsius instead of kelvins in the Carnot formula gives absurd answers, such as eighty percent for the ocean plant.
