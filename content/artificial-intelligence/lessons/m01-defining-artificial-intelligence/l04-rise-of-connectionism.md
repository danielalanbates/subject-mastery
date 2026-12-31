# The Rise of Connectionism

The first paper about artificial neural networks was really a paper about logic. In 1943 the neurophysiologist Warren McCulloch and the young, largely self-taught logician Walter Pitts described brain cells as simple switches, each firing only when enough of its inputs fired, and showed that networks of such switches could compute statements of logic. For the next forty years two schools argued over which was the better starting point for intelligence, written logic or networks of simple units. How did the network school move from the margins to the center of the field?

Connectionism is the view that intelligence arises from many simple units joined by connections of different strengths, with knowledge stored in those strengths rather than in written rules. Three ideas set it apart from the symbolic school of the previous lesson. First, processing is parallel: thousands of units work at once, as the cells of a retina respond to a whole scene at once. Second, representation is distributed: a concept such as cup is not stored in one place but as a pattern of activity across many units, and each unit takes part in many patterns. Third, and most important, behavior is learned: the strengths change with experience instead of being typed in by a programmer.

The learning idea had a biological source. In 1949 the psychologist Donald Hebb proposed that when one cell repeatedly helps to fire another, the connection between them grows stronger. In 1958 Frank Rosenblatt, a psychologist at the Cornell Aeronautical Laboratory, built that kind of idea into a machine that learned. Rosenblatt's perceptron adjusted its own connection strengths whenever it misclassified a pattern, such as a shape shown to its grid of light sensors.

Then came the setback. In 1969 Marvin Minsky and Seymour Papert published a book, Perceptrons, proving that a network with a single layer of adjustable connections cannot learn some very simple distinctions, such as whether exactly one of two inputs is on. Networks with more layers could in principle do better, but nobody had a good way to train them, and interest and funding moved to symbolic work. The module on neural networks shows exactly why one layer fails and how more layers succeed.

The revival came in 1986. A two-volume collection called Parallel Distributed Processing, edited by David Rumelhart and James McClelland, laid out the connectionist program for psychology. In the same year Rumelhart, Geoffrey Hinton and Ronald Williams showed in the journal Nature that a method now called backpropagation could train networks with hidden layers; others had described the method earlier.

The worked case is one of the most argued-over models in that collection, a network that learned the past tense of English verbs.

Step one: the task. English has a regular pattern, add the ending written e d, giving walked and played, plus a set of irregular verbs such as went, sang and brought.

Step two: the rule-and-list account. On the traditional view, the mind holds a rule for regular verbs and a memorized list of exceptions. When memory fails, the rule steps in. That explains why young children who once said went sometimes start saying goed, before returning to went.

Step three: the network account. Rumelhart and McClelland's network took the sound pattern of a verb's stem as input and produced a sound pattern for its past tense, with nothing inside labeled rule or exception. Trained on hundreds of verbs, it produced regular forms for new verbs, mostly correct irregular ones, and errors like goed along the way. They argued that the appearance of a rule can emerge from connection strengths alone.

Step four: the critique. In 1988 Steven Pinker and Alan Prince replied at length. They showed that the model made errors no child makes, mangled some new verbs, and owed its pattern of goed errors partly to a sudden change in the mix of verbs it was trained on. Pinker later defended a mixed view: a genuine rule for regular verbs, and an associative memory for irregular ones.

Step five: what was settled. The question itself was not. But the model showed that a learning network can produce rule-like behavior without a written rule, and forced defenders of rules to say exactly what rules add. The argument continues today in a new form, over what large language models have and have not learned.

Now a check. Young children sometimes say brang instead of brought, by analogy with sing, sang and ring, rang. What feature of a network explains that error, and does the error count against Pinker's mixed view? Answer before going on.

A network generalizes by similarity, so a verb that sounds like sing is pulled toward a past tense that sounds like sang. But brang does not refute the mixed view, because Pinker's memory for irregular verbs also works by similarity. The two accounts part ways on regular verbs: the mixed view predicts that the rule applies equally to any new verb, however strange it sounds, while a pure network handles new verbs best when they resemble verbs it already knows.

The usual mistake is to take the word neural literally. A unit in these networks computes a weighted sum and passes it through a simple function. A living neuron is a cell with thousands of connections, electrical spikes and chemical signals, and brains learn by mechanisms that backpropagation only loosely resembles. Brains inspired the approach; they are not what it copies.

You can now state what connectionism claims, trace its history from 1943 through the setback of 1969 to the revival of 1986, and weigh the past-tense debate from both sides.

## Key ideas

- Connectionism holds that intelligence arises from many simple units whose connection strengths, not written rules, store knowledge and change with experience.
- McCulloch and Pitts modeled neurons as threshold switches in 1943, Hebb proposed that co-active connections strengthen in 1949, and Rosenblatt's perceptron learned from its errors in 1958.
- Minsky and Papert's 1969 book proved limits of single-layer networks, and interest fell until the 1986 Parallel Distributed Processing volumes and the backpropagation paper revived it.
- A network that learned English past tenses without a written rule was challenged by Pinker and Prince in 1988, and the rules-versus-networks question remains open.
- Artificial neural networks are loosely inspired by brains, not faithful models of them.
