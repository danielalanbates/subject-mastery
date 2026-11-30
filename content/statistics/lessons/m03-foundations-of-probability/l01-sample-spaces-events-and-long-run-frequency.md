# Sample Spaces, Events, and Long-Run Frequency

After summarizing past data, we now shift our focus to quantifying future uncertainty. This requires a formal language for chance processes and a clear understanding of probability. A chance process, or random trial, is a repeatable situation where individual outcomes are uncertain, but a predictable pattern emerges over many repetitions. Consider rolling a standard die or spinning a wheel. While single outcomes are unpredictable, repeating the process many times reveals a stable, underlying structure.

To analyze a chance process, we begin by defining its sample space: the complete set of all possible individual outcomes. For example, rolling a standard six-sided die once gives a sample space of six distinct outcomes: one, two, three, four, five, or six. Each outcome must be unique, and together they cover every possibility. Sample spaces can be discrete, with a countable number of outcomes, like our die roll, or continuous, with infinitely many, like exact arrival times. This lesson focuses on discrete sample spaces.

An event is any outcome or collection of outcomes from the sample space. It is a specific subset of possibilities that we choose to focus on. For instance, in our die-rolling example, let event E be the outcome of rolling an even number. Event E is made up of three specific outcomes from the sample space: two, four, and six. Alternatively, let event H be the outcome of rolling a number greater than four. Event H consists of two outcomes: five and six. When the die lands on a six, both event E and event H have occurred on that single trial.

Now, how do we assign a probability to an event? A probability is a number between zero and one, inclusive, quantifying its likelihood. For many chance processes, we assume all individual outcomes in the sample space are equally likely. When this is true, we calculate an event's probability as the number of favorable outcomes divided by the total number of outcomes. For our fair die, event E, rolling an even number, has three favorable outcomes, so its probability is three divided by six, or one half, which is point five. Event H, rolling a number greater than four, has two favorable outcomes, so its probability is two divided by six, or one third.

What does a probability of point five or one third actually mean? In the frequentist school of statistics, an event's probability is its long-run relative frequency. If you repeat a chance process many times under identical conditions, the relative frequency—the fraction of trials where the event occurs—will stabilize toward a single fixed number between zero and one. This limiting number is the event's probability. A probability of zero means the event never occurs; one means it occurs every time. The sum of probabilities for all distinct outcomes in a sample space must equal one.

This stabilizing behavior is governed by one of statistics' most fundamental principles: the law of large numbers. It states that as the number of independent trials of a chance process increases, the observed relative frequency of an event approaches its true probability.

Consider flipping a balanced coin ten times. We might see seven heads, a relative frequency of point seven. This doesn't mean the true probability is point seven; ten flips are too few. But if we flip the coin 10,000 times, we might get 5,020 heads, a relative frequency of point five zero two. With hundreds of thousands of flips, the proportion of heads will move closer and closer to point five.

It's crucial to understand what the law of large numbers does not say. It does not imply past outcomes force future ones to balance out. If a fair coin lands on heads five times in a row, the coin has no memory; the probability of heads on the sixth flip remains point five. The law of large numbers works not by self-correction, but by dilution. Those initial extra heads become negligible when divided by tens of thousands of future flips.

By anchoring probability in long-run relative frequency, sample spaces, and events, we gain a firm foundation for measuring uncertainty. In our next lesson, we will build on these definitions to see how the probabilities of related events interact, exploring the complement rule and the addition rule.

## Key ideas

- A sample space is the set of all possible outcomes of a chance process, which can be discrete or continuous, and an event is a specific collection of those outcomes.
- For equally likely outcomes, the probability of an event is the number of favorable outcomes divided by the total number of outcomes in the sample space.
- Under the frequentist interpretation, the probability of an event is its relative frequency over a very large number of repeated trials, ranging from zero for an impossible event to one for a certain event, with the probabilities of all distinct outcomes in a sample space summing to one.
- The law of large numbers states that as the number of independent trials increases, the observed proportion of an event's occurrences approaches its true probability.
- The law of large numbers operates through dilution over many trials, not through self-correction or memory of past outcomes.
