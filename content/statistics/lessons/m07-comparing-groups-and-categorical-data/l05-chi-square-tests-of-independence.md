# Chi-Square Tests of Independence and Homogeneity

In the fall of 1973, 8,442 men and 4,321 women applied to graduate study at the University of California, Berkeley. About forty-four percent of the men were admitted, and about thirty-five percent of the women. Those numbers form a two-way table: two categorical variables recorded for each person, with one count in each cell where a row meets a column. Is the decision associated with sex? A chi-square test answers that question. Whether it means what it seems to mean is harder, and Berkeley is the classic warning.

A chi-square test of independence asks whether two categorical variables measured on one sample are related. The null hypothesis says they are independent, meaning the distribution of one is the same at every level of the other; the alternative says they are associated. As with goodness of fit, find the counts the null predicts, total the scaled squared gaps, and compare the total with a chi-square distribution.

Where do the expected counts come from? If the two variables are independent, every row should split in the same proportions as the whole table. So a cell's expected count is its row total times its column total, divided by the grand total. That is the multiplication rule for independent events applied to counts.

Here is a made-up worked case. A gym surveys a random sample of two hundred members. One hundred twenty are under forty, and eighty are forty or older. Asked for a favorite class, fifty choose cycling, one hundred choose weights and fifty choose yoga. Among the younger members, forty choose cycling, fifty-five weights and twenty-five yoga. Among the older members, ten choose cycling, forty-five weights and twenty-five yoga.

Step one: the null says age group and favorite class are independent among all members; the alternative says they are associated.

Step two: the expected counts. For younger members and cycling, one hundred twenty times fifty, divided by two hundred, is thirty. In the same way, younger members expect sixty for weights and thirty for yoga, and older members expect twenty, forty and twenty.

Step three: the contributions. Cycling holds the biggest gaps. Younger members chose it ten more times than expected, contributing one hundred over thirty, about three point three. Older members chose it ten fewer times, contributing one hundred over twenty, which is five. The four remaining gaps are each five, contributing about point four two and point six three for weights, and about point eight three and one point two five for yoga.

Step four: the six contributions add to about eleven point four six.

Step five: the degrees of freedom are the number of rows minus one, times the number of columns minus one, here one times two, which is two. Once two cells in the top row are filled in, the totals fix every other cell.

Step six: software gives the area beyond eleven point four six, with two degrees of freedom, as about point zero zero three. We reject independence. Comparing rows describes it: a third of younger members favor cycling, against an eighth of older members.

Suppose instead the gym had drawn separate samples of younger and older members. The question becomes whether the distribution of favorite classes is the same in two populations. That is a chi-square test of homogeneity, with identical arithmetic and a differently worded conclusion. Either way the conditions are random sampling or assignment, independent individuals, and, in this course, every expected count at least five. For a two-by-two table, the chi-square statistic is the square of the two-proportion z statistic from earlier in this module. The streptomycin trial's z of about two point seven two squares to about seven point four, with the same p-value.

The usual mistake is to read an association in a combined table as the effect of one variable on the other. Back to Berkeley. In 1975 Peter Bickel, Eugene Hammel and William O'Connell published an analysis in Science that looked department by department. Take two of the six largest departments. In the first, sixty-two percent of eight hundred twenty-five male applicants were admitted, and eighty-two percent of one hundred eight women. In the second, six percent of men and seven percent of women got in. Women did better in both. Yet combine just these two departments and about forty-five percent of men are admitted, against about twenty-five percent of women.

The reversal comes from where people applied. Most of these men applied to the department that admitted most applicants; most of these women applied to the one that rejected nearly everyone. Department is a confounding variable, in the sense of the first module, linked both to the applicant's sex and to the chance of admission. Bickel's team found no evidence of bias against women in departmental decisions. An association that reverses when a third variable is taken into account is called Simpson's paradox, after a 1951 paper by Edward Simpson.

Your turn. In a table with three rows and four columns, one cell's row total is sixty, its column total is fifty, and the grand total is one hundred fifty. What is that cell's expected count, and how many degrees of freedom does the test have? Answer before going on.

Sixty times fifty, divided by one hundred fifty, is twenty. The degrees of freedom are three minus one times four minus one, which is six.

You can now test two categorical variables for association and recognize when a combined table can mislead.

## Key ideas

- A cell's expected count under independence is its row total times its column total divided by the grand total.
- The chi-square test for a two-way table has degrees of freedom equal to the number of rows minus one times the number of columns minus one.
- A test of independence uses one sample classified two ways, while a test of homogeneity compares separate samples, and both use the same arithmetic.
- The made-up gym table gives a chi-square statistic of about eleven point four six on two degrees of freedom and a p-value of about point zero zero three.
- In the 1973 Berkeley data, women were admitted at higher rates than men in each of two large departments, yet at a lower rate when the two were combined, an example of Simpson's paradox.
