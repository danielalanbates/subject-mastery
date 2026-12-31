# Reliable Delivery with TCP

In October 1986 the data rate between the Lawrence Berkeley Laboratory and the University of California, Berkeley, two sites about four hundred yards apart, fell from thirty-two thousand bits a second to forty. That is eight hundred times slower. Van Jacobson, who studied the collapse, found that no cable or computer had failed. Overloaded routers were dropping packets, and computers were resending them so eagerly that the resends themselves clogged the network. How can the internet deliver data reliably over links that lose packets, and how can resending go wrong?

Start with what the internet protocol promises, which is very little. It makes a best effort. A router with a full queue simply discards new packets. Packets can also be duplicated, and because routes change hop by hop, as the last lesson showed, they can arrive out of order. The Transmission Control Protocol, or TCP, is a transport-layer protocol that turns this unreliable service into a reliable stream of bytes for programs. It grew from a design Vint Cerf and Bob Kahn published in 1974, and in 1978 it was split from the internet protocol, which kept the job of addressing and routing.

TCP rests on four mechanisms. First, sequence numbers: every byte sent is numbered, and each chunk of data, called a segment, carries the number of its first byte. Second, acknowledgments: the receiver keeps telling the sender the number of the next byte it expects, which confirms everything before it. Third, a timer: if a segment is not acknowledged within a timeout set a little longer than the round-trip time, the sender sends it again. Fourth, a reordering buffer: segments that arrive early are held until the gap before them fills, then handed to the program in order.

Before any data flows, the two computers perform a three-way handshake. The first says it wants to connect and announces the number its bytes will start from. The second acknowledges that and announces its own starting number. The first acknowledges the second's number. Now each side knows where the other's count begins. Real connections start from numbers that are hard to guess, partly so that an outsider cannot slip forged segments into the stream.

Here is the worked case. To keep the arithmetic simple, the sender's numbering starts at one, and it sends four segments of a thousand bytes each.

Step one: the segments go out back to back, without waiting for each acknowledgment. Segment one holds bytes one to one thousand, segment two bytes one thousand one to two thousand, segment three bytes two thousand one to three thousand, and segment four bytes three thousand one to four thousand.

Step two: a busy router drops segment two.

Step three: the receiver gets segment one and replies that it next expects byte one thousand one. Then segment three arrives. There is a gap, so the receiver holds segment three in its buffer and replies, again, one thousand one. Segment four arrives, is held, and gets the same reply.

Step four: the sender's timer for segment two runs out, and it sends segment two again. Modern versions also resend early when several identical acknowledgments pile up, a strong hint that one segment went missing.

Step five: the copy arrives. The receiver now holds bytes one through four thousand without a gap. It hands all four thousand to the program in order and replies that it next expects byte four thousand one. That single acknowledgment confirms everything.

Now a check. Suppose instead that segment two arrives safely but the acknowledgment for it is lost, and the acknowledgment for segment three, saying three thousand one, reaches the sender before the timer for segment two runs out. Does the sender resend segment two? Answer before going on.

No. An acknowledgment of three thousand one means every byte before three thousand one has arrived, segment two included. Because acknowledgments are cumulative, a later one covers a lost earlier one. Even if the sender had resent segment two, the receiver would see from the sequence numbers that it already had those bytes and would throw the duplicate away.

Now back to Berkeley. Resending is the cure for a lost packet, but when packets are lost because routers are overloaded, every resend adds to the overload. Jacobson's fix, published in 1988 and still at work inside TCP, treats loss as a sign of congestion. The sender cuts its sending rate sharply, then raises it slowly while acknowledgments keep coming.

All this checking costs time, and sometimes late data is worse than lost data. In a live call, a sound that arrives half a second late is useless, and waiting for it would freeze everything behind it. For such cases programs use the User Datagram Protocol, or UDP, which adds little more than a label saying which program a packet is for. It has no numbering, no acknowledgments and no resending. Online games, voice and video calls, and quick one-packet questions such as the name lookups of the next lesson often use it.

The usual mistake is to think TCP guarantees delivery. No protocol can make a cut cable carry data. What TCP guarantees is that the program receives the bytes complete, in order and without duplicates, or else is told the connection has failed. Reliable here does not mean private, either; protecting what is sent is the job of the encryption in a later module.

You can now trace sequence numbers and acknowledgments through a lost segment, explain why cumulative acknowledgments cover lost replies, and say when a program should choose UDP instead.

## Key ideas

- The internet protocol only makes a best effort, so packets can be lost, duplicated or reordered on the way.
- TCP numbers every byte, has the receiver acknowledge the next byte it expects, resends unacknowledged segments after a timeout and reorders early arrivals.
- When segment two of four is lost, the receiver keeps acknowledging byte one thousand one until the resent copy arrives, then acknowledges byte four thousand one.
- Acknowledgments are cumulative, so a later acknowledgment covers a lost earlier one, and duplicates are recognized by their sequence numbers and discarded.
- After the congestion collapse of 1986, TCP was changed to slow down when packets are lost, because overloaded routers are the usual cause.
- UDP skips numbering, acknowledgments and resending, which suits live calls and games where late data is useless.
