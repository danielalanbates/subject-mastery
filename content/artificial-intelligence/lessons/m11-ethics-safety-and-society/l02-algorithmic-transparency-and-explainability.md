# Algorithmic Transparency and Explainability

In the 1990s a research project trained several models to predict which pneumonia patients were likely to die, so that low-risk patients could be treated at home. One model was a set of readable rules, and one rule said that patients with asthma were at lower risk. The data really did show this, for a reason the model could not see: asthmatic patients with pneumonia were usually sent straight to intensive care, and the extra care saved them. Followed blindly, the rule would have sent the most vulnerable patients home. Rich Caruana, who had trained a neural network on the same data, later recalled that it was the most accurate model. The team chose not to use it, because no one could tell whether it had learned the same deadly pattern. When a model's reasoning is hidden, how can anyone find out what it has learned, and how far can the answers be trusted?

A model whose reasoning people cannot follow is called a black box. A deep network computes through millions or billions of weights, and inspecting them one by one tells almost nothing. There are three broad responses.

The first is to avoid the black box. Some models are interpretable by design: short rule lists, small decision trees, and additive models, which add up one learned curve per input so that each input's effect can be plotted and read. The asthma rule was caught precisely because the rules could be read. Caruana's later work built additive models accurate enough for such medical data. In 2019 the computer scientist Cynthia Rudin argued that for high-stakes decisions about people, builders should use interpretable models wherever they perform about as well, rather than explain black boxes afterwards. On data with a modest number of meaningful inputs, they often do. On images, sound and text, they usually do not.

The second response explains a black box from the outside, one decision at a time. A widely used approach borrows an idea from game theory, published by Lloyd Shapley in 1953 for dividing a payout fairly among players. Treat the inputs as players and the model's output as the payout. An input's credit is its average contribution, over every order in which the inputs could be revealed. To reveal an input means to use its real value; an unrevealed input is filled in with typical values from the data. Here is a worked case, made up for clarity.

Step one: the scores. A loan model gives the average applicant a score of fifty. Revealing only this applicant's income gives seventy. Revealing only the applicant's debt gives forty. Revealing both gives sixty-five.

Step two: income first. Income adds twenty, from fifty to seventy. Debt then adds minus five, from seventy to sixty-five.

Step three: debt first. Debt adds minus ten, from fifty to forty. Income then adds twenty-five, from forty to sixty-five.

Step four: average the orders. Income's credit is the average of twenty and twenty-five, twenty-two and a half. Debt's credit is the average of minus five and minus ten, minus seven and a half. The two credits add to fifteen, exactly the distance from the average score to this applicant's score, and averaging over orders shares out the part that depends on the two inputs together.

Now a check. Suppose revealing both inputs had given sixty instead of sixty-five, with everything else the same. What credit does each input get now? Answer before going on.

Income gets twenty and debt gets minus ten. In both orders income adds twenty and debt adds minus ten, so the order no longer matters. The inputs now act independently, and the credits are simply their separate effects.

The third response opens the box. The lesson on word embeddings showed that meaning in a network is spread across directions, not stored one idea per number, and promised that researchers who want nameable features must search for them. One reason is that a network can represent more features than it has units by overlapping them, an arrangement called superposition. A method called dictionary learning trains a second, simpler network to rewrite a model's internal activity as a sum of a few features drawn from a very large set. In 2024 researchers at the companies Anthropic and OpenAI reported extracting millions of such features from large production language models. Many were nameable. One responded to the Golden Gate Bridge, whether it appeared in text or in images, and artificially amplifying it made the model bring up the bridge in unrelated answers. The intervention matters: a feature that changes behavior when altered is evidence about mechanism, not just correlation. As of the mid-2020s, this kind of work can explain small pieces of large models, nowhere near a whole decision.

The usual mistake is to trust an explanation because it is plausible. An explanation can look sensible and still not reflect what the model computed. In 2018 Julius Adebayo and colleagues tested popular methods that highlight the pixels behind an image classifier's answer. Some produced nearly the same maps even after the network's weights were scrambled, so those maps showed the image's edges, not the model's reasoning. Attention weights, as the module on specialized architectures warned, are partial evidence in the same way. The test of an explanation is faithfulness: change what it says matters, and the output should change accordingly.

You can now distinguish interpretable models from post-hoc explanations, compute input credits by averaging over orders, describe how researchers search for features inside networks, and test an explanation for faithfulness.

## Key ideas

- A pneumonia risk model that learned asthma lowers risk shows why readable models can expose dangerous patterns that a more accurate black box would hide.
- Interpretable models such as rule lists and additive models can often match black boxes on data with a modest number of meaningful inputs, but rarely on images, sound and text.
- Shapley credit averages an input's contribution over every order of revealing the inputs; with scores fifty, seventy, forty and sixty-five, income gets twenty-two and a half and debt minus seven and a half.
- Dictionary learning rewrites a network's activity as a few features from a large set, and amplifying a found feature tests whether it actually drives behavior.
- An explanation is trustworthy only if it is faithful: some highlighting methods produced nearly the same maps for networks with scrambled weights.
