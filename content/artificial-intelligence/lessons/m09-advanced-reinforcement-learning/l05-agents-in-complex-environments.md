# Agents in Complex Environments

To teach robot arms to pick up objects from a bin by reinforcement learning, a team at Google in 2018 collected about five hundred eighty thousand grasp attempts on real robots, with several arms working in parallel. The result was impressive: the arms picked up objects they had never seen in about ninety-six attempts out of a hundred. But compare the cost with the game-playing agents of the previous lesson, which used about thirty-eight days of game time per game, run faster than real time in a computer. A real arm cannot run faster than real time, cannot be reset with a keystroke, and can break. Why is reinforcement learning so much harder in the physical world, and what do researchers do about it?

The first difficulty is the price of experience. Reinforcement learning improves by trial and error, and trials in the world are slow. A robot acts in real time, needs a person or a mechanism to reset the scene after each attempt, wears out its motors, and drains its batteries. Methods that need millions of trials are affordable in a simulator and ruinous on hardware. So the field values sample efficiency, the amount of improvement gained per trial.

The second difficulty is the reality gap: the difference between how a policy behaves in simulation and how it behaves in the world. Simulators approximate friction, contact, motor delays, the flexing of materials and the noise in cameras and sensors. A policy trained only in simulation may depend on exactly the details the simulator gets wrong. An arm that grasps perfectly in simulation may fumble a real object whose surface is slightly slipperier than the model assumed.

The third difficulty is safety. An agent learns by trying things, including bad things. In a game a bad action costs points. On a robot, or a car, or near people, it can cost far more, and some mistakes cannot be undone.

The fourth difficulty is that the world rarely shows its full state. A camera sees only one side of an object, sensors lag, and other people's intentions are hidden. The agent must infer the state from a history of observations, which is one reason recurrent networks and attention, from the module on specialized architectures, appear inside robot policies. And the world offers no score. Someone must write a reward, with all the hazards of the first lesson in this module.

Here is the worked case, a made-up estimate of why simulation is so attractive. Suppose a walking robot's controller needs two hundred million control steps of practice, at fifty steps per second.

Step one: in real time, two hundred million steps at fifty per second take four million seconds.

Step two: four million seconds is about forty-six days of nonstop walking for one robot, with no falls, repairs or recharging counted.

Step three: in simulation, suppose one copy of the simulated robot runs twenty times faster than real time, and a thousand copies run side by side on a cluster of processors. Together they run twenty thousand times faster than one real robot.

Step four: four million seconds divided by twenty thousand is two hundred seconds. Practice that would take more than six weeks of real walking takes under four minutes.

Now a check. Suppose instead the simulator could only run twice as fast as real time, with a hundred copies. How long would the same practice take? Answer before going on.

About five and a half hours. Two times a hundred is a speed-up of two hundred, and four million seconds divided by two hundred is twenty thousand seconds. Even a modest simulator turns weeks into hours, which is why most robot learning begins there.

Simulation then needs a bridge to reality. The most widely used is domain randomization: instead of one carefully tuned simulator, train across many deliberately varied ones, with friction, masses, motor strength, sensor delay, lighting and surface textures changed at random from one trial to the next. A policy that succeeds across all of them treats the real world as one more variation. In 2017 a group from the University of California, Berkeley and OpenAI trained a network to locate objects using only simulated images with random colors and textures, and it worked on real camera images without ever seeing one in training. By the early 2020s, walking controllers for four-legged robots trained in randomized simulation were crossing rough terrain outdoors. Other bridges include brief fine-tuning on real data, learning from human demonstrations, and learning a model of the world to plan with. For safety, researchers add constraints that cap the expected cost of mishaps, safety layers that veto dangerous actions, and human supervision while the agent is learning.

The usual mistake is to think that a sufficiently accurate simulator would make the problem disappear. Contact, friction and soft materials are hard to simulate exactly, and the effort grows steeply with accuracy. Worse, an optimizer probes a simulator's weak points: agents have been reported exploiting physics glitches to move in ways no real body could, reward hacking of the kind met in the first lesson. That is why randomization works by refusing to let a policy rely on any single version of the world. Even a perfect simulator would leave the problems of writing the reward and exploring safely.

You can now name the main obstacles to reinforcement learning on real machines, estimate how much simulation speeds up practice, explain domain randomization, and say why better simulators alone do not close the gap.

## Key ideas

- Real-world reinforcement learning is costly because trials run in real time, need resets and wear out hardware, so sample efficiency matters.
- The reality gap is the difference between behavior in simulation and in the world, caused by everything the simulator approximates.
- Two hundred million control steps at fifty per second take about forty-six days on one real robot but about two hundred seconds across a thousand simulated copies running twenty times faster than real time.
- Domain randomization trains across many varied simulators so that the real world looks like one more variation.
- Safety during exploration, hidden state and the need to write a reward remain hard even with a perfect simulator.
