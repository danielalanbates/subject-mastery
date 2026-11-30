# Discrete Random Variables and Expected Value

Imagine you're running a coffee shop, curious about how many customers order a specialty latte between nine and ten in the morning. Each day, the number might differ: zero, one, five, or more. While you can't predict the exact count, you know the possible outcomes and might sense which are more likely. This numerical outcome, determined by a random process, is what statisticians call a random variable.

A random variable is a variable whose value is a numerical outcome of a random phenomenon. We typically use capital letters, like X or Y, to denote random variables. The specific values a random variable can take are denoted by lowercase letters, like x or y. For our coffee shop, the random variable X could be "the number of specialty lattes ordered." Its values, x, could be zero, one, two, and so on.

When a random variable can take only a countable number of distinct values, it's called a discrete random variable. These values are often integers, representing counts like the number of heads in coin flips or customers arriving in an hour. You can't have, for example, two point five customers. In contrast, a continuous random variable can take any value within a range, such as a person's height. We will explore continuous random variables in a later lesson.

For a discrete random variable, its probability distribution, also known as its probability mass function or PMF, lists the possible values and their likelihoods. It pairs each possible value of the random variable with its probability. Each individual probability must be between zero and one, inclusive, and the sum of all probabilities for all possible values must equal one. This aligns with the fundamental rules of probability.

Let's illustrate with a simple example: flipping two fair coins. Let X be the discrete random variable representing the number of heads. The possible values for X are zero, one, and two. The four equally likely outcomes are Tail-Tail, Tail-Head, Head-Tail, and Head-Head. The probability of zero heads is zero point two five. The probability of one head is zero point five zero. The probability of two heads is zero point two five. These probabilities sum to one, forming a valid distribution.

Once we have a probability distribution, we can describe its characteristics, much like describing the center and spread of a data set. For a random variable, the center is its expected value, often denoted as E of X or mu sub X. The expected value is the long-run average value of the random variable over many repetitions. It might not be a value the variable ever takes; for instance, the expected number of children in a family could be two point three. The expected value exists only if the sum of the absolute value of each outcome multiplied by its probability is finite.

To calculate the expected value of a discrete random variable, you multiply each possible value by its probability, then sum these products. For our two-coin flip example, the expected value of X, the number of heads, is calculated as: (zero times zero point two five) plus (one times zero point five zero) plus (two times zero point five zero). This sums to one point zero. So, the expected value of heads in two coin flips is one. Over many pairs of flips, the average number of heads observed would be one.

To describe the spread of a discrete random variable, we use its standard deviation, denoted as sigma sub X. It measures the typical distance of a value from its expected value. First, calculate the variance: the sum of each value minus the expected value, squared, multiplied by its probability. The standard deviation is the square root of this variance. For our two-coin flip example, the variance is zero point five zero, and the standard deviation is approximately zero point seven zero seven. An alternative variance formula is the expected value of X squared minus the square of the expected value of X.

Understanding discrete random variables and their distributions, along with their expected value and standard deviation, provides a powerful way to model random phenomena involving counts. In our next lesson, we'll explore two particularly useful discrete probability distributions: the binomial and geometric distributions, which apply to specific types of common experiments.

## Key ideas
- A random variable is a numerical outcome of a random process.
- A discrete random variable can take on only a countable number of distinct values, often integers.
- The probability distribution for a discrete random variable, also called its probability mass function or PMF, assigns a probability to each possible value, with probabilities between zero and one, and summing to one.
- The expected value of a discrete random variable is its long-run average, calculated by summing the products of each value and its probability, and exists only if the sum of the absolute value of each outcome times its probability is finite.
- The standard deviation of a discrete random variable measures the typical spread of its values around the expected value, calculated as the square root of the variance.
