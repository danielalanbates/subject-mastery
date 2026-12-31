# Scatterplots and the Correlation Coefficient

In 1973 the statistician Francis Anscombe published four small data sets in The American Statistician. Each had eleven pairs of numbers. All four had the same average horizontal value, nine, and the same average vertical value, seven and a half. All four had the same correlation, about point eight two, and the same best-fitting straight line. Plotted, they looked nothing alike. The first was a loose cloud rising from left to right. The second was a smooth arch that climbed and then bent back down. The third lay almost perfectly on a line except for one point far above it. In the fourth, ten points stood in a single vertical column, and one point far to the right created the whole correlation by itself. His point was that a summary number is only as good as the picture behind it, so describe the picture first.

A scatterplot shows two quantitative variables measured on the same individuals, one dot per individual. The explanatory variable, the one we think may help explain the other, goes on the horizontal axis; the response goes on the vertical axis. We describe a scatterplot by three features. Direction: positive if the dots tend to rise from left to right, negative if they tend to fall. Form: whether the pattern follows a straight line, a curve, or separate clusters. Strength: how tightly the dots hug that form. Then we name any individual points that stand apart.

For straight-line patterns, the correlation coefficient puts direction and strength into one number, usually called r. Francis Galton introduced the idea of correlation in 1888, and Karl Pearson published the formula still used today in 1896; both, as module six noted, promoted eugenics. The idea behind the formula is a vote. Draw a vertical line through the mean of the horizontal variable and a horizontal line through the mean of the vertical variable, dividing the plot into four quarters. A point above average on both variables, or below average on both, votes positive. A point above on one and below on the other votes negative. Each vote is weighted by how far the point sits from both means, measured in standard deviations, so that the units cancel.

Here is a worked case with made-up data. Five houseplants receive two, three, four, five and six hours of direct light a day, and over a month they grow eight, eleven, nine, ten and twelve centimeters. Described in words, the dots drift upward from left to right, roughly along a straight line, with moderate scatter and no outliers.

Step one: the means. The average light is four hours, and the average growth is ten centimeters.

Step two: the deviations from the means. For light they are negative two, negative one, zero, one and two. For growth they are negative two, one, negative one, zero and two.

Step three: multiply each plant's two deviations. The products are four, negative one, zero, zero and four, adding to seven. The single negative product belongs to the plant with three hours of light and eleven centimeters of growth, below average on one and above on the other, the one plant that bucks the trend.

Step four: scale the sum. The squared deviations for light add to ten, and so do those for growth. The correlation is the sum of products divided by the square root of ten times ten, so seven divided by ten, which is point seven. That division does the same job as converting both variables to standard scores.

Step five: interpret. A correlation of point seven describes a fairly strong positive linear association between light and growth in these five plants.

The correlation always lies between negative one and positive one, reaching either end only when every point falls exactly on a straight line. It has no units: measure the light in minutes and the growth in millimeters, and r is still point seven. It treats the two variables alike, so swapping the axes leaves it unchanged. And because it sums weighted votes, one far-flung point can dominate it, as Anscombe's third and fourth data sets show. These plants were not randomly assigned their light, so even a strong correlation would not show that light caused the growth; a sunny windowsill might also be the one that gets watered most.

The usual mistake is to read the correlation as the steepness of the trend. It is not. If growth were recorded in millimeters, the trend would rise ten times as steeply, and the correlation would not change at all. A nearly flat trend with points hugging it closely can have a correlation near one, while a steep trend with wide scatter can have a modest one. Correlation measures how tightly the points follow a line, not how fast the line rises.

Your turn. Five points have horizontal values negative two, negative one, zero, one and two, and vertical values four, one, zero, one and four, so each vertical value is the square of the horizontal one. What is their correlation? Predict it, then check it. Answer before going on.

The correlation is zero. The vertical mean is two, so the vertical deviations are two, negative one, negative two, negative one and two. The products with the horizontal deviations are negative four, one, zero, negative one and four, which add to zero. The relationship is perfect, yet it is a curve, a U shape, and the positive and negative votes cancel exactly. A correlation near zero means no straight-line relationship, not no relationship.

You can now describe a scatterplot, compute and interpret a correlation, and say what it cannot tell you.

## Key ideas

- A scatterplot is described by its direction, its form, its strength and any points that stand apart.
- The correlation coefficient adds the products of each point's standardized deviations from the two means, so points above or below average on both variables push it up.
- The correlation lies between negative one and positive one, has no units, and is unchanged when the two variables swap roles.
- Five made-up plants with light of two to six hours and growth of eight to twelve centimeters have a correlation of point seven.
- Correlation measures how tightly points follow a straight line, not the line's steepness, and it can be zero for a perfect curved relationship.
