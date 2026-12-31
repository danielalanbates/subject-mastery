# Learning Through Trial and Error

In 1898 the American psychologist Edward Thorndike published a study of cats shut in puzzle boxes, cages that opened when the animal pulled a loop or pressed a lever. A cat's first escape came after long scrabbling, almost by accident. Over repeated trials the useless movements fell away and the escapes became quick. Thorndike later summed this up as the law of effect: an action followed by a satisfying result becomes more likely, and one followed by discomfort less likely. Nobody showed the cats the right move; they had only the outcome. Can a machine learn good behavior from outcomes alone, and what makes that harder than learning from labels?

The machine version is called reinforcement learning. A learner called the agent repeatedly observes the situation it is in, called the state, chooses an action, and receives two things back from its environment: a new state, and a number called the reward. The agent's rule for choosing an action in each state is its policy, and the aim is a policy that collects as much reward as possible over time, not just at the next step.

Three features set this apart from the supervised learning of two lessons ago. First, the feedback grades instead of instructing. A label says what the right output was; a reward says only how good the chosen action turned out, and nothing about the actions not taken. Second, the feedback is often delayed. A chess program may make forty moves before learning that it won, and must then work out which moves deserve the credit, a puzzle called credit assignment. Third, the agent's choices shape its own data. A supervised learner studies a fixed set of examples, but an agent that never tries a route never learns what lies along it.

Because of the delay, the quantity an agent maximizes is the return: the total of the rewards it will collect from now on. Each future reward is first multiplied by a discount factor, a number between zero and one, once for every step it lies in the future. The discount makes a reward sooner worth more than the same reward later, and keeps the total finite in tasks that never end. A discount near one makes the agent patient; a discount near zero makes it impatient.

Here is the worked case, a made-up delivery drone at a fork. The left branch ends at a drop point right away, worth a reward of one. The right branch needs two more flight steps, each worth nothing, before reaching a drop point worth five. The discount factor is nine tenths.

Step one: the return for going left is the reward of one, collected immediately, so one.

Step two: the return for going right counts the reward of five, two steps later. It is multiplied by nine tenths twice, which gives four point oh five.

Step three: compare. Four point oh five beats one, so a policy that maximizes return goes right, even though going left pays more at the very next step.

Step four: lower the discount factor to one half. The reward of five is now multiplied by one half twice, giving one and a quarter. Right still wins, but narrowly.

Now a check. Lower the discount factor once more, to four tenths. Which branch does the drone choose? Answer before going on.

Left. Five multiplied by four tenths twice is eight tenths, less than the one available immediately. Nothing about the world changed; only the agent's patience did. The discount is part of the task's definition, chosen by the designer, and it changes which behavior counts as best.

The drone's returns were easy because we stated the rewards. A real agent does not know them in advance and must estimate them from experience. A typical method keeps an estimate of the return for each action in each state and, after every trial, moves the estimate part of the way toward what actually happened. Over thousands of trials the estimates for good actions rise, the policy shifts toward those actions, and the scrabbling turns into a quick escape. To get good estimates, though, the agent must sometimes try actions that currently look worse, since an untried action's estimate never improves. That tension between using what it knows and finding out more is the subject of a later lesson on exploration, and the methods for estimating returns fill the module on reinforcement learning.

The usual mistake is to think the agent should simply take whichever action pays most right now. That greedy rule chooses left in step three and gives up about four times the return. Rewards measure immediate outcomes; behavior is judged by return. A related mistake is to treat the reward as a description of the goal that the agent understands. It is only a number, and the agent will pursue whatever earns that number, including shortcuts the designer never intended. Designing rewards well is its own subject, taken up later in the course.

Reinforcement learning suits problems where a good outcome is easy to score but the right action is hard to specify: games, robot control, the timing of traffic signals in simulation. It is costly in experience, since an agent may need millions of trials, which is why many agents train in simulators before touching anything real.

You can now name the parts of a reinforcement learning problem, compute a discounted return, explain how the discount changes the best choice, and say why feedback that grades is harder to learn from than feedback that instructs.

## Key ideas

- In reinforcement learning an agent observes a state, chooses an action by its policy, and receives a reward and a new state from its environment.
- A reward grades the chosen action without saying which action would have been best, and it often arrives many steps after the actions that earned it.
- The agent maximizes return, the sum of future rewards with each multiplied by the discount factor once per step of delay.
- In the drone case a reward of five two steps away was worth four point oh five at a discount of nine tenths, beating an immediate one, but only eight tenths at four tenths.
- An agent must estimate returns from experience and must sometimes try actions that look worse, because untried actions are never learned about.
