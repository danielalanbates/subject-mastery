# The Engineering Method in Practice

In the summer of 1901, Wilbur and Orville Wright flew a glider at Kitty Hawk, North Carolina, and it lifted far less than their calculations promised. The calculations rested on published data, including tables from the German glider pioneer Otto Lilienthal and a long-accepted constant for the force of air on a surface. That autumn the brothers built a small wind tunnel in their bicycle shop in Dayton and tested roughly two hundred model wing shapes. The constant turned out to be too high. Their 1902 glider, designed from their own measurements, flew well. What did they do right, in the order they did it?

They followed what engineers call the engineering method: a sequence of steps that turns a need into a working thing, with a test at each stage that can send you back. The steps are these. Define the need. Turn it into requirements that can be measured. Generate concepts. Analyze the promising ones. Build and test. Then return to whichever earlier step the test proved wrong, and go round again.

Two features make it a method and not a checklist. First, each step produces something that can be checked against the step before. A requirement is checked against the need, a calculation against the requirement, a test against the calculation. Second, when a test fails, you go back to the step whose assumption failed, not simply to the start. The Wrights did not abandon the glider concept. Their test pointed at an input to their analysis, the published data, so that is what they replaced.

Here is a worked case. A warehouse wants a powered conveyor to lift boxes from the loading floor to a mezzanine.

Step one, define the need in words. Boxes must reach the mezzanine without anyone carrying them up the stairs.

Step two, make it measurable. The boxes weigh up to twenty kilograms each, the mezzanine is two and a half meters up, and the line must handle twelve boxes a minute. A requirement you cannot measure, such as fast enough, cannot be tested later, so this step comes before any sketch.

Step three, choose a concept. Among a lift platform, a spiral conveyor and an inclined belt, the team picks the inclined belt, because it moves boxes continuously and has few moving parts.

Step four, analyze it. Raising one box takes energy equal to its weight times the height. The weight is twenty times nine point eight one, about one hundred ninety-six newtons, and times two and a half meters that is about four hundred ninety joules per box. Twelve boxes a minute is about five thousand nine hundred joules every sixty seconds, which is about ninety-eight watts, call it one hundred watts of useful lifting. Belts and gearboxes waste energy in friction, so the team assumes only half the motor's power reaches the boxes. That calls for about two hundred watts, and they choose a two-hundred-fifty-watt motor to leave room.

Step five, build and test. A prototype belt runs at full rate, and the motor draws about three hundred watts and runs hot. The calculation of useful power is sound, so the failure points at the weakest assumption, the guess that half the power would survive friction. The test shows that only about a third does, since one hundred divided by three hundred is a third.

Step six, return to the step the test overturned. The team can buy a larger motor, or it can reduce friction with better rollers under the belt and bring the efficiency back toward one half. Either way the next analysis uses the measured figure, not the hopeful one, and the next test checks it.

Here is the usual mistake. People picture the method as a straight line, need to concept to product, and treat a failed test as bad luck to be patched. The patch is often a bigger part bolted on, which hides the question of why the first one failed. The method's real power is diagnostic. A failed test tells you which assumption was wrong, and fixing that assumption fixes every later step that used it.

A second mistake is to skip step two. Teams that start sketching before the requirement is measurable often build a fine machine for the wrong job, then argue about whether it works, because nobody wrote down what working meant.

Now a check. Suppose the warehouse adds a second mezzanine and the boxes must now rise five meters instead of two and a half, at the same twelve boxes a minute. Using the efficiency the test measured, what motor power does the analysis now call for? Answer before going on. Doubling the height doubles the energy per box, so the useful lifting power doubles to about two hundred watts. At an efficiency of one third, the motor must supply about three times that, roughly six hundred watts. If the team used the old guess of one half, it would pick a motor of about four hundred watts and repeat the overheating, which is exactly why test results feed back into analysis.

You can now name the steps of the engineering method, explain why a measurable requirement comes before any concept, and use a failed test to locate the assumption that needs to change.

## Key ideas
- The engineering method runs from need to measurable requirements, concepts, analysis, and build and test, then loops back to the step a test proves wrong.
- A requirement must be measurable, such as twelve twenty-kilogram boxes a minute raised two and a half meters, or no later test can show whether the design works.
- Lifting energy is weight times height, so that conveyor needs about one hundred watts of useful power before friction losses.
- When the prototype drew about three hundred watts, the test showed the efficiency was about one third, not the assumed one half.
- A failed test should send the team to the assumption that failed, as the Wrights replaced published data with their own wind tunnel measurements in 1901.
