# Cache Hierarchies and Coherence

Cache hierarchies place fast small memories near cores with slower shared levels behind, while coherence protocols maintain single writer invariants across cores seeing consistent copies. This lesson develops MESI state machines governing shared exclusive modified invalid lines, inclusion policies constraining upper levels containing lower contents, and directory based protocols scaling coherence beyond broadcast snooping limits. Students finish by explaining why cache locality makes access order decisive, and how false sharing converts independent data into coherence traffic storms.

Locality principles organize hierarchy levels. Temporal reuse favors keeping hot lines in L1 caches measured in cycles, spatial reuse fetches full lines exploiting neighbor access patterns. Associativity trades hit rate against lookup latency and power, set associative organizations balancing conflict misses against tag comparison costs. Inclusive last-level caches contain copies of lines held in lower levels, so evicting a line must back-invalidate it below; exclusive designs partition capacity across levels without duplication. Replacement policies evolved from LRU approximations through learning based predictors adapting to reuse distance distributions workloads exhibit. Prefetchers stride and stream detect patterns issuing early fetches hiding DRAM latency at bandwidth costs. Prefetcher aggressiveness knobs exposed through firmware now let operators tune bandwidth against accuracy per workload class in fleet management.

MESI protocols assign each line states modified exclusive shared invalid across caches. Snooping buses broadcast transactions observing other caches states, interventions forwarding data from modified owners. Store buffers and invalidation acknowledgments order visibility across cores under memory consistency models hardware and software co design. Directory protocols replace broadcast with pointer tracking at scaling costs in directory memory and latency hops. False sharing occurs when independent variables share lines ping ponging between cores, padding and layout remedies measured in coherence traffic reductions.

Non uniform memory access extends hierarchy across sockets. NUMA distances make remote node accesses multiples slower, first touch policies and migration balancing locality against load spread. Page placement and thread affinity co tuning decides realized bandwidth on multiprocessors. Cache coherent interconnects fabric topologies ring mesh and fully connected trade hop latency against scaling radix limits. Heterogeneous memory tiers promote hot pages through migration engines tracking access frequencies hardware counters expose.

Accelerator coherence extends protocols beyond CPU cores. GPU memory consistency relaxes ordering across warps and device scopes, scoped synchronization primitives giving programmers scoped guarantees rather than global uniformity. CXL attached memory devices participate in coherence domains with home agent responsibilities distributing directory functions. Chiplet based processors route coherence traffic across die to die links whose latencies reintroduce NUMA like distance effects inside nominally uniform packages.

Students should trace MESI transitions under read write upgrade sequences. Students should explain inclusion guarantees constraining eviction choices across levels. Students should contrast snooping broadcast scaling against directory pointer tracking. Students should diagnose false sharing coherence traffic from line ping ponging. Students should explain scoped consistency models for accelerator memory hierarchies.

Students should check that modified lines reside uniquely across caches. Students should verify that snoop interventions forward current data correctly. Students should confirm that inclusive evictions back invalidate lower copies. Students should recheck stride prefetch accuracy against pollution costs. Students should examine NUMA placement effects on bandwidth measurements. Students should test whether padding eliminates false sharing slowdowns. Students should sanity check miss rates against stack distance predictions.

Students should apply these mechanisms to a multicore scaling investigation. They should separate coherence traffic from memory bandwidth saturation in scaling limits. They should verify predictions against hardware performance counters. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram MESI state transitions for a shared line sequence. They should calculate cache miss penalties from stated hit rates. Finally, they should explain why coherence invariants precede performance tuning.

## Key ideas

- Locality organizes fast levels ahead of shared slow levels.
- MESI states enforce single writer coherence invariants.
- Snooping broadcasts scale until directories take over.
- Inclusion constrains evictions across hierarchy levels.
- False sharing converts layout flaws into traffic storms.
