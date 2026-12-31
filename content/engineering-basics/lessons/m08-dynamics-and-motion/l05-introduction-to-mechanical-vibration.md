# Introduction to Mechanical Vibration

The Millennium Bridge, a steel footbridge across the Thames in London, opened on June tenth, 2000. Crowds made it sway from side to side, and it was closed two days later. The cause was not wind or a weak structure. The bridge had a sideways mode of vibration near one cycle per second, close to the rate at which a walker's weight shifts from foot to foot. As it began to move, walkers fell into step with it, and their steps pushed it further. After dampers were fitted it reopened in 2002. How can ordinary footsteps move a steel bridge, and how do engineers keep machines and structures out of that trap?

Every elastic structure that has mass can vibrate. The simplest model is a mass on a spring. Pull the mass aside and the spring pulls back; it overshoots, the spring pulls the other way, and it swings back and forth. The rate at which it does so on its own is its natural frequency. A stiffer spring pulls back harder, so the mass reverses sooner and the frequency rises. A larger mass responds more slowly, so the frequency falls. The result is that the natural frequency in cycles per second, called hertz, equals one over two pi, times the square root of the stiffness divided by the mass. The Physics lesson Simple Harmonic Motion gives the same result as the period, two pi times the square root of mass over stiffness.

A real structure has many natural frequencies, each with its own pattern of motion called a mode shape: a footbridge can bounce, sway or twist. Each one behaves like its own mass and spring.

Now push the system repeatedly. If the pushes come at a rate far from the natural frequency, the motion stays small. If they come at or near the natural frequency, each push arrives in step with the motion and adds energy, and the swings grow. That is resonance. What limits it is damping, any process that removes energy from the motion: friction in joints, flexing of materials, or fluid forced through small openings in a damper. With little damping, the motion at resonance can be many times larger than the same force would cause if applied slowly. The Millennium Bridge's walkers added a twist, because their pushes kept in step with the bridge as it moved. Adding dampers removed enough energy that the motion could no longer build.

The famous collapse of the Tacoma Narrows Bridge on November seventh, 1940, is often described as resonance, but that is not quite right. Steady wind did not simply shake it at its natural frequency. The deck's twisting changed the way the wind flowed around it, so the wind's forces fed energy into the twisting itself, a self-excited motion called aeroelastic flutter.

Here is the worked case, the everyday job of isolating a machine. A made-up four-hundred-kilogram fan runs at one thousand five hundred revolutions per minute, which is twenty-five cycles per second, and a slight imbalance shakes it at that rate. Springs under the fan must keep that shaking out of the building.

Step one, choose a target. Isolation works only when the forcing frequency is well above the natural frequency, more than about one point four times it, the square root of two. Aim for a natural frequency of five hertz, a fifth of the forcing rate.

Step two, find the stiffness. Rearranged, the stiffness is the mass times two pi times the frequency, squared. Two pi times five is about thirty-one point four, and its square is about nine hundred eighty-seven. Times four hundred kilograms, that is about three hundred ninety-five thousand newtons per meter, the total for all the springs.

Step three, find how far the springs sag under the fan's weight. The weight is about three thousand nine hundred twenty-four newtons. Divided by the stiffness, that is about ten millimeters. A handy check follows: a support that sags about ten millimeters under its load has a natural frequency of about five hertz, and one that sags four times as much has half the frequency.

Step four, estimate the benefit. Ignoring damping, the fraction of the shaking force passed to the floor is one over the square of the frequency ratio minus one. With a ratio of five, that is one over twenty-four, about four percent.

Step five, consider starting up. On its way up to speed the fan briefly passes through five hertz, and a little damping in the mounts keeps that moment of resonance mild.

Here is the usual mistake. People stiffen the mounts to stop a vibrating machine, reasoning that firmer means steadier. Stiffer mounts raise the natural frequency toward the forcing frequency and can create resonance where there was none. To isolate, go softer; to fix a resonance that is already happening, change the stiffness or mass decisively, or add damping.

Now a check. To isolate a slower machine, an engineer wants the fan's mounts at two and a half hertz instead of five. How must the stiffness change, and how far will the springs sag? Answer before going on. The frequency follows the square root of stiffness, so halving it needs a quarter of the stiffness, about ninety-nine thousand newtons per meter. The sag is four times as much, about forty millimeters. Real isolation and structural vibration problems are checked by a qualified engineer, often with measurements.

You can now calculate a natural frequency from stiffness and mass, explain resonance and damping, and size simple isolation mounts.

## Key ideas
- A mass on a spring vibrates at a natural frequency of one over two pi times the square root of stiffness over mass, rising with stiffness and falling with mass.
- Resonance occurs when repeated forcing matches a natural frequency, and damping removes energy to limit the motion.
- The Millennium Bridge swayed because walkers fell into step with a sideways mode near one hertz, while the Tacoma Narrows Bridge failed by aeroelastic flutter rather than simple resonance.
- Isolation works only when the forcing frequency exceeds about one point four times the natural frequency, so a fan at twenty-five hertz is set on springs tuned near five hertz.
- Mounts that sag about ten millimeters under their load give about five hertz, and stiffening mounts can push a machine into resonance.
