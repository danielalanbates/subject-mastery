# The Base Rate Fallacy

In 2003 a committee of the National Research Council, part of the United States National Academies, published a review of the polygraph, the so-called lie detector. One of its most important warnings had nothing to do with how the machine works. When a large workforce is screened for spies, the committee explained, real spies are so rare that even a test considerably more accurate than the polygraph would flag far more loyal employees than spies. Most people who failed such a screen would be innocent. How can a test that usually gets the answer right produce mostly false alarms?

The answer is the base rate. A base rate is the proportion of a reference class that has some property before any test is applied: how common spies are among employees, or a disease among patients. The base rate fallacy is the error of judging how likely something is from the evidence alone, while ignoring how common it was to begin with. It is the reference class of this module's first lesson, forgotten at exactly the moment it matters.

Two numbers describe a test, and neither is the number we want. One is the hit rate: of the cases that really have the property, the share the test flags. The other is the false alarm rate: of the cases without the property, the share the test flags anyway. What we want is a third number: of the cases the test flags, the share that really have the property. That third number depends on the base rate, and the clearest way to see why is to count imaginary cases.

Here is a made-up case, worked in steps.

Step one: state the setting. A university uses an invented software tool to detect essays written by a machine rather than by a student. The maker reports that the tool flags ninety-eight percent of machine-written essays and only one percent of essays students wrote themselves. Suppose that at this university, one essay in a hundred is machine-written.

Step two: imagine ten thousand essays. With a base rate of one in a hundred, one hundred are machine-written and nine thousand nine hundred are honest work.

Step three: count the true alarms. The tool flags ninety-eight percent of the one hundred machine-written essays, which is ninety-eight essays.

Step four: count the false alarms. The tool flags one percent of the nine thousand nine hundred honest essays, which is ninety-nine essays.

Step five: put them together. The tool flags ninety-eight plus ninety-nine, one hundred ninety-seven essays in all. Of those, ninety-eight are machine-written. So a flagged essay is machine-written ninety-eight times out of one hundred ninety-seven, just under half the time.

Step six: check the reason. The false alarm rate is tiny, but it applies to a huge group, the honest essays, while the hit rate applies to a small one. Ninety-nine false alarms from the large group almost match ninety-eight true alarms from the small group. Rarity is doing the work. The same pattern appears wherever something rare is screened for: fraud among card payments, weapons in airline luggage, a rare disease in the general population.

The stakes here are not abstract. A student accused on the strength of that flag alone would face what is really a coin toss, presented as near certainty. A flag is a reason to look further, not a verdict.

The usual mistake is called the confusion of the inverse. It treats "the tool flags ninety-eight percent of machine-written essays" as if it said "ninety-eight percent of flagged essays are machine-written." Those are different conditional claims. One runs from what the essay is to whether it gets flagged, the other from the flag back to what the essay is, and only the base rate connects them. A second mistake is to use the wrong base rate. The right one is the rate in the group the case actually comes from. A tool used only on essays a teacher already finds suspicious is working on a group with a much higher base rate, and the answer changes.

Your turn. The same tool, with the same hit rate and false alarm rate, is used in a course where one essay in five is machine-written. Out of a thousand essays, how many are flagged, and what share of the flagged essays are machine-written? Answer before going on.

Of a thousand essays, two hundred are machine-written, and the tool flags ninety-eight percent of them, which is one hundred ninety-six. The other eight hundred are honest, and one percent of them, eight essays, are flagged. That makes two hundred four flagged essays, of which one hundred ninety-six are machine-written, about ninety-six percent. It is the same tool with a very different meaning, because the base rate rose from one in a hundred to one in five.

You can now define a base rate, count your way to the share of flagged cases that really have a property, explain why rare properties produce mostly false alarms even from good tests, and avoid the confusion of the inverse.

## Key ideas
- A base rate is the proportion of a reference class that has a property before any test or other evidence is considered.
- The base rate fallacy judges likelihood from the evidence alone while ignoring how common the property was to begin with.
- The share of flagged cases that really have a property depends on the hit rate, the false alarm rate and the base rate together.
- With a base rate of one in a hundred, a tool that catches ninety-eight percent and falsely flags one percent is right only about half the time it flags.
- The confusion of the inverse treats the chance of a flag given the property as if it were the chance of the property given a flag.
