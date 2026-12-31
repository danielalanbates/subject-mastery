# Sample Spaces, Events, and Long-Run Frequency

In April 1940 the mathematician John Kerrich was visiting Copenhagen when German forces occupied Denmark, and he spent the rest of the Second World War interned in a camp there. He tossed a coin 10,000 times and recorded every result. He got 5,067 heads, a proportion of point five zero six seven. That is not exactly one half, but it is close. What does it mean to say that a coin lands heads with probability one half, and why did ten thousand tosses come so near to it?

Start with the language. A chance process is any repeatable action whose result on one occasion cannot be predicted: a coin toss, the sex of the next baby born in a hospital, whether a seed sprouts. Each possible result is an outcome. The sample space is the list of all possible outcomes, with nothing left out and nothing counted twice. An event is any collection of outcomes, a question you can answer yes or no once the process has run. This course names events with letters such as E and F.

A worked case: the next two births at a hospital.

Step one: list the sample space in order of birth. Boy then boy, boy then girl, girl then boy, girl then girl. That is four outcomes. Boy then girl and girl then boy are different outcomes, because the order differs.

Step two: describe some events. Let E be "at least one girl". It contains three of the four outcomes, everything except boy then boy. Let F be "both the same sex", which contains boy then boy and girl then girl. The two events share one outcome, girl then girl.

Step three: find probabilities by counting. If the four outcomes are equally likely, the probability of an event is the number of outcomes in it divided by four. So event E has probability three quarters and event F has probability one half.

Step four: question the assumption. Are boys and girls equally likely? Birth records say no. In most populations, about one hundred five boys are born for every one hundred girls, so the share of births that are boys is about one hundred five out of two hundred five, close to point five one two. Counting outcomes gives the right probability only when the outcomes really are equally likely, and the way to learn whether they are is to watch the process many times.

That points to what a probability is. The relative frequency of an event is the number of times it happened divided by the number of trials. Toss a coin ten times and the relative frequency of heads may be point three or point seven. Toss it ten thousand times and it settles down. The probability of an event is the value that its relative frequency settles toward as the trials go on. This is the frequentist meaning of probability; module eleven meets the Bayesian school, which also uses probability for degrees of belief. On either reading, a probability runs from zero, for an event that cannot happen, to one, for an event that must, and the probabilities of all the outcomes in a sample space add to one.

Why should relative frequencies settle at all? Jacob Bernoulli proved that they do in his book Ars Conjectandi, published in 1713, eight years after his death. His result, now called the law of large numbers, concerns trials repeated under the same conditions, each unaffected by the others. It says that the chance of the relative frequency straying from the probability by more than any small amount you name shrinks toward zero as the number of trials grows.

Now the usual mistake. Many people think the law works by balancing: after a run of heads, tails is due. It does not. A coin has no memory, and the next toss is still an even chance. The law works by dilution, and a second worked case shows how. Suppose, in a made-up run, the first ten tosses of a fair coin give eight heads.

Step one: the relative frequency so far is point eight, three heads more than half of ten.

Step two: toss nine hundred ninety more times. Nothing pays back the extra heads, so expect about half of the new tosses, four hundred ninety-five, to be heads.

Step three: that makes five hundred three heads in one thousand tosses, a relative frequency of point five zero three.

Step four: carry on to ten thousand tosses. Expect 4,995 heads among the new 9,990 tosses, for 5,003 in all, a relative frequency of point five zero zero three. The surplus is still there, three heads more than half, but it has become a smaller and smaller share of a growing total.

Your turn. A fair coin gives fourteen heads in its first twenty tosses. If you toss it 980 more times, what relative frequency of heads should you expect for all one thousand tosses? Answer before going on.

Expect about half of the 980 new tosses, four hundred ninety, to be heads. With the first fourteen, that makes five hundred four heads in one thousand tosses, a relative frequency of point five zero four. The early surplus, four heads above half, is still there, but it now barely moves the proportion.

You can now describe a chance process by its sample space and its events, find probabilities by counting when outcomes are equally likely, and explain why relative frequency closes in on the probability without any balancing. The rules for combining events, beginning with "not" and "or", are built from this language.

## Key ideas

- A sample space lists every possible outcome of a chance process exactly once, and an event is any collection of those outcomes.
- When outcomes are equally likely, an event's probability is the number of outcomes in it divided by the number in the sample space, but equal likelihood is an assumption that data can overturn.
- In the frequentist meaning, the probability of an event is the value its relative frequency settles toward over many repetitions.
- Jacob Bernoulli's law of large numbers, published in 1713, says that the relative frequency is ever more likely to lie close to the probability as trials accumulate.
- The law works by dilution, not balancing: eight heads in the first ten tosses becomes about 5,003 heads in 10,000, still three above half.
