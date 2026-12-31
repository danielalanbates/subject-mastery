# Growth and Decay Revisited

In 1949 Willard Libby and James Arnold, at the University of Chicago, tested a new kind of clock on wood whose age historians already knew, including wood from ancient Egyptian tombs. The clock was carbon fourteen, a radioactive form of carbon that living things take in until they die. The ages came out right, and in 1960 Libby received the Nobel Prize in Chemistry for radiocarbon dating. The whole method rests on one law: carbon fourteen disappears at a rate proportional to the amount still there. Why does that law force an exponential curve, and how does integration turn it into a working formula?

Each carbon fourteen atom has the same small chance of decaying in any given year, however old the atom is. So a sample with twice as many atoms has twice as many decays per year. Call the number of atoms N, a function of time t in years. The law says the derivative of N with respect to t equals negative k times N, where k is a positive constant. Growth runs the same way with the sign reversed: in a colony where every cell divides at the same steady rate, the derivative of N is positive k times N.

Now integrate. Divide both sides by N, so one over N, times the derivative of N, equals negative k. The left side is the derivative of the natural logarithm of N, by the chain rule. Integrate both sides from time zero to time t. By the fundamental theorem, the left side becomes the natural logarithm of N at time t, minus the natural logarithm of N at time zero, and the right side becomes negative k t. Undo the logarithm with the exponential: N at time t equals the starting amount times e to the negative k t. For growth it is e to the positive k t. No shape was assumed; the proportional law alone produced the curve.

The constant k comes from the half-life, the time for half of the atoms to decay. For carbon fourteen that is about five thousand seven hundred thirty years. Setting e to the negative k times five thousand seven hundred thirty equal to one half gives k times five thousand seven hundred thirty equal to the natural logarithm of two. So k is about zero point six nine three divided by five thousand seven hundred thirty, about zero point zero zero zero one two one per year. In plain terms, about one hundred twenty-one of every million atoms decay in a year.

Integration has a second job: adding up a rate over time. Here is the worked case: what fraction of a fresh sample's carbon fourteen decays during its first thousand years?

Step one: write the rate. The number of decays per year at time t is k times N, which is k times the starting amount times e to the negative k t.

Step two: set up the total. The number of decays in the first thousand years is the integral from zero to one thousand of that rate, d t.

Step three: integrate. An antiderivative of k e to the negative k t is negative e to the negative k t. Evaluated from zero to one thousand, it gives one minus e to the negative one thousand k, all times the starting amount.

Step four: compute. One thousand k is about zero point one two one, and e to the negative zero point one two one is about zero point eight eight six. So about eleven point four percent of the atoms decay in the first thousand years.

Step five: check two ways. The formula for N says that after one thousand years about eighty-eight point six percent remain, and the missing eleven point four percent matches the integrated rate, as the fundamental theorem promises. A rough estimate also agrees: the starting rate of one hundred twenty-one per million per year, held for a thousand years, would give twelve point one percent. The true figure is a little lower, because the rate falls as atoms are used up.

Libby's own measurement of the half-life was about five thousand five hundred sixty-eight years. Later measurements gave the figure used here, but by agreement laboratories still report a conventional radiocarbon age computed with Libby's value, and then calibrate it.

The usual mistake is to treat decay as a straight line: if half is gone after one half-life, surely the rest is gone after a second. It is not. Each half-life removes half of what is left, so after two half-lives a quarter remains, and after three, an eighth. After fifty thousand years about a quarter of one percent remains, which is roughly where radiocarbon dating runs out. A straight line loses the same amount each year; an exponential loses the same fraction.

Your turn. A culture grows at a rate proportional to its size and doubles every twenty minutes. Using the formula from this lesson, by what factor does it grow in two hours? Answer before going on.

Here k is the natural logarithm of two divided by twenty, per minute. Two hours is one hundred twenty minutes, so the factor is e to the power one hundred twenty k, which is e to the power six times the natural logarithm of two. That is two to the sixth, sixty-four. Two hours hold six doublings.

You can now derive the exponential law from a proportional rate, find its constant from a half-life or doubling time, and integrate a rate to find a total.

## Key ideas

- A quantity whose rate of change is proportional to its size, the derivative of N equal to k times N, must be the starting amount times e to the k t.
- The law follows by integrating one over N times the derivative of N, which is the derivative of the natural logarithm of N.
- The constant equals the natural logarithm of two divided by the half-life, about zero point zero zero zero one two one per year for carbon fourteen.
- Integrating the decay rate over the first thousand years shows that about eleven point four percent of a sample's carbon fourteen decays in that time.
- Exponential decay removes the same fraction, not the same amount, in each half-life, so a quarter remains after two half-lives.
