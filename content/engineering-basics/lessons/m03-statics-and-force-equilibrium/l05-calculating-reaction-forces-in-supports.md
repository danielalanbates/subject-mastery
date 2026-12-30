# Calculating Reaction Forces in Supports

Look closely at the ends of a highway bridge span and you will usually find that the two ends are not held the same way. At one end the beams sit on a bearing that holds them in place. At the other they sit on a bearing that lets them slide a little, often with a gap in the road surface above it. The span grows on a hot afternoon and shrinks on a cold night, and the sliding end lets it do so freely. Why not fix both ends firmly? And how much force does each support carry?

Both questions turn on what a support prevents. A support pushes back only in the directions in which it stops movement, and the force it pushes back with is called a reaction. There are three standard kinds. A roller stops movement at right angles to the surface it rests on and allows sliding along it, so it supplies one reaction, at right angles to that surface. A pin, a hinge that cannot slide, stops movement in every direction but allows turning, so it supplies two reaction components, horizontal and vertical. A fixed support, such as a beam built solidly into a wall or a post set in concrete, stops movement and turning, so it supplies two components and a moment.

Now count. A flat structure has three equilibrium equations, as the lesson on static equilibrium showed. A beam with a pin at one end and a roller at the other has two plus one, three reactions, exactly what three equations can find. Such a structure is called statically determinate. Pin both ends and there are four reactions, one too many. The equations can no longer say how the horizontal forces divide, because that depends on how the beam stretches, and in particular on temperature. A span locked at both ends would be squeezed as it warmed, by forces the designer cannot find from statics alone. The roller is how the designer keeps the forces predictable, which answers the bridge question.

Here is the worked case. A steel beam six meters long rests on a pin at its left end and a roller at its right. A machine weighing twelve kilonewtons sits on it two meters from the left end. Ignore the beam's own weight.

Step one, draw the free-body diagram. The beam carries twelve kilonewtons down at two meters. The pin supplies an upward reaction and a horizontal one. The roller supplies an upward reaction.

Step two, take moments about the pin, which removes both of its components. The machine turns the beam with twelve times two, twenty-four kilonewton meters. The roller's reaction acts six meters away and turns the other way, so it must be twenty-four divided by six, four kilonewtons.

Step three, add up the vertical forces. The two reactions must total twelve, so the pin carries twelve minus four, eight kilonewtons upward.

Step four, add up the horizontal forces. Nothing pushes sideways, so the pin's horizontal reaction is zero.

Step five, check with moments about the roller. The pin's eight kilonewtons, six meters away, gives forty-eight kilonewton meters. The machine, four meters from the roller, gives twelve times four, forty-eight the other way. The check balances.

The result makes sense when you read it back. The support nearer the load carries more of it, two thirds against one third, in proportion to the load's distance from the other support.

Now carry the same twelve kilonewtons a different way. Suppose a short beam sticks out two meters from a column, built in with a fixed connection, and the machine sits at its tip. This is a cantilever. The vertical reaction at the column is simply twelve kilonewtons. But the connection must also supply a moment, twelve times two, twenty-four kilonewton meters, to stop the beam from rotating downward. If the connection resists that moment with two rows of bolts three tenths of a meter apart, one row pulls and the other pushes, each with twenty-four divided by three tenths, eighty kilonewtons. A twelve-kilonewton machine creates eighty-kilonewton forces in the connection. That is the price of a fixed support, and why the choice of support is a design decision, not a detail.

Here is the usual mistake. People give each support an equal share, or they give the larger share to the support farther from the load, because they measure the lever arm from the wrong end. Taking moments about one support and dividing by the full span avoids both errors, and the check about the other support catches any slip. A second mistake is to forget that a fixed support carries a moment at all, which leaves the connection designed for twelve kilonewtons when it must handle eighty.

Now a check. On the original six-meter beam, the machine is moved to four and a half meters from the left end. What does each support now carry? Answer before going on. Moments about the pin give twelve times four and a half, fifty-four kilonewton meters, so the roller carries fifty-four divided by six, nine kilonewtons. The pin carries the remaining three. The roller, now nearer the load, takes three quarters of it. Real supports and connections are designed by a qualified engineer to the governing code, which adds load cases and margins this example leaves out.

You can now say which reactions a roller, a pin and a fixed support supply, tell whether a beam is statically determinate, and find its reactions with one moment equation, a force balance and a check.

## Key ideas
- A support supplies a reaction only in the directions in which it prevents movement, so a roller gives one force, a pin gives two components, and a fixed support gives two components and a moment.
- A beam on a pin and a roller has three reactions for three equations and is statically determinate, and the roller also lets the beam expand without being squeezed.
- For a six-meter beam with twelve kilonewtons two meters from the pin, moments about the pin give four kilonewtons at the roller and the force balance leaves eight at the pin.
- The support nearer a load carries more of it, in proportion to the load's distance from the other support.
- A fixed support for a two-meter cantilever with twelve kilonewtons at its tip must supply a twenty-four kilonewton meter moment, which bolt rows three tenths of a meter apart resist with eighty kilonewtons each.
