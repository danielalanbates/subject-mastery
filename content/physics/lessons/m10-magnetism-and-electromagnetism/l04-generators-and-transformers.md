# Generators and Transformers

Many large steam turbines in North America spin at exactly three thousand six hundred revolutions per minute. Their counterparts in much of Europe spin at three thousand. The generators in hydroelectric dams turn far more slowly, often only one or two hundred revolutions per minute. These speeds are locked to the electric grid, which alternates sixty times a second in North America and fifty in Europe. Why should a spinning machine's speed fix the rhythm of the current in your wall, and how does spinning metal make electricity?

Both answers come from Faraday's law of induction: a changing magnetic flux through a coil induces a voltage. A generator changes the flux by turning. Picture a flat coil spinning in a uniform field. When the coil faces the field squarely, the flux through it is greatest. A quarter turn later the coil lies edge-on to the field and the flux is zero. Another quarter turn, and the flux is greatest again, but threading the coil from the other side. The flux rises and falls smoothly, so the induced voltage rises and falls too, reversing direction every half turn. That is alternating current, and in the simplest machine each turn of the shaft gives one full cycle.

How large is the voltage? The flux changes fastest as the coil passes edge-on, and there the peak voltage equals the number of turns times the field times the coil's area times the angular speed in radians per second. Take a made-up coil of two hundred turns, each a square ten centimeters on a side, in half a tesla, turning sixty times a second. The angular speed is two pi times sixty, about three hundred seventy-seven radians per second. The peak comes out at about three hundred seventy-seven volts.

Now the grid's rhythm. A simple two-pole generator gives one cycle per turn, so sixty cycles a second needs sixty turns a second, three thousand six hundred a minute. Real power-station generators usually spin an electromagnet inside fixed coils, with the same effect. A machine with more pairs of magnet poles gives more cycles per turn, which is why a slow water turbine can still deliver sixty hertz.

Where does the energy come from? With nothing connected, no current flows and the shaft turns easily. Connect a load, and current flows in the coils. By Lenz's law, that current's magnetic field opposes the motion that causes it, so the coils drag against the turning. The turbine must push harder to keep the speed, burning more fuel or passing more water. A generator is a motor run backward, and every joule of electrical energy is work done against that magnetic drag.

A transformer uses induction without any motion. Two coils, the primary and the secondary, are wound on a shared iron core. Alternating current in the primary makes a changing flux, and the iron carries nearly all of it through the secondary. Every turn of either coil sees the same changing flux, so every turn has the same voltage induced in it. The voltages of the two coils are therefore in the same ratio as their numbers of turns. Large transformers waste less than one percent of the power, so power out nearly equals power in. If the voltage goes up, the current must come down by the same factor. With direct current, the flux would not change and the secondary would give nothing, which is one big reason grids use alternating current.

Why raise the voltage? Heat lost in a line equals the current squared times the line's resistance. Here is a worked case with made-up but realistic figures. A power station sends one hundred million watts down a line with a total resistance of five ohms.

Step one: try sending it at the generator's twenty thousand volts. Power divided by voltage gives a current of five thousand amperes.

Step two: find the loss. Five thousand squared, twenty-five million, times five ohms is one hundred twenty-five million watts. That is more than the power being sent, so this plan cannot work at all.

Step three: step the voltage up twenty times with a transformer, to four hundred thousand volts. The current falls twenty times, to two hundred fifty amperes.

Step four: find the new loss. Two hundred fifty squared, sixty-two thousand five hundred, times five ohms is about three hundred thirteen thousand watts, about a third of one percent of the power sent.

Step five: compare. The current fell by twenty times, and the loss fell by twenty squared, four hundred times. Near towns, step-down transformers reverse the process for safe use.

Here is the usual mistake: thinking a step-up transformer gives you more. It raises the voltage, but the current falls in proportion, so the power out can never exceed the power in. A transformer trades voltage for current.

Now a check. A transformer has one thousand two hundred turns on its primary, connected to one hundred twenty volts, and sixty turns on its secondary. What voltage does the secondary give? If the secondary supplies two amperes, roughly what current does the primary draw? Answer before going on.

The turns ratio is twenty to one downward, so the secondary gives one hundred twenty divided by twenty, six volts. Power is conserved, so the current goes the other way: the primary draws two amperes divided by twenty, a tenth of an ampere.

You can now explain how rotation induces an alternating voltage, why a load makes a generator harder to turn, and how a transformer's turns ratio sets its voltages and currents.

## Key ideas

- A coil turning in a magnetic field has a flux that rises and falls, so it produces alternating voltage that reverses every half turn.
- A generator's peak voltage equals turns times field times area times angular speed, and a two-pole machine needs three thousand six hundred turns a minute for sixty hertz.
- When a generator supplies current, Lenz's law makes the coils drag against the motion, so the electrical energy comes from work done turning the shaft.
- A transformer's voltages are in the ratio of its turns, and because power is nearly conserved its currents are in the inverse ratio.
- Line loss equals current squared times resistance, so stepping voltage up twenty times cuts the current twenty times and the loss four hundred times.
