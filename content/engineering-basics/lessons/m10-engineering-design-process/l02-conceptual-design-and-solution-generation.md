# Conceptual Design and Solution Generation

In 1962, NASA picked a way to land people on the Moon that many of its own engineers had first dismissed. The obvious plans were to fly one huge rocket straight there and back, or to assemble a vehicle in orbit around Earth. The chosen plan, lunar orbit rendezvous, sent a small, separate lander down to the surface while the main craft waited in lunar orbit. Leaving most of the mass in orbit saved so much fuel that one large rocket could do the whole mission. The lesson for designers is that the best concept is often not the first one anyone thinks of. So how does a team make sure the good idea is even on the table?

Conceptual design is the stage between a finished set of requirements and detailed drawings. Its job is to generate many different ways of meeting the requirements, then narrow them to one or two worth developing. Two forces work against it. Teams fall in love with their first idea, and they start judging ideas before they have enough of them. The methods of conceptual design exist to hold off both.

The first method is to state the function in neutral words. A function written as a verb and a noun, such as deliver water or store energy, leaves room for every way of doing it. A function written as a mechanism, such as heat the pipe, has already chosen. The second method is to generate before judging. In brainstorming, the group agrees that no idea is criticized until the list is long, because a weak idea often sparks a strong one. The third is the morphological chart, which lists each sub-function in a row and several ways of doing it beside it, so that combinations nobody proposed can be read off. The fourth is screening against the requirements with quick numbers, to discard concepts that cannot work. Only then comes comparison.

Here is the worked case, a made-up mountain hut whose water comes from a spring through a plastic pipe one hundred meters long. The pipe lies thirty centimeters deep, and it freezes every winter. The rocky ground makes digging expensive, and the hut runs on solar panels that give it about two kilowatt-hours a day in winter.

Step one, the function. The team writes it as deliver water to the hut all winter, not as stop the pipe from freezing. That wording keeps open answers that never warm the pipe at all.

Step two, generate concepts. The list includes burying the pipe below the frost line, wrapping it in electric heating cable, and laying it in an insulated shallow trench. It also includes letting a small trickle run all the time, so the water never sits still long enough to freeze, and a drain-back design that empties the pipe after each use. Burying deeper is the obvious answer, so the team chooses it as the datum, the reference every other concept is compared against.

Step three, screen with quick numbers. Heating cable for buried pipe typically draws around ten watts per meter in cold conditions. One hundred meters of it would draw about one thousand watts, or twenty-four kilowatt-hours a day. The hut has about two. Heat trace is out, however tidy it sounds.

Step four, compare the survivors in a Pugh matrix. For each criterion, such as cost, reliability, ease of installation and maintenance, each concept is marked plus if better than the datum, minus if worse, and same if no different. The insulated shallow trench is plus on cost and installation, since it avoids blasting rock, but minus on reliability in a very long cold spell. Trickle flow is plus on cost, installation and maintenance, minus on wasting spring water. Drain-back is plus on cost but minus on reliability, because one forgotten valve leaves a full pipe to freeze.

Step five, combine strengths. The matrix suggests a hybrid nobody proposed at first: an insulated shallow trench plus a small trickle, so the insulation slows heat loss and the moving water carries in fresh heat from the spring. The hybrid scores better than every single concept, including the datum. The team then checks it against every requirement before choosing it.

Here is the usual mistake. A team scores concepts with careful weighted numbers before it has generated more than two or three. A precise comparison of a short list hides the better answer that was never written down. A second mistake is to treat the Pugh matrix totals as the decision rather than as a prompt to think about why one concept wins and whether its weaknesses can be fixed.

Now a check. Suppose the team had written the function as keep the pipe warm. Which concepts from the list would likely never have been proposed? Answer before going on. Trickle flow and drain-back. Neither warms the pipe. One keeps the water moving and the other removes it, and both meet the real need of delivering water.

This stage connects closely to the requirements that come before it. Defining Functional Requirements and Specifications warned against writing a solution into a requirement, and the same habit, applied to the function statement, is what opens the field here. The quick screening numbers are the same kind of reasoning taught in Making Rough Engineering Estimates.

You can now state a function neutrally, generate concepts before judging them, screen them with rough numbers, and compare the survivors against a datum to find a stronger combined design.

## Key ideas
- Conceptual design generates many different ways of meeting the requirements and narrows them before detailed design begins.
- Stating the function in neutral verb and noun form keeps open solutions that a mechanism-based statement would exclude.
- Ideas should be generated before they are judged, because early criticism shortens the list and loses good concepts.
- Quick estimates screen out concepts that cannot meet the requirements, such as heating cable that needs far more energy than is available.
- A Pugh matrix compares concepts with plus, minus and same against a datum and often points to a hybrid that beats every single option.
