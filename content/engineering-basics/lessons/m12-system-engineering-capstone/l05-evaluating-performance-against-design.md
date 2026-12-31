# Evaluating Performance Against Design Requirements

The first creek level warning station for the made-up county has been built, installed at the low crossing and run through its test plan. A folder of logs now sits on the project engineer's desk. The station is solar powered, reports over the cellular network, and must warn the road crew at least thirty minutes before the creek reaches the road. Some results look good, one looks bad, and one problem appeared that no test was looking for. What does the team do with a mixed verdict?

Evaluating performance means comparing measured results with each requirement and with the predictions of the design models, then acting on the differences. Three questions apply to every result. Did it meet the requirement? Did it match the model, and if not, why? And did the field reveal a need the requirements missed? The first is verification, the third is validation, and the second is how the models improve for the next design.

Step one, sensor accuracy. The requirement allows two centimeters of error either way. Ten readings were taken against a surveyed reference. Each time the station reported the level higher than the truth, by eight tenths, one point one, nine tenths, one point three, one, one point two, seven tenths, one, one point one and nine tenths of a centimeter. The mean error is one centimeter, the standard deviation is about eighteen hundredths, and the largest is one point three. Every reading is within two centimeters, so the requirement passes. But the errors are not scattered around zero. They are biased high by about one centimeter. The team calibrates out that offset, which leaves a much smaller spread and restores the margin.

Step two, energy endurance. The model predicted thirty-six watt-hours a day, and the battery holds about two hundred five usable watt-hours. With the panel covered, the station actually used about forty-two watt-hours a day, about seventeen percent more. At that rate the usable energy lasts two hundred five divided by forty-two, about four point nine days. The station stopped reporting during day five. The requirement fails.

Step three, find the cause before fixing. The modem log shows repeated connection attempts. The signal at the crossing is weaker than at the shop where the model's figures were measured, and each failed attempt costs energy. This is the model gap. The team updates the energy model with field data, so the next station starts from the true figure.

Step four, the fix and the retest. A thirty amp-hour battery holds about three hundred eighty-four watt-hours, about three hundred seven usable, which lasts about seven point three days at forty-two watt-hours a day. The eighty-watt panel still yields more than the station uses on a typical winter day, though refilling takes longer. With the new battery fitted, the endurance test is rerun as regression, and the other tests that the change could affect are rerun too.

Step five, validation. Over the first months, the station raised two false alarms. Once a floating log passed under the radar, and once ice built up beneath it. Each time it read a sudden jump in level and lit the signs. No requirement had mentioned false alarms, yet a crew that answers too many will learn to ignore the station, which defeats its purpose. That is a gap in the requirements, and it goes back to the start. One fix is to require two readings in a row above the threshold before alarming. With fifteen-minute sampling, that adds fifteen minutes, so the threshold must move to sixty-seven centimeters below the road. A better fix is to sample every minute once the level comes near the threshold, so confirmation costs only a minute and little energy.

Here is the usual mistake. Teams declare a pass because every requirement was met, or declare failure and rush to a bigger part without finding the cause. A pass with a hidden bias, a fail with an unexplained model gap, and a field problem no requirement covered are all signals that the design process must loop back.

Now a check. Suppose the team cuts the modem's retry attempts and measured use falls to forty-one watt-hours a day. With the thirty amp-hour battery, does the station meet the five-day requirement? Answer before going on. Yes. Three hundred seven usable watt-hours divided by forty-one gives about seven and a half days, a comfortable margin over five.

This final step closes the loop that runs through the whole module and the whole course. The need became requirements and an architecture in Translating Needs into System Architecture. Models predicted behavior, trade-offs chose a design, a test plan set the criteria, and evaluation now feeds what was learned back into the next design. Root Cause and Failure Analysis taught the same discipline from the side of failure: find the cause, fix it, and change the process so it stays fixed. That loop, carried out honestly with numbers and evidence, is what engineering is.

You can now compare test results with requirements and models, separate verification from validation, trace a model gap to its cause, and loop a design back with regression testing.

## Key ideas
- Evaluating performance compares results with requirements, compares them with model predictions, and asks whether the field revealed a missing need.
- A result can pass a requirement and still show a bias worth correcting, such as readings consistently one centimeter high.
- When a result misses a model prediction, the cause should be found and the model updated before the design is changed.
- Field use can reveal requirement gaps, such as false alarms from debris, that no verification test was designed to catch.
- After any fix, regression testing reruns every test the change could affect.
