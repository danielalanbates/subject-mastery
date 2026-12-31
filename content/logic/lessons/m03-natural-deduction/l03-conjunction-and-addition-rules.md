# Conjunction and Addition Rules

In most American civil trials, the side bringing the claim must prove each element of it by a preponderance of the evidence, meaning more likely than not. Legal scholars have long pointed to a puzzle in that rule. Suppose a claim has two elements, each shown to be sixty percent likely, and the two are independent of each other. Then the chance that both hold is sixty percent of sixty percent, which is thirty-six percent. Each element passes, yet the claim as a whole is less likely than not. Probability does not carry over to a conjunction. Truth does: if each of two statements is true, the statement joining them with “and” is true too. That difference is why logic can have a rule for joining claims. This lesson gives that rule, its reverse, and a stranger rule for building a disjunction.

The rule of conjunction says: from P on one line and Q on another, write “P and Q.” It is valid because a conjunction is true exactly when both of its parts are true, and the premises supply both. The rule of simplification runs the other way: from “P and Q,” write P, or write Q. It is valid for the same reason; a true conjunction has two true parts, and you may take either one. Together, these two rules let a proof package separate results into one line and unpack a combined line into its parts.

The rule of addition says: from P, write “P or Q,” where Q may be any statement at all. That sounds like cheating. You may add a statement you know nothing about, or one you know to be false. But recall what a disjunction claims. It is true when at least one part is true. If P is true, “P or Q” is true whatever Q is. The new line says less than P said, not more, so nothing false can creep in. Addition never lets you assert Q; it only lets you assert that P or Q holds, which P already secures.

Why would anyone want a weaker line? Because rules and laws often list alternatives in the antecedent of a conditional, and modus ponens needs the whole antecedent, exactly as written. Addition is how a single fact is fitted to a list of options.

Here is a proof built on a rule of the kind some American states use, letting a voter vote by mail if the voter is at least sixty-five or has a disability. The voter is hypothetical. Let S stand for “the voter is at least sixty-five,” D for “the voter has a disability,” and M for “the voter may vote by mail.”

Line one, a premise: if S or D, then M. The antecedent is the whole disjunction “S or D.”

Line two, a premise: S and not D. The voter is seventy and has no disability.

Line three: S. This follows by simplification from line two.

Line four: S or D. This follows by addition from line three. Notice that D is false in this case, and the line is still true, because S is true.

Line five: M. This follows by modus ponens from lines one and four. Line four is exactly the antecedent of line one, which is why it was worth writing.

Line six: not D. This follows by simplification from line two, taking its other part.

Line seven: M and not D. This follows by conjunction from lines five and six. The voter may vote by mail, and qualifies without any disability.

Look at what the proof could not have done without addition. Line three, S, is not the antecedent of line one, so modus ponens cannot use it directly. A reasoner who sees that a seventy-year-old obviously qualifies is making exactly the step in line four, silently. The proof simply makes it visible and checkable.

The usual mistake is to run addition backward. From “P or Q” you may not write P. If all you know is that the voter is at least sixty-five or has a disability, you do not know which. Simplification does not help, because it works only on a line whose main connective is “and,” and this line's main connective is “or.” The same caution applies inside conditionals. From “if S and D, then M,” you may not simplify to get S, because that line's main connective is “if, then,” not “and.” Every rule applies to a whole line, judged by its main connective.

Your turn. Line one: the bridge is closed and the ferry is running. Line two: if the bridge is closed, traffic is diverted. Derive the line “traffic is diverted and the ferry is running,” naming the rule for each new line. Answer before going on.

Line three: the bridge is closed, by simplification from line one. Line four: traffic is diverted, by modus ponens from lines two and three. Line five: the ferry is running, by simplification from line one. Line six: traffic is diverted and the ferry is running, by conjunction from lines four and five. Simplification had to come first, because modus ponens needs the antecedent “the bridge is closed” on a line of its own, not buried inside a conjunction.

You can now join lines with conjunction, separate them with simplification, widen a line with addition to fit a disjunctive antecedent, and explain why each rule can never lead from truth to falsehood. The next lesson adds a different kind of step: assuming something for the sake of argument.

## Key ideas
- Conjunction: from P and from Q on separate lines, write P and Q.
- Simplification: from P and Q, write P, or write Q, and it applies only to a line whose main connective is and.
- Addition: from P, write P or Q for any statement Q, because a disjunction is true whenever one of its parts is true.
- Addition is useful for meeting a conditional whose antecedent is a disjunction, as in the mail-voting proof where S became S or D before modus ponens.
- From P or Q alone, neither P nor Q may be written, and truth, unlike probability, always carries over from two statements to their conjunction.
