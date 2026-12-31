# Map Projections and Distortion

In 1569 the Flemish mapmaker Gerardus Mercator published a world map built for sailors. On it, a course held at one compass bearing, say always due northeast, appears as a straight line, so a navigator could lay a ruler from port to port and read off the heading. Four and a half centuries later, the same map hangs in classrooms, and on it Greenland looks about as large as Africa. Africa is in fact about fourteen times larger. How can one map be a masterpiece and a distortion at the same time?

The root of the answer is a result proved by the mathematician Carl Friedrich Gauss in 1827: a curved surface like a sphere cannot be laid flat without stretching or tearing it. A sheet of paper can be rolled into a cylinder without stretching, but it cannot be wrapped around a ball. So every flat map of the Earth distorts something. A map projection is the mathematical rule that carries each point on the globe to a point on the flat map, and choosing one means choosing which distortion to accept.

Four properties are at stake. Area: a projection that keeps the relative sizes of regions correct is called equal-area. Shape: one that keeps angles correct in every small neighborhood, so small features look right, is called conformal. Distance: one that keeps true distances from one chosen point, or along certain lines, is called equidistant. Direction: one that shows true directions from its center is called azimuthal. No projection can be both conformal and equal-area. Some keep neither and spread the errors around, and these are called compromise projections.

Mercator's map is conformal. To keep angles true as the meridians, which really meet at the poles, are drawn as parallel lines, the map must stretch east-west distances at high latitudes. To keep shapes right, it stretches north-south distances by the same factor. That factor, the scale factor, equals one divided by the cosine of the latitude.

Here is the worked case: how big Greenland looks on Mercator's map.

Step one, near the equator the cosine is about one, so the scale factor is about one. Africa, which straddles the equator, is drawn close to its true size, about thirty million square kilometers.

Step two, at thirty degrees the cosine is about point eight seven, so lengths are stretched about one point one five times. Areas are stretched by the square of that, about one point three three.

Step three, at sixty degrees the cosine is one half, so lengths are doubled and areas are multiplied by four.

Step four, Greenland's center lies near seventy-two degrees north. There the scale factor is about three point two, and areas are stretched about ten and a half times. Greenland's true area is about two point two million square kilometers, so it is drawn as if it were about twenty-three million, close to Africa's thirty, and its northern half is stretched even more.

Step five, at ninety degrees the cosine is zero and the scale factor is infinite. The poles cannot appear at all, which is why Mercator maps are cut off somewhere short of them.

Here is the usual mistake. Believing that some map shows the world without distortion, so that a projection is either right or wrong. Gauss's result rules that out. The useful question is what a map is for. Mercator is the right choice for a navigation chart, and its conformal cousin is used by many online street maps because, zoomed in, streets meet at true angles. It is a poor choice for comparing the sizes of countries.

That point became public argument in 1973, when the German historian Arno Peters promoted an equal-area projection as fairer to the tropical countries that Mercator shrinks in comparison with Europe and North America. It was essentially the same projection the Scottish clergyman James Gall had described in 1855, and it is now often called Gall-Peters. Supporters argued that a map's picture of size shapes how people see the world's regions. Many cartographers replied that equal-area projections were already well known, and that this one badly stretches the shapes of tropical lands north to south. Both sides agreed that area matters. They disagreed over whether this map was the best way to show it. Many atlases now use a compromise. The National Geographic Society adopted the Robinson projection in 1988 and the Winkel tripel, another compromise, in 1998.

Now a check. Choose a property for each job: a chart on which a sailor holds a constant compass bearing, and a map comparing how much forest each country has. Then say how much Mercator stretches areas at forty-five degrees. Answer before going on.

The sailor needs a conformal map, and Mercator is the classic one. The forest map needs an equal-area projection, because the comparison is about size. At forty-five degrees the cosine is about point seven one, so lengths stretch about one point four one times, and areas by the square of that, which is two.

You can now explain why every flat map distorts, name the four properties a projection can keep, compute Mercator's stretch at any latitude, and match a projection to a purpose.

## Key ideas

- Gauss proved in 1827 that a sphere cannot be flattened without distortion, so every map projection trades away area, shape, distance or direction.
- No projection is both conformal, keeping local shapes and angles, and equal-area, keeping relative sizes, and compromise projections spread the error around.
- Mercator's 1569 projection is conformal and makes constant compass courses straight, but stretches areas by one over the cosine of latitude, squared.
- At about seventy-two degrees north the stretch is about ten and a half times, so Greenland looks nearly as large as Africa although Africa is about fourteen times larger.
- The debate over Gall-Peters, promoted in 1973, turned on how best to show area fairly, and the right projection depends on what the map is for.
