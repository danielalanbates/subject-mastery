# Memory Management: Allocators, Huge Pages, and Sharing

The kernel page allocator partitions memory zones watermark reclaim policies serve, while user space allocators slab caches fragmentation strategies shape application footprints. This lesson develops buddy allocators zone lists order splitting merging, per CPU slab caches object reuse economies, and kernel samepage merging deduplication scanning sharing economics. Students finish by explaining why allocator choice changes tail latencies measured benchmarks, and how memory compaction migrates pages restoring huge page contiguous regions under fragmentation pressure.

Buddy allocation splits power of two blocks recursively allocation requests rounding orders. Free lists per order zone coalesce buddies release merges restore larger blocks. Watermarks low high reserve thresholds trigger reclaim direct compaction paths allocation under pressure performs. Zone lists normal DMA DMA32 high memory DMA restricted devices serve capable regions. Per-CPU page caches batch allocations and frees, grouping operations to improve allocator fast paths. Contiguous allocations drivers huge pages allocations reserve regions boot time fragmentation strongest guarantees.

Slab caches allocate fixed size kernel objects metadata lives alongside objects constructor destructors manage states. SLUB per CPU partial lists fast paths lockless allocations. Slabinfo observability fragment leak diagnostics operators inspect. User space malloc implementations ptmalloc arenas tcmalloc jemalloc differ thread caching size class mapping fragmentation behaviors. Transparent huge pages promote anonymous regions khugepaged collapses scanning alignment preserving faults. Userfaultfd postcopy live migration page faults services remote memory pools implement.

Kernel samepage merging scans identical anonymous pages merging shared read only copies. KSM scanning rates thresholds workloads deduplicate virtualized identical guests. Memory cgroups charges pages faults accounting hierarchy limits groups enforce. Swap cache zswap compressed cache tiers eviction latency SSD swap balances. Reclaim algorithms LRU lists active inactive pages working set estimation kswapd background pressure responses. NUMA balancing migrates pages threads local nodes automatic policies tune thresholds.

NUMA allocation policies place pages nodes explicitly. First touch defaults allocate thread faulting memory node localities code paths dictate, interleave policies spread bandwidth bound accesses round robin pages allocation. Bind migrate policies libraries libnuma interfaces applications tune per phase behaviors. Automatic balancing migrations background relocate pages following thread migrations observed.

Allocator profiling exposes fragmentation invisible footprints. jemalloc statistics heap profiles arenas dump live allocated bytes fragmentation ratios services dashboards track. malloc_trim returns top heap pages operating systems footprint accountability restore. Valgrind massif heap history timelines leak suspects localize allocation sites retention causes.

CMA regions reserve contiguous memory device drivers offline. Contiguous memory allocator pools carve regions video codecs device firmware isolate, migration movable pages reclaim reserved areas on request. Boot time reservations waste memory idle systems dynamics balance.

Students should trace buddy splitting allocation order rounding necessities. Students should explain watermark thresholds triggering reclaim compaction paths. Students should contrast kernel slab object caches versus user malloc size classes. Students should derive KSM deduplication savings identical page scans. Students should contrast NUMA placement policies against automatic balancing migrations. Students should explain allocator profiling exposing fragmentation footprints.

Students should check that buddy coalescing restores blocks release merges. Students should verify that per CPU caches batch page allocator traffic. Students should confirm that huge page promotion preserves alignment requirements. Students should recheck cgroup charging hierarchy memory accounting paths. Students should examine zswap compression ratios swap latency tiers. Students should test whether NUMA balancing improves memory locality empirically. Students should sanity check fragmentation metrics allocators expose.

Students should apply these mechanisms to a memory pressure incident investigation. They should separate allocator fragmentation from working set growth causes. They should verify predictions against slabinfo and compaction counters. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should simulate buddy splits for a stated request size. They should calculate KSM savings from identical page fractions. Finally, they should explain why watermark thresholds reserve emergency pages.

## Key ideas

- Buddy splitting allocates power of two order blocks zones.
- Watermarks trigger reclaim paths memory pressure demands.
- Slab caches reuse fixed objects per CPU fast paths.
- Samepage merging deduplicates identical anonymous pages.
- Compaction migrates pages restoring contiguous regions.
