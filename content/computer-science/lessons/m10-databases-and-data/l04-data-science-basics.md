# Data Science Basics

In 2010 the Harvard economists Carmen Reinhart and Kenneth Rogoff published a short paper reporting that economic growth falls off sharply once a country's government debt passes ninety percent of its yearly output. The finding was widely cited in arguments about government budgets. In 2013 Thomas Herndon, a graduate student at the University of Massachusetts Amherst, tried to reproduce it for a class assignment. Using the authors' own spreadsheet, he and his professors Michael Ash and Robert Pollin found that one averaging formula skipped the rows of five countries, and they also disputed which years had been left out and how countries were weighted. With all three changes, the high-debt group's average growth rose from slightly below zero to about two percent. Reinhart and Rogoff acknowledged the spreadsheet error but maintained that high debt still goes with slower growth, and economists still debate how strong that link is. How does raw data become a conclusion, and where along the way can a careful person go wrong?

Data science is the work of turning recorded data into conclusions that can be trusted. It usually runs in four stages. Collection gathers the data from sensors, logs, surveys or existing databases, often with queries like those in the lesson on SQL. Cleaning finds and fixes errors, duplicates and gaps. Exploration summarizes and plots the data to see its shape. Conclusion tests whether a pattern is real and what it means. The stages loop back: exploring often reveals dirt that cleaning missed.

Here is the worked case, a made-up week of rentals at one bike-share dock, exported from two systems and merged. The rows read: Monday, one hundred twelve. Tuesday, ninety-eight. Tuesday again, ninety-eight. Wednesday, blank. Thursday, one hundred five. Friday, nine thousand nine hundred ninety-nine. Saturday, one hundred forty-one. Sunday, one hundred twenty-nine.

Step one: look before you compute. A spreadsheet that treats the blank as zero and averages all eight rows reports about one thousand three hundred thirty-five rentals a day, more than ten times any real day. Nothing crashed, and the number looks precise.

Step two: remove the duplicate. Tuesday appears twice because both systems exported it. Keep one copy.

Step three: decide what the strange values mean. The system's manual says nine thousand nine hundred ninety-nine is the code for no reading, so Friday is missing, not huge. Wednesday's blank is also missing. Neither is zero; the dock was open both days.

Step four: compute from what remains. Five real days total five hundred eighty-five rentals, an average of one hundred seventeen a day. The middle value, the median, is one hundred twelve. Then write down every cleaning decision: one duplicate removed, two days marked missing, and why.

Step five: explore. The weekend days average one hundred thirty-five rentals and the three known weekdays average one hundred five. That is a pattern worth noting, but with one week of data it is a hint, not a finding.

Now a check. Suppose an analyst fixed the duplicate and the error code but left Wednesday's blank as zero. What average would they report, and by how much would it be off? Answer before going on.

They would divide five hundred eighty-five by six days instead of five, giving ninety-seven and a half. That is nineteen and a half rentals a day too low, an error of about one sixth, from a single blank cell. A missing value means we do not know, and treating it as zero quietly claims the dock sat idle.

The usual mistake is to think of cleaning as neutral housekeeping that happens before the real analysis. Every cleaning step is a decision that can move the answer, as the dock showed and as the 2013 debt case showed on a much larger stage. That is why careful analysts keep cleaning in code or written steps that anyone can rerun, rather than in hand edits, and report what they removed. A result that others can reproduce from the raw data is worth far more than one they must take on trust.

The conclusion stage has its own traps. The first is confounding, when a third factor drives both things you are comparing. Suppose the city put up advertisements for the bikes that Saturday. Rentals were higher on Saturday and Sunday, but weekends were already busier, so the week cannot show whether the advertisements worked. A fair comparison would set this weekend against earlier weekends, or test the advertisements at some docks and not others. The second trap is searching many patterns and reporting the one that looks striking. Look at enough combinations of dock, day and weather, and some will differ by chance alone. The third is forgetting how the data was collected. A dock that ran out of bikes on Saturday afternoon recorded rentals, not demand, so the true weekend appetite was probably higher still. Data records what was measured, under the conditions of measuring, and no more.

You can now walk raw data through collection, cleaning, exploration and conclusion, catch duplicates and disguised missing values, compute what a bad cleaning choice does to an average, and name the traps that make a pattern look like more than it is.

## Key ideas

- Data science moves through collection, cleaning, exploration and conclusion, and exploring often sends the analyst back to clean again.
- Duplicates, error codes and blanks must be found and labeled before computing, because a spreadsheet will average them without complaint.
- In the made-up dock data, cleaning gave an average of one hundred seventeen rentals a day, while treating one missing day as zero gave ninety-seven and a half.
- Every cleaning decision can change the result, so it should be recorded and reproducible, as the 2013 reanalysis of a 2010 debt study showed.
- Confounding factors, searching many patterns for a striking one, and the way data was collected can all make a pattern look stronger than it is.
