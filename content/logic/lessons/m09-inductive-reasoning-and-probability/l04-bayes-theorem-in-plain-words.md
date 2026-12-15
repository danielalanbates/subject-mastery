# Bayes Theorem in Plain Words

Imagine a doctor tells you that a quick blood test for a rare illness has come back positive. Your mind jumps to the worst case. Yet the illness affects only one person in a thousand. The test catches nearly every true case, but it also raises a false alarm about five percent of the time. How likely is it that you actually have the disease? The answer is much lower than most people expect, and a simple calculation shows why.

In the previous lesson we saw how ignoring the base rate makes a rare event feel common. That mistake is called the base rate fallacy. Bayes theorem gives a precise rule for correcting it. It blends what we believed before the test with what the test result tells us now. The theorem does not replace intuition. It makes the hidden arithmetic open to inspection.

Let us name the three ingredients. The prior probability is your best estimate before the new evidence arrives. The posterior probability is your updated estimate after you have seen the evidence. Between them sits the likelihood, and here care is needed. There are really two likelihoods. One is the chance of seeing the evidence if the hypothesis is true. The other is the chance of seeing the same evidence if the hypothesis is false. Neither one is a belief about the hypothesis. Each is the chance of the evidence under an assumption.

Here is the rule in plain words. Take each possible world, and multiply your prior for that world by how likely the evidence would be in it. Then add those products together to get the total chance of seeing the evidence at all. Finally, divide the product for the world you care about by that total. The answers across all the worlds then add up to one hundred percent.

Now the clinic, told with people instead of percentages. Picture one hundred thousand people tested. One in a thousand is sick, so one hundred people are sick. The test catches ninety nine percent of them, so ninety nine sick people test positive. The other ninety nine thousand nine hundred are healthy. Five percent of them, which is four thousand nine hundred and ninety five people, also test positive. So about five thousand people test positive, and only ninety nine of them are really sick. Ninety nine out of roughly five thousand is about two percent. That is the posterior.

Notice the two questions that people confuse. One is: if you are sick, how likely is a positive test? That is ninety nine percent. The other is: if you have a positive test, how likely are you to be sick? That is about two percent. They are different questions with different answers. Mixing them up is the core error Bayes corrects.

A second example is an email spam filter. Suppose ten percent of incoming mail is spam. The word "free" appears in eighty percent of spam but only five percent of legitimate mail. Take the spam world first. Ten percent times eighty percent gives eight percent. Take the legitimate world next. Ninety percent times five percent gives four and a half percent. The total is twelve and a half percent. Divide eight by twelve and a half, and you get about sixty four percent, nearly two thirds. One clue moved the estimate a long way, because the prior was not tiny.

The posterior from one round becomes the prior for the next piece of evidence. Suppose a second test is run and it also comes back positive. Suppose also that the two tests make errors independently, given whether the person is truly sick or healthy. That condition matters. Then you start from two percent and update again. The result is about twenty eight percent. That is higher, but still far from certain. A negative result would have pushed the number down instead. Evidence raises a probability when it is more likely if the hypothesis is true, and lowers it when it is more likely if the hypothesis is false.

The lesson of Bayes is that sound belief revision is disciplined arithmetic, not a gut feeling. The base rate must stay in the calculation. Evidence is never absolute. Its force depends on how much more likely it is under one hypothesis than under its rivals. Keeping that in mind makes your confidence honest and easy to check.

Next we turn from updating beliefs to choosing actions, using expected value and decision trees.

## Key ideas
- Bayes theorem turns a prior belief and new evidence into a posterior belief by weighing every possible world.
- A likelihood is the chance of the evidence under one assumption, so it is not a belief about the hypothesis.
- The chance of a positive test given disease is different from the chance of disease given a positive test.
- With a rare condition, even an accurate test can leave a positive result at only about two percent.
- Repeated updating can raise or lower a probability, reusing the same test figures assumes the errors are independent, and a second positive here reaches only about twenty eight percent.
