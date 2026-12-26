# Reasoning Under Uncertainty

In the mid-1970s a Stanford program called Mycin advised doctors on bacterial infections of the blood. Its rules did not end with therefore. A published example said, in substance, that if an organism stains gram-negative, is rod-shaped and grows without oxygen, there is suggestive evidence, with strength six tenths, that it belongs to the group of bacteria called Bacteroides. Why did a program built from rules need a number at the end of each one, and what is the right way to reason with such numbers?

Logic, as the previous lesson used it, assumes three things: that every statement is either true or false, that rules have no exceptions, and that we know the facts that matter. Real problems break all three, in different ways, and each break has its own remedy. Keeping them apart is the main skill of this lesson.

The first break is exceptions. John McCarthy called it the qualification problem: almost any rule about the real world needs an endless list of qualifications to be strictly true. A car starts when the key is turned, unless the battery is flat, the tank is empty, the exhaust is blocked, and so on without end. One remedy is default reasoning: conclude the usual thing unless there is evidence of an exception, and withdraw the conclusion if such evidence arrives. Told only that the key was turned, a default reasoner concludes that the car starts; told also that the battery is flat, it withdraws that conclusion. Reasoning of this kind is called non-monotonic, because adding a fact can remove a conclusion, which never happens in classical logic. Raymond Reiter and McCarthy each published a formal system for it in 1980.

The second break is noisy and incomplete evidence. A stain result points toward a group of bacteria without proving it. Here the remedy is a degree of belief, a number saying how strongly the evidence supports a conclusion. Mycin's numbers, called certainty factors, ran from minus one, certainly false, to plus one, certainly true.

The third break is vagueness. Is a room at twenty-four degrees Celsius warm? Nothing is uncertain there; the word warm simply has no sharp edge. Lotfi Zadeh's fuzzy logic, introduced in 1965, handles this by letting a statement be true to a degree, so the room might be warm to degree seven tenths. Fuzzy truth and degree of belief are easily confused, but they answer different questions: how well a vague word fits a known case, versus how likely a precise statement is to be true.

Here is the worked case: how Mycin combined evidence, with made-up figures in its style. Two rules support the same conclusion about an organism. For two positive certainty factors, the combining rule was to take the first, then add the second multiplied by the gap between the first and one.

Step one: the first rule gives six tenths.

Step two: the second rule gives five tenths. The gap between six tenths and one is four tenths, and five tenths of that is two tenths. The combined certainty is eight tenths.

Step three: a third rule, also five tenths, arrives. The gap is now two tenths, and half of it is one tenth, giving nine tenths.

The combining rule has sensible features. Agreeing evidence raises belief, the result never passes one, and the order in which evidence arrives makes no difference.

Now a check. Two rules support a conclusion with certainty factors of four tenths and five tenths. What is the combined certainty factor? Answer before going on.

Seven tenths. The gap after four tenths is six tenths, and five tenths of that is three tenths; four tenths plus three tenths is seven tenths.

Here is the catch, and it is the usual mistake of this whole style of reasoning: treating pieces of evidence as independent when they are not. Suppose the second and third rules in the worked case both rested on the same laboratory test. The combining rule cannot tell, so it raised belief from eight tenths to nine tenths on what was really one piece of evidence counted twice. Analyses in the 1980s showed that certainty factors behave consistently with probability only under strong independence assumptions that real medical evidence often violates. Certainty factors also ignored how common each infection is to begin with.

Mycin itself, with several hundred rules, performed well. In a blinded evaluation published in 1979, outside specialists rated its choices of antibiotic acceptable at least as often as those of the Stanford physicians judged alongside it. Even so, it was never used routinely on patients, a reminder that accuracy in a test is only one step toward use in practice.

The lesson the field drew was not that degrees of belief were a mistake, but that they needed a sound mathematical basis, one that handles dependence between pieces of evidence and the starting rate of each hypothesis explicitly. That basis is probability theory, which the next lesson puts to work.

You can now tell exceptions, noise and vagueness apart, name the remedy for each, combine certainty factors by hand, and explain why counting dependent evidence twice inflates confidence.

## Key ideas

- Real-world reasoning breaks classical logic in three different ways: rules have exceptions, evidence is noisy or missing, and words are vague.
- Default reasoning concludes the usual case and withdraws the conclusion when an exception appears, so adding a fact can remove a conclusion.
- Fuzzy logic measures how well a vague word fits a case, which is different from a degree of belief in a precise statement.
- Mycin combined two positive certainty factors by adding the second times the gap between the first and one, so six tenths and five tenths gave eight tenths.
- Combining dependent evidence as if it were independent counts the same information twice and inflates confidence.
