# Weak Induction

One is one. One plus three is four. One plus three plus five is nine. Add seven and the total is sixteen, add nine and it is twenty-five. Every running total of the odd numbers is a perfect square. The Sicilian mathematician Francesco Maurolico gave an argument for this pattern in a book on arithmetic published in 1575, and it is often cited as one of the earliest proofs by induction. The question is what it takes to know it for every case, and exactly what a proof by induction is allowed to assume.

The proof module set out the method. A base case shows the statement for the first natural number, which in this course is one. An inductive step shows that whenever the statement holds for some natural number k, it also holds for k plus one. The assumption that it holds for k is the inductive hypothesis. This form is called weak, or ordinary, induction, because the step leans only on the single case just before.

Why do these two finite pieces of work settle infinitely many cases? The rigorous answer rests on a property of the natural numbers called the well-ordering principle: every collection of natural numbers that is not empty has a smallest member. Suppose the base case and the step are both proved, yet the statement fails somewhere. Then the failures form a collection that is not empty, so there is a smallest failure. Call it m. It is not one, because the base case holds. So m minus one is a natural number, and since m is the smallest failure, the statement holds for m minus one. But then the inductive step, applied with k equal to m minus one, says it holds for m. That contradicts the choice of m, so there are no failures at all.

The habit that keeps induction honest is naming everything first: the statement, as a sentence about n; the hypothesis, as that sentence for one particular k and nothing more; and the target, the sentence for k plus one, written out in full.

Here is the worked case. Step one: name the statement. The odd number in position n is two n minus one. The third, for example, is two times three minus one, which is five. So the statement for n says that one plus three, and so on up to two n minus one, equals n squared. Step two: the base case. For n equal to one, the sum is the single term one, and one squared is one. Step three: the hypothesis. Assume that for one particular natural number k, the odd numbers from one up to two k minus one add to k squared. Step four: the target. The next odd number after two k minus one is two k plus one. So the target says that the odd numbers from one up to two k plus one add to the quantity k plus one, squared. Step five: the step. The new sum is the old sum plus one more term. By the hypothesis, the old sum is k squared, so the new sum is k squared plus two k plus one. Step six: recognise the result. The quantity k plus one, squared, multiplies out to exactly k squared plus two k plus one. The target holds, and by induction the statement holds for every natural number. As a check, with k equal to three, nine plus seven is sixteen, which is four squared.

The step has a picture in it. Lay out k squared dots as a square, k on a side. The next square needs a new row, a new column and one corner dot: k plus k plus one dots, the next odd number.

The formula also reaches sums that do not start at one. The sequences module added the odd numbers from eleven to twenty-nine by pairing and got two hundred. Here, twenty-nine is two times fifteen minus one, so the odd numbers up to twenty-nine add to fifteen squared, which is two hundred twenty-five. The odd numbers up to nine add to five squared, twenty-five. Subtracting gives two hundred, as before.

The usual mistake is to state the hypothesis as "assume the statement is true for every n." That assumes the very thing to be proved, and the argument becomes circular. The hypothesis covers one unnamed k, and the step must work for any k, which is a different and much smaller claim. A related slip is to start from the target and work until something true appears, which proves nothing about the target.

Your turn. Prove that seven to the n, minus one, is divisible by six for every natural number n. Name the hypothesis and the target first. Answer before going on.

The base case: seven minus one is six. The hypothesis: for one particular k, seven to the k, minus one, equals six times some whole number m. The target: seven to the quantity k plus one, minus one, is a multiple of six. The step: call seven to the k, minus one, the old number, which is six m. Then seven to the quantity k plus one, minus one, equals seven times the old number, plus six. That is seven times six m, plus six, which is six times the quantity seven m plus one. With k equal to one, that gives six times eight, forty-eight, which is seven squared minus one.

You can now explain why induction is valid and set out a proof with its statement, hypothesis and target named.

## Key ideas

- The well-ordering principle, that every non-empty collection of natural numbers has a smallest member, is why a base case and an inductive step prove a statement for every natural number.
- The inductive hypothesis assumes the statement for one particular k, never for every n.
- Writing the target, the statement for k plus one, in full before starting keeps the step honest.
- The sum of the first n odd numbers is n squared, because adding the next odd number, two k plus one, to k squared gives the quantity k plus one, squared.
- Seven to the n, minus one, is always divisible by six, since each new value is seven times the previous value, plus six.
