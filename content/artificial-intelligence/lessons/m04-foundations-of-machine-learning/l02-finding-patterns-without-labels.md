# Finding Patterns Without Labels

In 1957 Stuart Lloyd, an engineer at Bell Telephone Laboratories, needed to choose a small set of standard levels for turning a smoothly varying voice signal into digital pulses, and he devised a simple loop that picks those levels from data. His memo was not formally published until 1982. Under the name k-means, a term coined by James MacQueen in 1967, the same loop is still one of the most used methods in data analysis, and nobody tells it what the groups should be. How can an algorithm find structure in data that carries no labels, and how would anyone know whether the structure is real?

Unsupervised learning works from inputs alone. There are no answers to imitate, so the goal is to describe the data themselves: which examples resemble one another, which features move together, which cases are unusual. Each question has its own methods, and each still needs the parts named in the previous lesson, a family, a loss and a search, except that the loss now scores a description of the data rather than misses against labels.

Clustering divides examples into groups whose members are similar. Similar has to be made precise, and k-means makes it a distance: two examples are close if their features are close. The analyst chooses the number of clusters, the k in the name. The loss is the total of the squared distances from each example to the center of its cluster, and the loop lowers it with two alternating moves. First, assign each example to the nearest center. Second, move each center to the average of the examples assigned to it. Neither move can raise the loss, since each example joins the closest center available, and the average is the point closest, in squared distance, to a group. So the loop must settle.

Here is the worked case, a made-up gym that records how many times six members visited last month: two, four, six, fourteen, sixteen and eighteen visits. We ask for two clusters and start, badly, with centers at two and four.

Step one: assign. The member with two visits is nearest the center at two. Every other member, from four visits to eighteen, is nearer the center at four.

Step two: update. The first cluster holds only the two, so its center stays at two. The second holds four, six, fourteen, sixteen and eighteen, which average eleven point six.

Step three: assign again. Four and six are now nearer two than eleven point six, so they move to the first cluster. Fourteen, sixteen and eighteen stay in the second.

Step four: update again. The first center moves to four, the average of two, four and six, and the second to sixteen. Assigning once more changes nothing, so the loop stops, with occasional visitors around four and regulars around sixteen. The total squared distance has fallen from four hundred forty-four, with the starting centers, to sixteen.

The gym never said which members were regulars. The grouping came from distances alone, and the bad start was repaired along the way. Bad starts are not always repaired: k-means can settle into a poor grouping, so in practice it is run from several starting points and the run with the lowest loss is kept.

Now a check. A seventh member visited nine times. With the final centers at four and sixteen, which cluster does that member join, and where does that cluster's center move? Answer before going on.

Nine is five from four and seven from sixteen, so the member joins the occasional visitors. Their center moves to the average of two, four, six and nine, which is five and a quarter.

Clustering finds one kind of structure. A second kind is that features often move together, so data recorded with many numbers may really vary in only a few directions. Dimensionality reduction finds those directions. Principal component analysis, introduced by Karl Pearson in 1901, finds the straight-line directions along which the data spread most, so that hundreds of correlated measurements can be summarized by a handful of new ones with little lost. A third kind is density: learning which inputs are common makes it possible to flag ones that are rare, which is how many fraud and fault detectors work. The language models of a later module take a related route: they learn from raw text by predicting hidden parts of it, so the text supplies its own answers.

The usual mistake is to treat the clusters an algorithm returns as discoveries about the world. K-means always returns exactly as many clusters as it was asked for, even when the data are an even smear with no gaps at all. A clean partition is the method's output, not evidence. Whether groups are real has to be checked another way. Do they reappear in fresh data? Does a different number of clusters fit far worse? Do the groups predict something nobody used to form them, such as which members renew?

That checking is the real difficulty of learning without labels. With no answers there is no direct score of being right, only the method's own loss, which rewards whatever the method was built to find.

You can now run k-means by hand, explain why its loop must settle, name three kinds of structure that unsupervised methods seek, and say why a tidy grouping is not yet a finding.

## Key ideas

- Unsupervised learning works from inputs without labels, seeking structure such as clusters, a few main directions of variation, or which inputs are rare.
- K-means alternates between assigning each example to its nearest center and moving each center to the average of its examples, and neither move can raise the total squared distance.
- In the gym case, starting centers at two and four ended at four and sixteen, separating occasional visitors from regulars.
- Principal component analysis, introduced by Pearson in 1901, summarizes many correlated measurements by the few directions along which the data spread most.
- K-means returns as many clusters as requested even in data with no gaps, so a grouping must be checked on fresh data or against outcomes before it counts as real.
