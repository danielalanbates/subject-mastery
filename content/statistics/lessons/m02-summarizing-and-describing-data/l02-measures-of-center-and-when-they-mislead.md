# Measures of Center and When They Mislead

Suppose a tiny tech startup has five employees, where each person earns fifty thousand dollars a year. The typical earnings, the middle earnings, and the arithmetic average are all fifty thousand dollars. Now imagine the company hires a chief executive officer who makes five hundred thousand dollars, bringing the total workforce to six people. The average salary jumps to one hundred twenty-five thousand dollars overnight, even though no original employee received a raise. If a recruiter advertises that the average salary at this firm is in six figures, that statement is mathematically accurate, yet completely misleading to a job applicant.

In summarizing data, the first goal is identifying its center—a single value intended to describe a typical observation. Statisticians rely on three classic measures of center: the mean, the median, and the mode. Each defines what is typical in a different way, and knowing when each measure succeeds or fails is essential for honest analysis.

Let us start with the sample mean, commonly called the average. To calculate the sample mean, we add all observed values together and divide that sum by the sample size. Conceptually, the mean represents the physical balance point of a distribution. Mathematically, the mean is the optimal estimator under a squared-error loss function, minimizing the sum of squared distances from the center to every data point. Because every observation enters the addition step, changing even one data point shifts the mean.

Next is the median, defined as the middle value when data are placed in order from smallest to largest. The median is the fiftieth percentile of a distribution, dividing the observations into two equal halves. Under an absolute-error loss function, which measures distances without squaring them, the median is the value that minimizes total absolute error. If a dataset has an even number of observations, we calculate the median by averaging the two central values.

The third measure of center is the mode, defined as the value that appears most frequently in a dataset. The mode is especially valuable for categorical data, where arithmetic operations are impossible, and for identifying multiple peaks in multimodal distributions. For continuous numerical data where exact repeated values are rare, statisticians often estimate the mode using a histogram or a smoothing method called kernel density estimation.

For a symmetric unimodal distribution, the mean, median, and mode all coincide at the exact same value. Consider a simple made-up dataset listing five home prices in a town, measured in thousands of dollars: one hundred, one hundred ten, one hundred twenty, one hundred thirty, and one hundred forty. Adding these five values gives six hundred, which divided by five yields a sample mean of one hundred twenty thousand dollars. The middle observation gives a median of one hundred twenty thousand dollars.

Now suppose a luxury estate sells for nine hundred thousand dollars, adding a sixth price. The new sum of 1,500 yields a sample mean of two hundred fifty thousand dollars. For the median of these six ordered values, we average the two middle numbers, one hundred twenty and one hundred thirty, producing a median of one hundred twenty-five thousand dollars. One extreme observation pulled the mean up by one hundred thirty thousand dollars, while the median shifted by only five thousand dollars.

We say that the median is resistant, or robust, to outliers and skewness, while the sample mean is sensitive, or non-resistant. The mean is sensitive because its formula uses the exact numerical magnitude of every observation. The median is resistant because it relies on relative ranking, remaining indifferent to how far away an extreme value sits on the number line.

This distinction highlights a central trade-off between robustness and efficiency. While the median is more resistant to extreme values, the sample mean is statistically more efficient when data come from a normal population, the symmetric bell-shaped pattern we study later in this course. Higher efficiency means the sample mean varies less from sample to sample, providing more precise estimates for symmetric normal data.

When data are strongly skewed—such as household income or real estate values—the median provides a far more realistic summary of a typical individual experience. When data are symmetric and free of severe outliers, researchers prefer the sample mean because of its statistical efficiency.

Relying on a measure of center alone leaves half the story untold. Two cities might share an average daily temperature of sixty degrees Fahrenheit, yet one enjoys mild weather year-round while the other swings between subzero winters and scorching summers. To understand a dataset completely, we must also measure how far observations spread out around that center, which is where we turn in our next lesson.

## Key ideas

- For a symmetric unimodal distribution, the sample mean, median, and mode coincide at the exact same value.
- The median is the fiftieth percentile of a distribution and minimizes absolute-error loss, while the sample mean minimizes squared-error loss.
- The median is resistant to extreme values, whereas the sample mean offers greater statistical efficiency when data follow a normal distribution.
- The mode identifies the most frequent value or distribution peaks and is often estimated for continuous data using a histogram or kernel density estimation.
- Analysts select the mean for symmetric distributions to maximize efficiency and the median for skewed distributions to resist outliers.
