# Deep Reinforcement Learning Successes

One program, forty-nine games. In February 2015 a team at DeepMind reported in the journal Nature on a single learning system, with the same network design and settings throughout. It had learned to play forty-nine Atari video games from the 1970s and 1980s using only the pixels on the screen and the score. On more than half of the games it reached at least three quarters of the score of a professional human games tester. The system was called a deep Q-network. Q-learning was decades old, and neural networks were older. Why had combining them been so hard, and what made it work?

Q-learning, from the previous lesson, keeps an action value for every state and action. In a board game with a small number of positions those values fit in a table. An Atari screen is a grid of thousands of colored pixels, and almost no screen ever repeats exactly, so a table is hopeless. A network can stand in for the table: it takes the screen as input, uses convolutional layers from the module on specialized architectures, and outputs one action value for each joystick move. Because similar screens produce similar outputs, what it learns about one screen carries over to others.

The trouble is that this combination tends to be unstable. The network learns toward targets computed from its own estimates. Its consecutive experiences are nearly identical frames, which violate the assumption, underlying gradient descent, that training examples are independent. And every update shifts the estimates for many states at once, including those that serve as targets. Estimates can chase each other upward without limit. The 2015 system tamed this with two devices. Experience replay stores past transitions, each a state, action, reward and next state, in a large memory and trains on random samples of them, which breaks up the runs of near-identical frames and reuses each experience many times. A target network, a frozen copy of the main network that is refreshed only every several thousand updates, supplies the targets, so the goal stops moving with every update.

Here is the worked case, one update with made-up numbers.

Step one: draw a stored transition at random from the replay memory. In it the agent pressed fire, received a reward of one, and saw a next screen.

Step two: ask the target network for the action values of that next screen. Suppose its two moves are valued at two and at three. The target is the reward plus the discount factor, ninety-nine hundredths, times the best of them: one plus two point nine seven, which is three point nine seven.

Step three: ask the main network for its value of pressing fire on the original screen. Suppose it says three and a half. The error is forty-seven hundredths, and the squared-error loss is about twenty-two hundredths.

Step four: backpropagation moves the main network's weights to raise that value toward three point nine seven. The target network stays unchanged until its next scheduled copy.

Step two hides a bias. Now a check. A state has two actions, each actually worth zero. The network's estimate of each is off by plus one or minus one, at random and independently. On average, what is the larger of the two estimates? Answer before going on.

One half. Of the four equally likely combinations, three have at least one estimate at plus one, so the larger estimate is plus one, and only one has both at minus one. The average of one, one, one and minus one is one half. Taking the best of noisy estimates is biased upward, so Q-learning targets tend to overestimate. A fix called double Q-learning, applied to deep networks in 2016, uses one network to choose the best action and the other to value it, which removes most of the bias.

The next breakthroughs added search. In 2017 DeepMind described a system that learned chess, shogi and Go starting from nothing but the rules, by playing against itself. One network proposed promising moves and judged positions, and a tree search, the look-ahead of the module on search, used those judgments to concentrate on the most promising lines instead of trying them all. The games it played became the training data for the next round. After about a day of training on a very large array of specialized processors, it defeated the strongest existing programs in all three games. Then came games with hidden information and many simultaneous decisions. In 2019 a team of five agents from OpenAI beat the reigning world champion team at the online battle game Dota 2, and a DeepMind agent reached the top rank, Grandmaster, on the public ladder of the strategy game StarCraft Two.

The usual mistake is to read these results as evidence that reinforcement learning is efficient or general. The 2015 system trained on each game separately, using about thirty-eight days of game time per game, while the human tester had about two hours of practice. The later systems used vastly more play, and the StarCraft agent began by imitating replays of human games. All of them had what the physical world does not offer: perfect simulators that run faster than real time, reset instantly, and announce an exact score.

You can now explain why a network replaces the table of action values, compute a deep Q-learning target and error, describe how replay and target networks stabilize training, and show why maximizing over noisy estimates overestimates.

## Key ideas

- A deep Q-network replaces the table of action values with a network that maps a game screen to one value per action, generalizing across similar screens.
- Experience replay trains on random samples of stored transitions, and a frozen target network supplies targets, which together stabilize learning.
- With a reward of one, a discount of ninety-nine hundredths and a best next value of three, the target is three point nine seven, and a current estimate of three and a half has an error of forty-seven hundredths.
- Maximizing over noisy estimates is biased upward, so two actions actually worth zero with estimates off by plus or minus one give an average maximum of one half, which double Q-learning corrects.
- Later systems combined learned judgment with tree search or many agents, but all relied on fast, resettable simulators and enormous amounts of play.
