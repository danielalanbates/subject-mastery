# Communicating Technical Decisions Clearly

In the United States, a licensed professional engineer who seals a set of structural drawings takes legal responsibility for them. The seal is a stamp with a name and a license number, and it says, in effect, I checked this and I answer for it. What it does not say is why. The reasons live elsewhere, in calculations, memos and reports, and a decision is only as defensible as those documents make it. So what does a document need to contain for someone else to trust a technical decision, or to find the flaw in it?

The answer is a short chain of reasoning that a reader can follow and check. It has five links. The decision itself. The requirement it meets. The result that shows it meets it, with the margin. The assumptions the result depends on. And the alternatives that were rejected, with the reason for each. Leave out any link and the reader has to take your word for something, which is exactly what a seal cannot ask of anyone.

Order matters as much as content. The people who act on engineering decisions are often managers, owners, inspectors or other engineers with little time. They need the decision and its basis first, and the supporting arithmetic after, where a checker can find it. A report that walks through its calculations in the order they were done and reveals the answer on page nine forces every reader to become a detective.

Here is a worked case, with figures invented for the example. A steel bracket that supports a run of pipes is bolted to a column. The design load on the connection is ninety kilonewtons. Each bolt, as used in this connection, is rated to carry twenty kilonewtons. The project's design basis, which in this example requires the connection's capacity to be at least one point two five times the load, sets the margin. In real work that margin comes from the governing code, and a qualified engineer checks the connection.

Step one, do the analysis. Four bolts give a capacity of eighty kilonewtons, less than the load, so four fail outright. Five bolts give one hundred kilonewtons, a ratio to the load of about one point one one. Six bolts give one hundred twenty kilonewtons, a ratio of about one point three three.

Step two, write the decision first, with its basis in the same breath. Use six bolts. Six bolts give a capacity of one hundred twenty kilonewtons against a design load of ninety, a ratio of one point three three, which meets the project minimum of one point two five.

Step three, state the assumptions plainly. The ninety kilonewtons comes from the load calculation for the pipe rack, including the weight of pipes full of water. The bolts share the load equally, which holds only if the load passes through the center of the bolt group.

Step four, name the rejected alternative and the reason. Five bolts would carry the load, but their ratio of about one point one one is below the project minimum and leaves little room if the bolts share unevenly.

Step five, say what would change the decision. Six bolts stop being enough if the design load rises above ninety-six kilonewtons, because one hundred twenty divided by one point two five is ninety-six. They also need checking again if the bracket is redesigned so that the load sits off center.

Read those five pieces together and they fit in a short paragraph. A manager can act on the first two sentences. A checker can test every number. And a future engineer, asked years later whether the bracket can take a heavier pipe, can answer from the document instead of starting over, because the threshold of ninety-six kilonewtons is already written down.

Here is the usual mistake. Engineers write the conclusion as a quality, safe, adequate, acceptable, instead of as a comparison. "The connection is safe" invites the questions, safe against what, and by how much? "One hundred twenty kilonewtons of capacity against ninety of load, a ratio of one point three three against a required one point two five" answers them before they are asked. Every claim of adequacy should name the two numbers being compared and their units.

A second mistake is to hide uncertainty. If the load estimate is rough, say so and say how rough. Readers forgive an honest range far more readily than a precise number that later turns out to be a guess.

Now a check. The plant manager reads the memo and asks one question: would five bolts be safe? What is the clear, honest answer? Answer before going on. Five bolts would carry the calculated load, one hundred kilonewtons of capacity against ninety, but with a ratio of only about one point one one, below the one point two five the project requires. So five bolts do not meet the design basis, and the reason that basis exists is to cover what the calculation cannot see, such as uneven sharing between bolts. A yes would be misleading and a bare no would be unexplained. The answer names the numbers and the rule.

Plain words help as much as structure. Use one name for each thing throughout, the same name in the text and in the calculations. Give units with every number. Keep sentences short enough to quote.

You can now write a technical decision as a checkable chain, lead with the decision and its basis, and state adequacy as a comparison with a margin and a threshold that would change your mind.

## Key ideas
- A defensible technical decision states the decision, the requirement, the result with its margin, the assumptions, and the rejected alternatives with reasons.
- The decision and its basis come first and the supporting calculations after, because readers who act on a decision need its basis before its arithmetic.
- Adequacy should be written as a comparison of two numbers with units, such as one hundred twenty kilonewtons of capacity against ninety of load, never as a bare word like safe.
- Stating the threshold that would change the decision, such as a load above ninety-six kilonewtons for six bolts at a required ratio of one point two five, lets later readers reuse the work.
- Assumptions such as equal sharing among bolts must be written down, because a later change that breaks an assumption silently breaks the result.
