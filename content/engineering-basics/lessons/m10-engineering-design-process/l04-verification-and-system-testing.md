# Verification and System Testing

The Hubble Space Telescope was launched in April 1990 with a main mirror polished with superb precision to the wrong shape. Its edge was too flat by about two millionths of a meter, enough to blur every image. The cause was not careless polishing. The instrument used to check the mirror's shape during manufacture had one lens sitting about one point three millimeters out of place, so the test said the mirror was perfect when it was not. No test of the complete optical system was run before launch. Astronauts fitted corrective optics in December 1993. How can a careful team test thoroughly and still be fooled?

Testing has two separate jobs. Verification asks whether the product meets its written requirements: did we build it right? Validation asks whether the product meets the user's real need: did we build the right thing? A product can pass every verification test and still fail validation, if the requirements left something out.

Each requirement is verified by one of four methods. Inspection checks something by looking or measuring, such as a label or a dimension. Analysis uses calculation or simulation. Demonstration shows a function working without detailed measurement. Test measures performance under controlled conditions. Testing also happens at several levels: single components, assembled subsystems, and the integrated system. Integration testing matters because parts that each pass can still fail together, through heat, vibration, electrical noise or a mismatched interface.

Three principles keep tests honest. First, test at the worst conditions the requirement names, not the convenient ones. Second, account for measurement uncertainty, so that a reading near the limit is not taken as a pass. Third, fix the pass or fail criteria before the test runs, and verify the test equipment itself. Hubble's lesson is the third one: the test instrument was trusted without an independent check.

Here is the worked case, a made-up motor controller for a farm pump house. The requirement says the hottest internal component shall stay at or below seventy degrees Celsius with the surrounding air at forty-five degrees Celsius.

Step one, the convenient test. An engineer runs the controller on a bench in a room at twenty-two degrees and reads forty-seven degrees on the hottest component, a rise of twenty-five degrees. Adding twenty-five to forty-five predicts exactly seventy. That is not a pass. It is a prediction sitting on the limit, and it assumes the rise stays the same in hotter air, which is often false, because some components produce more heat as they warm.

Step two, the measurement uncertainty. The thermocouple and logger together are accurate to about one and a half degrees either way. To be confident the true value is at or below seventy, the team sets a guard band and accepts readings only up to sixty-eight and a half.

Step three, the real test. Five units are run at full load in an environmental chamber held at forty-five degrees until temperatures settle. The hottest components read sixty-seven, sixty-eight, sixty-nine, seventy and seventy-one degrees.

Step four, the verdict. Three of the five exceed the guard band, and one exceeds the limit outright. The design fails. The team does not pick the best unit, and it does not rerun the worst one until it reads lower. It adds a larger heat sink, then retests all five units under the same conditions. Testing several units matters because no two are built exactly alike, and a fix that works on one good unit may not work on the worst one.

Step five, validation. A field visit shows the controller will sit in a sheet-metal shed in full sun, where the air inside can be hotter than forty-five degrees. That is a gap in the requirement, not a test failure. The team takes it back to the requirements and revises them before the next round.

Here is the usual mistake. Teams test under convenient conditions and extrapolate, or they retest until one run passes and report that one. Both produce a pass that tells you nothing. A test plan that fixes the conditions, the number of units, the uncertainty and the criteria in advance closes both doors.

Now a check. After the heat sink is added, the five units read sixty-three, sixty-four, sixty-four, sixty-five and sixty-six degrees in the forty-five-degree chamber. Does the design pass verification? Answer before going on. Yes. Every reading is below the guard band of sixty-eight and a half, so even with the instrument's uncertainty, the true temperatures are at or below seventy. Validation for the hot shed still needs its own answer.

Verification depends on how requirements were written. Defining Functional Requirements and Specifications insisted that every requirement name its conditions and its method of checking, which is exactly what makes this test possible. Prototypes from Rapid Prototyping and Physical Models answer early questions, while verification tests the finished design against the full list.

You can now separate verification from validation, choose a verification method, set a guard band for measurement uncertainty, and refuse a pass that came from convenient conditions or repeated tries.

## Key ideas
- Verification checks a product against its written requirements, while validation checks it against the user's real need.
- Requirements are verified by inspection, analysis, demonstration or test, at component, subsystem and integrated system levels.
- Tests should run at the worst conditions the requirement names, with pass criteria fixed before testing begins.
- A guard band subtracts measurement uncertainty from the limit, so readings near the limit are not counted as passes.
- Test equipment must itself be checked independently, because a faulty test can certify a faulty product.
