# The Domain Name System

Routers can deliver a packet only to a number, yet almost nobody types numbers to reach a website. Somewhere, a typed name must be turned into an internet protocol address, in a fraction of a second, for any of hundreds of millions of names, each kept up to date by its own owner. Who keeps that list, and how can it be both current and fast?

In the early ARPANET the answer was a single text file. It listed every computer's name and address, the Network Information Center at the Stanford Research Institute maintained it, and every site downloaded fresh copies. As the network grew, the file grew, the downloads grew, and so did the arguments over who could have which name. In 1983 Paul Mockapetris published the design that replaced it, the Domain Name System, or DNS.

The design has two ideas. The first is a hierarchy of responsibility. A name is read from right to left. The rightmost part is the top-level domain, such as org, com, or a two-letter country code such as uk. At the top sit the root servers, which know only which servers are responsible for each top-level domain. Those servers in turn know only which servers are responsible for each name registered beneath them. At the bottom, each organization runs or rents authoritative servers, the official source for its own names. So each owner updates only its own records, and no one machine holds the whole list. The root itself is reached at thirteen named addresses, run by twelve organizations, and answered by well over a thousand machines around the world that share those addresses.

The second idea is caching, the trick from the hash tables lesson of keeping the result of slow work for reuse. Your device does not climb the hierarchy itself. It asks a recursive resolver, a server run by your internet provider or a public service, which does the climbing and remembers what it learns. Every answer comes with a time to live, a number of seconds the owner allows it to be reused.

Here is the worked case: the first lookup of a made-up name, tickets dot harborfest dot org, by a resolver whose cache is empty.

Step one: your laptop asks the resolver for the address of tickets dot harborfest dot org.

Step two: the resolver asks a root server. The root does not know the address and does not try to. It replies with the servers responsible for org.

Step three: the resolver asks one of the org servers. It replies with the authoritative servers for harborfest dot org.

Step four: the resolver asks harborfest's authoritative server, which answers with an address, say one hundred ninety-two dot zero dot two dot forty-four, from a range set aside for examples. The answer carries a time to live of three thousand six hundred seconds, one hour.

Step five: the resolver stores all three replies, each with its own time to live, and passes the address to your laptop. That took four questions across the network, each a small exchange of one request and one reply, usually carried by UDP from the last lesson.

Now the payoff. When the next person using that resolver asks for the same name within the hour, the answer comes straight from the cache, in one exchange instead of four. Someone asking about a different name ending in org skips the root entirely, because the resolver already knows the org servers. Each exchange might cost tens of milliseconds of latency, so caching makes names feel instant, and it keeps the root servers from drowning in questions.

Now a check. Harborfest keeps its time to live at one hour, and a busy resolver serves thousands of people who look up the name all day. About how many times a day must that resolver ask harborfest's server? And if harborfest moves to a new address, how long might those people be sent to the old one? Answer before going on.

About twenty-four times a day, once each time the cached answer expires, however many people ask. And for up to an hour after the move, since a cached answer stays in use until its time to live runs out. That is the trade caching makes: speed and lighter load in exchange for answers that can be briefly out of date. Owners planning a move often shorten the time to live beforehand, so the old answer fades quickly.

The usual mistake is to think the root servers hold every name and that every lookup passes through them. The root holds only the list of top-level domains and their servers, well over a thousand entries, and thanks to caching most lookups never reach it. A related mistake is to imagine a change being pushed out across the internet. Nothing is pushed. Old answers simply expire, cache by cache.

One weakness follows from caching. A forged answer accepted by a resolver would mislead everyone who relies on it until it expired. An extension called the DNS security extensions lets owners sign their records so that resolvers can check them, though as of the mid-2020s many names remain unsigned.

You can now trace a lookup from resolver to root to top-level domain to authoritative server, explain what the time to live controls, and work out how caching trades speed for freshness.

## Key ideas

- The Domain Name System, designed by Paul Mockapetris in 1983, replaced a single shared file with a hierarchy in which each owner keeps its own names.
- Root servers know only the servers for each top-level domain, those know the servers for each name beneath them, and authoritative servers hold the actual records.
- A recursive resolver climbs the hierarchy on a device's behalf, so with an empty cache it asks a root server, a top-level domain server and the authoritative server in turn.
- Every answer carries a time to live, and a resolver reuses it until it expires, so a one-hour time to live means about twenty-four questions a day to the owner's server.
- Caching makes lookups fast and spares the root servers, at the cost of changes taking up to one time to live to be seen.
