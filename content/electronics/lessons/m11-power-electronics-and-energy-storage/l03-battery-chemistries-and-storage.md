# Battery Chemistries and Storage

A capacitor stores energy in an electric field and can release it in a flash, but it holds relatively little. When a device must run for hours or days away from a wall outlet, it needs a battery, which stores energy in chemical form and releases it steadily as direct current. Batteries power phones, cars, medical implants, and backup systems, and choosing one well means understanding a handful of numbers and a few serious hazards.

Strictly speaking, a single unit is a cell, and a battery is several cells connected together, though everyday speech uses battery for both. Every cell has the same basic parts: two electrodes made of different materials, an electrolyte between them that lets charged atoms called ions move, and a separator that keeps the electrodes from touching. Chemical reactions at the electrodes want to happen, but they can only proceed if electrons travel from one electrode to the other. The electrolyte blocks electrons, so they must take the long way, through the external circuit, doing useful work on the way. When the circuit is open, the reaction pauses. Connect a load, and current flows.

The voltage of a cell depends on its chemistry, not its size. A common alkaline cell provides about one and a half volts, whether it is a tiny cell or a large one. A rechargeable nickel-metal hydride cell provides about one point two volts. A lead-acid cell provides about two volts, so a twelve volt car battery contains six cells in series. A lithium-ion cell has a nominal voltage of about three point six or three point seven volts, rising to about four point two volts when full and falling to around three volts when empty. A variant called lithium iron phosphate runs at about three point two volts and is prized for its long life and better tolerance of abuse.

Cells that are used once and discarded, such as ordinary alkaline cells, are called primary cells. Those that can be recharged by driving current backward through them, reversing the chemical reaction, are called secondary or rechargeable cells.

The amount of charge a cell can deliver is its capacity, usually stated in milliamp-hours. A phone cell rated at three thousand milliamp-hours can, in principle, supply three hundred milliamps for ten hours, or three thousand milliamps for one hour. The energy it stores is its voltage times its capacity. A three point seven volt cell of three thousand milliamp-hours, which is three amp-hours, holds about eleven watt-hours of energy. Watt-hours are the fairer way to compare batteries of different voltages.

Capacity is not fixed. Drawing current quickly usually yields less total capacity than drawing it slowly, and cold weather reduces capacity sharply, which is why phones die early on a ski slope and cars struggle to start on frozen mornings. Engineers describe charging and discharging speed relative to capacity. A current that would empty the cell in one hour is called the one-hour rate; for our three amp-hour cell that is three amps. Half that current takes about two hours, and twice that current takes about half an hour.

Every cell also has internal resistance, the battery's version of the source resistance from the op-amp module. When current flows, some voltage is lost inside the cell. A cell with an internal resistance of one tenth of an ohm, supplying two amps, loses two tenths of a volt internally, so its terminal voltage sags. That lost voltage also becomes heat. Internal resistance rises as a cell ages and as it gets cold, which is the real reason an old battery that reads a normal voltage with nothing connected can fail the moment it is asked to do work.

To get more voltage, cells are connected in series, positive to negative; the voltages add while the capacity stays the same. To get more capacity, matched cells are connected in parallel, positive to positive; the capacity adds while the voltage stays the same. Electric bicycles and laptops combine both, for example several parallel groups wired in series.

How much energy fits in a given weight is called specific energy. Lead-acid batteries store roughly thirty to forty watt-hours per kilogram, which is fine for a car's starter battery but far too heavy for a phone. Nickel-metal hydride roughly doubles or triples that. Lithium-ion cells store roughly one hundred fifty to two hundred seventy watt-hours per kilogram, which is why they power nearly every portable device and electric vehicle today. All batteries also slowly lose charge while sitting unused, called self-discharge, at rates that differ widely by chemistry.

Now the hazards, which are real. A lithium-ion cell packs a lot of energy into a small space with a flammable electrolyte. If it is overcharged, crushed, punctured, overheated, or short-circuited, it can enter thermal runaway: it heats, the heat speeds the internal reactions, those reactions release more heat, and the cell can vent burning gas or catch fire within seconds. Such fires are hard to put out and can reignite. Never puncture, crush, or heat a lithium cell, never short its terminals, and stop using any battery that is swollen, damaged, or unusually hot. Store and charge lithium batteries away from flammable materials, and recycle them through proper collection points rather than household trash, where crushed cells start fires.

Other chemistries have their own dangers. A car battery can deliver hundreds of amps into a short circuit, enough to weld a wrench or melt a ring, and lead-acid batteries contain corrosive acid and release flammable hydrogen gas while charging. Even a small coin cell is dangerous if swallowed, a serious risk for young children.

Batteries store energy safely only when they are charged correctly and protected from abuse. The next lesson covers how charging circuits and protection circuits do exactly that.

## Key ideas

- A cell produces electricity from a chemical reaction that can only proceed when electrons flow through an external circuit.
- Cell voltage depends on chemistry, about one and a half volts for alkaline, one point two for nickel-metal hydride, two for lead-acid, and about three point seven for lithium-ion.
- Capacity in milliamp-hours times voltage gives stored energy in watt-hours, and capacity falls at high currents and low temperatures.
- Internal resistance makes a battery's voltage sag under load and grows as the battery ages or gets cold.
- Lithium-ion cells can enter thermal runaway if overcharged, damaged, or shorted, so swollen or damaged cells must be taken out of use and recycled properly.
