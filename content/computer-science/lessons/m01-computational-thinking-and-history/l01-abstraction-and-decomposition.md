# Abstraction and Decomposition

On 23 September 1999, NASA's Mars Climate Orbiter fired its engine to slip into orbit around Mars, passed behind the planet as planned, and was never heard from again. The investigation found that the spacecraft itself had worked. The fault lay in a handoff between two pieces of ground software written by two different teams. One piece, built at Lockheed Martin in Colorado, reported the effect of small thruster firings in pound-force seconds. The other, run by navigators at NASA's Jet Propulsion Laboratory in California, expected newton seconds, as the written agreement between the teams required. One pound-force second is about four point four five newton seconds, so every small push was underestimated by that factor, the errors added up during the cruise, and the orbiter arrived far lower than planned. Splitting the work between teams was not the mistake; no single team could have written all of it. So what makes a split succeed, and what made this one fail?

Computer science answers with two ideas that work as a pair. The first is decomposition: breaking a problem into smaller problems, each small enough to understand and solve on its own. The second is abstraction: describing a piece by what it does while hiding how it does it. The description that remains, saying exactly what goes into a piece and what comes out, is called its interface.

Why does breaking a problem up help at all? Because the hard part of a large problem is not its size but the number of ways its parts can affect one another. Five parts that may each depend on the details of every other part give ten pairs to keep in mind. Ten such parts give forty-five. The pairs grow roughly with the square of the number of parts, so a project that doubles in size can become about four times harder to think about. Decomposition pays off only when abstraction cuts those pairs. If each part depends on the interfaces of its neighbors, and never on their insides, you can think about one part at a time.

Here is a worked case, made up for the purpose. A school district wants a program that texts each family the time its child's bus will arrive.

Step one: name the pieces. Piece one reads the list of students and home addresses. Piece two groups nearby addresses into bus stops. Piece three puts the stops in order along a route. Piece four estimates the arrival time at each stop. Piece five sends the messages.

Step two: write each interface. Piece two takes a list of addresses and returns a list of stops, each with the students assigned to it. Piece four takes stops in route order and returns a time for each stop, in hours and minutes of local time. Piece five takes students, phone numbers and times, and sends.

Step three: hide everything else. The person writing piece five never learns how stops were grouped or routes ordered. Piece three might use a clever method or a crude one, and piece four does not care, as long as the stops arrive in order.

Step four: count what must be checked. Five pieces in a chain have four handoffs, instead of ten pairs whose details all matter. Each handoff is also a place to test: feed piece two a known list of addresses and check that every student lands at exactly one stop.

Now a check. The district drops text messages and switches to notifications in a phone app. Which of the five pieces must be rewritten? Answer before going on.

Only piece five. Its interface stays the same, students, contacts and times, so pieces one through four never notice the change. That is the payoff of hiding detail: a good decomposition keeps each likely change inside one piece.

Return to the orbiter. Its software had been decomposed, and the two pieces had a written interface. But the unit, a detail that belonged in the interface, was treated by one side as a private choice. The usual mistake about abstraction is to think it means being vague, leaving things out. It means the opposite. An interface must be stricter than the code behind it, because it is the only thing the other side can rely on. Abstraction hides how a piece works; it never hides what the piece promises. Units, the order of items, what happens when a list is empty: all of that is part of the promise and must be stated exactly.

Abstraction also stacks. The person writing piece five uses a messaging service without knowing how phone networks route a text, and the people who built that service relied on an operating system without knowing how its disk stores bytes. Each layer offers a simpler world to the layer above. The coming modules climb that stack from the bottom, from bits and logic gates to processors, operating systems and programs, and each level makes sense only because the one beneath it keeps its promises.

You can now take a problem too large to hold in your head, cut it into pieces with exact interfaces, and predict which pieces a given change will touch.

## Key ideas

- Decomposition breaks a large problem into smaller problems that can each be understood and solved separately.
- Abstraction describes a piece by what it does and hides how it does it, and the exact statement of what goes in and comes out is its interface.
- The difficulty of a system grows with the number of ways its parts can affect each other, and abstraction cuts that number by letting parts depend only on interfaces.
- A good decomposition keeps each likely change inside one piece, so switching from texts to app notifications touches only the sending piece.
- The Mars Climate Orbiter was lost in 1999 because one piece of software reported pound-force seconds where its interface called for newton seconds.
- Abstraction is not vagueness: an interface must state units, order and special cases more strictly than the code behind it.
