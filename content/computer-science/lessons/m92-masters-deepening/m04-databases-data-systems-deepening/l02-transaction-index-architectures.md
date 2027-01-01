# Transaction Processing and Index Architectures

Transactional engines combine B tree and log structured indexes with concurrency control and recovery, deciding how reads find rows and how crashes roll back cleanly. This lesson develops B tree page splits and buffer management under workload locality, LSM tree compaction trading write amplification for read efficiency, and MVCC version visibility coordinating readers with writers. Students finish by explaining why a write optimized index makes reads slower in a different pattern, and how version chains let readers start before writers finish.

B trees organize ordered keys into balanced pages with fanout in the hundreds, making point lookups logarithmic with small constants and range scans sequential. Page splits propagate upward on overflow while merges reclaim space on deletion, with fill factor choices trading split frequency against wasted space. Buffer pools cache hot pages under replacement policies tuned to workload locality, where clock and LRU variants approximate optimal eviction. Write ahead logging records changes before data pages flush, giving recovery redo and undo semantics that survive power loss at any instruction boundary.

LSM trees invert the design for write heavy workloads. Memtable writes buffer in memory before flushing sorted runs to disk, while background compaction merges runs and discards deleted versions. Leveled compaction bounds read amplification through scheduled merges, while tiered compaction favors write throughput. Bloom filters per run test absence quickly without disk reads for most negative lookups. Space amplification from obsolete versions awaiting compaction is the standing cost, monitored through compaction debt metrics operators watch like queue depth.

MVCC versions rows rather than locking readers out. Writers create new versions while readers snapshot visibility rules that select the version current at transaction start. Garbage collection of old versions waits until no active snapshot can see them, with vacuum policies balancing bloat against read latency. Index entries point through version chains so scans traverse history efficiently. Isolation semantics emerge from visibility rules combinations, connecting this lesson's engine mechanics to the distributed transactions module preceding it.

Secondary indexes multiply maintenance against query gains. Every secondary index duplicates keys across storage and must be updated transactionally with the base table, turning write throughput into a per index tax. Covering indexes include queried columns in the index itself, eliminating heap fetches for index only scans at the cost of wider entries. Partial indexes restrict entries to rows matching a predicate, shrinking maintenance for common selective queries. Index portfolio selection is therefore workload accounting: read patterns served per index against write amplification charged per index, revisited as workloads evolve.

Students should explain B tree fanout page split propagation through balanced levels. Students should trace LSM memtable flush through compaction runs discarding versions. Students should contrast leveled compaction read bounds against tiered write throughput. Students should explain MVCC visibility snapshots coordinating concurrent readers writers. Students should explain covering index heap fetch elimination against wider entry costs.

Students should check that buffer pool hit rates dominate point lookup latencies. Students should verify that bloom filters skip absent keys without disk reads. Students should confirm that version retention follows oldest active snapshot bounds. Students should recheck write ahead log redo semantics after simulated power loss. Students should examine compaction debt accumulation under write bursts. Students should test whether fill factors predict split frequencies empirically. Students should sanity check vacuum progress against table bloat measurements.

Students should apply these mechanisms to a write latency incident. They should separate compaction backlog from buffer pool thrashing in symptoms. They should verify predictions against engine metrics and storage latency records. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram B tree splits through three page insertions. They should calculate LSM read amplification from run counts per level. Finally, they should explain why write optimization taxes reads in LSM designs.

## Key ideas

- B trees balance ordered access against split maintenance.
- Write ahead logging makes recovery semantics durable.
- LSM compaction trades write amplification for read efficiency.
- Bloom filters skip absent keys cheaply.
- MVCC snapshots let readers proceed during writes.
