# Packets and Protocols

On the evening of 29 October 1969, Charley Kline, a student programmer at the University of California, Los Angeles, tried to log in to a computer at the Stanford Research Institute, several hundred kilometers to the north, over the new ARPANET. He typed the letter L, then O, and the distant computer crashed before the G arrived. So the first message on the network that grew into the internet was lo. About an hour later the full login worked. Today billions of devices share its successor, over copper, glass fiber and radio. How does data cross such a patchwork, and what decides how fast it arrives?

The first answer is that data travels in packets. A packet is a small chunk of data with a header in front, a few dozen bytes saying where it comes from, where it is going and where it fits in the whole. The telephone network of 1969 worked differently: a call reserved a path for its whole length, even through the silences. Packets share every link among many conversations, so no capacity sits idle while one speaker pauses. A damaged or lost packet costs only itself, not the whole transfer. And a long download cannot block a short message, because packets from both take turns in the queues at each link, the queues of the stacks and queues lesson.

The second answer is protocols. A protocol is an agreed set of rules for the format and order of messages, so that machines built by strangers understand each other. The internet's protocols are arranged in four layers, each using the one below and ignoring its details, the abstraction of the very first lesson. The link layer moves a packet across one link to the next device, whether over an Ethernet cable or by Wi-Fi radio. The internet layer, run by the internet protocol, carries packets across many links from one computer to another anywhere. The transport layer connects particular programs on the two end computers. The application layer holds the rules of particular services, such as the web or email.

As data goes down the layers on the sending computer, each layer adds its own header in front, a process called encapsulation. Each device along the way reads and replaces only the link layer's header, because that part concerns a single hop. The receiving computer strips the headers in reverse order. The payoff of layering is independence. A web browser works the same over cable, fiber or Wi-Fi, and a new kind of radio link needs no new web.

Here is the worked case: sending a photo of three million bytes from a phone over a made-up home connection.

Step one: cut it into packets. Ethernet and Wi-Fi commonly allow at most about one thousand five hundred bytes in a packet. The transport and internet headers take about forty of those, leaving about one thousand four hundred sixty for the photo. Three million divided by one thousand four hundred sixty is about two thousand fifty-five packets.

Step two: separate two measures of speed. Bandwidth is how many bits a connection can carry each second. Latency is how long one bit takes to get from one end to the other. Say this connection has a bandwidth of fifty million bits a second, called fifty megabits a second, and a latency of thirty milliseconds.

Step three: time the photo. Three million bytes is twenty-four million bits. Pushing them out at fifty megabits a second takes forty-eight hundredths of a second, and the last bit needs thirty more milliseconds to arrive. Ignoring headers and queues, that is about half a second, mostly bandwidth.

Step four: double the bandwidth to one hundred megabits a second. Pushing the bits out now takes twenty-four hundredths of a second, plus the same thirty milliseconds: about a quarter of a second. Doubling bandwidth nearly halved the time.

Step five: send a game's update of two hundred bytes, which is sixteen hundred bits. Pushing them out takes about thirty-two millionths of a second. Arriving takes thirty milliseconds. Here latency is almost the whole story.

Now a check. You upgrade to a thousand megabits a second. How much sooner does that two-hundred-byte game update arrive? Answer before going on.

Hardly any sooner. The pushing-out time falls from about thirty-two millionths of a second to under two millionths, but the thirty milliseconds of latency stay exactly where they were. Bandwidth helps big transfers; latency rules small, back-and-forth ones.

Latency has a floor set by physics. Light in glass fiber travels about two hundred thousand kilometers a second, about two-thirds of its speed in empty space. So every two hundred kilometers of cable adds at least a millisecond, and four thousand kilometers at least twenty, before counting any waiting in queues at the devices along the way. The time for a packet to go and a reply to return is called the round-trip time, and it matters whenever one side must wait for an answer.

The usual mistake is to treat a connection's advertised speed, its bandwidth, as how quickly everything happens. A connection can have plenty of bandwidth and still feel sluggish for video calls and games because its latency is high, as with a satellite far above the Earth. Speeding up a small exchange means shortening the distance or the waiting, not widening the link.

You can now explain why data moves in packets, name the four layers and what each one does, and estimate a transfer's time from its size, the bandwidth and the latency.

## Key ideas

- Data crosses networks in packets, small chunks with headers, which share links efficiently and lose only themselves when something goes wrong.
- A protocol is an agreed set of rules for messages, and the internet's protocols form four layers: link, internet, transport and application.
- Each layer adds its own header as data goes down and the receiver removes them in reverse, so any layer can change without the others.
- Bandwidth is bits per second and latency is the delay for one bit, so a photo of three million bytes at fifty megabits a second takes about half a second with thirty milliseconds of latency.
- Light in fiber covers about two hundred kilometers per millisecond, so distance sets a floor on latency that no bandwidth upgrade removes.
