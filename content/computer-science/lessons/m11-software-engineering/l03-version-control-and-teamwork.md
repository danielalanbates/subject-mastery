# Version Control and Teamwork

In April 2005 the programmers who build the Linux operating system kernel, spread across many companies and countries, suddenly lost their tool for tracking changes. They had used a commercial system called BitKeeper under a free license since 2002, and its owner withdrew that license after a dispute. Linus Torvalds, who leads the kernel project, began writing a replacement, which he called Git, and within days it was keeping track of its own code. Today it is the most widely used system of its kind. What does such a tool actually record, and how can thousands of people change the same files without wrecking each other's work?

Version control is software that records the history of a set of files. The basic unit is a commit: a saved snapshot of every file in the project, together with who made it, when, a short message saying why, and a link to the commit or commits it came from. Linked together, commits form the project's history, and any earlier snapshot can be brought back exactly. Git names each commit by a hash of its contents, using the kind of function described in the security module, so altering any part of the history would change the names and be noticed. In a distributed system like Git, every programmer's copy holds the whole history, so work goes on without a central server and any copy can rebuild a lost one.

A branch is a named line of development, a label that moves forward as new commits are added to it. A team usually keeps one main branch that should always work. Each change, a new feature or a bug fix, starts on its own branch from some commit on the main one, so unfinished work never disturbs anyone else. When the change is ready, it is merged: its commits are combined with whatever has happened on the main branch in the meantime.

Here is the worked case, a made-up museum whose website includes a four-line file of visitor information. Line one says open Tuesday to Sunday. Line two says hours ten until five. Line three says adult tickets twelve dollars. Line four says free entry on the first Thursday of each month.

Step one: Ana and Ben each start a branch from the same commit, which becomes their common ancestor. Ana changes line three to fifteen dollars. Ben changes line two to ten until six.

Step two: merge. The tool does not simply compare Ana's file with Ben's, because then it could not tell who changed what. It does a three-way merge, comparing each version with the common ancestor. Line two differs from the ancestor only on Ben's side, so Ben's line is taken. Line three differs only on Ana's side, so Ana's line is taken. Lines one and four are unchanged on both. The merged file has both edits, and nobody had to choose.

Step three: a conflict. Suppose Ben had also changed line three, to fourteen dollars. Now line three differs from the ancestor on both sides, in different ways. No rule can say which price is right, so the tool stops, marks the line as a conflict and shows both versions. A person decides, perhaps after asking the museum's director, and records the decision in a new commit.

Now a check. Start again from the original four lines. Ana deletes line four, ending the free Thursdays. Ben's branch changes line one and leaves line four untouched. What does the merge do with line four? Answer before going on.

Line four is deleted, automatically. Compared with the ancestor, only Ana's side changed it, and a deletion is a change like any other. Had Ben also edited line four, say to fix a typo, both sides would have changed it and the tool would report a conflict.

That brings us to the usual mistake: believing that a merge without conflicts is correct. The tool merges text, line by line; it does not understand meaning. Suppose Ana changes line one to open Wednesday to Sunday, closing on Tuesdays, while Ben changes line four to free entry on the first Tuesday of each month. Different lines, no conflict, a clean merge, and a page that offers free entry on a day the museum is closed. In programs the same thing happens when one person renames something that another person's new code still uses. Catching these errors is the job of automated tests and of people.

The people part is code review. On most teams a change cannot reach the main branch until someone else has read it. The author opens a request to merge the branch, often called a pull request. Reviewers see exactly which lines changed, ask questions, suggest fixes and approve when satisfied, while the team's tests run automatically on the proposed result. Review catches mistakes the author was too close to see, such as the closed Tuesday. It also spreads knowledge, so that more than one person understands each part of the system, and it keeps the code readable for whoever maintains it years later. Because every step is recorded, the history also answers the question asked after every failure: what changed, when, by whom and why.

You can now explain what a commit records, how branches let people work in parallel, how a three-way merge decides each line or declares a conflict, and why review and testing are still needed after a clean merge.

## Key ideas

- A commit is a snapshot of every file with its author, time, message and parent, and the chain of commits lets any earlier version be restored exactly.
- Git, begun by Linus Torvalds in April 2005, is distributed, so every copy holds the whole history, and it names commits by a hash of their contents.
- A branch is a separate line of development, so each change can be built without disturbing the main branch until it is merged.
- A three-way merge compares both versions with their common ancestor, taking any line changed on one side and declaring a conflict where both sides changed it differently.
- A merge without conflicts can still be wrong, as when a museum page closes on Tuesdays but offers free Tuesdays, which is why code review and tests come before merging.
