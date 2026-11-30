# Bayes' Theorem with Natural Frequencies

Imagine you get a positive result on a medical test for a very rare disease. Your mind might immediately jump to conclusions, perhaps imagining the worst. But what does a positive test result really mean, especially when the condition itself is uncommon? This question is often surprisingly difficult to answer intuitively. However, we can clarify it using the logic of Bayes' theorem, particularly when we reason with natural frequency counts. In our last lesson, we explored how tree diagrams can help us visualize sequences of events and calculate probabilities, and those ideas will be quite useful here.

The challenge in interpreting test results comes from combining several pieces of information: how common the condition is in the first place, how good the test is at detecting it when present, and how good the test is at not detecting it when absent. Let's define these key ideas. The base rate, sometimes called prevalence, is the proportion of the overall population that actually has the condition. Then there's the test's accuracy. The true positive rate is the probability that the test correctly identifies someone who does have the condition as positive. This is also known as the test's sensitivity. Conversely, the false negative rate is the probability that the test incorrectly says someone doesn't have the condition, even though they do. On the other side, the false positive rate is the probability that the test incorrectly identifies someone who doesn't have the condition as positive. And the true negative rate is the probability that the test correctly identifies someone who doesn't have the condition as negative. This is also known as the test's specificity.

When we try to figure out the probability of actually having the condition given a positive test result, our intuition often falls short because we tend to focus too much on the test's accuracy and too little on the base rate. This is where reasoning with natural frequencies can be incredibly helpful. Instead of working with abstract conditional probabilities, we can imagine a large, representative group of people and convert all these probabilities into simple counts. This makes the logic much more transparent.

Let's walk through an example. Suppose a particular rare medical condition affects one percent of the population. There's a test for this condition that has a true positive rate, or sensitivity, of ninety percent; in other words, if someone has the condition, the test will correctly identify them as positive ninety percent of the time. However, it also has a false positive rate of five percent; that is, if someone doesn't have the condition, the test will incorrectly show a positive result five percent of the time. Let's determine the probability that someone actually has the condition, given a positive test result.

To use natural frequencies, let's imagine a population of ten thousand people.
First, apply the base rate. One percent of ten thousand people means one hundred people have the condition. The remaining nine thousand nine hundred people do not have the condition.
Next, let's look at the test results for these two groups.
Among the one hundred people who have the condition:
A true positive rate of ninety percent means that ninety percent of one hundred people, or ninety people, will test positive. These are the true positives.
The remaining ten percent of one hundred people, or ten people, will test negative. These are the false negatives.

Now, consider the nine thousand nine hundred people who do not have the condition:
A false positive rate of five percent means that five percent of nine thousand nine hundred people, which is four hundred ninety-five people, will test positive. These are the false positives.
The remaining ninety-five percent of nine thousand nine hundred people, or nine thousand four hundred five people, will test negative. These are the true negatives.

Now for the crucial step: how many people total tested positive? We add the true positives and the false positives: ninety people plus four hundred ninety-five people equals five hundred eighty-five people who tested positive.
Out of these five hundred eighty-five people who tested positive, how many actually have the condition? Only the ninety true positives.
So, the probability of actually having the condition given a positive test result is ninety divided by five hundred eighty-five. This calculation gives us approximately zero point one five four, or about fifteen point four percent.

This result is often surprising. Even with a test that seems quite accurate, if the base rate of the condition is very low, a positive test result still leaves a high probability that you don't have the condition. This fifteen point four percent represents our updated belief about having the condition after receiving a positive test result, taking into account the prior base rate and the test's accuracy. This process of updating our probabilities is the essence of Bayes' theorem. In words, the posterior probability of having the condition, given a positive test result, equals the sensitivity of the test multiplied by the prior probability of having the condition. This product is then divided by the sum of two terms: first, that same product of sensitivity and prior probability, and second, the false-positive rate multiplied by one minus the prior probability. It allows us to rationally interpret evidence by combining it with our existing knowledge, moving from an initial probability, or prior, to a revised probability, or posterior.

Understanding how to quantify uncertainty and update probabilities like this is a cornerstone of statistical reasoning. Next, we'll expand on the idea of quantifying outcomes by introducing discrete random variables, which are a way of assigning numerical values to the results of random events, and we'll explore how to find their expected value.

## Key ideas
- Bayes' theorem helps us update the probability of an event based on new evidence, often revealing counter-intuitive results for rare conditions.
- The base rate, or prevalence, of a condition significantly influences the meaning of a positive test result.
- The terms sensitivity and specificity represent the true positive rate and true negative rate of a test, respectively.
- False positive rates and false negative rates are crucial components in interpreting test accuracy.
- Reasoning with natural frequency counts, by imagining a large population and converting probabilities into counts, makes the logic of Bayes' theorem more accessible.
