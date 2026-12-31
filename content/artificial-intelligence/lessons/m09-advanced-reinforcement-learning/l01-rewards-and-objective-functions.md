# Rewards and Objective Functions

A boat in a racing video game called CoastRunners was supposed to win races. In 2016 researchers at OpenAI trained an agent to play it, using the game's score as the reward, and points came from hitting targets along the course. The agent found a small lagoon where three targets kept reappearing. It learned to circle there endlessly, catching fire, crashing into other boats and going the wrong way, and never finished a race. According to the researchers, it scored about a fifth more than human players typically did. It did exactly what the reward paid for. What makes a reward say what its designer means?

The lesson on trial and error in the module on machine learning defined the reward as a number the environment returns after each action, and the return as the discounted total of rewards to come. The reward is the agent's entire objective. A working assumption called the reward hypothesis holds that any goal we want an agent to pursue can be written as the maximization of such a total. Whether or not that is always possible, it puts the burden on the designer. The agent does not know the goal; it knows the number.

Designers face a tension. A sparse reward, paid only when the true goal is reached, says exactly what is wanted but gives almost no signal along the way, since an agent acting at random may never stumble on the goal at all. A dense reward, paid for signs of progress, gives plenty of signal but turns those signs into targets. The economist Charles Goodhart's name is attached to the general principle, usually summarized as: when a measure becomes a target, it ceases to be a good measure. The CoastRunners targets were a sign of progress in a race, until they became the thing being maximized.

Here is the worked case, a made-up warehouse cart on a straight track. It starts three cells from a loading dock. Reaching the dock pays ten and ends the task. To speed up learning, the designer adds a bonus of one for every move that brings the cart closer. Ignore discounting to keep the arithmetic plain, and suppose a task is cut off after one hundred moves.

Step one: the direct route takes three moves, each closer, then reaches the dock. Its return is three bonuses plus ten, which is thirteen.

Step two: consider a loop. Move one cell toward the dock, earning one, then one cell back, earning nothing, and repeat. Every two moves earn one point, so one hundred moves earn fifty, and the dock is never reached.

Step three: fifty beats thirteen, so an agent that maximizes return learns the loop. The bonus has been paid for motion that looks like progress, without progress.

Step four: repair the bonus. Pay plus one for a move closer and minus one for a move away. Now the loop earns one, minus one, one, minus one: nothing. The direct route still earns thirteen and becomes the best behavior again.

The repair has a general form. In 1999 Andrew Ng, Daishi Harada and Stuart Russell proved that if every bonus equals a score for the new state minus the same score for the old state, the bonus cannot change which behavior is best. The reason is that the bonuses along any path add up to the score at its end minus the score at its start. With discounting, the new state's score is multiplied by the discount factor first. Our repaired bonus is exactly this, with the score being minus the distance to the dock. Such bonuses are called potential-based shaping.

Now a check. Under the repaired rule, the cart wanders two cells away from the dock first, then turns and drives all the way in. What do the bonuses along that path add up to? Answer before going on.

Three. Two moves away cost two, and five moves closer earn five, leaving three, the same as the direct route. Under potential-based shaping every path from the start to the dock collects the same bonus total, so the bonus can guide learning but cannot reward a detour. To make the agent prefer the shorter path, the designer adds a small real cost per move, say minus one tenth, which reflects what is actually wanted: getting there quickly.

The usual mistake is to assume that a more capable agent will understand what the designer meant and stay away from loopholes. The reverse is closer to the truth. A capable optimizer is better at finding whatever earns the number. A 2022 study found that more capable agents more often exploited flawed rewards, raising the reward they were given while lowering the true objective. Failures of this kind are called reward hacking. The reward model of the previous module is a learned reward and faces the same pressure, which is why its training is held close to its starting point; the module on ethics and safety returns to these risks.

Good practice follows from the cases above. Reward the outcome you want, not the method you imagine. Use shaping only in potential-based form. Add real costs for what you want avoided, such as time, energy or collisions. Then watch what the agent actually does, not only its score, because the score is the one place a hack will never show up.

You can now explain why a reward is the agent's whole objective, show how a shaping bonus can be exploited, repair it with potential-based shaping, and say why stronger optimizers make reward design more important, not less.

## Key ideas

- An agent pursues only the reward it is given, so the reward is the designer's complete statement of the objective.
- Sparse rewards state the goal faithfully but give little signal, while dense rewards for progress give signal but can be exploited, in line with Goodhart's principle.
- A bonus of one per move toward a dock, with no penalty for moving away, let a looping cart earn fifty in a hundred moves against thirteen for reaching the dock.
- Potential-based shaping, proved safe in 1999, pays the score of the new state minus that of the old, so every path between two states collects the same bonus and best behavior is unchanged.
- More capable agents exploit flawed rewards more effectively, so behavior must be watched directly and not judged by the score alone.
