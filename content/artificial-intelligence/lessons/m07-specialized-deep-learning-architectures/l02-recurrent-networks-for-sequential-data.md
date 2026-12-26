# Recurrent Networks for Sequential Data

Take a long stream of letters from simple English sentences, remove every space and full stop, and train a network to guess, at each point, the next letter. Where will it make its mistakes? In a 1990 paper called Finding Structure in Time, the cognitive scientist Jeffrey Elman reported the answer. The error was high at the first letter of each word and fell as the word went on. Nobody had told the network where words begin. It found them, because once a word is under way its ending is predictable, while the next word is not. How does a network carry the past forward, and why does that memory fade?

The networks met so far take an input of fixed size. Text, speech and sensor readings arrive as sequences of varying length, in which order matters. A recurrent network handles them with one addition: a hidden state, a list of numbers that it carries from one step of the sequence to the next. At each step the network takes two things, the new input and its own hidden state from the step before. It weights each, adds them, applies an activation, and the outcome becomes the new hidden state. An output, such as a guess at the next letter, is read from that state.

The same weights are used at every step. This is weight sharing across time, the counterpart of the convolutional filter reused across space. It means the network has a fixed number of weights whether the sequence is five items long or five thousand, and whatever it learns about a pattern at the start of a sentence applies to the same pattern at the end.

Here is the worked case, a recurrent network shrunk to a single number of state so that we can follow it by ear. The new state is one half times the old state, plus the new input, with no activation. The state starts at zero, and the inputs are four, zero, zero, two.

Step one: the first input is four, and one half of the starting zero is zero, so the state becomes four.

Step two: the input is zero, so the state is one half of four, which is two.

Step three: the input is zero again, and the state halves to one.

Step four: the input is two, so the state is one half of one, plus two, which is two and a half.

The final state summarizes the whole sequence, but not evenly. The four at the start now contributes only one half, because it has been halved three times, leaving an eighth of its size. The two at the end contributes in full. With a memory weight of one half, an input twenty steps back would count for about one millionth of its original size.

Now a check. Feed the same network the sequence two, zero, zero, four: the same numbers in a different order. What is the final state? Answer before going on.

Four and a quarter. The two at the start shrinks to a quarter, and the four arrives at the end in full. A model that merely added up its inputs would give six either way. The recurrent state depends on order, which is what makes it suited to sequences.

The fading in the worked case is also the network's central weakness in training. For training, the network is unrolled into one long chain with a copy of the same layer for every step, and backpropagation runs back along it, a procedure called backpropagation through time. The rate at which the final loss depends on an early input is a product of one factor per step, just as rates multiplied across layers in the lesson on training deep networks. Factors below one shrink the signal toward nothing, so the network never learns that an early word mattered. Factors above one blow it up. This is the vanishing and exploding gradient problem again, across time instead of depth, and it made long-range links hard to learn, such as a verb agreeing with a subject thirty words earlier.

The standard remedy was the long short-term memory network, published by Sepp Hochreiter and Jürgen Schmidhuber in 1997. Alongside the hidden state it keeps a second list of numbers, called the cell, which is updated mainly by addition rather than by repeated multiplication. Three gates, each a set of sigmoid units giving values between zero and one, decide how much of the old cell to keep, how much new information to write into it, and how much of it to reveal as output. When the keep gate sits near one, information and the training signal pass through many steps almost undiminished. Gated recurrent networks drove much of the progress in speech recognition and translation in the 2010s.

The usual mistake is to picture the hidden state as a recording of everything the network has read. It is a fixed-size summary. A state of a few hundred numbers must stand for a paragraph of any length, so the network keeps what training taught it to keep and overwrites the rest, and it cannot go back and reread. A second limit is practical: step four cannot begin until step three is finished, so the steps of one sequence cannot run at the same time, however much parallel hardware is available.

You can now run a recurrent update by hand, explain why its state depends on order, trace the vanishing gradient to repeated multiplication across steps, and say how gates relieve it.

## Key ideas

- A recurrent network carries a hidden state from step to step, combining it with each new input using the same weights at every step.
- With the update of half the old state plus the input, the sequence four, zero, zero, two ends at two and a half, while two, zero, zero, four ends at four and a quarter, so order matters.
- Backpropagation through time multiplies one factor per step, so training signals from distant steps vanish or explode, which makes long-range dependencies hard to learn.
- Long short-term memory networks add a cell updated mainly by addition, with gates between zero and one that decide what to keep, write and reveal, so information can survive many steps.
- The hidden state is a fixed-size summary rather than a record, and its steps must be computed in order, which limits parallel training.
