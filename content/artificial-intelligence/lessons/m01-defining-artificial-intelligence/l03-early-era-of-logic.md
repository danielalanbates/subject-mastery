# The Early Era of Logic

In 1958 Herbert Simon and Allen Newell made a set of predictions in the journal Operations Research. Within ten years, they wrote, a digital computer would be the world's chess champion and would discover and prove an important new mathematical theorem. A machine did beat the reigning world chess champion in a match, but nearly forty years later. Why were two careful scientists so confident, and what did the gap between promise and result teach the field?

Their confidence rested on a program that already worked. In 1955 and 1956 Newell, Simon and the programmer Cliff Shaw, working at the Rand Corporation and the Carnegie Institute of Technology, built the Logic Theorist. It proved theorems from the second chapter of Whitehead and Russell's Principia Mathematica, the great attempt to derive mathematics from logic, and eventually managed thirty-eight of the first fifty-two.

The idea behind it was stated fully twenty years later as the physical symbol system hypothesis. A symbol is a physical pattern, such as a string of characters in memory, that stands for something. A physical symbol system is a machine that builds, copies, combines and transforms such patterns by rules. Newell and Simon's hypothesis, set out in their 1976 Turing Award lecture, was that such a system has the necessary and sufficient means for general intelligent action. Necessary means that anything intelligent, a human brain included, must at bottom be processing symbols. Sufficient means that a suitably programmed computer could be intelligent. It was a scientific claim, open to test, and the early programs were the tests.

The second idea was search guided by rules of thumb. A proof is a path from axioms to a theorem, and the number of possible paths explodes as proofs grow longer. The Logic Theorist did not try them all. It worked backward from the theorem it wanted, looking for known results that could be turned into it by substitution. A rule of thumb that cuts a search down, without guaranteeing success, is called a heuristic, and heuristics became the trademark of the symbolic school.

The third idea came from psychology. Newell and Simon recorded people thinking aloud as they solved puzzles, found a recurring method, and built it into a program called the General Problem Solver, first run in 1957. The method is means-ends analysis: compare where you are with where you want to be, pick the most important difference, and apply an operator, an action with conditions, that reduces it. If the operator's conditions are not yet met, meeting them becomes a new subgoal.

Here is the worked case, a made-up task. The goal is a sofa in a third-floor flat; at the start it sits in a van on the street. The operators are: carry it up the stairs, which needs two people and a sofa that fits the stairwell; remove its legs, which needs a screwdriver; and phone a friend, which needs nothing.

Step one: find the difference. The sofa is in the wrong place, so choose the operator that changes its location, carry it up the stairs.

Step two: check that operator's conditions. Only one person is present, so getting a second person becomes a subgoal. Phoning a friend has no conditions, so apply it.

Step three: check the next condition. With its legs on, the sofa does not fit the stairwell, so making it fit becomes a subgoal, and removing the legs achieves it. A screwdriver is at hand, so apply it.

Step four: every condition of carrying it up the stairs is now met. Apply it, and the difference is gone.

Notice what the program needed: a complete list of operators, each with exact conditions and effects, all written by a person. That is both the strength and the weakness of the approach.

Now a check. Suppose there is no screwdriver and no operator for getting one. What does means-ends analysis do next? Answer before going on.

It backs up. The subgoal of making the sofa fit fails, so the method returns to the original difference and looks for another operator that removes it, such as hoisting the sofa through a window, if the list contains one. If it does not, the program simply fails, however obvious another way might be to a person.

That failure points to the problems that slowed the symbolic school. The first was the combinatorial explosion: puzzles with dozens of possibilities became real problems with billions, and heuristics helped less than hoped. The second, named by John McCarthy and Patrick Hayes in 1969, was the frame problem: when an action happens, a logical description must also capture what did not change. Carrying the sofa upstairs leaves the van's colour, the street's name and countless other facts as they were, and a system must avoid deducing each one separately. The third was that everyday knowledge proved vast and mostly unstated. In 1973 a report to the British government by the mathematician James Lighthill judged that the field had failed to meet its promises, and British funding for it was sharply cut.

The usual mistake is to conclude that the symbolic era was a dead end. Its ideas run through route planners, chip verification, scheduling software and mathematical proof checkers, all of which search through explicit symbols, and through the next two modules of this course. What failed was the bolder claim that hand-written symbols and heuristics alone would soon reach general intelligence.

You can now explain the physical symbol system hypothesis, run means-ends analysis on a small task, and name the three obstacles that cooled the early optimism.

## Key ideas

- The Logic Theorist of 1955 and 1956 by Newell, Shaw and Simon proved theorems from Principia Mathematica by guided search, and in 1958 Simon and Newell predicted a computer chess champion within ten years.
- The physical symbol system hypothesis holds that building and transforming symbols by rules is both necessary and sufficient for general intelligent action.
- Means-ends analysis reduces the most important difference between the current state and the goal, turning an operator's unmet conditions into subgoals.
- The combinatorial explosion, the frame problem and the size of unstated everyday knowledge limited the early symbolic programs.
- Symbolic methods survive in planning, verification, scheduling and proof checking, even though the early hope of quick general intelligence failed.
