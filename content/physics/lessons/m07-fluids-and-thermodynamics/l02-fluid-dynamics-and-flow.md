# Fluid Dynamics and Flow

On 1 June 2009, Air France Flight 447, an Airbus A330 flying from Rio de Janeiro to Paris, crashed into the Atlantic, and all two hundred twenty-eight people aboard died. French investigators found that the chain of events began when ice crystals briefly blocked the aircraft's pitot tubes, small open tubes that point forward into the airflow. The airspeed readings became unreliable, the autopilot disconnected, and the crew lost control. How can a tube that measures nothing but pressure tell a pilot how fast the aircraft is moving?

The answer is a link between the speed of a moving fluid and its pressure, first worked out by Daniel Bernoulli in his Hydrodynamica of 1738.

Start with a model. An ideal fluid is incompressible, meaning its density never changes, and it flows without internal friction, which is called viscosity. Water is close to incompressible. Air is not, but at speeds well below the speed of sound it behaves almost as if it were. The flow is also steady, unchanging with time at each place.

The first rule is continuity. In a pipe full of incompressible fluid, whatever volume enters one end each second must leave the other end, because the fluid cannot pile up or thin out. The volume passing each second is the cross-sectional area times the speed. So where the pipe narrows to a quarter of its area, the fluid must move four times as fast.

The second rule is Bernoulli's, and the reason for it comes straight from Newton's second law. A parcel of fluid that speeds up must have a net force pushing it forward. In a level pipe, the only thing that can supply that force is the surrounding fluid, pushing harder from behind than from ahead. So the pressure behind the parcel is higher than the pressure in front. Follow the parcel into a narrow, fast section, and it has moved into lower pressure. Where a fluid moves faster, its pressure is lower.

Bernoulli put this as an energy account. Along the path of a parcel, the pressure, plus one half of the density times the speed squared, plus the density times g times the height, stays constant. The middle term is kinetic energy per cubic meter, and the last is gravitational potential energy per cubic meter. Pressure is the third share, the work the surrounding fluid can do. When one share grows, another must shrink, just as in the lesson on conservation of mechanical energy.

Now the pitot tube. Its open end faces the oncoming air, so air entering it is brought to rest. By Bernoulli's rule, that air has traded all its kinetic energy per cubic meter for pressure. A second opening on the side of the aircraft, called a static port, feels the pressure of air flowing past undisturbed. The difference between the two pressures is one half of the air's density times the speed squared, and the instrument turns that into airspeed.

Here is a worked case with made-up figures for a small aircraft flying low, where air has a density of about one point two kilograms per cubic meter.

Step one: the instrument reads a difference of one thousand two hundred pascals between the pitot tube and the static port.

Step two: that difference equals one half of the density times the speed squared. Double the difference to get two thousand four hundred, and divide by the density, one point two. The speed squared is two thousand square meters per second squared.

Step three: the square root of two thousand is about forty-four point seven meters per second.

Step four: convert to check the size. Multiplying by three point six gives about one hundred sixty-one kilometers per hour, a sensible speed for a light aircraft.

Step five: notice the role of density. Higher up the air is thinner, so the same pressure difference means a higher true speed. Pilots still fly by the indicated value, because a wing's lift also depends on one half of the density times the speed squared.

Here is the usual mistake, and it concerns wings. A popular story says air going over the curved top of a wing must meet the air going underneath at the back edge at the same moment, so it has farther to go and must travel faster. Wind tunnel smoke shows that air over the top actually arrives first. The wing's shape and its tilt make the air above flow faster, and Bernoulli's rule then gives lower pressure above. The same lift can be described another way. The wing deflects air downward, and by the third law the air pushes the wing up. Both descriptions are correct, and neither needs the equal-time story.

Now a check. The pressure difference across the same pitot tube grows from one thousand two hundred pascals to four thousand eight hundred, at the same air density. How fast is the aircraft now moving? Answer before going on.

The difference is four times as large, and it is proportional to the speed squared, so the speed doubles, to about eighty-nine meters per second.

The model has limits. Real fluids have viscosity, which drains energy along a pipe, and fast or obstructed flow breaks into swirling turbulence, where Bernoulli's rule holds only roughly. Near the speed of sound, air compresses and the formula must be corrected.

You can now use continuity to find how speed changes with area, and Bernoulli's rule to turn a pressure difference into a speed.

## Key ideas

- Continuity says that in a steady incompressible flow, cross-sectional area times speed stays constant, so fluid speeds up where a pipe narrows.
- A parcel of fluid speeds up only if the pressure behind it exceeds the pressure ahead, so faster flow has lower pressure.
- Bernoulli's equation says pressure plus one half of density times speed squared plus density times g times height stays constant along a streamline in an ideal fluid.
- A pitot tube measures the pressure rise of air brought to rest, one half of density times speed squared, so one thousand two hundred pascals in low-level air means about forty-five meters per second.
- The claim that air over a wing must rejoin air from underneath at the same time is false, and lift can be described either by Bernoulli's pressure difference or by the wing deflecting air downward.
