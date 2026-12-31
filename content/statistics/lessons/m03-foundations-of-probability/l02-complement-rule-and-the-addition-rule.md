# The Complement Rule and the Addition Rule

In a 1983 paper, the psychologists Amos Tversky and Daniel Kahneman reported what happened when they described an invented woman named Linda. In their sketch, paraphrased here, Linda is thirty-one, single, outspoken and very bright. She studied philosophy, and as a student she cared deeply about discrimination and social justice and took part in antinuclear demonstrations. People were asked which is more probable: that Linda is a bank teller, or that Linda is a bank teller and active in the feminist movement. A large majority chose the second. Whatever Linda is like, that answer cannot be right. Every feminist bank teller is a bank teller, so the second event sits inside the first and can never be more probable. So how must the probabilities of "not", "or" and "both" fit together?

Start with "not". The complement of an event E is the event that E does not happen: every outcome in the sample space that is not in E. Between them, an event and its complement contain every outcome exactly once, and the probabilities of all the outcomes add to one. So the probability of the complement is one minus the probability of the event. For the two births of the previous lesson, the complement of "at least one girl" is "boy then boy", with probability one quarter, which is why "at least one girl" has probability three quarters.

The complement earns its keep with "at least one". At least one defect, at least one failure or at least one match can happen in many ways, but the complement, none at all, happens in only one. Later lessons use this move again and again.

Now "or". In probability, "E or F" means that at least one of the two events happens, possibly both. Two events are mutually exclusive, also called disjoint, when they cannot happen together. For mutually exclusive events, the probability of E or F is the probability of E plus the probability of F, because no outcome is counted twice. "Both boys" and "both girls" are mutually exclusive, so the chance that two births are the same sex is one quarter plus one quarter, one half.

When events can happen together, plain adding counts the shared outcomes twice, once with each event. The general addition rule repairs that. The probability of E or F is the probability of E plus the probability of F, minus the probability of E and F together. The subtraction removes the overlap's second copy. For mutually exclusive events the overlap is zero, and the general rule reduces to plain adding.

A worked case with made-up figures. Among a factory's phones, six percent have a scratched screen, four percent have a faulty battery, and one percent have both. What is the chance that a phone picked at random has at least one of these defects?

Step one: add the two probabilities. Point zero six plus point zero four is point one zero. That counts the phones with both defects twice.

Step two: subtract the overlap once. Point one zero minus point zero one is point zero nine, so the chance of at least one defect is nine percent.

Step three: use the complement. The chance of a phone with neither defect is one minus point zero nine, which is point nine one.

Step four: check with counts. Think of 1,000 phones. Sixty are scratched and forty have a bad battery, but ten of those are the same phones. So fifty are scratched only, thirty have a bad battery only and ten have both, which makes ninety with a defect and nine hundred ten without. The counts agree with the rule.

The overlap also settles Linda. "Teller and feminist" is the overlap of two events, and an overlap is part of each event, so its probability can never exceed the probability of either one. In the same way, "E or F" contains each event, so its probability is never less than the larger of the two.

The usual mistake is adding the probabilities of events that overlap. A forecast of a sixty percent chance of rain on Saturday and sixty percent on Sunday does not mean a one hundred twenty percent chance of a wet weekend, which is impossible. Rain on one day does not rule out rain on the other. What the rules do say is that the chance of rain on at least one day lies between sixty and one hundred percent, and pinning it down needs the overlap. If the chance of rain on both days were forty percent, the chance of at least one wet day would be sixty plus sixty minus forty, which is eighty percent.

Your turn. In a made-up town, thirty percent of households have a dog, twenty-five percent have a cat, and ten percent have both. What share of households has neither? Answer before going on.

First find dog or cat: thirty plus twenty-five minus ten gives forty-five percent. Neither is the complement, one hundred minus forty-five, so fifty-five percent of households have neither a dog nor a cat. Adding without subtracting the overlap would have left only forty-five percent with neither, which is wrong.

You can now find the probability that an event fails to happen, and the probability that at least one of two events happens, subtracting the overlap whenever the events can occur together. When the overlap itself has to be read from data, a two-way table of counts is the tool.

## Key ideas

- The complement of an event is the event that it does not happen, its probability is one minus the event's probability, and it turns "at least one" into "none".
- For mutually exclusive events, which cannot happen together, the probability that at least one happens is the sum of their probabilities.
- The general addition rule says the probability of E or F is the probability of E plus the probability of F minus the probability of both, because plain adding counts the overlap twice.
- With six percent of phones scratched, four percent with a faulty battery and one percent with both, nine percent have at least one defect and ninety-one percent have neither.
- The probability that two events both happen can never exceed the probability of either one, which is why the popular answer about Linda fails.
