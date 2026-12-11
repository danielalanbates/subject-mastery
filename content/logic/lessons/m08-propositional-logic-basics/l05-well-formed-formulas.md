# Well Formed Formulas

So far our statements have been short, with one operator or two. Real arguments use longer statements, with operators stacked inside each other, and the question is how to read them without getting lost. The rules for building such statements are called the rules for well-formed formulas, and a formula is well formed when it follows the rules, so that there is exactly one way to read it. A formula that breaks the rules is not false, it is meaningless, like a sentence with no verb, and logic cannot use it until it is repaired.

The rules are simple. First, any single letter, such as p or q or r, is a well-formed formula on its own. Second, if you have a well-formed formula, then putting the word not in front of the whole of it gives you another well-formed formula. Third, if you have two well-formed formulas, then joining them with and, or, if then, or if and only if gives you another well-formed formula, provided you mark the grouping clearly. Fourth, nothing else is a well-formed formula. That is the whole system, and everything complicated in propositional logic is built by applying those rules again and again.

Grouping is where the work happens, and in speech we mark grouping with words rather than with marks on a page. Consider the statement that it is raining and the game is cancelled, or the roads are closed. As written in words, it is ambiguous. It could mean that it is raining, and either the game is cancelled or the roads are closed. Or it could mean that either it is raining and the game is cancelled, or the roads are closed. The two readings are different statements with different truth conditions, and a listener cannot tell which one the speaker meant unless the speaker groups the parts explicitly.

In speech, we group with phrasing and with the word either. Say it the first way, and it sounds like this. It is raining, and either the game is cancelled or the roads are closed. Say it the second way, and it sounds like this. Either it is raining and the game is cancelled, or the roads are closed. The word either opens a group, and the word or closes it, and the listener hears which parts belong together. In writing, logicians use round brackets for the same job, but since these lessons are written for the ear, we will always group in words, saying either and or, and naming the parts in order.

The most important grouping rule is the idea of the main operator, which is the last operator you apply when you build the statement up, and the first one you meet when you take it apart. In the statement that either it is raining and the game is cancelled, or the roads are closed, the main operator is or, because the whole statement is a disjunction whose two parts are the conjunction it is raining and the game is cancelled, and the simple statement that the roads are closed. In the statement that it is raining, and either the game is cancelled or the roads are closed, the main operator is and, because the whole statement is a conjunction whose two parts are the simple statement that it is raining, and the disjunction that the game is cancelled or the roads are closed.

Finding the main operator is the key to reading any complex statement, and it is also the key to building truth tables for one, which is the work of the next module. You work from the inside out. You find the truth values of the smallest parts first, then you apply the innermost operators, and then you work outward until you reach the main operator, whose column gives the truth value of the whole statement.

Negation has the tightest scope, and that is a common source of error. The statement not p and q is read as not p, and q, which is a conjunction whose first part is negated. The negation belongs to p alone, not to the whole conjunction. To negate the whole conjunction, you must say it explicitly, as in it is not the case that p and q, which is a different statement with different truth conditions. Hearing the difference is a skill, and it is worth practising out loud until it becomes automatic.

In our next lesson, we will begin truth tables, the method that decides the status of any well-formed formula by working through its rows one at a time, starting with how to build a truth table.

## Key ideas

- A formula is well formed when it is built from letters by the rules, so that there is exactly one way to read it.
- Grouping must be said out loud with words like either and or, since a flat reading of p and q or r is ambiguous.
- The main operator is the last operator applied when building the statement, and finding it is the key to reading any complex statement.
- Negation has the tightest scope, so not p and q means not p, and q, which is different from not the whole conjunction of p and q.
- Well-formedness is about structure, not truth, and a formula that is not well formed cannot be given a truth value at all.
