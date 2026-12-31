# Requirements and Design

In December 1972 David Parnas, then at Carnegie Mellon University, published a short paper with a dry title: On the Criteria To Be Used in Decomposing Systems into Modules. He took one small program, which built an alphabetical index of titles, and split it into parts in two different ways. The first way followed the steps of the work: read the input, rearrange the words, sort them, print the result. The second way gave each part one design decision to hide, such as how the text was stored in memory. Both versions ran. But when Parnas listed likely changes, many of them forced edits across several parts of the first version, while in the second most touched only one. Before anyone can split a system well, though, someone has to know what it is for. How does a vague wish become a list of definite requirements, and how should the system then be divided?

Requirements come first. A requirement is a statement of what the system must do or how well it must do it, written so that someone can check whether it has been met. Functional requirements describe behavior: what the system does in response to what. Non-functional requirements describe qualities: speed, capacity, security, reliability, ease of use. Requirements say what, not how. Choosing the how is design.

Here is the worked case, a made-up school district that wants a system for parents to order school lunches in advance.

Step one: hear the wish. The cafeteria manager says parents should be able to order lunches easily, and the system has to be fast. Both halves are sincere and neither can be tested. Easily for whom? Fast compared with what?

Step two: turn it into functional requirements by asking questions and watching how ordering works now. The answers become statements such as these. A parent can order a lunch for each of their children for any school day up to two weeks ahead. Orders for a day close at nine in the morning that day. A parent can cancel an order until the same deadline and receives a refund to their account.

Step three: make the qualities measurable. Fast becomes this: with five hundred parents using the system at once, the order page appears within two seconds for at least ninety-five of every hundred requests. Easily becomes: in a trial, at least nine of ten parents who have never seen the system place an order without help. Each statement now has a pass or fail test, and a tester can trace each test back to the requirement it checks.

Step four: design by hiding decisions. Following Parnas, the designers list the decisions most likely to change and give each one its own module. A menu module hides how menus are stored and answers one question: what is offered on this date, at what price. A rules module hides the ordering deadline and the cancellation policy. A payment module hides which payment company the district uses. A notices module hides whether reminders go out by email or text. Each module's interface, the set of requests it accepts and the answers it promises, is all the other modules may rely on.

Step five: test the design against change. The district switches payment companies; only the payment module changes. The deadline moves to half past eight; only the rules module changes. Had the system been split by steps of the work, say taking an order, then charging, then confirming, each step would contain pieces of the deadline and the payment details, and both changes would spread through all of them.

Two words describe what step five measured. Cohesion is how closely the contents of one module belong together; the rules module, holding every ordering policy and nothing else, has high cohesion. Coupling is how much modules depend on each other's insides; modules that talk only through their interfaces have low coupling. Good designs aim for high cohesion and low coupling, because then a change has one place to go.

The usual mistake is the one Parnas exposed: dividing a system by the order in which its work happens, because that is how we picture it running. A flowchart of steps feels natural, but steps share data and assumptions, so a change to one assumption touches every step. Divide by decisions that might change, and keep each behind an interface. This is the abstraction from the first module and the function interfaces from the programming module, applied to a whole system.

Now a check. Which of these three is a well-written requirement for the lunch system? First, the app should be user-friendly. Second, a parent can cancel an order until nine in the morning on the day of the lunch. Third, the system shall store orders in a hash table. Answer before going on.

Only the second. It says what the system must do and can be tested directly. The first is a wish with no test until someone says what friendly means. The third may be a fine idea, but it is a design decision, a how, and writing it into the requirements forbids better choices later.

You can now turn a vague request into functional and non-functional requirements that can be tested, divide a system into modules that each hide one likely change, and judge a design by asking where each change would land.

## Key ideas

- A requirement states what a system must do or how well, in words precise enough to test, and leaves how to build it to design.
- Functional requirements describe behavior, such as orders closing at nine in the morning, while non-functional requirements set measurable qualities, such as two seconds for ninety-five of every hundred requests.
- David Parnas showed in 1972 that dividing a system so each module hides one likely-to-change decision keeps changes local.
- An interface is the set of requests a module accepts and answers it promises, and other modules may rely only on it.
- High cohesion inside modules and low coupling between them mean that switching payment companies or moving a deadline changes one module.
