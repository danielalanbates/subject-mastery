# Policies and Value Functions

A backgammon program that had never been shown a single human game taught itself by playing against itself, hundreds of thousands of times, and came close to the level of the world's best players. Gerald Tesauro of IBM described the program, called TD-Gammon, in the early 1990s. It held no list of good moves. What it learned was one judgment: from any position, how likely is each side to win? Its moves followed from that judgment. It tried each legal move and picked the one that led to the position it judged best. Strong players began studying its choices. Why is learning how good positions are such a powerful way to learn what to do, and how can a program learn it from its own games?

Two ideas need to be kept apart. A policy is the agent's strategy: a rule that says which action to take in each state, or with what probability to take each action. A value function is the agent's forecast: for each state, the return it expects to collect from there onward if it follows its policy. The return, from the module on machine learning, is the total of future rewards, each discounted once per step of delay. A related forecast, the action value, gives the expected return for taking one particular action in a state and following the policy after that.

The two are tied together. Given action values, a good policy is easy: in each state, choose the action with the highest value. Given a policy, its values are fixed by a consistency condition that Richard Bellman made central to his work on dynamic programming in the 1950s. The value of a state equals the expected reward of the next step plus the discounted value of the state that follows. A forecast must agree with the forecast one step later, adjusted for what happens in between.

That condition is also a way to learn. Temporal-difference learning, set out by Richard Sutton in 1988 and the source of the TD in TD-Gammon's name, nudges each forecast toward the reward just received plus the discounted forecast of the next state. This target uses an estimate to improve an estimate, so the agent learns after every step without waiting for the end of a game.

Here is the worked case, with made-up numbers. An agent is in a state called Ridge, whose value it currently estimates at four. It acts, receives a reward of one, and lands in a state called Valley, whose value it estimates at six. The discount factor is nine tenths and the learning rate is one half.

Step one: compute the target. The reward of one, plus nine tenths of Valley's six, gives one plus five point four, which is six point four.

Step two: compute the error, the target minus the current estimate. Six point four minus four is two point four. It is positive, so Ridge turned out better than forecast.

Step three: move the estimate part of the way toward the target. Half of two point four is one point two, so Ridge's value becomes five point two.

Step four: repeat over many steps and many games. Good outcomes ripple backward, one step at a time, from the states where rewards arrive to the states that lead to them. This is how a backgammon program learns that a position many moves from the end is strong.

Now a check. Go back to Ridge at four, but suppose Valley's estimate had been two instead of six. What does Ridge's estimate become? Answer before going on.

Three point four. The target is one plus nine tenths of two, which is two point eight. The error is minus one point two, and half of that lowers Ridge to three point four. A disappointing next state pulls the forecast down even when the reward itself was positive.

Methods differ in which of the two ideas they learn. Value-based methods learn action values and act greedily on them. Q-learning, introduced by Christopher Watkins in 1989, does this with a twist: its target uses the best action value in the next state. It therefore learns the values of the best policy even while the agent behaves differently, for instance while trying new things. Policy-based methods instead adjust the policy directly, raising the probability of actions that led to high returns. They suit problems with smoothly varying actions, such as how hard to turn each motor of a robot arm, where picking the single best of infinitely many actions is impractical. Actor-critic methods combine the two: an actor holds the policy, and a critic learns values and uses its temporal-difference errors to tell the actor whether each action turned out better or worse than expected.

The usual mistake is to treat a state's value as a fixed property of the state. A value is always the value under some policy. The same backgammon position is worth more to a strong player than to a weak one, because what happens next depends on who is choosing. That is why learning alternates: better values allow a better policy, and a better policy changes the values, which must then be learned again. Early in training, the values describe a poor player, and a position can look hopeless only because the agent does not yet know how to play it.

You can now distinguish a policy from a value function, state the consistency condition between neighbouring values, carry out a temporal-difference update, and explain why values change as the policy improves.

## Key ideas

- A policy says what action to take in each state, while a value function forecasts the discounted return expected from each state when following that policy.
- The value of a state equals the expected next reward plus the discounted value of the following state, a consistency condition that ties neighbouring forecasts together.
- Temporal-difference learning moves an estimate toward the reward plus the discounted next estimate: from four, with reward one, next value six, discount nine tenths and learning rate one half, it becomes five point two.
- Value-based methods act greedily on learned action values, policy-based methods adjust the policy directly, and actor-critic methods use a learned critic to grade an actor.
- A value depends on the policy that follows, so values must be relearned as the policy improves.
