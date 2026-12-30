# Defining Functional Requirements and Specifications

Most refrigerated vaccines must be kept between two and eight degrees Celsius, and many are damaged by freezing as surely as by heat. So "keep the vaccines cold" is not just vague. Taken literally, it invites a design that freezes them. A team asked to build a carrier for vaccines must first turn a need into statements that can be designed against and tested. How is that done?

Engineers keep three layers apart. A need is what the user wants, in the user's words. A requirement is a statement, written by the engineering team, of what the product must do or be. A specification is the full set of requirements, each with a target value and a way to check it. The central habit is to say what the product must do and leave how to the designers. A requirement that names a material or a mechanism shuts out alternatives before anyone has compared them.

Functional requirements say what the product must do. Performance requirements say how well, with numbers. Interface requirements say how it meets people and other things, such as a carrying strap sized for an adult's hand. Constraints come from outside, such as a cost limit or a regulation. By long convention, the word shall marks a binding requirement, and should marks a goal.

A good requirement passes five tests. It is necessary, so deleting it would lose something. It is unambiguous, so every reader takes it the same way. It is verifiable, by inspection, analysis, demonstration or test. It is feasible within physics and budget. And it is free of any particular solution. Each requirement should also be traceable, linked back to the need or rule it came from and forward to the tests that will check it.

Here is the worked case, a made-up carrier for a clinic network whose staff walk vaccines to villages up to two days away, with no electricity on the route.

Step one, the functional requirement. The carrier shall keep its payload between two and eight degrees Celsius throughout transport. It names both limits, so freezing counts as failure just as warming does. It says nothing about ice, foam or batteries.

Step two, the conditions. A duration with no conditions cannot be tested. So the team writes that the carrier shall hold that range for at least forty-eight hours in surrounding air held steady at forty degrees Celsius, the hottest the routes are expected to see, with no external power. It shall also weigh no more than fifteen kilograms loaded, so one person can carry it. Each statement now names its own test: a temperature logger among dummy vials, inside a warm room, for two days.

Step three, a feasibility check, of the kind Making Rough Engineering Estimates recommends. Suppose a design used six kilograms of ice. Melting ice absorbs about three hundred thirty-four thousand joules per kilogram, so six kilograms absorbs about two million joules. Spread over forty-eight hours, one hundred seventy-two thousand eight hundred seconds, that allows an average heat leak of about eleven point six watts.

Step four, what the walls must achieve. Taking the inside at about five degrees, the temperature difference is thirty-five degrees. Eleven point six watts divided by thirty-five degrees allows about a third of a watt per degree through the whole box. Spread over half a square meter of wall, that is a U-value, as Thermal Radiation and Insulation defined it, of about two thirds of a watt per square meter per degree.

Step five, the verdict. Good rigid foam conducts about two and a half hundredths of a watt per meter per degree, so the wall needs roughly four centimeters of it, before allowing for the lid seal. The requirement is demanding but feasible. Notice that the six kilograms of ice and the foam appear only in the check. They are one possible design, and they stay out of the requirement.

Here is the usual mistake. Teams write the solution into the requirement: the carrier shall contain six kilograms of ice packs in polyurethane foam. That cannot fail by being wrong, only by being disobeyed, and it rules out a phase-change material that melts at five degrees, which would also protect vials from freezing. The opposite mistake is a requirement with no numbers or no conditions, such as keep vaccines cold for two days, which no test can pass or fail.

Now a check. The clinics ask for seventy-two hours instead of forty-eight. With the same six kilograms of ice, what heat leak and wall performance would be needed, and what else could change? Answer before going on. Two million joules over two hundred fifty-nine thousand two hundred seconds allows about seven point seven watts, or about twenty-two hundredths of a watt per degree, roughly six centimeters of foam. Or the design could carry about nine kilograms of ice with the original walls, if the weight limit allows. The requirement changes. The choice between those answers stays with the designers.

Requirements also grow during a project, as wishes pile up. A written, numbered specification gives everyone a baseline, so changes are made deliberately, with their cost in time and money understood. Medical cold-chain equipment is also tested against the rules of the health authorities that buy it, so a real team adds those as constraints.

You can now turn a need into testable requirements with numbers and conditions, keep design choices out of them, and check feasibility with a quick model before design begins.

## Key ideas
- A requirement states what a product must do, measurably and verifiably, and leaves how to the designers.
- A good requirement is necessary, unambiguous, verifiable, feasible, free of a particular solution, and traceable to its source and its test.
- A performance number is testable only with its conditions stated, such as forty-eight hours in a steady forty-degree surrounding.
- A quick model can check feasibility: six kilograms of melting ice over forty-eight hours allows a heat leak of about eleven point six watts.
- Writing a design choice into a requirement shuts out better alternatives, and writing a requirement without numbers makes it untestable.
