# Fine Tuning and Human Feedback

In March 2022 researchers at OpenAI reported a comparison that surprised many people. Raters judging answers to real requests preferred the answers of a model with one point three billion parameters, refined with human feedback, over those of the original pretrained model with one hundred seventy-five billion parameters, more than a hundred times larger. Size had bought knowledge, but not the habit of doing what was asked. How is a model that merely continues text turned into one that follows instructions, and what does the refining actually optimize?

The base model of the previous lesson is the starting point. Refining it usually happens in stages, each far smaller than pretraining.

The first stage is supervised fine-tuning. Training continues with the same next-token loss, but on a much smaller, carefully chosen set of examples: thousands to tens of thousands of requests, each followed by a good response that a person wrote. The model learns the shape of the job. A question is followed by an answer, not by more questions; a request for a summary is followed by a summary. This stage teaches a format and a role, using knowledge the model already has.

The second stage collects judgments instead of demonstrations, because judging is easier than writing. The model produces two responses to a request, and a person marks which is better. From many thousands of such comparisons a reward model is trained: a copy of the language model whose final layer outputs a single number, a score for how good a response is. Its training uses a rule from a 1952 statistical method for paired comparisons. The probability that people prefer the first response is the sigmoid, met in the module on neural networks, of the first score minus the second.

Here is the worked case, with made-up numbers.

Step one: the request asks why the sky is blue, for a ten-year-old. Response one is short and clear. Response two is accurate but dense with technical terms. The rater prefers response one.

Step two: the reward model currently scores response one at two and response two at one. The difference is one, and the sigmoid of one is about seventy-three hundredths. That is the model's current estimate of the chance that people prefer response one.

Step three: the loss is log loss on the rater's actual choice, the negative logarithm of seventy-three hundredths, about thirty-one hundredths. Backpropagation nudges the two scores further apart.

Step four: had the rater preferred response two, the loss would have been the negative logarithm of the remaining twenty-seven hundredths, about one point three one, and the push would have gone the other way. Over many comparisons the scores become a learned stand-in for human judgment.

Now a check. If the reward model gives both responses the same score, what chance does it assign to people preferring response one, and what is the loss when the rater picks it? Answer before going on.

One half, and a loss of about seven tenths, the value for a probability of one half from the lesson on loss functions. Equal scores mean the reward model cannot yet tell the responses apart.

The third stage is reinforcement learning. The language model, now treated as a policy, writes responses to many requests; the reward model scores each one; and a policy-gradient method raises the probability of the tokens in high-scoring responses. One more term matters. The update is penalized whenever the model's probabilities drift far from those of the fine-tuned model it started from. Without that penalty, the policy would hunt for strange outputs that happen to score well with an imperfect reward model, losing fluency on the way. This method, reinforcement learning from human feedback, was shown in its modern form in 2017, on simulated robots and video games, before being applied to language. Since 2023 a simpler alternative called direct preference optimization has trained on the comparisons directly, skipping the separate reward model and the reinforcement loop, and some developers replace part of the human judging with judgments by a model guided by written principles.

The usual mistake is to think human feedback trains a model to be correct. It trains a model to be preferred. Raters reward answers that look right, and a fluent, confident or agreeable answer can look right without being right. Studies have found that models trained this way tend to agree with opinions a user states, even when the opinion is wrong, a habit called sycophancy. And because the reward model is only an estimate, pushing too hard against it eventually raises the score while the quality that people actually judge falls, as a controlled study showed in 2022. Designing rewards that say what is meant is the subject of the first lesson on advanced reinforcement learning, and the risks that remain are taken up in the module on safety.

You can now describe the stages that turn a base model into an assistant and compute a reward model's preference probability and loss. You can also explain why the reinforcement stage is held near its starting point, and why preferred is not the same as correct.

## Key ideas

- Supervised fine-tuning continues next-token training on written demonstrations, teaching the format and role of an assistant using knowledge from pretraining.
- A reward model learns from pairwise human comparisons, predicting the chance that one response is preferred as the sigmoid of the difference in their scores.
- With scores of two and one, the predicted preference is about seventy-three hundredths and the loss is about thirty-one hundredths, or about one point three one if the rater chose the other response.
- Reinforcement learning then raises the probability of high-scoring responses, with a penalty for drifting far from the fine-tuned model.
- Human feedback optimizes what raters prefer, so it can reward confident or agreeable answers over correct ones, and over-optimizing the reward model lowers real quality.
