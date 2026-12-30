# System Safety and Risk Mitigation

A sign that says danger, keep out is usually the weakest safety measure in a factory. It depends on someone noticing it, reading it, believing it and obeying it, every single time, including on a rushed night shift. Safety engineers rank their options, and signs sit near the bottom of the list. What sits at the top, and why?

The ranking is called the hierarchy of controls. At the top is elimination: remove the hazard, or remove the need for people to be near it. Next is substitution: replace the hazard with a lesser one, such as a less toxic cleaner or a lower voltage. Then come engineering controls, physical features that protect people without relying on their choices, such as guards, interlocks and ventilation. Below those are administrative controls, which are procedures, training, permits and signs. At the bottom is personal protective equipment, such as gloves and goggles, which protects only the person wearing it and only when it is worn correctly. The higher the control, the less it depends on human behavior.

Good engineering controls are fail-safe, meaning their likely failures leave the system in a safe state. An interlock switch on a guard door, for example, is built so that a broken wire or a failed contact stops the machine rather than letting it run. Lockout and tagout puts each worker's own lock on the energy isolation points before they enter a machine, so no one else can restart it. Management of change requires any change to equipment or procedures to be reviewed for new hazards before it is made.

The psychologist James Reason described accidents with what is now called the Swiss cheese model. Each layer of protection is like a slice of cheese with holes, its weaknesses. An accident happens when the holes in every layer line up. Adding independent layers, and shrinking the holes in each, makes that alignment rarer.

Here is the worked case, a made-up robot welding cell. A technician enters the cell about fifty times a year to clear jams. If the robot were somehow left active, there would be about a one in a hundred chance per entry that it moved into the person.

Step one, a procedure alone. The rule says to stop the robot before entering. Suppose the procedure is skipped or done wrong one time in ten. The expected injury frequency is fifty entries times one tenth times one hundredth, five hundredths per year, or about once in twenty years. Over a working life, that is likely to hurt someone.

Step two, add an engineering control. An interlocked gate cuts the robot's power when opened, and it fails to do so about one time in a thousand. Now the procedure and the interlock must both fail. The frequency becomes five hundredths times one thousandth, five in a hundred thousand per year, or about once in twenty thousand years.

Step three, eliminate most entries. The team redesigns the feeder so jams are rare and can mostly be cleared from outside, cutting entries to two a year. With both layers still in place, the frequency falls to about two in a million per year. The top of the hierarchy delivered the biggest single gain. Every entry that no longer happens is an exposure that no procedure or interlock has to guard.

Step four, the hole that grows. Go back to the original cell, with fifty entries a year, and suppose workers, frustrated by stoppages, tape the interlock so that it fails one time in ten instead of one in a thousand. The frequency rises from five in a hundred thousand to about five thousandths per year, once in two hundred years, a hundredfold worse. A defeated safeguard usually signals a design that makes work harder, so the fix includes asking why people bypassed it.

Real machine guarding and interlocks are designed by qualified people to the governing machinery safety standards.

Here is the usual mistake. Organizations respond to a hazard with a new rule, more training or another sign, because those are cheap and fast, and then count them as if they were as reliable as a guard. Procedures matter, but they sit low in the hierarchy because people under pressure skip them. The other mistake is treating layers as independent when one cause, such as production pressure, weakens them all at once.

Now a check. Production doubles and then doubles again, so technicians enter the original cell two hundred times a year, with both the interlock and the procedure in place. How often should an injury be expected? Answer before going on. Two hundred entries times one tenth times one thousandth times one hundredth gives two in ten thousand per year, or about once in five thousand years. The layers still work, but more exposure has raised the risk fourfold, which is a reason to revisit elimination.

These calculations use the same AND logic as the fault trees in Quantitative Risk Assessment Methods, and they depend on the independence that Reliability Engineering and Redundancy warned about.

You can now rank safety measures by the hierarchy of controls, explain fail-safe design, lockout and management of change, and estimate how layers of protection combine and how a defeated layer undoes them.

## Key ideas
- The hierarchy of controls ranks elimination first, then substitution, engineering controls, administrative controls and personal protective equipment.
- Higher controls work better because they depend less on human behavior.
- Fail-safe design ensures that a likely failure, such as a broken wire in an interlock, leaves the system in a safe state.
- Independent layers of protection multiply their failure probabilities, so the chance of every layer failing together becomes very small.
- A defeated safeguard can raise risk a hundredfold, and it usually signals a design that makes work harder.
