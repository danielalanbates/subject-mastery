# Inference and Logical Deduction

In October 1996 a theorem-proving program called EQP, written by William McCune at Argonne National Laboratory, settled a question that had resisted mathematicians for about sixty years. The question, raised in the 1930s and associated with Herbert Robbins, asked whether three short equations were enough to define a Boolean algebra, the algebra of true and false. The program found a proof after about eight days of computing, and the proof was then checked independently. How can a program find a proof that people could not, and why should anyone trust what it finds?

The trust comes from two properties. A rule of inference is sound if it never leads from true premises to a false conclusion. A proof system is complete if every conclusion that really follows from the premises can be derived in it. With a sound rule, every derived statement is guaranteed to follow; with completeness, nothing that follows is out of reach. A program that applies a sound rule without error inherits the guarantee, however long the proof.

Much of automated theorem proving rests on a single rule introduced by John Alan Robinson in 1965, called resolution. It works on clauses, statements made of simple pieces joined by or, where each piece is a plain statement or its negation. Take the clause either the vent is open or the alarm sounds, and the clause the alarm does not sound. One contains a statement and the other its negation, so resolution cancels the pair and combines what is left: the vent is open. Any set of statements in first-order logic can be rewritten as clauses, so this one rule serves for everything.

Resolution is used in a particular way, called refutation. To prove a goal, add its negation to what you know and show that a contradiction follows. The contradiction shows up as the empty clause, which is what remains when a statement is cancelled against its own negation with nothing left over. If assuming the goal false leads to contradiction, the goal must be true.

Here is the worked case, a made-up greenhouse controller that knows four things. First, if the vent is open, the temperature falls. Second, if the heater is on, the temperature does not fall. Third, the vent is open or the alarm sounds. Fourth, the heater is on. The goal is to prove that the alarm sounds. As clauses, the first fact says the vent is not open or the temperature falls, and the second says the heater is not on or the temperature does not fall.

Step one: assume the goal is false by adding the clause the alarm does not sound.

Step two: resolve it with the third fact, the vent is open or the alarm sounds. The alarm cancels, leaving the vent is open.

Step three: resolve that with the first clause. The vent cancels, leaving the temperature falls.

Step four: resolve that with the second clause. The falling temperature cancels, leaving the heater is not on.

Step five: resolve that with the fourth fact, the heater is on. Nothing is left: the empty clause. Assuming the alarm silent led to contradiction, so the alarm sounds.

Notice that step two used a fact containing an or. The rule chaining of the previous lesson handles only rules with a single conclusion and cannot use such a fact directly. Resolution handles it with no special treatment.

Now a check. Remove the fourth fact, so the controller no longer knows that the heater is on. Does the refutation still close, and does the alarm still follow? Answer before going on.

It does not close. Step four leaves the heater is not on, and nothing cancels it. That is not a failure of the method; the conclusion really does not follow. A world in which the vent is open, the temperature falls, the heater is off and the alarm is silent satisfies all three remaining facts.

For large rule bases, the direction of reasoning matters. Forward chaining starts from the facts and applies rules until the goal appears, as the expert system in the previous lesson did. Backward chaining starts from the goal and looks for rules that would conclude it, turning their conditions into subgoals, which is efficient when there is one question and many irrelevant facts. The programming language Prolog, created in Marseille in 1972 by Alain Colmerauer and Philippe Roussel, runs backward chaining as depth-first search. It therefore inherits the weakness of depth-first search from the module on search: a badly ordered rule can send it down an endless branch.

There is a hard limit as well. For full first-order logic, a complete prover will find a proof whenever one exists, but no program can always recognize, in finite time, that no proof exists; on some questions it searches forever. That follows from results proved by Alonzo Church and Alan Turing in 1936.

The usual mistake is to read not proved as false. In classical logic, failing to derive a statement shows only that it does not follow from what you know. Some systems, Prolog among them, deliberately treat whatever they cannot prove as false. That shortcut is safe in a database that lists every relevant fact, and dangerous wherever knowledge is incomplete, which is the subject of the next lesson.

You can now define soundness and completeness, turn simple rules into clauses, carry out a resolution refutation, and say what a failed refutation does and does not show.

## Key ideas

- A sound rule never leads from true premises to a false conclusion, and a complete system can derive every conclusion that follows.
- Resolution, introduced by Robinson in 1965, cancels a statement against its negation in two clauses and combines what remains.
- To prove a goal by refutation, add its negation and derive the empty clause; in the greenhouse case four resolutions proved that the alarm sounds.
- When a refutation cannot close, the goal does not follow from the facts, as removing the heater fact showed.
- Forward chaining works from facts toward goals, backward chaining from goals back to conditions, and Prolog runs backward chaining as depth-first search.
- Failing to prove a statement does not show it is false, unless a system deliberately assumes that whatever it cannot prove is false.
