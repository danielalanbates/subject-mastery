# Testing and Debugging

On 9 September 1947 the operators of the Harvard Mark Two, a relay computer built for the United States Navy, found a moth trapped in one of its relays. They taped it into the machine's logbook beside the words "First actual case of bug being found." The page is now at the Smithsonian's National Museum of American History. The word actual is the giveaway: engineers had called faults bugs for decades, and Thomas Edison used the word in letters in 1878. Grace Hopper, who worked on the Mark Two team, loved to tell the story, which is why it is often wrongly said that she coined the term. Most bugs since have been mistakes in instructions, not insects. How do programmers find them before users do, and track them down when they escape?

Testing means running software on chosen inputs and checking the outputs against what the requirements say should happen. It works at three levels. A unit test checks one small piece, such as a single function, on its own. An integration test checks that several pieces work correctly together. A system test checks the whole product the way a user would meet it. Teams usually write many unit tests, because they are fast and point straight at the broken piece, fewer integration tests, and fewer still system tests, which are slow but closest to reality.

Here is the worked case, a made-up online shop whose rule says orders under fifty dollars pay six dollars shipping and orders of fifty dollars or more ship free. A programmer writes a shipping function that, in words, says: if the total is more than fifty, charge nothing; otherwise charge six.

Step one: unit tests at the boundary. Bugs cluster where behavior changes, so the tester picks totals just below, exactly at and just above fifty. Forty-nine dollars ninety-nine is charged six, which is correct. At exactly fifty dollars the function charges six, but the rule says free. The test fails. More than and at least differ at precisely one value, and the boundary test was chosen to land on it. Fifty dollars and one cent ships free, correctly. After the fix, all three pass.

Step two: an integration test. The shipping function expects the total before tax, and its unit tests pass. The cart module computes a total that includes tax, and its unit tests pass too. Put them together and a basket of forty-seven dollars with three dollars of tax reaches the shipping function as fifty and ships free. Neither piece is wrong by its own tests; they disagree about what total means. Only a test of the two together, with a basket near the boundary, reveals it.

Step three: a system test. A tester, or a script driving a browser, adds items, checks out, and confirms that the receipt and the confirmation email show the right shipping charge. This catches what the lower levels cannot see, such as the email template showing an old price.

Step four: a bug escapes anyway. Customers report wrong shipping charges, and the last version known to be correct was sixty-four commits ago. Debugging is the work of finding the cause of a known failure. Rather than read all sixty-four changes, the programmer tests the commit halfway between good and bad. If it is already wrong, the fault came in the first half; if it is right, the second half. Each test halves the range, exactly like binary search from the algorithms module, so six tests find the guilty commit among sixty-four. Version control makes this possible, because every snapshot can be brought back exactly.

Step five: fix the cause and keep the evidence. The programmer first writes a test that reproduces the failure and watches it fail, then fixes the code and watches it pass. That test stays in the collection forever as a regression test, so the same bug cannot quietly return.

Now a check. The last good version was five hundred commits ago. At most how many tests does halving need to find the commit that introduced the bug? Answer before going on.

Nine. Eight halvings can only narrow the range to one commit when there are no more than two hundred fifty-six, and five hundred is more than that. Nine halvings cover up to five hundred twelve.

The usual mistake in debugging is changing code by guesswork until the symptom goes away. Raising the shipping threshold by a cent might make one complaint disappear while the real cause, the confusion over tax, remains. Treat debugging as an experiment. Reproduce the failure reliably. Form a hypothesis about the cause. Test it with a debugger, which pauses the program and shows every variable's value step by step, or with log messages that record what the program did. Fix the cause the evidence points to, then confirm with the regression test. And remember from the lesson on what makes a good algorithm that passing tests show only that the cases tried work, which is why choosing cases well, at boundaries and at the seams between pieces, matters so much.

You can now explain what unit, integration and system tests each catch, choose boundary cases for a rule, find a faulty commit by halving, and debug by reproducing, hypothesizing and testing instead of guessing.

## Key ideas

- Unit tests check one piece alone, integration tests check pieces working together, and system tests check the whole product as a user meets it.
- Boundary tests just below, exactly at and just above a threshold catch the common confusion between more than and at least.
- Two units can each pass their own tests and still fail together when they assume different meanings for the same value, which only an integration test reveals.
- Testing the commit halfway between a good and a bad version halves the search each time, so six tests cover sixty-four commits and nine cover five hundred.
- Debugging should reproduce the failure, test a hypothesis, fix the cause and keep a regression test, rather than change code until the symptom vanishes.
