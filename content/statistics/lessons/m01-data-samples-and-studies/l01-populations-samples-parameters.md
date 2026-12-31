# Populations, Samples, Parameters, and Statistics

Usually on the first Friday of the month, the United States Bureau of Labor Statistics announces the national unemployment rate. The figure describes a labor force of well over a hundred million people, yet almost none of them are asked. The number comes from the Current Population Survey, which the Census Bureau carries out each month by interviewing people in about sixty thousand households. How can a few tens of thousands of households speak for a whole country, and how far should we trust what they say?

Every statistical investigation passes through four stages. First comes a question about a group, stated precisely enough that it could be settled if we could see everyone. For unemployment it is this: of all the people who either have a job or are available for one and have looked recently, what share have no job? Second comes data collection, a plan for whom to measure and how. Third comes analysis, summarizing what the data show. Fourth comes a conclusion about the original question, with an honest statement of how uncertain it is. No clever analysis rescues data that were gathered badly.

Two words keep the stages straight. The population is the entire group the question is about. The sample is the part of the population that is actually measured. For the unemployment survey, the population is, roughly, everyone in the country aged sixteen or older who is not in the military or living in an institution such as a prison. The sample is the people living in that month's interviewed households.

Two more words name the numbers. A parameter is a number that describes the population, such as the true unemployment rate across the whole country. A parameter is fixed, but we almost never know it. A statistic is a number computed from the sample, such as the unemployment rate among the people interviewed. A statistic is known as soon as the data are in, but it would come out differently in a different sample. Remember the pairs by first letters: population with parameter, sample with statistic. In later lessons you will hear the usual names: the population mean is mu, the sample mean x bar, the population proportion p and the sample proportion p hat.

To see how well a statistic estimates a parameter, take a made-up population small enough to see completely: five shops on one street, with one, two, three, four and ten employees.

Step one: find the parameter. The five shops employ twenty people in all, so the population mean is twenty divided by five, which is four employees per shop.

Step two: draw a sample of two shops by chance, say the shops with one and three employees. The sample mean is two, which misses the parameter by two.

Step three: draw another sample, the shops with two and ten employees. The sample mean is six, which misses by two in the other direction.

Step four: list all ten possible pairs of shops. Their sample means run from one and a half up to seven, and not one of them equals four. The six pairs that leave out the large shop all come in low. The four pairs that include it all come in high.

Step five: average the ten sample means. They add to forty, so their average is exactly four, the parameter.

That small case holds two facts the rest of this course builds on. First, a statistic varies from sample to sample, a property called sampling variability. Any single estimate is off by some amount, and the gap between a statistic and its parameter that comes from the luck of the draw is called sampling error. It is not a blunder, just the price of looking at part instead of the whole. Second, when the sample is chosen by chance, the method has no tilt: averaged over all the samples it could have produced, it lands on the truth. That is why the unemployment figure deserves trust: no single month is exact, but the method does not lean, and its typical error can be calculated.

The usual mistake is to think a sample must include a large fraction of the population to be accurate. Sixty thousand households is a small sliver of the country, yet it is plenty. As long as the sample is a small part of a large population, its accuracy depends on how many are measured and how they are chosen, and hardly at all on what fraction of the population that is. The module on sampling distributions and confidence intervals shows why, and measures the typical error exactly.

Your turn. A made-up town's records show that the mean age of all its 8,000 residents is forty-one. A reporter asks fifty people at the town's farmers' market whether they own a dog, and twenty say yes, which is forty percent. Which number is a parameter, and which is a statistic? Answer before going on.

The mean age of forty-one is a parameter, because it describes every resident, taken from the town's own records. The forty percent is a statistic, computed from fifty people. Notice also that shoppers at a market were not chosen by chance, so the reporter's number may lean one way. How samples should be chosen, and how they go wrong, is the subject of the lesson on sampling methods and bias.

You can now name the population, sample, parameter and statistic in any study, and explain why an honest sample's number is wrong by some amount yet right on average.

## Key ideas

- A statistical investigation moves from a precise question, through data collection and analysis, to a conclusion that states its uncertainty.
- The population is the whole group a question is about, and the sample is the part actually measured.
- A parameter describes the population and is fixed but usually unknown, while a statistic is computed from a sample and varies from sample to sample.
- In the five-shop example, no sample of two gives the population mean of four, but the ten possible sample means average exactly four.
- Sampling error is the chance gap between a statistic and its parameter, and a sample's accuracy depends on its size and how it was chosen, not on what fraction of the population it covers.
