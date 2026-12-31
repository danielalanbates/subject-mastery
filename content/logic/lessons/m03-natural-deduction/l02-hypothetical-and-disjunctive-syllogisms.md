# Hypothetical and Disjunctive Syllogisms

In The Sign of the Four, published in 1890, Arthur Conan Doyle has Sherlock Holmes remind Watson of a maxim Holmes often repeats: when you have eliminated the impossible, whatever remains, however improbable, must be the truth. Holmes presents it as a method of detection. A logician sees a rule of inference inside it, and also a trap. This lesson adds two rules to the proofs of the last lesson. One lets you chain conditionals together; the other lets you eliminate options. Both are valid, and the question is what each one actually guarantees.

The first rule is hypothetical syllogism. From “if P then Q” and “if Q then R,” write “if P then R.” A syllogism is an argument with two premises, and this one is called hypothetical because its premises and conclusion are all conditionals. Notice what the rule needs: the consequent of the first conditional must be exactly the antecedent of the second. That shared middle link, Q, is what makes the chain.

Why is it valid? The conclusion “if P then R” could be false only in a situation where P is true and R is false. In such a situation, Q is either true or false. If Q is true, then “if Q then R” has a true antecedent and a false consequent, so the second premise is false. If Q is false, then “if P then Q” has a true antecedent and a false consequent, so the first premise is false. Either way a premise fails. So no situation makes both premises true and the conclusion false.

The second rule is disjunctive syllogism. From “P or Q” and “not P,” write Q. Equally, from “P or Q” and “not Q,” write P. The reason is short. A disjunction is false only when both parts are false, so a true disjunction guarantees that at least one part is true. Deny one part, and the other is left standing. Holmes's maxim is this rule used again and again: list the possibilities, deny them one by one, and accept what remains.

Here is a proof that uses hypothetical syllogism, set in a made-up state with a drought plan. Let P stand for “the main reservoir fell below forty percent of capacity,” Q for “the state declared a drought emergency,” and R for “lawn watering was restricted.”

Line one, a premise: if P then Q. The plan requires an emergency declaration when the reservoir drops below forty percent.

Line two, a premise: if Q then R. An emergency declaration brings watering restrictions with it.

Line three, a premise: not R. This summer, lawn watering was not restricted.

Line four: if P then R. This follows by hypothetical syllogism from lines one and two. The middle link, the emergency declaration, drops out.

Line five: not P. This follows by modus tollens from lines four and three, because line three denies the consequent of line four. So the reservoir did not fall below forty percent.

Step six adds disjunctive syllogism. Suppose the water agency's report also says that either the reservoir fell below forty percent or a new well supplied the summer's extra demand. Line five denies the first option. By disjunctive syllogism, the new well supplied the extra demand. Every step in the chain cites a rule, and every rule is valid, so if the premises are true, so is each line.

The usual mistake with hypothetical syllogism is a chain whose links do not meet. From “if P then Q” and “if R then Q,” nothing follows about P and R. Both conditionals end at the same place, but neither leads from one to the other. Here is that pattern with real content. If a city wins its bid to host the Olympic Games, its hotels fill. If a big convention comes to town, its hotels fill. It does not follow that if the city wins the bid, a convention comes to town. Check every chain by finding the middle link: it must be the consequent of one conditional and the antecedent of the next, word for word.

The usual mistake with disjunctive syllogism is not in the rule but in the premise. The rule is valid, so the conclusion is only as good as the disjunction. Holmes's maxim works only if the list of possibilities was complete; if the true explanation was never on the list, eliminating everything else leads confidently to a falsehood. That is why a disjunction offered with only two options deserves suspicion, a theme module seven takes up as the false dilemma.

Your turn. Derive P from these premises, naming the rule for each new line. Line one: P or Q. Line two: if Q then R. Line three: not R. Answer before going on.

Line four: not Q, by modus tollens from lines two and three. Line five: P, by disjunctive syllogism from lines one and four. The order matters. Disjunctive syllogism needs the denial of one option, and here that denial was not given; it had to be derived first. Looking at what a rule needs, and asking where it could come from, is the habit that makes longer proofs possible.

You can now chain conditionals with hypothetical syllogism, eliminate options with disjunctive syllogism, explain why each is valid, and spot a broken chain or a disjunction that leaves out a possibility.

## Key ideas
- Hypothetical syllogism: from if P then Q, and if Q then R, write if P then R.
- Hypothetical syllogism requires the consequent of the first conditional to be exactly the antecedent of the second, so if P then Q and if R then Q yield nothing.
- Disjunctive syllogism: from P or Q, and not P, write Q, and from P or Q, and not Q, write P.
- Disjunctive syllogism is valid because a true disjunction has at least one true part, but its conclusion is only as reliable as the list of options in the disjunction.
- Holmes's maxim about eliminating the impossible is repeated disjunctive syllogism and works only when every real possibility was on the list.
