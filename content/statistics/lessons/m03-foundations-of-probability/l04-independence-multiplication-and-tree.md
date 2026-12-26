# Independence, Multiplication, and Tree Diagrams

In November 1999 an English solicitor, Sally Clark, was convicted of murdering her two baby sons, who had died suddenly in 1996 and 1998. At her trial the pediatrician Roy Meadow told the jury that the chance of two sudden infant deaths in a family like hers was about one in seventy-three million. He reached that figure by taking one in 8,543, a study's estimate for a single such death in a comparable family, and squaring it. In 2001 the Royal Statistical Society publicly criticized the calculation, and in 2003 her convictions were overturned on appeal. What was wrong with squaring?

Squaring is the multiplication rule for independent events, and it is only as good as the independence behind it. Two events are independent when knowing that one has happened does not change the probability of the other. In the language of the previous lesson, E and F are independent when the probability of F given E equals the plain probability of F. If the conditional probability differs from the plain one, even a little, the events are dependent, and knowing one tells you something about the other.

Where does multiplying come from? Rearrange the definition of conditional probability. The probability of E and F together equals the probability of E times the probability of F given E. This is the general multiplication rule, and it holds for any two events. It says: first E must happen, and then, in the world where E has happened, F must happen too. If the events are independent, the probability of F given E is just the probability of F, and the rule shrinks to multiplying the two plain probabilities.

Now the Clark case comes into focus. Squaring one in 8,543 treats a second sudden infant death as independent of the first. But babies in one family share genes and a home, and there are good reasons to expect that some families carry a higher risk. If so, the probability of a second death given a first is larger than one in 8,543, and the true chance of two deaths is far larger than one in seventy-three million. The figure carried a second error as well. It was the probability of two such deaths in an innocent family, not the probability of innocence given two deaths, which is the prosecutor's fallacy from the previous lesson. Double murder by a parent is also extremely rare, and the two rare explanations must be compared with each other.

Multi-stage problems are easiest to organize with a tree diagram, which can be followed in words. Start at a single point. Draw one branch for each outcome of the first stage, labelled with its probability. From the end of each branch, draw branches for the second stage, labelled with conditional probabilities, given what happened on the first. To find the chance of a whole path, multiply along it.

A worked case with made-up numbers. A drawer holds five batteries, and two of them are dead. You take out two, one after the other, without putting the first back.

Step one: the first stage. The first battery is good with probability three fifths and dead with probability two fifths.

Step two: the second stage after a good first battery. Four batteries remain, two good and two dead, so the second is good with probability two quarters and dead with probability two quarters.

Step three: the second stage after a dead first battery. Four remain, three good and one dead, so the second is good with probability three quarters and dead with probability one quarter.

Step four: multiply along each of the four paths. Good then good is three fifths times two quarters, which is three tenths. Good then dead is also three tenths. Dead then good is two fifths times three quarters, again three tenths. Dead then dead is two fifths times one quarter, one tenth. The four paths add to one, as every complete tree must.

Step five: test for independence. Overall, the second battery is dead on two paths, three tenths plus one tenth, which is two fifths. But given that the first was dead, the second is dead with probability only one quarter. The conditional and plain probabilities differ, so the draws are dependent. Had you put the first battery back before drawing again, the second draw would be independent of the first, and the chance of two dead batteries would be two fifths times two fifths, four twenty-fifths.

The usual mistake, the one made in the Clark trial, is to multiply plain probabilities without checking independence. A second confusion is between independent and mutually exclusive events. Mutually exclusive events cannot happen together, so if one happens, the other's chance drops to zero. That is the strongest possible dependence, not independence.

Your turn. In a made-up town, forty percent of adults drink coffee daily, thirty percent jog, and twelve percent do both. Are coffee drinking and jogging independent here? Answer before going on.

Multiply the plain probabilities: point four times point three is point one two, exactly the share who do both. Put another way, the chance of jogging given coffee is point one two divided by point four, which is point three, the same as the plain chance of jogging. Knowing that someone drinks coffee tells you nothing about whether they jog, so the two are independent.

You can now test two events for independence, find the chance that both happen with the general multiplication rule, and lay out a multi-stage problem as a tree, multiplying along paths and adding across them.

## Key ideas

- Two events are independent when the probability of one, given the other, equals its plain probability.
- The general multiplication rule says the probability of E and F is the probability of E times the probability of F given E, and it reduces to multiplying plain probabilities only for independent events.
- In the Sally Clark trial, squaring one in 8,543 to get about one in seventy-three million wrongly assumed that two infant deaths in one family were independent.
- A tree diagram puts conditional probabilities on its later branches, multiplies along each path, and its complete set of paths adds to one.
- Drawing two of five batteries with two dead, without replacement, gives two dead with probability one tenth, and the draws are dependent.
- Mutually exclusive events with positive probabilities are always dependent, never independent.
