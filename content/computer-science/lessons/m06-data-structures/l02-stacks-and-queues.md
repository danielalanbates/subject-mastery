# Stacks and Queues

In 1957 two mathematicians in Munich, Friedrich Bauer and Klaus Samelson, applied for a German patent on a method for working out formulas by machine. At its heart was what they called the cellar principle. As the machine read a formula, it set aside the parts it could not finish yet in a store where the last item put in was always the first taken out. That way it handled brackets inside brackets without losing its place. The idea spread far beyond formulas. It now keeps track of function calls, as the lesson on recursion showed, and of the actions behind an editor's undo button. Its mirror image, where the first item in is the first out, runs print queues. Why do these two rules for taking items out matter so much, and how are they built?

Both structures are defined by what you may do, not by how the data is laid out. A definition of that kind is called an abstract data type. A stack allows three operations: push, which adds an item on top; pop, which removes the top item; and peek, which looks at the top item without removing it. Its rule is last in, first out. A queue allows two main operations: add an item at the back, and remove the item at the front. Its rule is first in, first out. Neither allows reaching into the middle, and that restriction is the point: each operation touches only an end, so it can be made to take constant time.

Here is the worked case, with made-up actions and printing jobs.

Step one: undo. In an editor, a user types a heading, then makes it bold, then deletes a paragraph. Each action is pushed onto the undo stack as it happens, so from bottom to top the stack holds typed heading, bold, deleted paragraph.

Step two: the user presses undo twice. The first press pops deleted paragraph and reverses it, so the paragraph comes back. The second pops bold and removes the bold. The typed heading stays on the stack. Actions are reversed in exactly the opposite order to the one in which they were made, which undo needs, because later actions depend on earlier ones: there is no way to remove the bold from a heading that is no longer there.

Step three: redo. Many editors push each undone action onto a second stack. Redo pops from that stack and applies the action again, and any brand-new action empties it, because the old future no longer fits.

Step four: printing. Three documents reach a shared printer, in this order: Ana's twelve pages, then Ben's three, then Cy's five. The printer manages a page every three seconds. In a queue, Ana's job finishes after thirty-six seconds, Ben's after forty-five and Cy's after sixty. Each person waits behind exactly the jobs that arrived earlier.

Now a check. Start with an empty stack. Push red, green and blue. Pop once. Push yellow. Pop twice. Which colors come out, in order? Then do the same with a queue: add red, green and blue, remove one, add yellow, remove two. Answer before going on.

The stack gives out blue, then yellow, then green, and red is left at the bottom. The queue gives out red, green and blue, in the order they arrived, and yellow is left waiting. Same operations, opposite rules, different results.

That leads to the usual mistake: choosing between a stack and a queue by convenience instead of by the order the task demands. Give undo a queue and the first press would remove the heading typed minutes ago, leaving the bold and the deletion stranded. Give the printer a stack and Cy's five pages would print first, then Ben's, then Ana's; worse, in a busy office where new jobs keep arriving, the job at the bottom of the stack could wait indefinitely. The question to ask is whether the newest item or the oldest should be served next.

Building them efficiently uses the last lesson. A stack fits an array neatly: keep a count of the items, push into the next empty slot, and pop from the last filled one. Nothing ever shifts, so both take constant time. A queue is trickier. Removing from the front of an array would shift every remaining item along, linear work on every removal. The standard fix keeps two positions, one for the front and one for the back, and lets both wrap around to the start of the array when they reach its end. This arrangement, called a ring buffer, makes adding and removing constant-time. A linked list that keeps the addresses of both its first and last nodes works too.

Queues are everywhere that work must wait its turn: keystrokes waiting for a busy program, data packets waiting at a network link, and the programs taking turns in the round-robin scheduler from the lesson on operating systems. Stacks appear wherever work must be finished in the reverse of the order it was started: undo, function calls, and brackets inside brackets.

You can now trace pushes and pops, and additions and removals, by hand, say which rule a task needs, and explain how each structure is built so that every operation takes constant time.

## Key ideas

- A stack is last in, first out, with push, pop and peek acting only on the top.
- A queue is first in, first out, adding at the back and removing from the front.
- Undo uses a stack because actions must be reversed in the opposite order to the one in which they were made.
- A print queue serves jobs in arrival order, so jobs of twelve, three and five pages at three seconds a page finish after thirty-six, forty-five and sixty seconds.
- Pushing red, green and blue, popping, pushing yellow and popping twice gives blue, yellow, green, while the same steps on a queue give red, green, blue.
- A stack fits an array directly, while a queue needs a ring buffer or a linked list so that removing from the front takes constant time.
