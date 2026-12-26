# Measures of Center and When They Mislead

Every September the United States Census Bureau publishes its annual report on household income, and the number in the headline is the median household income, not the mean. The Bureau computes the mean too, and in recent reports it runs tens of thousands of dollars higher than the median. Both are honest summaries of the same households. Why lead with the median, and how do you decide which center to trust?

The answer depends on what each measure responds to. A measure of center is a single number meant to stand for a typical value. There are three in common use.

The mean is the sum of the values divided by how many there are, the familiar average. It has a physical picture. Put the values as weights on a number line, and the mean is the point where the line balances. Each value pulls on the mean in proportion to how far away it sits, so the distances above the mean exactly cancel the distances below it.

The median is the middle value once the data are put in order. With an odd number of values it is the single middle one. With an even number it is halfway between the two middle ones. Half the data lie at or below the median and half at or above it.

The mode is the most common value. It is the only one of the three that works for a categorical variable: you can name the most popular blood type, but not an average blood type.

Here is a worked case with made-up data: the number of books six people read last year, which were zero, two, three, three, four and thirty.

Step one: the mean. The six values add to forty-two, and forty-two divided by six is seven books.

Step two: the median. The values are already in order, and with six of them the median falls halfway between the third and fourth values. Both are three, so the median is three books.

Step three: the mode. Three appears twice and every other value once, so the mode is three books.

Step four: check the balance. Measured from the mean of seven, the five lighter readers sit below by seven, five, four, four and three, which add to twenty-three. The heavy reader sits above by twenty-three. The two sides cancel, as the balance picture says they must.

Step five: test what one person does. Remove the reader of thirty books. The remaining five values add to twelve, so the mean drops to two point four, while the median stays at three. One reader moved the mean from about two and a half books to seven and left the median untouched.

The reason is in how each is built. The mean uses the size of every value, so a single far-off value drags it along. The median uses only the order of the values. If the heavy reader had read three hundred books instead of thirty, the median would still be three, while the mean would leap to fifty-two. A measure that barely moves when a few values become extreme is called resistant. The median is resistant and the mean is not.

That explains the Census choice. Household incomes are skewed right, in the language of the previous lesson: most households cluster in a broad middle while a long tail of very high incomes stretches upward. The tail pulls the mean up, so the mean overstates what a typical household earns, and the median reports the household in the middle. In general, a long right tail puts the mean above the median, a long left tail puts it below, and in a roughly symmetric distribution the two nearly agree.

So how do you choose? If the distribution is skewed or has outliers and you want a typical case, use the median. If it is roughly symmetric, the mean and median agree, and the mean is usually preferred because it uses every value and pairs with the standard deviation, the measure of spread in the next lesson. For a categorical variable, use the mode. And there is one important case where the mean wins even under heavy skew: when the total matters. The mean times the count gives back the total. A book club planning its library order for those six readers needs forty-two books, which is seven times six, and the median of three would leave it far short. An insurer planning for claims, or a city planning water supply, needs the mean for the same reason.

The usual mistake is to read the mean as the typical value, as if about half the data lay above it. In the book example only one of the six readers read more than the mean of seven. Whenever the mean and median differ sharply, the gap itself is news: it signals skew or outliers.

Your turn. A made-up batch of light bulbs mostly lasts about a thousand hours, but a few fail within the first week. Which is larger, the mean lifetime or the median lifetime? Answer before going on.

The median is larger. The early failures form a long tail toward low values, so the distribution is skewed left, and that tail pulls the mean down below the median.

You can now compute the mean, median and mode, explain why one extreme value moves the mean but not the median, and choose the measure that fits the shape of the data and the question being asked.

## Key ideas

- The mean is the balance point of the data, the median is the middle value in order, and the mode is the most common value and the only one that works for categories.
- For books read of zero, two, three, three, four and thirty, the mean is seven while the median and mode are three.
- The median is resistant to extreme values because it depends only on order, while the mean is pulled toward a long tail.
- In right-skewed data such as household income the mean exceeds the median, which is why the Census Bureau headlines the median.
- The mean is the right summary when a total matters, because the mean times the count gives back the total.
