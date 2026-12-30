# Translating Needs into System Architecture

The road department of a made-up rural county writes one sentence to its engineers. We need to know before the creek floods the low crossing on the county road, early enough to close it, and there is no power out there. Every lesson in this module follows the same made-up project, a solar-powered creek level warning station, from that sentence to a final judgment on whether it works. The first job is to turn the sentence into something that can be built. Where do you start when the need is clear but the system does not exist yet?

Systems engineering is the discipline of designing a whole made of parts that must work together. Its first output is an architecture, a description of what the system does, what it is made of, and how the parts connect. Engineers build it in two views. The functional architecture lists what must happen, written as verbs and nouns, without naming hardware: measure water level, decide when to warn, warn drivers, notify the road crew, supply power, support the equipment and protect it from weather. The physical architecture assigns those functions to real subsystems. These are a radar level sensor on an arm over the water, a controller, a cellular modem and flashing warning signs. They also include a solar panel and battery, a steel pole on a concrete footing, and a sealed enclosure.

Two more ideas hold the architecture together. The system boundary says what is inside the design and what is outside. Here the creek, the cellular network and the county's office are outside, and the design must meet them as they are. An interface is any place where two parts exchange something. In this station, parts exchange force where the pole carries the panel and enclosure, energy from battery to loads, heat from the sun to the enclosure, and data from sensor to controller to network. Most system failures happen at interfaces, so each one gets a written definition.

Then come requirements flowed down from the need, and budgets allocated to each subsystem. The V model pictures this: the left side of the V breaks the system into ever smaller parts, and the right side tests them back up again, each level checked against the requirements written at the same level.

Here is the worked case, flowing the need down into one number that every subsystem will depend on: how far below the road surface the alarm threshold must sit.

Step one, the top requirement. After talking with the road crew, the engineers write that the station shall warn at least thirty minutes before water reaches the road surface. Thirty minutes is how long a crew needs to reach the crossing and close the gates.

Step two, the worst rise rate. Stream gauge records from similar nearby creeks suggest the fastest plausible rise is about one centimeter per minute. Thirty minutes of warning at that rate means water must be detected at least thirty centimeters below the road.

Step three, the sampling delay. Taking a reading uses energy, so the first design samples every fifteen minutes. In the worst case, the water crosses the threshold just after a reading and is caught fifteen minutes later, after rising fifteen more centimeters. The threshold must sit fifteen centimeters lower.

Step four, delivery and accuracy. Sending the alert and lighting the signs takes up to five minutes, worth five more centimeters. The sensor is accurate to about two centimeters either way, so two more are added in case it reads low. The threshold is thirty plus fifteen plus five plus two, fifty-two centimeters below the road.

Step five, the trade at the interface. Sampling every five minutes would cut the sampling allowance to five centimeters and allow a threshold of forty-two centimeters. But it would triple the energy used for measuring, which reaches straight into the electrical subsystem. The budget shows that a choice in one subsystem changes another, which is why the architecture is designed as a whole.

Here is the usual mistake. Teams jump from the need straight to hardware and pick a sensor, a radio and a battery before writing the requirements and interfaces. Each part may be excellent, but nobody has checked that the delays and energy add up to thirty minutes of warning. The same need written as a list of components hides every interaction.

Now a check. The road crew asks for forty-five minutes of warning instead of thirty, keeping fifteen-minute sampling. Where must the threshold sit? Answer before going on. Forty-five centimeters for the warning, plus fifteen for sampling, five for delivery and two for accuracy, gives sixty-seven centimeters below the road.

This flow-down uses the habits of Defining Functional Requirements and Specifications, now applied to a whole system rather than one product. The functional view is the neutral function statement of Conceptual Design and Solution Generation, extended to every part.

You can now separate functional and physical architecture, draw a system boundary, name its interfaces, and flow a top-level need down into a numerical requirement that ties subsystems together.

## Key ideas
- A system architecture describes what a system does, what parts it is made of, and how those parts connect.
- The functional architecture lists required functions without hardware, and the physical architecture assigns them to subsystems.
- Interfaces between subsystems carry force, energy, heat or data, and many system failures occur at them.
- Flowing down a requirement adds up every delay and error, as when thirty minutes of warning becomes a threshold fifty-two centimeters below the road.
- A choice in one subsystem, such as sampling rate, can change the demands on another, such as the power supply.
