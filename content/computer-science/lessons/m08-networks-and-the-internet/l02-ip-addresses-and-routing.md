# IP Addresses and Routing

On Sunday 24 February 2008, YouTube disappeared for most of the internet for about two hours. Pakistan's telecommunications regulator had ordered the country's providers to block the site inside Pakistan. Pakistan Telecom did so by telling its own routers that a block of YouTube's addresses lived inside its network. That announcement leaked to a provider in Hong Kong, which passed it on to the world. Routers everywhere believed it and sent YouTube's traffic to Pakistan, where it was thrown away. Why did one wrong announcement beat YouTube's own, and how does any router decide where a packet goes?

Every device on the internet is reached through an internet protocol address, which the internet layer of the last lesson writes into each packet's header. In version four of the internet protocol an address is thirty-two bits, written as four numbers from zero to two hundred fifty-five, each standing for eight bits, separated by dots. Version six, with one hundred twenty-eight bits, exists because version four's supply ran short. An address has two parts. The first bits, called the prefix, name a network; the rest pick out one machine within it. Networks are handed blocks of addresses that share a prefix, and the length of the prefix, in bits, says how big the block is.

A router is a device that passes packets between the several links it joins. For each arriving packet it reads the destination address and looks it up in its routing table, a list of prefixes, each paired with the neighbor to hand matching packets to next. When more than one prefix matches, the router follows the longest prefix match rule: the most specific entry wins. Routers keep entries for blocks, not for individual machines. And no router plans a whole journey. Each one picks only the next hop, so the route emerges hop by hop.

Here is the worked case, the 2008 incident. YouTube announced the block starting at two hundred eight dot sixty-five dot one hundred fifty-two dot zero, with a prefix of twenty-two bits. Pakistan Telecom announced the block starting at two hundred eight dot sixty-five dot one hundred fifty-three dot zero, with a prefix of twenty-four bits.

Step one: write the third numbers in binary. One hundred fifty-two is one, zero, zero, one, one, zero, zero, zero. One hundred fifty-three is one, zero, zero, one, one, zero, zero, one.

Step two: find YouTube's block. Twenty-two bits means the first two numbers, sixteen bits, plus the first six bits of the third number: one, zero, zero, one, one, zero. The last two bits of the third number can be anything, so the third number runs from one hundred fifty-two to one hundred fifty-five. That block holds one thousand twenty-four addresses.

Step three: find Pakistan Telecom's block. Twenty-four bits fixes all of the first three numbers, so the block is just two hundred eight dot sixty-five dot one hundred fifty-three, followed by any last number: two hundred fifty-six addresses, all inside YouTube's block.

Step four: route a packet bound for two hundred eight dot sixty-five dot one hundred fifty-three dot twenty. Both entries match, the longer twenty-four-bit entry wins, and the packet heads toward Pakistan. The false route did not win by being louder. It won by being more specific.

Step five: undo it. YouTube announced the same twenty-four-bit block, then narrower twenty-five-bit blocks, which beat the false entry by the same rule, and the Hong Kong provider stopped passing it on.

Now a check. During the incident, where would a packet for two hundred eight dot sixty-five dot one hundred fifty-five dot twenty go? Answer before going on.

To YouTube. One hundred fifty-five is one, zero, zero, one, one, zero, one, one. Its first six bits match YouTube's prefix, but it is not Pakistan Telecom's one hundred fifty-three, so only YouTube's entry matches.

How do routers fill their tables? They exchange announcements with their neighbors, saying which blocks they can reach. Between independent networks this is done by the Border Gateway Protocol, and for most of its history a router largely believed what its neighbors told it. That trust is how the mistake spread so far in minutes. Since then, signed records of which network may announce which block have spread, though as of the mid-2020s they are not checked everywhere.

The same announcements make the internet hard to break. In the early 1960s Paul Baran at the Rand Corporation proposed a network with many paths, with messages in blocks that could route around damage. Donald Davies at Britain's National Physical Laboratory reached a similar design independently and gave the packet its name. Historians stress that the ARPANET was built mainly to share research computers, not to survive war, but it adopted many paths. When a cable is cut, the routers at each end stop hearing announcements across it and switch to other routes, usually within seconds to minutes.

The usual mistake is to picture someone, or something, planning each packet's route from a map of the whole internet. Nobody holds that map. Each router knows only which neighbor to use for each block, and the route results from many local choices. That is why it adapts to failures without central control, and why one bad announcement can travel so far.

You can now read a version four address and its prefix, decide which routing entry a packet matches, and explain how hop-by-hop routing both survives failures and spreads errors.

## Key ideas

- A version four internet protocol address is thirty-two bits written as four numbers from zero to two hundred fifty-five, and its first bits, the prefix, name a network.
- A router looks up each packet's destination in its routing table and hands the packet to the neighbor listed for the longest matching prefix.
- In 2008 a twenty-four-bit announcement for part of YouTube's twenty-two-bit block won the longest match and diverted YouTube's traffic to Pakistan Telecom.
- Each router chooses only the next hop from announcements its neighbors make, so routes emerge without anyone planning the whole path.
- The internet's many paths let routers switch around a failed link, an idea proposed by Paul Baran in the early 1960s and adopted by the ARPANET.
