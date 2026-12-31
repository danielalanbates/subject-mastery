# The Development Life Cycle

In October 1968 about fifty experts from Europe and North America met in Garmisch, in the Bavarian Alps, at a conference sponsored by the Science Committee of the North Atlantic Treaty Organization. Its title used a phrase that was then unusual: software engineering. The organizers chose it on purpose, as a provocation. Large programs were arriving late, over budget and full of errors, and participants spoke of a software crisis. If bridges could be built on schedule, why not programs? Part of the answer they reached for was process: a defined path that every piece of software follows from idea to retirement. What are the stages of that path, and why do teams disagree about how to move through them?

Most descriptions name the same stages. Planning decides whether the project is worth doing and roughly what it will cost. Requirements pin down what the software must do. Design decides how it will be divided into parts. Construction is writing the code. Testing checks that it works. Deployment puts it in users' hands. Maintenance fixes faults and adapts the software for as long as it is used, which is usually far longer than it took to build. Retirement ends it on purpose: users are warned, data is moved elsewhere, and support stops. Microsoft, for example, ended support for Windows XP on 8 April 2014, more than twelve years after its release, and stopped publishing regular security fixes for it. The life cycle is all of these stages together.

The oldest way to move through them is to do each stage once, in order, finishing one before starting the next. This came to be called the waterfall model, because work flows downhill and does not climb back. It is often traced to a 1970 paper by Winston Royce. Royce did draw the stages in sequence, but he wrote that doing them straight through, once, was risky, and he recommended feedback between stages and building an early trial version. The name waterfall came later, from other writers.

The other family of methods works in short cycles. In February 2001 seventeen software developers met at a ski resort in Snowbird, Utah, and wrote the Manifesto for Agile Software Development. It valued working software, collaboration with customers and responding to change over heavy documentation, contract terms and fixed plans. Agile teams work in iterations, often two weeks long. Each iteration takes a small piece of the system through requirements, design, construction and testing, and ends with working software that users can try.

Here is the worked case, a made-up city library building a system for booking its meeting rooms over twelve months.

Step one: the waterfall plan. Requirements take months one and two, design months three and four, construction months five through nine, testing months ten and eleven, and launch is month twelve. Librarians first touch working software during acceptance testing in month ten or eleven.

Step two: the iterative plan. Fifty-two weeks make twenty-six two-week iterations. After the second iteration, at week four, the team shows a bare system that books one room for one date. Every two weeks after that, librarians try a slightly larger version. That is about two dozen chances for feedback instead of one.

Step three: a surprise. Book clubs and tutoring groups need the same room every week for months, and nobody mentioned this at the start because it seemed obvious. Under the waterfall plan the librarians discover the gap in month eleven, when the stored design already assumes every booking is a single date. Fixing it means reopening design, construction and testing, and the launch slips. Under the iterative plan they notice it at the week-four demonstration, when one booking is the only thing the system does, and the next iteration adds repeating bookings while little depends on the old assumption.

Step four: the lesson. The waterfall's weakness is not that it plans, but that it learns late. Feedback from real use is the cheapest way to find a misunderstood requirement, and the iterative plan buys that feedback early and often.

The usual mistake is to think agile means no planning and no documents. The manifesto's authors said they still valued plans and documentation, only less than the items they put first. Agile teams plan constantly, in small steps, and revise. The reverse mistake is to treat waterfall as foolish. Where requirements are fixed by law or physics and changes are costly, as in some aircraft and medical software, careful staged plans with formal reviews remain common, often with iterations inside each stage.

Now a check. One team must change a payroll system to apply a new tax rule that has been published in full and takes effect on a fixed date. Another team is building the first app for a new company that does not yet know what its customers will pay for. Which project gains more from short iterations, and why? Answer before going on.

The new company's app gains more. Its biggest risk is building the wrong thing, and only frequent releases to real users reveal what the right thing is. The payroll change has requirements that are already known and unlikely to move, so a planned sequence works well there, though even that team would test in small pieces.

You can now name the stages from planning to retirement, describe how waterfall and agile methods move through them, and judge which approach suits a project by asking how well its requirements are known and how costly late changes would be.

## Key ideas

- The development life cycle runs through planning, requirements, design, construction, testing, deployment, maintenance and retirement, and maintenance usually lasts far longer than construction.
- The waterfall model completes each stage once in order, although Winston Royce's 1970 paper warned that a single straight pass was risky.
- Agile methods, named in a 2001 manifesto, repeat all the stages in short iterations that each end with working software users can try.
- In the made-up library project, iterations exposed the need for repeating bookings at week four, while the waterfall plan found it in month eleven.
- Agile does not mean no planning, and plan-driven methods still suit projects whose requirements are fixed and whose late changes are costly.
