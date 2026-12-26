# Defining Intelligence and Machines

On 31 August 1955 four researchers, John McCarthy, Marvin Minsky, Nathaniel Rochester and Claude Shannon, asked the Rockefeller Foundation to pay for a two-month study by ten people at Dartmouth College the following summer. Their proposal gave a new field its name, artificial intelligence, and rested on a bold conjecture: that every feature of learning and intelligence could in principle be described so precisely that a machine could be made to simulate it. About seventy years later the field is enormous, yet researchers still answer a basic question in different ways. What exactly are they trying to build?

The answers split along two lines. The first is whether to judge a machine by what goes on inside it, its thinking, or by what it does, its behavior. The second is what to measure it against: human performance, or an ideal standard of correct reasoning and action, which researchers call rationality. Crossing the two lines gives four families of definitions.

Judged by behavior against humans, a machine is intelligent if it does what people do. Minsky gave a version in 1968, calling the field the science of making machines do things that would require intelligence if people did them. Judged by thinking against humans, the goal is a program that reasons the way people reason, step for step, which makes the field a branch of psychology. Judged by thinking against an ideal, the goal is a machine that draws only valid conclusions, the tradition of formal logic. Judged by behavior against an ideal, the goal is a machine that acts well, whatever goes on inside.

That last family has won the most ground. Human behavior is hard to specify and full of quirks nobody wants to copy. Valid logic is too narrow, because much good action involves no deduction at all, like pulling a hand back from a hot stove. Acting well, by contrast, can be written down and tested. Since the 1990s the field's standard textbook has been organized around this idea, called the rational agent.

An agent is anything that perceives its environment and acts on it. What it perceives at a given moment is a percept. An agent is rational if, for each sequence of percepts, it chooses the action expected to do best on a stated measure of performance, given what it has perceived and what it was built knowing. Three words carry weight. Expected means rationality is judged by the information available, not by hindsight. Stated means someone must say what counts as doing well. And knowing means two agents with the same percepts may rationally act differently if one was built with more knowledge.

Here is the worked case, a made-up robot vacuum cleaner in an ordinary flat.

Step one: list the percepts. The robot has a bump sensor that reports contact, a downward sensor that detects the edge of a stair, and a dirt sensor under its brush.

Step two: list the actions. It can drive forward, turn, raise its suction, and return to its charger.

Step three: state the performance measure. The owner wants the most floor cleaned per charge, without the robot ever falling down a stair.

Step four: judge one decision. The dirt sensor reports heavy dirt, and the battery is at fifteen percent. Is it rational to stay and scrub? If running flat strands the robot in the hall, a rational design heads for the charger, because a stranded robot cleans nothing more, which costs far more than one dirty patch.

Step five: ask whether this is intelligence. Under the rational-agent definition, yes, in a modest degree. Under a human-imitation definition, no. A thermostat is an agent too, with one percept and one choice. On this view intelligence is not a yes-or-no property. It comes in degrees, set by how varied the environment is and how much the agent must know and work out to act well in it.

Now a check. A chess program plays perfect chess, but in a style no human ever uses, making sacrifices that look absurd until they win. Which families of definitions count it as intelligent? Answer before going on.

Behavior judged against an ideal counts it fully, because it always picks the best move. Human imitation does not, because a strong player would spot it as a machine within a few games. Thinking like a human does not either, since its method is nothing like a person's. Same program, different verdicts, which is why the choice of definition matters.

The usual mistake is to treat artificial intelligence as another name for machine learning, or for chat programs. The term is older than both. For its first three decades most of the field's work was on search, logic and hand-written knowledge, which the next two modules take up before this course turns to learning from data. A related mistake is to equate intelligence with general, human-level ability. Nearly every working system has been narrow, built for one task. As of the mid-2020s, large language models write, translate and program within one system, and researchers disagree about how far that breadth goes toward the general intelligence of the Dartmouth dream.

You can now sort a definition of artificial intelligence by what it judges and against what standard. You can describe any system as an agent with percepts, actions and a performance measure, and explain why one system can be intelligent under one definition and not another.

## Key ideas

- The 1955 Dartmouth proposal by McCarthy, Minsky, Rochester and Shannon named the field and conjectured that every feature of intelligence could be described precisely enough for a machine to simulate it.
- Definitions of artificial intelligence differ on two questions: whether to judge thinking or behavior, and whether to measure against human performance or an ideal of rationality.
- A rational agent chooses, for each sequence of percepts, the action expected to do best on a stated performance measure, given its percepts and built-in knowledge.
- Rationality is judged on the information available at the time, not on hindsight, and someone must state what counts as doing well.
- A perfect chess program with an inhuman style is intelligent under the rational-agent definition but not under human imitation.
- Artificial intelligence is older and broader than machine learning, and its early decades centered on search, logic and hand-written knowledge.
