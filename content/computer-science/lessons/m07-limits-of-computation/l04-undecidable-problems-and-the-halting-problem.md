# Undecidable Problems and the Halting Problem

Around 1637 Pierre de Fermat wrote in the margin of a book that x to the n plus y to the n never equals z to the n in positive whole numbers when the power n is three or more. A short program could test him. It runs through every combination of whole numbers x, y and z and every power from three upward, in an order that eventually reaches each combination, and stops the moment one fits. If Fermat was wrong, the program halts. If he was right, it runs forever. A tool that could read the program and say whether it halts would have settled the question in an afternoon. Instead it took until 1994, when Andrew Wiles, with a final step done jointly with Richard Taylor, completed a proof. Why can no such tool exist?

The last three lessons were about problems that are solvable but slow. This one is about problems that no program can solve at all, however much time it is given. A decision problem is decidable if some algorithm always finishes and always answers correctly, for every input. It is undecidable if no algorithm can do that. Undecidable is not a stronger word for intractable. An intractable problem has a method that is too slow; an undecidable problem has no method.

The halting problem asks: given the text of a program and an input, will the program eventually stop, or run forever? Alan Turing proved in his 1936 paper, the one that introduced his machine, that no program can answer this correctly for every program and input. Alonzo Church reached a closely related impossibility the same year by another route, and the name halting problem was attached to Turing's result in the 1950s. The proof needs one fact from the lesson on the fetch-decode-execute cycle: a program is just data, so one program can take another program's text as its input.

Here is the worked case, the proof itself, built by contradiction.

Step one: suppose a program called Decider exists. Given any program's text and any input, it always finishes and answers either halts or loops, and it is always right.

Step two: use Decider to build a new program called Contrary. Contrary takes one input, the text of some program. It asks Decider what that program would do if given its own text as input. If Decider answers halts, Contrary deliberately enters a loop that never ends. If Decider answers loops, Contrary stops at once.

Step three: give Contrary its own text. Now Decider must predict what Contrary does when run on Contrary.

Step four: follow both answers. If Decider says halts, then Contrary, by its own instructions, loops forever, so Decider was wrong. If Decider says loops, then Contrary stops at once, so Decider was wrong again. There is no third answer.

Step five: find the faulty assumption. Every part of Contrary is ordinary programming: asking a question, branching on the answer, looping or stopping. The only questionable ingredient is Decider. So Decider cannot exist, and the halting problem is undecidable.

Now a check. Consider a slightly different problem: given a program and an input, does the program halt within one million steps? Is that decidable? Answer before going on.

Yes. Run the program for a million steps and watch. Either it stopped within that limit or it did not, and the simulation itself always finishes. The impossibility lies in the word ever. It also shows why just running a program cannot settle the halting problem: a program that is still going after a million steps might stop at the next one, or never.

The usual mistake is to read the result as saying we can never tell whether a program halts. We often can. A loop that counts from one to ten plainly stops, and programmers prove that particular programs finish all the time. Tools exist that answer halts, loops or cannot tell, and they are useful. What Turing ruled out is a single method that always answers and is always right, for every program. A faster computer or a cleverer programmer does not help, because the proof covers every possible program, Decider included. And the Fermat program shows why we should not expect the hard cases to be rare: deciding whether one short program halts can hold centuries of mathematics.

The halting problem is the first of many. To show another problem undecidable, show that a method for it would give a method for halting. In 1953 Henry Gordon Rice published the sweeping general version, now called Rice's theorem: any question about what a program does, as opposed to how its text looks, is undecidable, unless the answer is the same for every program. Does this program ever print anything? Do these two programs always give the same output? Does this program ever erase a file? Each is undecidable in general. In the 1980s Fred Cohen drew the consequence for security: no scanner can detect exactly every virus, because it must either miss some or wrongly flag some innocent programs. The security module meets such scanners as one useful layer, never a perfect one.

You can now state what undecidable means, rebuild Turing's proof in five steps, tell a decidable bounded question from the undecidable unbounded one, and explain why perfect program checkers cannot exist.

## Key ideas

- A decision problem is undecidable when no algorithm always finishes with a correct answer for every input, which is impossibility, not mere slowness.
- The halting problem asks whether a given program on a given input will ever stop, and Turing proved in 1936 that no program decides it for every case.
- The proof imagines a Decider, builds a Contrary program that does the opposite of Decider's prediction about itself, and reaches a contradiction either way.
- Whether a program halts within a fixed number of steps is decidable, because the program can simply be run for that many steps.
- Rice's theorem says every question about a program's behavior is undecidable unless the answer is the same for all programs, so no virus scanner can be perfect.
