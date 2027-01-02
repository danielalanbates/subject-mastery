# Filesystems: Journaling, Copy on Write, and Log Structure

Filesystems guarantee durability crash consistency ordering through write ahead journals, copy on write shadow trees, and log structured segment cleaning trading write amplification against recovery speed. This lesson develops ordered data journaling modes metadata consistency properties, Btrfs ZFS shadow paging snapshot economics, and Flash friendly log structure segment compaction garbage collection dynamics. Students finish by explaining why fsync semantics surprised application developers for decades, and how flash translation layers interact filesystem designs cache policies double caching debates.

Journaling filesystems write intent logs before checkpointing metadata changes into homes. Ordered mode journals metadata only forcing data writes precede metadata commits preserving consistency without full data duplication. Full data journal mode replicates data writes through log doubling write traffic strongest guarantees. Barrier and flush commands sequence volatile cache contents durable media ordered writes semantics filesystem mount options honor. ext4 delayed allocation clusters writes improving allocation decisions crash exposure windows debated. Recovery replays committed transactions discards uncommitted tails guaranteeing filesystem structural consistency application data recency caveats remain.

Copy on write filesystems never overwrite live blocks, new versions shadow trees switch roots atomically commit. Btrfs and ZFS checksumming traverse integrity scrubbing detects repairs silent corruption redundancies permit. Snapshots share blocks copy on write references making point in time views cheap space. Send receive replication streams diverge snapshots transferring changes efficiently. Compression transparent inline variants trade CPU space. Copy on write fragmentation penalties random overwrite workloads raise, reflink shared extents cloning shortcut operations mitigate.

Log structured filesystems append writes sequential segments cleaning live data forward garbage collection. Flash translation layers below perform wear leveling garbage collection invisible filesystems duplicating efforts double write amplification mitigations TRIM discard signaling reclaim coordination. F2FS segments sized flash erase blocks policies hot cold separation lifetimes extend device endurance. LSM trees databases adopt log structure segment compaction analogous data structures.

Durability contracts reach applications through fsync fdatasync sync_file_range semantics subtle data metadata distinctions. O_DIRECT bypasses page cache alignment obligations. Atomic write units emerging NVMe formats guarantee sector atomicity hardware. Database doublewrite buffers WAL designs assume filesystem ordering primitives depend precisely. Failure domain misunderstandings crash consistency versus data durability produce application bugs decades literature analyzes.

Scrub and verification workloads close the integrity loop. Background scrub passes traverse every allocated block validating checksums repairing from redundancy before corruption ages unrecoverable. Fsck offline reconstruction tools remained recovery paths journaling can not salvage catastrophic metadata destruction scenarios. Tiered storage integration moves cold extents cloud tiers transparent migration policies lifecycle rules express.

Students should trace ordered journaling commit sequences data before metadata. Students should explain shadow tree root switching snapshot atomicity semantics. Students should contrast full journal versus ordered mode write costs. Students should derive segment cleaning costs from live data ratios. Students should explain scrub traversal repairing corruption from redundancy.

Students should check that recovery replays only committed journal transactions. Students should verify that checksums detect silent corruption scrub paths. Students should confirm that reflink clones share extents without copying. Students should recheck fsync flush ordering volatile cache contents. Students should examine TRIM coordination relieving flash garbage collection. Students should test whether snapshots diverge efficiently send receive streams. Students should sanity check write amplification against device counters.

Students should apply these mechanisms to a database durability audit. They should separate crash consistency guarantees from data recency guarantees. They should verify predictions against fault injection power loss drills. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should sequence journal commit steps for a metadata update. They should calculate cleaning write amplification from live ratio assumptions. Finally, they should explain why copy on write snapshots cost little space.

## Key ideas

- Journals log intents before checkpointing metadata homes.
- Ordered mode flushes data before metadata commits.
- Shadow trees switch roots atomically on commits.
- Segment cleaning relocates live data during reclamation.
- Durability needs flush ordering volatile caches honor.
