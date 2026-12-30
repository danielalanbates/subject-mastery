# Charge, Voltage, and Current

The charge gauge on an electric forklift does not measure charge. No instrument can be pointed at a battery to read how many coulombs are left inside it. Instead, the battery's monitoring electronics count. Many times a second they measure the current flowing out or in, multiply it by the time, and keep a running total, a method called coulomb counting. Why count charge rather than simply read the battery's voltage, and what does an engineer do with the count?

Start with what is being counted. Electric charge is a property of matter that comes in two kinds, positive and negative. In a metal wire the charges that move are electrons, each carrying about one point six times ten to the minus nineteenth coulombs. Current is the rate at which charge passes a point, and one ampere is one coulomb per second. As The Metric System and SI Base Units noted, that is about six billion billion electron charges every second. So charge is current multiplied by time. Battery makers count it in ampere hours: one ampere flowing for one hour, which is three thousand six hundred coulombs.

Voltage is a different quantity. Its proper name is potential difference, and it is the energy each coulomb gains or loses between two points. One volt is one joule per coulomb. Inside a forty-eight-volt battery, chemical reactions lift every coulomb that passes through to forty-eight joules more energy. Outside, the coulombs flow through the cables and the motor, hand over that energy as work and heat, and return to the battery's other terminal. No charge is used up, which is why current needs a complete loop. What the battery spends is energy, and energy is charge multiplied by voltage.

That explains the gauge. Under load, a battery's voltage sags with the current being drawn and with temperature, so a reading taken while a truck is working says little about what is left. The count of coulombs tracks what has actually been taken out. Its weakness is drift. A small error in the current sensor adds up hour after hour, so the electronics reset the count whenever the battery reaches full charge, the one state that is known for certain.

Here is the worked case, a made-up warehouse tow tractor with a forty-eight-volt lead-acid traction battery rated at four hundred ampere hours. Logging shows that it draws an average of forty amperes across an eight-hour shift.

Step one, the charge. Four hundred ampere hours times three thousand six hundred seconds is one point four four million coulombs, the charge of about nine times ten to the twenty-fourth electrons.

Step two, the energy. One point four four million coulombs times forty-eight joules per coulomb is about sixty-nine million joules. A kilowatt hour is three point six million joules, so the battery holds about nineteen point two kilowatt hours.

Step three, the shift. Forty amperes for eight hours is three hundred twenty ampere hours. Operators of lead-acid traction batteries typically avoid drawing more than about four fifths of the rated charge, because deeper discharges shorten the battery's life. Four fifths of four hundred is exactly three hundred twenty. The battery just covers the shift, with no margin at all.

Step four, the battery ages. Traction batteries are commonly replaced when their capacity has fallen to about four fifths of its value when new. Late in life, the usable charge is four fifths of three hundred twenty, which is two hundred fifty-six ampere hours. At forty amperes that lasts six point four hours, and the tractor stops more than an hour and a half before the shift ends.

Step five, the decision. A five-hundred-ampere-hour battery, aged and drawn to four fifths, still offers three hundred twenty ampere hours, a full shift at the end of its life. Charging during breaks would be another answer. Either way, the choice rests on counting charge, not on the battery's label alone.

Here is the usual mistake. People compare batteries by ampere hours, as if the number measured energy. It measures charge. A twelve-volt battery of four hundred ampere hours holds the same charge as the forty-eight-volt one but only a quarter of the energy, because each of its coulombs carries a quarter as many joules.

Now a check. A rival supplier offers a twenty-four-volt battery of eight hundred ampere hours for the same tractor. Does it store more energy, and what average current would the motor need to do the same work? Answer before going on. Twenty-four volts times eight hundred ampere hours is nineteen thousand two hundred watt hours, exactly the same energy. But power is voltage times current, so at half the voltage the motor must draw twice the current, about eighty amperes on average. Heavier cables, larger switches and more heat in every connection follow from that choice.

A traction battery deserves respect even at forty-eight volts. A dropped wrench across its terminals can carry enough current to melt metal and burn skin, and charging lead-acid batteries gives off hydrogen. Household and higher voltages can drive a lethal current through the body, and that wiring follows the local electrical code and is done or inspected by a licensed electrician.

You can now turn ampere hours into coulombs and joules, keep charge and energy apart, and size a battery for a duty cycle with its aging in view.

## Key ideas
- Current is charge per second, so charge equals current times time, and one ampere hour is three thousand six hundred coulombs.
- Voltage is energy per unit charge between two points, so the energy a battery delivers equals the charge it moves times its voltage.
- Charge is not used up in a circuit; it circulates around a complete loop while the battery gives each coulomb energy and the load takes it.
- A forty-eight-volt, four-hundred-ampere-hour battery holds about one point four four million coulombs and about nineteen point two kilowatt hours.
- Ampere hours measure charge, not energy, so batteries of different voltages must be compared in watt hours.
