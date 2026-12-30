# How Trusses Distribute Forces

In 1840 William Howe patented a bridge truss whose diagonal members were timber, working in compression, and whose vertical members were iron rods, working in tension. In 1844 Thomas and Caleb Pratt patented a truss that turned the pattern around: verticals in compression, diagonals in tension. As iron and then steel replaced timber, the Pratt pattern spread. Why should it matter which members push and which pull?

A truss is a framework of straight members joined at their ends into triangles. Triangles matter because a triangle cannot change shape unless one of its sides changes length. Four bars pinned into a square fold flat at a touch, but add one diagonal and the frame locks. In a truss, any load that tries to distort the frame must therefore stretch or squeeze members along their length.

Engineers analyze a truss with an idealized model. The joints are treated as frictionless pins, and loads are applied only at joints. Under those assumptions each member is pulled or pushed only along its own line, carrying an axial force, tension or compression, with no bending. Real joints are bolted or welded plates, and members carry some secondary bending, but the ideal model gives the main forces well. It also tells designers to bring loads in at joints: a heavy load hung from the middle of a member makes that member act as a beam.

The forces are found by the method of joints. Each joint is a point in equilibrium, so the forces on it must balance horizontally and vertically, as in Static Equilibrium in Two Dimensions. Start at a joint with no more than two unknown members and work across.

Here is the worked case. A made-up roof truss is a single triangle: a bottom tie eight meters long, and two sloping rafters meeting at a peak three meters above the middle of the tie. Each rafter covers four meters horizontally and three vertically, so it is five meters long. A load of forty-eight kilonewtons hangs at the peak.

Step one, find the reactions. The truss and its load are symmetric, so each support carries half, twenty-four kilonewtons upward.

Step two, go to the left support joint. Three forces meet there: the reaction, the rafter and the tie. Only the rafter can balance the reaction vertically. The rafter rises three meters in every five of its length, so its vertical part is three fifths of its force. Three fifths of the rafter force must equal twenty-four, so the rafter carries forty kilonewtons. It pushes down on the joint, so it is in compression.

Step three, balance the same joint horizontally. The rafter's horizontal part is four fifths of forty, thirty-two kilonewtons, pushing the joint outward. Only the tie can hold it back, so the tie pulls inward with thirty-two kilonewtons. It is in tension.

Step four, check at the peak. Each rafter pushes up on the peak with its vertical part, twenty-four kilonewtons, so together they push up with forty-eight, matching the load. Their horizontal parts, thirty-two each way, cancel. The joint balances.

Step five, read the result as a beam. A simple span of eight meters with forty-eight kilonewtons at midspan has a peak moment of the load times the span over four, ninety-six kilonewton meters, as in Bending Moments and Shear Forces. Divide by the truss depth, three meters, and you get thirty-two kilonewtons, the tie force. A truss is a deep beam with its flanges pulled apart: the bending moment becomes a pair of opposite chord forces, and the deeper the truss, the smaller they are.

Now the Howe and Pratt question. A member in tension can be slender: a rod or cable carries its full strength however long it is. A member in compression can fail long before its material is crushed by bowing sideways, called buckling, and its buckling load falls with the square of its length. Double a strut's length and it buckles under a quarter of the load. Heavy timbers are thick enough to resist buckling and easy to join in compression, simply bearing against one another, while iron rods could be tightened with nuts, so Howe used timber diagonals and iron verticals. With slender iron and steel members, it pays to make the longer diagonals the tension members and keep the shorter verticals in compression, which is what the Pratt truss does.

Here is the usual mistake. People guess which members are in tension by intuition, often assuming that everything under a downward load is squeezed, and they mark the bottom tie in compression. Guessing invites sign errors. A reliable habit is to assume every unknown member is in tension, solve, and read a negative answer as compression. A related mistake is forgetting that a member in compression must be checked for buckling, not just for stress. Real trusses, their joints and their bracing are designed by a qualified engineer to the governing code.

Now a check. Suppose the same eight-meter truss with the same peak load were built six meters tall instead of three. What force would the tie carry? Answer before going on. The moment is still ninety-six kilonewton meters, and dividing by a depth of six meters gives sixteen kilonewtons, half as much. The rafters' forces also drop, though they become longer, and so more prone to buckling, which is the price of the extra depth.

You can now find member forces in a simple truss by the method of joints, tell tension from compression, and explain why depth and the choice of compression members shape a truss.

## Key ideas
- A truss is made of triangles, which cannot change shape without a member changing length, so loads at the joints become axial tension or compression.
- The method of joints balances horizontal and vertical forces at each joint, starting where only two members are unknown.
- An eight-meter triangular truss three meters tall with forty-eight kilonewtons at its peak has forty kilonewtons of compression in each rafter and thirty-two of tension in the tie.
- A truss acts as a deep beam whose chord forces equal the bending moment divided by the depth, so doubling the depth halves the tie force.
- Compression members can buckle at loads far below crushing, with buckling load falling as the square of length, which is why Pratt trusses put the long diagonals in tension.
