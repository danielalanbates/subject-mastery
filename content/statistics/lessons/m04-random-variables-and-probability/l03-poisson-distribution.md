# The Poisson Distribution

Why would a statistician care how many Prussian cavalrymen were killed by kicks from their horses? In 1898 the statistician Ladislaus Bortkiewicz published a short book called The Law of Small Numbers, and among its examples were deaths from horse kicks in Prussian army corps from 1875 to 1894. Each death was rare and impossible to foresee, yet the yearly counts followed a precise pattern. The pattern had been described decades earlier by the French mathematician Siméon Denis Poisson, in a book on probability published in 1837. When do rare, unpredictable events produce predictable counts?

The Poisson model applies when we count events in a fixed interval of time or space, and four things hold. The events happen independently of one another. They happen at a constant average rate. Two events never happen at exactly the same instant. And the count in one interval tells you nothing about the count in another. A single number fixes the whole model: the mean count per interval, often written with the Greek letter lambda.

Why should such counts follow one pattern? Think of each soldier on each day as a trial with a tiny chance of a fatal kick. That is a binomial setting with an enormous number of trials and a minute success probability. As the number of trials grows and the probability shrinks, with their product, the mean, held fixed, the binomial probabilities settle into the Poisson probabilities. In words, the Poisson probability of exactly k events is e raised to the power of negative the mean, times the mean raised to the power k, divided by k factorial. Here e is the constant about two point seven one eight, and k factorial is the product of the whole numbers from one to k, with zero factorial equal to one.

The same link explains the model's signature. A binomial count has variance equal to the number of trials times the success probability times the failure probability. When the success probability is tiny, the failure probability is almost exactly one, so the variance is almost exactly the number of trials times the success probability, which is the mean. For a Poisson count, the mean and the variance are equal.

A worked case with Bortkiewicz's numbers. A widely analyzed portion of his data covers ten cavalry corps over twenty years, two hundred corps-years in all. In one hundred nine corps-years there were no deaths, in sixty-five there was one, in twenty-two there were two, in three there were three, and in one there were four.

Step one: find the mean. The deaths add to one hundred twenty-two, and one hundred twenty-two divided by two hundred is point six one deaths per corps-year.

Step two: predict the corps-years with no deaths. The Poisson probability of zero is e to the power negative point six one, about point five four three. Times two hundred, that predicts about one hundred nine corps-years. One hundred nine were observed.

Step three: predict one death. The probability is point six one times point five four three, about point three three one. Times two hundred, that is about sixty-six, against sixty-five observed.

Step four: predict two deaths. The probability is point six one squared, divided by two, times point five four three, about point one zero one. That predicts about twenty, against twenty-two observed. For three and four deaths the model predicts about four and fewer than one, against three and one observed.

Step five: check the signature. The variance of the observed counts comes to about point six one, the same as the mean. Rare, independent accidents scattered over many soldiers produced exactly the pattern the model predicts.

The usual mistake is to use the Poisson model for counts that cluster. Customers arriving at a café come in rushes at lunchtime, and cases of a contagious illness bring more cases. When events trigger one another or the rate changes over the interval, counts vary more than the model allows, and the variance comes out well above the mean. Comparing the two is a quick first check. A second slip is to forget that the mean belongs to a particular interval: a rate of six per hour is a mean of three per half hour, and the probabilities must use the mean for the interval asked about.

Your turn. A made-up emergency department averages four arrivals per hour, steadily through the night, with arrivals independent of one another. For a half hour, what are the mean and the variance of the number of arrivals, and what is the probability of no arrivals at all? Answer before going on.

Half an hour at four per hour gives a mean of two arrivals, and for a Poisson count the variance is also two. The chance of no arrivals is e to the power negative two, about point one three five, so roughly one quiet half hour in seven or eight.

You can now say when the Poisson model fits, compute its probabilities from the mean alone, explain why its mean equals its variance, and use that equality to spot counts that cluster. The time you wait between Poisson events has a distribution of its own, and it is continuous rather than a count.

## Key ideas

- The Poisson model gives probabilities for counts of independent events that occur at a constant average rate in a fixed interval of time or space.
- The probability of exactly k events is e to the power of negative the mean, times the mean to the power k, divided by k factorial.
- The Poisson is the limit of the binomial with many trials and a tiny success probability, which is why its variance equals its mean.
- Bortkiewicz's horse-kick deaths, with a mean of point six one per corps-year, matched Poisson predictions of about one hundred nine, sixty-six and twenty corps-years with zero, one and two deaths.
- Counts whose variance is well above their mean, such as clustered arrivals or contagious illness, do not fit the Poisson model.
