# Boolean Algebra

Which numbers equal their own square? Zero, since zero times zero is zero, and one, since one times one is one. In 1854 George Boole published An Investigation of the Laws of Thought, and he took that equation, x times x equals x, as a basic law of an algebra of logic. Choosing the things that have some property, and then choosing from those the things that have it, gives nothing new. An algebra whose only values are zero and one obeys that law everywhere, and it is the arithmetic of true and false.

In Boolean algebra every variable is zero, for false, or one, for true. Plus means "or", times means "and", and "not x" flips zero and one. So x plus y is one when at least one of them is one, which makes one plus one equal to one. Boole's own rules differed in details, and the modern form came from later writers. Many ordinary laws survive. Order does not matter in sums or products, x plus zero is x, x times one is x, and x times the quantity y plus z equals x y plus x z.

New laws appear as well. X plus x is x, and x times x is x. X plus one is one, because "or true" is always true. X plus not x is one, and x times not x is zero. Strangest of all, plus distributes over times: x plus y z equals the quantity x plus y, times the quantity x plus z. In ordinary arithmetic that fails, since two plus three times four is fourteen, while five times six is thirty. In Boolean algebra it holds. If x is one, both sides are one. If x is zero, both sides reduce to y z.

De Morgan's laws, met for sets in the lesson on combining sets, govern "not". Not the quantity x plus y equals not x times not y. Not the quantity x times y equals not x plus not y. Check the first on four rows. The left side is one only when x plus y is zero, which needs x and y both zero. The right side is one only when not x and not y are both one, which again needs both zero. In hardware, a gate is a small circuit that computes one connective, and the next lesson builds them. De Morgan's laws say that an "or" gate followed by a "not" behaves exactly like an "and" gate whose two inputs each pass through a "not" first. Designers use that to trade one kind of gate for another.

De Morgan's laws also explain why the strange distributive law had to hold. Take any law, swap plus with times and zero with one, and the result is again a law. This is duality. It works because negating both sides of a law, and replacing every variable by its negation, turns each "or" into "and" and each one into zero. X plus zero equals x becomes x times one equals x. And the familiar law, x times the quantity y plus z equals x y plus x z, becomes the strange one.

Here is the worked case. A warning light must come on in three situations: x and y both on, x on with y off, or x off with y on. Written out, that is x y, plus x times not y, plus not x times y. Step one: the first two terms share x, so factor it out, giving x times the quantity y plus not y. Step two: y plus not y is one, so that group is x times one, which is x. The expression is now x plus not x times y. Step three: use the strange distributive law, giving the quantity x plus not x, times the quantity x plus y. Step four: x plus not x is one, so the whole expression is x plus y. Step five: check all four rows. With both zero, every original term is zero, and x plus y is zero. In each of the other three rows exactly one original term is one, and x plus y is one. The original needed three "and" gates, two "not" gates and an "or". The simplified light needs one "or" gate.

The usual mistake is to carry over the habit of cancelling. In ordinary algebra, if x plus y equals x plus z, then y equals z. Not here. Let x be one, y zero and z one. Then x plus y is one and x plus z is one, yet y and z differ. In the same way, x times y can equal x times z when x is zero, whatever y and z are. Boolean algebra has no subtraction or division to undo a step, so every simplification must use a law, not a cancellation.

Your turn. Simplify x times the quantity not x plus y. Then state the dual of your answer, as a law. Answer before going on.

Distribute: x times not x, plus x y. The first term is zero, so the answer is x y. Check: both sides are one only when x and y are both one. For the dual, swap plus and times: x plus not x times y equals x plus y. That is exactly steps three and four of the worked case, so duality had already given you that result for free.

You can now use duality to double every law you know, apply De Morgan's laws, and simplify an expression the way a circuit designer does.

## Key ideas

- In Boolean algebra the values are zero and one, plus means "or", times means "and", and one plus one equals one.
- Boolean algebra adds laws ordinary algebra lacks, including x times x equals x and x plus y z equals the quantity x plus y, times the quantity x plus z.
- Duality says that swapping plus with times and zero with one in any law gives another law.
- De Morgan's laws say not the quantity x plus y equals not x times not y, so an "or" gate followed by "not" acts like an "and" gate with inverted inputs.
- The expression x y, plus x times not y, plus not x times y simplifies to x plus y, replacing six gates with one.
- Cancelling is not allowed, since x plus y can equal x plus z with y and z different.
