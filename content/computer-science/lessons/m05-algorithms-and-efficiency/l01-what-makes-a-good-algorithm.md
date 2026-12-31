# What Makes a Good Algorithm

In 1968 Donald Knuth published the first volume of The Art of Computer Programming, and near its start he set down what a procedure needs in order to count as an algorithm. His list had five features: finiteness, definiteness, input, output and effectiveness. The first module described an algorithm loosely as a finite list of precise steps, and it promised to return to a harder question: whether a procedure gives the right answer for every input. A list of properties says what an algorithm must have. How do we show that a particular algorithm has them, and why can two correct algorithms for the same problem still differ?

Take the properties in plain words. Input means the algorithm says what it starts from and which inputs are allowed. Output means it says what it produces and how that relates to the input. Definiteness means each step is precise enough to carry out without judgment. Effectiveness means each step is basic enough to be done exactly, in principle with pencil and paper. Finiteness means that for every allowed input, it stops after a finite number of steps. To these we add correctness: for every allowed input, the output is the right one. Notice the words every allowed input in the last two. A test run checks one input, so no number of test runs can establish finiteness or correctness for all inputs. Those need an argument.

To argue about an algorithm we first need it written down clearly. Structured plain language, often called pseudocode, does this: short steps, one action each, built from the variables, decisions and loops of the last module, with no programming language's grammar.

Here is a worked case: deciding whether a word is a palindrome, the same read backward as forward.

Step one: state the input and output. The input is a word of letters. The output is yes if the word reads the same in both directions, and no otherwise.

Step two: write the steps. Put a left marker on the first letter and a right marker on the last. While the left marker is to the left of the right marker, compare the two marked letters. If they differ, answer no and stop. If they match, move the left marker one letter right and the right marker one letter left. When the loop ends, answer yes.

Step three: trace it on rotator. The markers start on the two letters r, which match. They move in to the two letters o, which match, and then to the two letters t, which match. Now both markers sit on the middle letter, so the left marker is no longer to the left of the right one. The loop ends and the answer is yes, after three comparisons. On lever, the first comparison finds l and r, and the answer is no at once.

Step four: argue that it always finishes. The gap between the markers is a whole number, and every pass of the loop shrinks it by two. A whole number cannot keep shrinking while staying above zero, so the loop ends after at most half the length of the word.

Step five: argue that it is correct. If it answers no, it has found two letters at the same distance from the two ends that differ, so the word is not a palindrome. If it answers yes, it has compared every such pair, and all of them matched. A middle letter, if there is one, matches itself. That is exactly what being a palindrome means.

The same problem has other algorithms. One builds a reversed copy of the word and compares it with the original, letter by letter. It is also correct and also finishes, but it needs extra memory for the copy, and it reverses the whole word even when the first and last letters already differ. Neither is simply better. Algorithms for one problem trade speed, memory and simplicity, and the right choice depends on the inputs expected and the machine at hand. The coming lessons show how to measure those trades.

Now a check. Someone rewrites the loop to keep going until the two markers land on the same letter. Does this version finish on the word noon? Answer before going on.

It does not. With four letters, the markers start on the first and fourth, move to the second and third, and then pass each other without ever landing on the same letter. The loop runs off the ends of the word. Yet this version works on rotator, level and every other word with an odd number of letters. Someone who tested it only on those words would have seen nothing but correct answers.

That is the usual mistake: treating a handful of successful tests as proof that an algorithm is correct. Tests can reveal that a bug is present. They cannot show that none is, because the inputs not tried are exactly where the trouble hides, here the words with an even number of letters. The defense is the kind of argument in steps four and five: a quantity that must shrink to show the algorithm ends, and a reason, tied to the definition of the right answer, that each possible output is justified.

You can now list the properties an algorithm must have, write one in structured plain language, argue that it always finishes and always answers correctly, and explain why a correct algorithm can still lose to another.

## Key ideas

- An algorithm has defined inputs and outputs, definite and effective steps, and finiteness, meaning it stops for every allowed input, and a good one is also correct for every allowed input.
- Finiteness and correctness are claims about every input, so they need an argument, not just test runs.
- The two-marker palindrome test finishes because the gap between the markers, a whole number, shrinks by two on every pass.
- The test is correct because a no means a mismatched pair was found and a yes means every pair of letters equally far from the ends matched.
- A version that waits for the markers to meet never finishes on noon, though it works on every word with an odd number of letters.
- One problem can have several correct algorithms that trade speed, memory and simplicity, such as comparing inward from both ends or reversing a copy.
