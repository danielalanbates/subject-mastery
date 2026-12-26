# Privacy and Data Rights

In 2021 researchers from Google, OpenAI, Apple and several universities showed that a public language model released in 2019 could be made to recite parts of its training text. They had it generate hundreds of thousands of passages, sorted out the ones it seemed unusually sure of, and, with the developers' help, checked them against the training data. Hundreds were word-for-word copies: news stories, software licenses, and the contact details of real people, including names, phone numbers and email addresses. The details had appeared somewhere online, and no one had expected a machine to repeat them to strangers. What do people risk when their data trains a model, and can a model learn from personal data without exposing any one person?

The first question is about collection. Data protection laws, such as the European Union's law in force since 2018, rest on principles older than modern machine learning. Purpose limitation says data gathered for one purpose should not be reused for an unrelated one without a good reason. Data minimization says collect only what the purpose needs. Training sets copied from the web strain both, gathering everything for purposes no one stated when the data was posted. The philosopher Helen Nissenbaum gave the underlying idea a name in 2004, contextual integrity. Privacy, on her account, is not secrecy. It is the expectation that information flows according to the norms of the setting where it was shared. A medical question asked on a support forum was public in one context; moving it into another can still wrong the person who asked.

The second question is about what a trained model gives away. Most of what a model learns is general, such as grammar and widely repeated facts. But an item that is unusual, or repeated many times, can be stored nearly whole, as the 2021 study showed. A subtler leak is membership. Because models usually fit their training examples a little better than new ones, an attacker who sees how confidently a model handles a record can guess whether that record was in the training set. Such membership inference attacks were demonstrated systematically in 2017. Knowing that a person's record was in a training set for a cancer clinic's model already reveals something about that person. And once a model is trained, deleting one person is hard. Their influence is spread across millions of weights, so honoring a request to be forgotten can mean retraining, or an approximate unlearning method whose completeness is difficult to verify.

The most rigorous protection is differential privacy, introduced by Cynthia Dwork and colleagues in 2006. A procedure is differentially private if its output would be almost equally likely whether or not any single person's data were included. Then nothing the output reveals can be pinned on one person. An older survey trick shows the idea, applied here to a made-up case.

Step one: the setup. A health app wants to learn how many of its users have a sensitive condition before training on their data. Each phone flips a fair coin in private. On heads it reports the truth. On tails it flips again and reports yes for heads and no for tails, whatever the truth.

Step two: the protection. A user who has the condition reports yes three times in four: half the time from the truthful branch, and a quarter of the time from the random one. A user without it reports yes one time in four. So any single yes is only three times as likely to come from someone with the condition as from someone without it. No report proves anything about the person who sent it.

Step three: the statistics survive. Suppose thirty-five percent of all reports say yes. A quarter of reports say yes by coin alone, and the truthful half adds the true rate times one half. So a quarter plus half the true rate equals thirty-five percent, and the true rate is twenty percent. With many users, the estimate is accurate even though every individual answer is deniable.

Step four: the price. That factor of three is the privacy guarantee, usually stated through its natural logarithm, about one point one, called epsilon. More randomness means a smaller epsilon and stronger privacy, but noisier estimates that need more users to be useful. Training a model with differential privacy follows the same logic: each example's influence on each update is capped, and noise is added. The cost is accuracy, falling hardest on rare cases and small groups, whose patterns are the easiest to drown in noise.

Now a check. If thirty percent of the reports said yes, what fraction of users have the condition? Answer before going on.

Ten percent. A quarter of the reports are yes by coin, leaving five percentage points, which is half the true rate. Doubling five gives ten.

The usual mistake is to think that a model keeps only general patterns, so its training data cannot leak. The 2021 extraction study and the membership attacks both refute it. Leakage is a matter of degree: it is greatest for rare, distinctive and repeated items, and smallest when training is designed to limit any one person's influence. Protections such as removing duplicates, filtering out personal details before training and differential privacy reduce the risk; none removes the separate question of whether the data should have been collected in the first place.

You can now explain contextual integrity, describe how models can memorize text and reveal membership, carry out a randomized-response calculation, and say what epsilon measures and what it costs.

## Key ideas

- Contextual integrity holds that privacy is violated when information moves out of the setting whose norms it was shared under, even if it was publicly visible.
- Language models can memorize rare or repeated training text, and a 2021 study recovered real people's contact details from a public model by sampling and sorting its outputs.
- Membership inference uses a model's extra confidence on training examples to guess whether a person's record was used, which can itself reveal sensitive facts.
- Differential privacy guarantees that a procedure's output is almost equally likely with or without any one person's data, with epsilon measuring how close.
- In randomized response with two fair coins, a yes is three times as likely from a true yes, giving epsilon of about one point one, and thirty-five percent yes reports imply a true rate of twenty percent.
