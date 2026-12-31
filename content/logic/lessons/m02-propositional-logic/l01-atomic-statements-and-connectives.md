# Atomic Statements and Connectives

In the third century BCE, the Greek poet Callimachus wrote, as Sextus Empiricus reported about four centuries later, that even the crows on the rooftops were cawing about which conditionals are true. The logicians of Athens were arguing over a question that sounds simple: when is a sentence of the form “if this, then that” true? The logician Philo gave an answer that modern logic still uses, and Philo's teacher Diodorus Cronus rejected it. To understand Philo's answer, we first need the general idea behind it: the truth of a compound sentence can be computed from the truth of its parts.

Module one treated statements as whole units. Now we look inside them. An atomic statement is one that contains no smaller statement as a part, such as the sentence the river is frozen. A compound statement is built from atomic statements by words called connectives. We will name atomic statements with capital letters, so that P might stand for the river is frozen, and Q for the ferry is running.

Each connective has a rule that fixes the truth of the compound from the truth of its parts.

Negation, “not P,” is true exactly when P is false. It flips the truth value and does nothing else.

Conjunction, “P and Q,” is true exactly when both parts are true. If either part is false, the whole is false. Logic treats “but” and “although” as conjunctions too, since “but” adds a note of surprise, not a new claim.

Disjunction, “P or Q,” is true when at least one part is true, and false only when both are false. Logic's “or” is inclusive: it allows both. When we mean one or the other but not both, we must say “but not both,” and that adds a second claim.

The conditional, “if P then Q,” has two named parts. The antecedent is the part after “if”; the consequent is the part after “then.” Philo's rule is that a conditional is false in exactly one case: when the antecedent is true and the consequent is false. In every other case it is true. Here is the reason, by way of a promise. “If you finish the report by Friday, you get Monday off.” The promise is broken only if you finish and do not get Monday off. If you never finish, nothing you are given or refused breaks it. Modern logic calls Philo's version the material conditional and uses it throughout this course. Logicians still debate whether it captures everything ordinary “if” means, as Diodorus would have insisted, and the upper-division courses return to that debate. One more phrase belongs here: “P only if Q” means “if P then Q.” The “only if” marks the consequent.

Here is a real definition taken apart. The United States National Weather Service defines a blizzard, roughly, by three conditions. There must be sustained wind or frequent gusts of thirty-five miles an hour or more. There must be considerable falling or blowing snow that frequently cuts visibility below a quarter of a mile. And these conditions must last three hours or longer.

Step one: name the parts. Let W stand for the first condition, about the wind. Let V stand for the second, about snow and visibility. Let T stand for the third, about duration.

Step two: find the main connective, the one that joins the largest pieces of the whole. The definition joins the three parts with “and.” So “this storm is a blizzard” is true exactly when W and V and T are all true.

Step three: look inside the parts. W is itself a disjunction of sustained wind and frequent gusts, and V a disjunction of falling and blowing snow. Snow both falling and blowing counts, which is the inclusive “or” that logic uses by default.

Step four: test a storm. Suppose gusts reach forty miles an hour, snow is falling and blowing, visibility is under a quarter mile, but the conditions last two hours. W and V are true, T is false, and so the conjunction is false. A fierce storm, but not a blizzard by definition.

The usual mistake is to misplace a “not.” “It is not the case that the storm had both high wind and low visibility” is true if either part fails. “The storm had neither high wind nor low visibility” is true only if both fail. The first denies a conjunction; the second is a conjunction of two denials. A storm with high wind and clear air makes the first true and the second false. When you hear “not,” ask what it covers: one atomic statement, or a whole compound?

Your turn. Another storm brings gusts of forty miles an hour for five hours, but the snow is light, and visibility stays at two miles. First, is “this storm is a blizzard” true? Second, is “if this storm is a blizzard, then visibility fell below a quarter mile” true? Answer before going on.

First, it is false, because V is false, and one false part sinks the conjunction. Second, the conditional is true. Its antecedent, “this storm is a blizzard,” is false, and by Philo's rule a conditional with a false antecedent is true. That matches the promise: a rule about blizzards is not broken by a storm that is not one.

You can now name atomic statements, find the main connective of a compound, and work out its truth from its parts using the rules for not, and, or, and if then.

## Key ideas
- An atomic statement contains no smaller statement, and a compound statement is built from atomic statements by connectives.
- Negation flips a truth value, a conjunction is true only when both parts are true, and an inclusive disjunction is false only when both parts are false.
- A material conditional, following Philo's rule, is false only when its antecedent is true and its consequent is false, and P only if Q means if P then Q.
- The Weather Service's blizzard definition is a conjunction of three conditions, so a storm that fails any one of them is not a blizzard.
- “Not both P and Q” is true when either part fails, while “neither P nor Q” is true only when both fail.
