# Comparing Energy Storage Mechanisms

Most hospital MRI scanners hold their magnetic field with a coil of superconducting wire, cooled by liquid helium. Once the current is set up, the coil's ends are joined into a closed loop and the power supply is removed. The current keeps circulating, usually for years. A charged capacitor also holds energy with no supply attached, but only if its two leads are kept apart; join them and the energy is gone in a spark. One store is kept by closing the circuit, the other by opening it. Why are the two components opposite in so many ways, and what does that make each one good for?

The root of the difference is which quantity each field depends on. A capacitor's electric field comes from charge separated across its plates, and that charge is proportional to the voltage between them. So a capacitor's energy is tied to its voltage: one half times capacitance times voltage squared. An inductor's magnetic field comes from moving charge, and it is proportional to the current through the coil. So an inductor's energy is tied to its current: one half times inductance times current squared. Almost every contrast between the two follows from swapping voltage and current. Engineers call this pairing duality.

First consequence: what cannot jump. A capacitor's voltage cannot change instantly, because changing it means moving charge, and moving a finite charge in no time would need an unlimited current. An inductor's current cannot change instantly, because changing it in no time would need an unlimited voltage. That is why a capacitor steadies voltage and an inductor steadies current.

Second consequence: behavior after a long time on a steady source. Once a capacitor's voltage has stopped changing, no more charge flows onto it, so it carries no current and acts like an open gap. Once an inductor's current has stopped changing, it induces no voltage, so it acts like a plain wire. Each settles into the other's opposite.

Third consequence: how each one holds its energy, which explains the scanner. A capacitor keeps its energy as long as nothing lets the separated charges reunite, so it must be left open. An inductor keeps its energy only as long as its current keeps flowing, so it must be left closed on itself. And a current flowing through any resistance turns energy into heat every second it flows.

Here is a worked case that makes the difference concrete. A two-hundred-microfarad capacitor charged to ten volts stores one half times two ten-thousandths times one hundred, which is one hundredth of a joule. A twenty-millihenry inductor carrying one ampere stores one half times two hundredths times one, also one hundredth of a joule. Now disconnect each from its source in the way that preserves it. The capacitor sits with its leads apart, and a good plastic-film capacitor typically still holds much of its charge an hour later, because the only path for its charge is through an extremely good insulator. The inductor is shorted across itself, and its copper winding has a resistance of two ohms. Its current now decays with a time constant of twenty millihenries divided by two ohms, ten milliseconds. Because energy depends on the current squared, the stored energy falls faster than the current. After ten milliseconds the current is down to about thirty-seven percent and the energy to about fourteen percent. After fifty milliseconds less than one hundredth of a percent of the energy remains.

So in ordinary electronics, a capacitor can store energy and an inductor can only hold it briefly. The scanner escapes this limit only because a superconductor has no resistance at all, so its current loses nothing as it circulates.

That shapes their everyday jobs. Capacitors act as local reservoirs of voltage. Inductors keep current from changing quickly. In switching power supplies, the subject of a later module, an inductor takes in energy and passes it on many thousands of times a second, holding it only in transit.

Check your understanding with a design choice. A digital chip draws its current in sharp bursts, and its supply voltage must not sag during them. Engineers place a component right beside the chip's power pins. Which one, and why? Decide before going on. It is a capacitor connected across the power pins. Its voltage cannot change instantly, so during each burst it supplies the extra current from its own stored charge while the voltage stays nearly steady, and the supply refills it between bursts. An inductor in series would do the opposite: it would fight the sudden rise in current the chip demands.

The usual mistake is to treat the two as interchangeable energy stores, as though an inductor could be charged up and set aside like a capacitor. Disconnect a current-carrying inductor and leave its ends apart, and its current has nowhere to go: you get the voltage spike of the last lesson and lose the energy at once. Short it instead, and its own resistance drains it within milliseconds.

Connected together, the two can pass energy back and forth between an electric field and a magnetic field, a behavior that belongs to the study of alternating current.

You can now state which quantity each component's energy depends on, predict what each one does at the instant of a change and after a long time, and explain why capacitors store energy while inductors in ordinary circuits only carry it briefly.

## Key ideas

- A capacitor's energy depends on its voltage and an inductor's on its current, and swapping voltage and current turns most facts about one into facts about the other.
- A capacitor's voltage and an inductor's current cannot change instantly, so a capacitor steadies voltage and an inductor steadies current.
- On a steady source a capacitor ends up acting like an open gap and an inductor like a plain wire.
- A capacitor keeps its energy with its leads apart, but an inductor must keep its current circulating, so in ordinary copper its energy drains through resistance within milliseconds.
- Two hundred microfarads at ten volts and twenty millihenries at one ampere each store one hundredth of a joule, but through two ohms the inductor keeps only about fourteen percent after ten milliseconds.
