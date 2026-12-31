# The Role of Standard Benchmarks

Beginning in the late 1980s, the United States defense research agency known as DARPA funded several speech recognition teams on an unusual condition. Every team trained on the same recorded speech. Then a government laboratory, the National Institute of Standards and Technology, scored every system on fresh recordings that no team had heard, with one rule for counting mistakes, the word error rate. Year after year the error rates fell. The linguist Mark Liberman later argued that this arrangement did more for progress than any single algorithm, and the statistician David Donoho called it the common task framework. Why should a shared test speed up a whole field, and what exactly does a score on it show?

A benchmark, in the sense used here, has four parts. There is a fixed set of examples, such as recordings, photographs or exam questions. There is a fixed scoring rule, such as word error rate or the accuracy, precision and recall of the previous lesson. The correct answers for the test portion are held back, kept secret by a referee or at least never used in training. And results are published side by side, often on a public table called a leaderboard. Well-known examples include a collection of photographs sorted into a thousand object categories, and a 2020 set of multiple-choice questions spanning fifty-seven school and professional subjects.

Each part closes off a way of fooling yourself or others. Without a fixed set of examples, every lab can test on whatever its method happens to handle, and an easy test makes any method look strong. Without a fixed scoring rule, a lab can pick the measure on which it wins. Without held-back answers, a team can tune its system to the test itself, which the lesson on data splits showed inflates scores. And without a public record, failures go unreported while successes are announced.

Fairness has a second, statistical benefit. When two systems answer the very same questions, the comparison between them is far sharper than when each is tested on its own sample. Here is a worked case, made up for clarity.

Step one: the scores. Two language models take the same benchmark of one thousand questions. Model one answers eight hundred twenty correctly, model two eight hundred. Is model one really better, or did it get lucky?

Step two: look only where they differ. On most questions both are right or both are wrong, and those questions say nothing about which model is better. Suppose they disagree on one hundred questions. Since model one finishes twenty ahead, it must be right on sixty of those and model two on forty.

Step three: ask what chance would produce. If the models were equally good, each disagreement would be like a coin toss. In one hundred tosses the typical distance from fifty, the standard deviation, is five. Sixty is two standard deviations out. A gap at least that large, in either direction, happens by chance about six times in a hundred.

Step four: conclude. The evidence leans toward model one, but not strongly. A twenty-point lead on a thousand questions is suggestive, not decisive. This method of counting only disagreements works because both models faced identical items. With different test sets, the difficulty of the questions would add its own noise on top.

Now a check. Keep the same scores, eight hundred twenty and eight hundred, but suppose the models disagree on only forty questions. How do the disagreements split, and is the case for model one stronger or weaker? Answer before going on.

Model one must be right on thirty of the forty and model two on ten. Chance predicts twenty each, with a standard deviation of about three, so thirty is more than three standard deviations out, which happens by chance only about two times in a thousand. The case is much stronger. The same twenty-point lead means more when the models agree on everything else, because then the lead cannot be the luck of a few coin tosses.

So what can a benchmark score show? It shows how a system performs on that collection of examples, under those conditions, scored by that rule. It is good evidence for ranking systems against each other on that task, and for tracking progress over time. Benchmarks also wear out. A language understanding benchmark released in 2018 had models scoring above its estimate of human performance within about a year, and a harder successor released in 2019 lasted about two. When top systems crowd near the ceiling, the test can no longer separate them, and the field builds a harder one.

The usual mistake is to treat the name of a benchmark as if it guaranteed the same test. Scores for language models are often reported under different conditions: with or without worked examples placed in the prompt, with one attempt or the best of several, with different wording of the instructions. Each choice can move the score by several points. A five-point gap between two reported numbers may be nothing more than a difference in conditions. Before comparing, check that the items, the prompt format, the number of attempts and the scoring rule were the same. If they were not, the comparison is not a fair one.

You can now name the parts of a benchmark and the abuse each one prevents, compare two systems on shared items by counting their disagreements, and say what a benchmark score does and does not establish. What a high score fails to show is the subject of the next lesson.

## Key ideas

- A benchmark fixes the examples, the scoring rule and the held-back answers, and publishes results side by side, so that labs cannot choose easy tests, friendly measures or tuning on the test.
- Shared test items allow paired comparison: only questions on which two systems disagree carry evidence about which is better.
- Leading by sixty to forty on one hundred disagreements happens by chance about six times in a hundred, while thirty to ten on forty disagreements happens about two times in a thousand.
- A benchmark score shows performance on that collection under those conditions, which supports ranking and tracking progress on that task.
- Scores are comparable only when items, prompt format, number of attempts and scoring rule match.
