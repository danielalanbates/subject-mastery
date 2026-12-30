# Quantitative Risk Assessment Methods

The engineers at a made-up water treatment plant are told that their tank of corrosive treatment chemical should overflow during a delivery about once every three hundred forty-five years. Is that good enough? And how could anyone arrive at such a number, for an event nobody has ever seen happen at the plant?

Risk combines two things: how often something bad happens and how bad it is. Quantitative risk assessment puts numbers on both, so that hazards can be ranked, compared with a target, and reduced where reduction buys the most. Three tools do most of the work. Failure mode and effects analysis finds and ranks what can go wrong. Fault tree analysis estimates how often a particular bad outcome happens. Expected cost turns frequency and consequence into one figure that can be weighed against the price of a fix.

Failure mode and effects analysis goes part by part, asking how each could fail, what that failure would cause, and how it would be noticed. Each failure mode is scored from one to ten for severity, for occurrence, and for detection, where a high detection score means the failure is hard to catch. The three scores are traditionally multiplied into a risk priority number.

That product has a known weakness. At the plant, a tank overflow might score severity nine, occurrence two and detection three, for a priority number of fifty-four. A slowly drifting level gauge might score severity three, occurrence six and detection five, for ninety. The gauge drift ranks higher, though the overflow could burn a worker. For that reason some newer handbooks replace the product with a table that puts severity first, and any high-severity mode gets attention whatever its total.

A fault tree starts from one undesired top event and works downward through the combinations of failures that cause it. An AND gate means every input must happen, so the probabilities multiply. An OR gate means any input is enough, so the chance that none happens is multiplied, and the result subtracted from one.

Here is the worked case, the overflow at the plant. During deliveries, the fill valve can stick open, which happens about twice in a hundred years, a frequency of two hundredths per year. An overflow follows only if the valve sticks and the high-level warning fails to stop the delivery. The warning fails if the alarm itself fails, with probability five hundredths, or if the operator misses or ignores it, with probability one tenth.

Step one, the OR gate. The warning works only if the alarm works and the operator responds: ninety-five hundredths times nine tenths, about eighty-six percent. So it fails with probability fourteen and a half percent.

Step two, the AND gate. The overflow frequency is two hundredths per year times fourteen and a half hundredths, about twenty-nine ten-thousandths per year. That is about once in three hundred forty-five years, the number from the opening.

Step three, the expected cost. Suppose an overflow would cost about four hundred thousand dollars in cleanup, repairs and lost work. Multiplying by the frequency gives about one thousand one hundred sixty dollars per year. Injury is not just a cost, so the team also compares the frequency with a safety target, but the money figure helps rank options.

Step four, a fix. An independent automatic valve that closes the fill line on a separate high-level switch, failing on demand about one time in a hundred, adds another AND gate. The overflow frequency drops to about twenty-nine millionths per year, and the expected cost to about twelve dollars per year. If the trip costs less than the risk it removes over its life, it pays for itself, and it protects people too.

Step five, a common cause check. If the automatic valve took its signal from the same level sensor as the alarm, one sensor fault would defeat both, and the AND gate would be a fiction. Independent means a separate sensor, wiring and power, as Reliability Engineering and Redundancy warned.

Here is the usual mistake. People treat the risk priority number as a measure of risk, or they multiply probabilities through an AND gate without checking that the inputs are really independent. Both produce precise figures that point the wrong way. A second mistake is to choose optimistic input numbers, such as an operator who never misses an alarm.

Now a check. Suppose the operator at the plant is often busy elsewhere and misses the alarm half the time. What are the new overflow frequency and expected cost, without the automatic valve? Answer before going on. The warning now fails with probability one minus ninety-five hundredths times one half, which is fifty-two and a half percent. The overflow frequency becomes about one hundredth per year, roughly once a century, and the expected cost about four thousand two hundred dollars per year. Human performance often dominates the answer.

These numbers are only as good as their inputs, which come from records, maker's data and judgment. Expected cost uses the same reasoning as the Statistics lesson Discrete Random Variables and Expected Value.

You can now score failure modes, build and solve a small fault tree, convert frequency and consequence into expected cost, and test whether a safeguard is really independent.

## Key ideas
- Risk combines the frequency of an undesired event with the severity of its consequences.
- Failure mode and effects analysis scores severity, occurrence and detection, but their product can rank a minor failure above a dangerous one.
- In a fault tree, an AND gate multiplies the probabilities of its inputs, while an OR gate's event happens if any one input happens.
- Expected cost, frequency times consequence, helps compare the value of different safeguards.
- An added safeguard reduces risk only if it is independent of the safeguards already present.
