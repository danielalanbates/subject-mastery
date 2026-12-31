# Open Questions in AI Research

How much text have human beings put on the public web? In 2024 Pablo Villalobos and colleagues at the research group Epoch AI estimated the usable stock of public human-written text at about three hundred trillion tokens. If the amount of data used to train language models kept growing at its recent pace, they projected, the largest training runs would use all of it sometime between 2026 and 2032. A field whose recent progress came largely from training bigger models on more data might run short of one ingredient. That projection is one of several unknowns that will decide where AI goes next. Which open questions matter most, and what would count as an answer to each?

The first open question is how far scaling can go. The module on language models showed that loss falls predictably as models, data and computation grow, and promised to return to what scaling may or may not deliver. Two things are uncertain: whether the ingredients can keep growing, and whether lower loss keeps buying abilities people value. Data is the clearest case to work through, with growth rates that are assumptions, not forecasts.

Step one: the starting point. An openly described model released in 2024 was trained on about fifteen trillion tokens. The stock is about three hundred trillion, twenty times larger.

Step two: doubling each year. Training sets of fifteen trillion become thirty, sixty, one hundred twenty, two hundred forty, then four hundred eighty trillion. The stock is passed during the fifth year. Twenty times is a little over four doublings.

Step three: tripling each year. Fifteen becomes forty-five, one hundred thirty-five, then four hundred five. The stock is passed in the third year. A modest change in the growth rate moves the date by years, which is why the published estimate is a range.

Step four: ways around. Text can be reused. A 2023 study found that training on the same data up to about four times was nearly as good as using fresh data, though more repetition helped less and less. Models can learn from images, audio and video. And models can generate training data for other models, which works well where outputs can be checked, as with mathematics and code. Where they cannot, a 2024 study in Nature found that models trained repeatedly on the output of earlier models gradually lost the rarer parts of the original data, a degradation its authors called model collapse.

Now a check. Suppose each token can be used four times, so the effective stock is four times three hundred, twelve hundred trillion tokens. With yearly doubling from fifteen trillion, about how many years until that is used up? Answer before going on.

A little over six. Twelve hundred divided by fifteen is eighty, and eighty is between six doublings, sixty-four, and seven, one hundred twenty-eight. Four uses of every token buys only about two extra years against doubling growth. Exponential demand overtakes any fixed supply quickly.

Even with ample data, the second half of the scaling question remains. Since 2024 much of the progress in mathematics and coding has come from spending more computation when answering, letting models work through problems at length, rather than from bigger training runs alone. Whether either kind of scaling brings reliable reasoning on unfamiliar problems, or mainly broader coverage of familiar ones, is disputed among researchers.

The second open question is learning after training. People learn continuously; a deployed model mostly does not. Simply continuing to train a network on new material tends to erase what it learned before, a problem called catastrophic forgetting, reported by Michael McCloskey and Neal Cohen in 1989 and still not solved in general. Related is efficiency. The previous lessons noted that people learn new skills from a handful of examples, while models need far more. A method that let models learn efficiently from their own experience would also ease the data problem.

The third open question is oversight. Training methods from the module on language models rely on people judging outputs. As systems tackle problems whose answers people cannot easily check, such as long programs or proofs in unfamiliar fields, how can anyone supervise them reliably? This is called the problem of scalable oversight. Proposals include having two systems argue opposite sides while a person judges the debate, an idea published in 2018, and having weaker but trusted systems check stronger ones. Interpretability, from the lesson on transparency, is part of the same effort: if internal features can be read, behavior can be checked from the inside as well as from the outputs.

Behind all three lies a theoretical gap. Classical theory predicted that very large networks would overfit, as the lesson on overfitting described, and they often generalize well instead. Why they do, and so when they will not, is only partly understood.

The usual mistake is to treat a trend as a law of nature. The data projection, the scaling curves and the growth in computation are all summaries of the past, and each depends on conditions that can change: an algorithmic advance, a shortage of chips or electricity, a new source of data. Extrapolating is useful for asking what would have to stay true, and dangerous when treated as a promise.

You can now explain why training data may run short, compute how growth rates and reuse change the date, and describe the open problems of scaling, continual learning and scalable oversight, with what is known and what is disputed.

## Key ideas

- A 2024 estimate put public human-written text at about three hundred trillion tokens, which recent growth in training sets would use up between 2026 and 2032.
- Starting from fifteen trillion tokens, yearly doubling passes three hundred trillion in the fifth year and tripling in the third, so the date is sensitive to the growth rate.
- Reusing data about four times works nearly as well as fresh data, but against doubling growth it adds only about two years.
- Training on new material tends to erase old learning, called catastrophic forgetting, which keeps most models from learning after deployment.
- Scalable oversight asks how people can reliably supervise systems working on problems whose answers they cannot easily check.
