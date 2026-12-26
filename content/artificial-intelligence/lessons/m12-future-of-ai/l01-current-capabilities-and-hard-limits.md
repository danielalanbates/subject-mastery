# Current Capabilities and Hard Limits

At the International Mathematical Olympiad of July 2024, the world's strongest high-school mathematicians faced six problems over two days. Two systems from Google DeepMind attempted the same problems and solved four, scoring twenty-eight points out of forty-two, one point short of a gold medal. There were caveats. People first translated the problems into a formal language that a computer can check, and some solutions took up to three days of computing rather than the contestants' four and a half hours per day. A year later, systems from two companies reached gold-medal level working directly in ordinary language within the time limits. In the same period, the best language models still sometimes invented court cases, misread simple diagrams, and lost track of long tasks. What decides where AI is reliable as of the mid-2020s, and where it still fails?

Start with what it does reliably. Machine translation between widely used languages, speech transcription, recognizing objects in photographs of the kinds it was trained on, writing routine code, predicting protein structures, and playing board games all work well enough to be used daily. The protein work earned a share of the 2024 Nobel Prize in Chemistry. These successes have two features in common. Either the system was trained on vast data much like what it meets in use, or its answers can be checked automatically, or both.

Checkability deserves a closer look, because it explains the olympiad result. The olympiad proofs were written in a formal language and verified by a proof checker, a program that accepts a proof only if every step follows from the rules. Wrong attempts cost time but could never be passed off as right. Here is the arithmetic of why that matters, in a made-up case.

Step one: one attempt. A model solves a certain kind of programming problem correctly thirty percent of the time.

Step two: many attempts without a checker. The model writes ten solutions. If nothing can tell the right ones from the wrong ones, you must pick one blindly, and your chance of holding a correct solution is still thirty percent. The extra attempts are wasted.

Step three: many attempts with a checker. Now suppose reliable tests reject every wrong solution. You fail only if all ten attempts fail. Each fails with probability seven tenths, so all ten fail with probability seven tenths multiplied by itself ten times, about three in a hundred. Success rises to about ninety-seven percent.

Step four: the lesson. Where an answer can be verified cheaply, as with code that has tests, formal proofs, or games with scores, a mediocre single attempt becomes a reliable system. Where checking needs a human expert, as with medical advice, legal citations or facts about the world, reliability is only as good as one attempt.

Now a check. A model succeeds on one attempt in ten, and a reliable checker is available. Roughly how often does it succeed with ten attempts? Answer before going on.

About sixty-five percent. Nine tenths multiplied by itself ten times is about thirty-five hundredths, the chance that every attempt fails, and one minus that is about sixty-five hundredths. Checking turns a weak model into a useful one, though not a perfect one.

Now the hard limits, each with its reason. First, fabrication, often called hallucination: fluent, confident statements that are false. A model trained to predict likely text produces likely-sounding text whether or not it knows the answer, and many training and testing schemes reward a confident guess over an admission of doubt. Second, long tasks. Errors compound across many steps, and a model that cannot notice and repair its own mistakes drifts. In 2025 the research group METR measured tasks by how long they take skilled people. The length of task that leading models could complete half the time had doubled roughly every seven months since 2019, reaching about an hour by early 2025. Whether that trend continues is disputed, and success half the time is far from reliability. Third, the physical world. Robots remain clumsy outside controlled settings, for the reasons the lesson on agents in complex environments gave: real experience is slow, costly and risky to collect. Fourth, learning efficiency. Models need far more examples than people to learn a skill, and most cannot keep learning from experience once deployed.

The usual mistake is to judge a machine by what is hard for people. The roboticist Hans Moravec observed in 1988 that computers found adult intellectual feats comparatively easy, while the perception and movement a small child manages were hard. The olympiad shows the pattern still holds in new forms. A system that proves a theorem may still misread a clock face or fold laundry badly, and success on one task predicts less about a neighboring task than it would for a person. The opposite mistake is to dismiss real abilities because the system also makes silly errors. Both mistakes come from treating capability as a single quantity, when it is a profile with peaks and gaps.

You can now explain why automatic checking turns unreliable attempts into reliable results, compute the gain from repeated attempts, name the main hard limits with their causes, and avoid judging a system by human difficulty.

## Key ideas

- As of the mid-2020s AI is reliable where training data closely matches use or where answers can be checked automatically, as with code tests, formal proofs and game scores.
- With a reliable checker, ten attempts at a thirty percent success rate succeed about ninety-seven percent of the time; without one, the rate stays at thirty percent.
- Fabrication persists because models trained to produce likely text, and rewarded for confident guesses, sound equally sure whether or not they know.
- Long multi-step tasks, physical manipulation, learning from few examples and learning after deployment remain hard limits.
- Moravec's observation that tasks hard for people can be easy for machines, and the reverse, means capability is a profile with peaks and gaps, not a single level.
