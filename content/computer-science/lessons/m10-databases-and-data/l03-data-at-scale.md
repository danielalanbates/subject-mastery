# Data at Scale

In 2003 three Google engineers published a paper describing the file system their company had built to hold its web data. It spread files across hundreds of ordinary machines, and it began from a striking assumption: disks, machines and network links would fail all the time, so failure had to be treated as normal rather than as an emergency. Why would anyone design a data store around constant failure, and what does spreading data across many machines cost?

A good hard drive reads roughly two hundred million bytes a second. A petabyte is a million billion bytes. Reading a petabyte from one drive would take five million seconds, about fifty-eight days. Spread the same petabyte across a thousand drives reading at once, and it takes about eighty-three minutes. No single machine closes a gap like that, so large systems scale out, adding more machines, rather than scale up, buying a bigger one. But many machines bring a new problem. Suppose each machine fails, on average, once every three years. With a thousand of them, you should expect nearly one failure a day.

Two techniques answer these two problems. Sharding, also called partitioning, splits the data so that each machine holds only part of it. Replication keeps copies of each part on several machines, so that losing one machine loses no data.

Here is the worked case, a made-up photo service with twelve terabytes of data.

Step one: shard by user. Turn each user's number into a hash, as in the hash table lesson, and take the remainder after dividing by four to pick one of four shards. Each shard then holds about three terabytes, and all of one user's photos sit together.

Step two: replicate. Keep each shard on three machines. That makes twelve machines and thirty-six terabytes of disk to store twelve terabytes of photos.

Step three: grow. The service needs a fifth shard, so the remainder is now taken after dividing by five. A user stays on the same shard only if the remainder by four and the remainder by five agree, and that happens for only one user in five. Eighty percent of all the data must move across the network at once. Large systems avoid this with a method called consistent hashing, which places shards and keys around an imaginary ring so that adding a fifth shard moves only about a fifth of the data, the part the new shard takes over.

Step four: a link breaks. Copies of one shard sit in two data centers, and the cable between them is cut. A user edits a caption on one side. The system must now choose. It can refuse the edit until the link returns, so that both copies always agree, or it can accept it and let the copies differ for a while.

That choice has a name. In 2000 Eric Brewer conjectured, and in 2002 Seth Gilbert and Nancy Lynch proved, a result known as Brewer's theorem, or the cap theorem after the initials of its three properties. Consistency means every read sees the most recent write. Availability means every request to a working machine gets an answer. Partition tolerance means the system keeps running when the network splits it into groups that cannot communicate. The theorem says that during a partition, a system cannot guarantee both consistency and availability.

The usual mistake is to summarize this as pick any two of the three. A system spread over a network cannot opt out of partitions, because cables are cut and switches fail whatever the designers prefer. So the real choice arises only during a partition, and it is between refusing some requests and serving possibly stale data. When the network is healthy, a system can be both consistent and available, though keeping copies in step still costs time on every write.

Now a check. A system holds data on ten shards, chosen by the remainder after dividing by ten, and adds an eleventh using the remainder after dividing by eleven. About what fraction of the data moves? Answer before going on.

Ten of every eleven pieces of data move. A key stays put only if its remainders by ten and by eleven agree, which happens for only ten of every hundred and ten numbers, one in eleven. With consistent hashing, only about one in eleven would move instead.

These pressures shaped databases that are not built on tables, often grouped under the label no SQL, now usually read as not only SQL. Joins across machines are slow, because matching rows means sending data over the network. So a document database stores everything usually read together, such as one user's profile with all its settings, as one nested record on one shard, and allows records to differ in shape. A key-value store keeps only a key and an opaque value, like a giant hash table spread over many machines. A wide-column store holds huge tables in which each row may have its own set of columns. A graph database stores nodes and edges directly, as in the graphs lesson, for questions about connections. Many of these systems choose availability during partitions and offer eventual consistency: if writes stop, all copies will come to agree, but a read right after a write may see older data. Others, including some distributed relational databases, choose consistency.

You can now explain why large data is sharded and replicated, and calculate how much data moves when a shard is added. You can state what the cap theorem does not say, and match a kind of non-table database to the data it suits.

## Key ideas

- Large data sets are spread across many machines because one drive or machine is too slow and too small, and with thousands of machines failures become a daily event.
- Sharding splits data across machines, and replication keeps several copies of each part so that losing a machine loses nothing.
- Choosing a shard by the remainder after dividing by the shard count moves most of the data when a shard is added, eighty percent going from four shards to five, while consistent hashing moves only about one part in five.
- The cap theorem, conjectured by Brewer in 2000 and proved in 2002, says that during a network partition a system cannot guarantee both consistency and availability.
- Document, key-value, wide-column and graph databases give up tables and easy joins to keep related data together on one machine, and many offer only eventual consistency.
