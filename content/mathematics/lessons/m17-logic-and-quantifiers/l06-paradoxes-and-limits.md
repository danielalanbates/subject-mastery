# Paradoxes and Limits

On the sixteenth of June 1902, the British philosopher Bertrand Russell wrote a letter to the German mathematician Gottlob Frege. Frege had spent years deriving arithmetic from a few laws of pure logic, and the second volume of his Basic Laws of Arithmetic was at the printer. Russell's letter showed, in a few lines, that one of those laws led to a contradiction. Frege added an appendix admitting the problem, saying in effect that hardly anything worse can happen to a scientific writer than to have a foundation give way just as the work is finished. What had gone wrong was self-reference, and the same twist later became a tool for proving what mathematics and computers cannot do.

The oldest version is the liar, usually credited to the Greek philosopher Eubulides in the fourth century BCE. Take the sentence "this sentence is false". If it is true, then what it says holds, so it is false. If it is false, then what it says fails, so it is true. It cannot consistently be given either value, which shows that a language able to speak about the truth of its own sentences can produce sentences that are not propositions at all.

Russell's paradox has the same shape, but inside mathematics. Frege's system allowed, in effect, a naive principle: for every property, there is a set whose members are exactly the things with that property. Call a set ordinary if it is not a member of itself. The set of all whole numbers is not a whole number, so it is ordinary. Russell had found the trouble in 1901, and it runs as follows.

Here is the worked case. Step one: by the naive principle, there is a set of all ordinary sets. Call it R. Step two: ask whether R is a member of R. Step three: suppose it is. Then R has the defining property of R's members, so R is ordinary, which means R is not a member of itself. That contradicts the supposition. Step four: suppose instead that R is not a member of R. Then R is ordinary, and R contains every ordinary set, so R is a member of R. That contradicts the supposition again. Step five: both cases are impossible, so R cannot exist, and the naive principle that produced it is false. Mathematicians repaired the foundations with axioms that allow fewer sets. In the system Ernst Zermelo published in 1908, for example, a property may only pick out members from a set that is already given. Run Russell's argument inside that rule and it proves something useful instead: no set contains everything.

A popular puzzle, often linked with Russell's name, puts the same trap in a village, and it makes a good test.

Your turn. A village barber shaves all those villagers, and only those, who do not shave themselves. The barber lives in the village. Who shaves the barber? Answer before going on.

Suppose the barber does. Then the barber is a villager who shaves themselves, and the barber shaves no such person, so the barber does not. Suppose the barber does not. Then the barber is a villager who does not shave themselves, and the barber shaves every such person, so the barber does. Both fail, so no such barber can exist. That is no crisis, since nobody expected every description of a barber to fit a real person. The shock with sets was that the contradiction came from a principle everyone had taken to be basic.

In 1931 Kurt Gödel turned the twist into a theorem. He gave every formula and every proof of a formal system a code number, so that statements about proofs became statements about whole numbers. He then built a sentence that says, in effect, "this sentence cannot be proved in this system". The liar spoke of truth; Gödel's sentence speaks of proof, and that change removes the paradox. If the system proved the sentence, it would prove something false, so a consistent system cannot prove it. And then what the sentence says is the case, so it is true. Gödel's first incompleteness theorem says that any consistent system whose axioms can be listed by a mechanical procedure, and which includes basic arithmetic, contains true statements about whole numbers that it cannot prove. His second theorem says such a system cannot prove its own consistency.

In 1936 Alan Turing applied the twist to computation. Could one program decide, for any program and any input, whether that program eventually stops? Suppose such a decider existed. Build a new program that takes any program's text, asks the decider whether that program stops when fed its own text, and then does the opposite, looping forever if the answer is yes and stopping if it is no. Feed this new program its own text. It stops exactly when it does not stop. So no decider exists. This is the halting problem, and it is the diagonal argument of Cantor from the lesson on infinity, wearing new clothes.

The usual mistake is to read Gödel as saying that mathematics is inconsistent, or that some truths can never be known by anyone. The theorem concerns one fixed system at a time. Gödel's sentence can be added as a new axiom, and the larger system then has an unprovable sentence of its own. Nor does the theorem say that any particular famous open problem is unprovable.

You can now explain why the liar has no truth value, run Russell's argument, and say precisely what Gödel and Turing proved about the limits of proof and computation.

## Key ideas

- The liar sentence "this sentence is false" cannot consistently be true or false, because each value forces the other.
- Russell's set of all sets that are not members of themselves would be a member of itself exactly when it is not, so the naive principle that every property defines a set is false.
- A barber who shaves exactly those villagers who do not shave themselves cannot exist, by the same argument.
- Gödel's first incompleteness theorem of 1931 says a consistent, mechanically listed system containing basic arithmetic leaves some true statements about whole numbers unprovable, and his second says it cannot prove its own consistency.
- Turing showed in 1936 that no program can decide, for every program and input, whether the program halts.
