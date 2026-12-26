# Interpreting Motion Graphs

Under federal rules in the United States, a car fitted with an event data recorder must store, among other things, its speed for the five seconds before a crash, sampled twice each second. After a collision, an investigator can download that list of speeds. But the questions that matter are often about place, not speed. Where was the car when the driver braked? How far back was it when the record began? The recorder never measured position at all. How can a list of speeds answer a question about distances?

Two graphs of motion do the work. In both, time runs along the horizontal axis, from left to right. On a position graph, the height of the line is the object's position. On a velocity graph, the height is its velocity. Each graph hides information in two places: its slope and the area beneath it.

Start with the position graph. The slope of a line is its rise divided by its run. On a position graph the rise is a change in position and the run is a change in time, so the slope is a change in position over a change in time, which is the average velocity. A steep line means fast motion. A flat line means the object is standing still. A line sloping down to the right means negative velocity, motion back toward the origin. When the line curves, the velocity is changing, and the velocity at one instant is the slope of the straight line that just touches the curve at that point, called the tangent line.

Now the velocity graph. By the same reasoning, its slope is a change in velocity over a change in time, which is the acceleration. A flat line means constant velocity, and a straight sloping line means constant acceleration.

The area beneath a velocity graph is the new idea. Suppose an object moves at a steady six meters per second for four seconds. Its velocity graph is a flat line at height six, and the region between that line and the time axis is a rectangle six high and four wide. Its area, six times four, is twenty-four, and the object's displacement is six meters per second times four seconds, twenty-four meters. That is no coincidence: height times width is velocity times time. When the velocity changes, slice the region into thin vertical strips. Over each thin strip the velocity is nearly constant, so each strip's area is the small displacement during that moment, and adding the strips gives the total. Calculus calls this sum an integral. Area below the time axis counts as negative, because there the velocity is negative.

Here is the worked case, with made-up figures. A recorder shows a car moving steadily at twenty-four meters per second for the first two seconds. Then the driver brakes, and the speed falls steadily to nine meters per second at the moment of impact, at five seconds. On a velocity graph that is a flat line at height twenty-four, followed by a straight line sloping down to height nine.

Step one: find the braking deceleration from the slope. The velocity changes by nine minus twenty-four, which is negative fifteen meters per second, over three seconds. The slope is negative five meters per second squared.

Step two: find the distance covered before braking. The first region is a rectangle twenty-four high and two wide, an area of forty-eight meters.

Step three: find the distance covered while braking. The second region is a rectangle nine high and three wide, twenty-seven meters, with a triangle on top, three wide and fifteen high, whose area is half of forty-five, twenty-two and a half meters. Together that is forty-nine and a half meters.

Step four: answer the investigator. The driver braked about fifty meters before the point of impact, and the record begins about ninety-eight meters back.

Step five: check. The constant-acceleration relation without time says nine squared equals twenty-four squared plus two times negative five times the distance. That is eighty-one equals five hundred seventy-six minus ten times the distance, so the distance is forty-nine and a half meters, matching the area.

Here is the usual mistake: reading a graph as a picture of the path. A velocity line that slopes downward does not show a car going downhill, or even going backward. In the worked case the line slopes down while the car is still moving forward, only slowing. Before reading any graph, say aloud which quantity the height stands for.

Now a check. A velocity graph starts at positive four meters per second, slopes straight down, crosses zero at two seconds, and reaches negative four meters per second at four seconds. At four seconds, what is the object's displacement from its start, and what total distance has it traveled? Answer before going on.

From zero to two seconds the region above the axis is a triangle two wide and four high, an area of four meters. From two to four seconds the region below the axis is the same size, negative four meters. The displacement is four plus negative four, zero: the object is back where it started. The distance counts both areas as positive, so it is eight meters. The object went out four meters, stopped, and came back.

You can now read velocity from the slope of a position graph, acceleration from the slope of a velocity graph, and displacement from the area under a velocity graph.

## Key ideas

- The slope of a position graph is the velocity, and at a single instant it is the slope of the tangent line.
- The slope of a velocity graph is the acceleration, so a straight sloping line means constant acceleration.
- The area under a velocity graph is the displacement, counted negative below the time axis, because each thin strip is a velocity times a short time.
- A car slowing steadily from twenty-four to nine meters per second over three seconds decelerates at five meters per second squared and covers forty-nine and a half meters.
- A graph shows a quantity against time, not the path, so a downward slope on a velocity graph can mean a car still moving forward but slowing.
