# P Versus NP

Here are eight numbers: fourteen, twenty-three, thirty-one, thirty-eight, forty-six, fifty-two, fifty-nine and sixty-seven. Is there a group of them that adds up to exactly one hundred eighty-two? Finding one could take a while. But if someone hands you thirty-one, thirty-eight, forty-six and sixty-seven, you can confirm the claim with three additions. Is that gap, between finding an answer and checking one, real, or has nobody yet found the right method? That is the most famous open question in computer science.

To ask the question precisely, we use decision problems, questions whose answer is yes or no, such as whether some group of numbers hits the target. The class P is the set of decision problems that some algorithm solves in polynomial time, the tractable problems of the last lesson. The class NP is the set of decision problems where every yes answer has evidence, called a certificate, that can be checked in polynomial time. Here the certificate is the group itself.

The letters NP stand for nondeterministic polynomial time: a machine that could guess the right certificate for free, then check it, would finish in polynomial time. No real machine guesses that way, and the name does not mean not polynomial. Every problem in P is also in NP, because a checker can simply ignore the evidence and solve the problem itself.

Here is the worked case, the subset problem on our eight numbers.

Step one: check the certificate. Thirty-one plus thirty-eight is sixty-nine. Add forty-six to make one hundred fifteen, and sixty-seven to make one hundred eighty-two. Three additions. For any list of n numbers, checking a proposed group takes fewer than n additions, which is linear time.

Step two: search with no hint. Each number is either in the group or out, so eight numbers give two to the eighth, two hundred fifty-six, possible groups. Each extra number doubles the count. With one hundred numbers there are about one point three million trillion trillion groups, and trying a billion a second would take about forty trillion years.

Step three: look for something cleverer. For small numbers like these there is a shortcut: list every total reachable so far, adding one number at a time, and the list never passes three hundred thirty, the sum of all eight. But its work grows with the size of the numbers, so for numbers hundreds of digits long it is hopeless. No known method is polynomial in the length of the numbers as written.

Step four: conclude. The subset problem is in NP, because checking is fast, but it is not known to be in P.

In 1971 Stephen Cook, at the University of Toronto, proved something striking about a problem called satisfiability. It asks whether a formula built from true-or-false variables with and, or and not, the operations from the logic gates lesson, can be made true by some choice of values. Cook showed that every problem in NP can be translated into satisfiability in polynomial time, with yes answers matching yes answers. Leonid Levin in the Soviet Union reached the same result independently, published in 1973. A problem that is in NP and that every NP problem translates into is called NP-complete. In 1972 Richard Karp showed twenty-one more problems to be NP-complete, among them a version of our subset problem. The yes-or-no traveling salesperson problem, which asks whether some tour is shorter than a given length, is NP-complete too.

So a fast method for any one NP-complete problem would solve them all: translate any NP problem in polynomial time, then run the fast method. The translated input is only polynomially larger, so the total work stays polynomial. And it cuts the other way: if any problem in NP is beyond polynomial time, every NP-complete problem is too.

Now a check. Someone tells you that no group of our eight numbers adds up to one hundred one. What short evidence could they give you, checkable as quickly as the four numbers were? Answer before going on.

No one knows of any in general. A yes answer comes with its group; a no answer, as far as anyone knows, has no short certificate. For eight numbers you can grind through all two hundred fifty-six groups, but that is searching, not checking. This lopsidedness is why NP is defined by its yes answers.

The question of whether P equals NP asks whether every problem whose answers can be checked quickly can also be solved quickly. As of the mid-2020s it is unsolved. Most researchers expect the answer to be no. Thousands of NP-complete problems, from scheduling to chip design, have resisted fast methods for decades, and each failure counts against all of them. Proving the answer is hard because it means ruling out every possible algorithm, including ones nobody has imagined, and some general proof techniques have been shown too weak to settle it.

The usual mistake is to read NP as meaning hard, or not polynomial. Sorting a list is in NP, because it is in P. The hard ones are the NP-complete problems, assuming P and NP differ. Two further cautions: factoring large numbers is in NP but is not known to be NP-complete, and quantum computers are not known to solve NP-complete problems quickly.

You can now define P and NP, check a certificate, explain why one fast NP-complete solver would solve every problem in NP, and say why the question stays open.

## Key ideas

- The class P holds decision problems solvable in polynomial time, and the class NP holds those whose yes answers have certificates checkable in polynomial time.
- NP stands for nondeterministic polynomial time, not for not polynomial, and every problem in P is also in NP.
- Checking that thirty-one, thirty-eight, forty-six and sixty-seven make one hundred eighty-two takes three additions, while searching blindly means trying up to two to the n groups.
- An NP-complete problem is one in NP that every NP problem can be translated into in polynomial time, as Cook and Levin showed for satisfiability.
- A polynomial-time method for any single NP-complete problem would give one for every problem in NP.
- Whether P equals NP is unsolved as of the mid-2020s, and most researchers expect that it does not.
