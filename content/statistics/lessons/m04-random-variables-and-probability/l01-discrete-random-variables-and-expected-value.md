# Discrete Random Variables and Expected Value

An American roulette wheel has thirty-eight pockets: the numbers one through thirty-six, plus zero and double zero. Bet one dollar on a single number and, if the ball lands there, the casino pays thirty-five dollars and you keep your stake. That payout would be fair on a wheel with thirty-six pockets. With thirty-eight, the casino can count on keeping about five cents of every dollar bet, however lucky one player is. How can a game of pure chance have a predictable value?

The answer starts with a new idea. A random variable is a number whose value is decided by the outcome of a chance process: the payout of a bet, the number of defective parts in a box. A random variable is discrete when its possible values can be listed one by one, as counts and payouts can. Its probability distribution gives every possible value together with its probability. Each probability lies between zero and one, and together they add to one.

The expected value of a random variable, also called its mean and often written with the Greek letter mu, is found by multiplying each possible value by its probability and adding the results. Why that recipe? Think of many plays. By the law of large numbers from the previous module, each value turns up in close to its probability's share of the plays. So the average result per play settles toward each value weighted by its probability. The expected value is the long-run average per play.

A worked case: the one-dollar bet on a single number. Call the bettor's net gain in dollars the random variable.

Step one: write the distribution. The ball lands on your number with probability one in thirty-eight, and you gain thirty-five dollars. Otherwise, with probability thirty-seven in thirty-eight, you lose your dollar, a gain of negative one. The two probabilities add to one.

Step two: find the expected value. Thirty-five times one thirty-eighth is thirty-five thirty-eighths. Negative one times thirty-seven thirty-eighths is negative thirty-seven thirty-eighths. Together they make negative two thirty-eighths of a dollar, about negative five point three cents per bet.

Step three: read it in the long run. Over a million one-dollar bets on single numbers, players as a group should expect to lose about 52,600 dollars.

Step four: measure the spread. The variance of a random variable weighs each squared distance from the mean by its probability and adds them, and the standard deviation is its square root. The value thirty-five sits about thirty-five point zero five above the mean. Squared, that is about 1,229, and one thirty-eighth of it is about thirty-two point three. The value negative one sits about point nine five below the mean. Squared, that is about point nine, and thirty-seven thirty-eighths of it is about point eight seven. The variance is about thirty-three point two, so the standard deviation is about five point seven six dollars.

Step five: compare a different bet. Eighteen of the pockets are red, and a one-dollar bet on red wins one dollar or loses one dollar. Its expected value is eighteen thirty-eighths minus twenty thirty-eighths, again negative two thirty-eighths. But its two values sit close to the mean, and its standard deviation is about one dollar. The two bets cost the same on average, yet the single number is almost six times as spread out. The expected value says what a bet costs in the long run; the standard deviation says how wild the ride is.

Notice that nothing here divides by one less than a count. In the lesson on spread, dividing by the sample size minus one corrected for estimating from a sample. A probability distribution is a model of the whole process, so its variance uses the probabilities themselves.

The usual mistake is to read the expected value as the result to expect from one play. No spin ever costs anyone five point three cents. Each spin either takes your dollar or pays thirty-five. An expected value need not even be a possible value. It describes the average over many repetitions, which is why it matters so much to the casino, which takes millions of bets, and so little as a prediction for one player's single spin.

Your turn. A made-up charity raffle sells two hundred tickets at five dollars each, with one prize worth four hundred dollars. What is the expected net gain of one ticket? Answer before going on.

The winner gains three hundred ninety-five dollars with probability one in two hundred, and everyone else loses five dollars with probability one hundred ninety-nine in two hundred. Three hundred ninety-five divided by two hundred is one point nine seven five, and five times one hundred ninety-nine divided by two hundred is four point nine seven five. The expected net gain is negative three dollars. A quicker route gives the same answer: the expected prize is four hundred divided by two hundred, two dollars, minus the five-dollar price. The charity keeps six hundred of the thousand dollars collected, three dollars a ticket.

You can now write the distribution of a discrete random variable, compute its expected value as a long-run average, and use its standard deviation to compare risks that cost the same on average.

## Key ideas

- A discrete random variable takes listable numerical values decided by chance, and its probability distribution gives each value with a probability, the probabilities adding to one.
- The expected value multiplies each value by its probability and adds the results, and by the law of large numbers it is the long-run average per repetition.
- A one-dollar single-number bet on an American wheel has an expected value of negative two thirty-eighths of a dollar, about negative five point three cents.
- The variance of a random variable weighs each squared distance from the mean by its probability, and the standard deviation, its square root, measures risk.
- A bet on red has the same expected value as a single-number bet but a standard deviation of about one dollar instead of about five point seven six.
- An expected value need not be a possible outcome and does not predict a single play.
