# Developing a Comprehensive Test Plan

Spacecraft engineers repeat a short rule: test like you fly, and fly like you test. It means that a test only counts if it reproduces the conditions the real system will face, and that the real system should never be asked to do something it was not tested for. The made-up county's creek level warning station will not fly, but it will sit alone at a flooded crossing in the dark with a battery drained by days of cloud and a rising creek. How do you test for a flood without waiting for one?

A test plan is the written agreement on how a system will be shown to meet its requirements, prepared before testing starts. Its backbone is a verification matrix, which lists every requirement beside its verification method, the specific test or analysis, the conditions, and the pass criterion. Nothing is left without a row, so gaps show up on paper rather than in the field. The plan sets the order of testing by risk, with the requirements most likely to fail tested first, while there is still time to redesign. It fixes the pass criteria in advance, as Verification and System Testing insisted. It includes a safety section, and it defines regression testing, the rerunning of affected tests after any change.

The station's riskiest requirements are the warning time, the energy endurance and the strength of the pole. Each gets a test designed to reproduce its worst case.

Step one, the warning time. The requirement is at least thirty minutes of warning, with the threshold set fifty-two centimeters below the road. A creek cannot be flooded on demand, so the team mounts the station over a flat target plate that a motor raises at one centimeter per minute, the fastest expected rise. The plate starts so that it would reach the level of the road surface at minute one hundred. It crosses the threshold at minute forty-eight. The test is arranged so the crossing happens just after a reading, the worst case, so the station detects it fifteen minutes later, at minute sixty-three. The alert and signs take up to five minutes, so the alarm must arrive by minute sixty-eight. That leaves thirty-two minutes of warning, a pass with two minutes covering sensor error.

Step two, endurance. The requirement is five dark days of operation. The panel is covered for five full days with the station working normally. The energy model from Modeling System Subcomponents and Interactions predicts that the station will use about one hundred eighty watt-hours of its two hundred five usable. The pass criterion is that the station is still reporting at the end of day five with the battery above its cutoff voltage. The team also logs the actual energy use, because a pass by a thin margin and a pass by a wide one teach different things.

Step three, the pole and footing. The design wind produces a bending moment of about one thousand three hundred twenty newton-meters at the base. A horizontal pull applied two meters up must therefore be about six hundred sixty newtons to reproduce it. The plan pulls to that load and no further, measures the deflection, and checks that the pole returns to its starting position with no cracking at the footing. This proof test confirms the design without overloading the real structure. The pole design itself is checked by a qualified engineer against the governing code.

Step four, safety. No field testing happens during high water. Anyone working near the creek wears a life jacket, the road crew sets up traffic control at the crossing, and everyone stands clear of the pull line during the load test. Battery handling follows the maker's instructions.

Step five, regression. If any test leads to a change, such as a new firmware version, every test that the change could affect is rerun, not just the one that failed.

Here is the usual mistake. Teams test the average case, such as a slow rise or a reading that happens to come soon after the crossing, and report a comfortable margin. The worst-case arrangement is what the requirement is really about. A second mistake is to stop testing once the first round passes and never rerun tests after later changes.

Now a check. During the warning-time test, the cellular network proves slow, and the alert takes twelve minutes to arrive instead of five. Does the station still pass? Answer before going on. No. The alarm arrives at minute forty-eight plus fifteen plus twelve, which is minute seventy-five, leaving only twenty-five minutes of warning. The requirement of thirty fails. The team must either sample faster near the threshold, lower the threshold, or find a faster path for the alert.

A comprehensive plan also saves time later, because every result already has a place to go and a criterion to meet. The final step of the project compares those results with the design, and that comparison is only as good as the plan behind it.

You can now build a verification matrix, order tests by risk, reproduce worst cases, design a proof test that does not overload a structure, and plan regression testing.

## Key ideas
- A test plan, written before testing, sets the method, conditions and pass criterion for every requirement.
- A verification matrix lists each requirement beside its test so that no requirement is left unverified.
- Tests should reproduce the worst case, such as a threshold crossed just after a reading, not the average case.
- A proof test reproduces the design load without exceeding it, confirming a structure without damaging it.
- After any change, regression testing reruns every test the change could affect.
