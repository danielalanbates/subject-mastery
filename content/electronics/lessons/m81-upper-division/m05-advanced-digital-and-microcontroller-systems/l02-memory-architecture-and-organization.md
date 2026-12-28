# Memory Architecture and Organization

Memory architecture organization SRAM DRAM caches hierarchies locality hit ratios miss penalties associativities replacement policies write backs. Memory hierarchies students analyze registers caches main memories disks latencies bandwidths capacities costs locality temporal spatial programs. Students must learn cache organizations direct mapped set associative fully ways lines blocks tags valid dirty bits. Memory architecture advanced level is data locality hierarchies caches memories. Fast small near. Slow large far hierarchies bridge gaps processors memories speeds diverge.

Cache organizations students compute hits misses compulsory capacity conflict cold misses compulsory, capacity conflict classifications replacement LRU FIFO random optimal Belady anomalies. Students should simulate cache traces address mappings block sizes associativities write allocate policies. Advanced digital level is cache hit miss performance analyses. Tags compare lines index bits addresses fields. Hits fast serve processors. Miss penalties stall pipelines memory accesses memories.

SRAM DRAM technologies students compare flip flop cells transistor capacitors refresh leakage densities speeds EEPROM flash nonvolatile wear endurance. Students should select memories embedded systems buffers frame stores code storage data persistence power costs. Memory architecture organization advanced level is semiconductor memory cells technologies comparisons. SRAMS fast volatile six transistor cells static. DRAMS dense capacitors refresh periodically leakage charge rows.

Virtual memory organizations students examine page tables TLBs demand paging page faults working sets thrashing protections shared libraries. Students should relate caches TLBs virtual addresses translations page walks permissions systems. Advanced digital systems level is virtual memory paging translation organizations. Pages fixed blocks virtual physical frames mappings tables. TLBs cache translations hit fast walks slow faults disk pages swap.

For practice compute cache hits misses penalties associativities replacements memory hierarchies latencies bandwidth technologies selections. Memory Architecture and Organization at advanced level is locality hierarchies caches pages cells technologies. Students distinguishing compulsory capacity conflict misses design caches memories programs processors systems performances stall cycles memory wall bottlenecks modern computing architectures continually address bandwidth latency gaps hierarchies.

Students should simulate a small cache trace by hand in a seminar exercise. They feed a sequence of word addresses through a direct-mapped cache configuration. Students mark tag matches, misses, and evictions line by line. They then repeat with two-way set associativity and compare miss counts. Conflict misses that vanish under associativity become visible immediately. Replacement policy effects appear when three blocks contest one set. Hand simulation builds intuition software simulators later confirm.


Students should conclude by estimating average memory access time from hit ratio and miss penalty. A ninety-five percent hit rate with twenty-cycle miss penalty yields roughly two cycles average. Students should then show how miss rate improvements dominate small hit-time optimizations. That arithmetic explains cache research priorities. They should also distinguish compulsory misses no organization can avoid. Trace-driven miss classification belongs in every cache design report.


Students should also study cache coherence basics for multicore systems in seminar discussion. Hardware protocols keep per-core copies consistent through invalidations and snoops. Students should distinguish MESI states and ownership transfers at a conceptual level. Memory consistency models then formalize which reorderings programmers may assume. This unit previews computer architecture topics beyond embedded systems. Coherence failures produce heisenbugs that timing changes hide and reveal.


Students should also compare DRAM refresh overheads against SRAM leakage in embedded power budgets. Refresh cycles consume energy periodically even at idle. SRAM leakage grows with array size and temperature in advanced processes. Students should estimate standby power for two candidate memories in a battery node design. Retention mode choices often dominate sleep-current specifications. Memory technology selection is power architecture.
 Indeed, memory technology selection shapes sleep-current specifications in battery-powered embedded designs in practice.

Average memory access time combines hit time and miss cost: hit time plus miss rate multiplied by miss penalty. The three compulsory, capacity, and conflict misses explain most cache behavior, and set associativity attacks conflict misses directly. A four-way set-associative cache of the same size as a direct-mapped cache typically removes most conflicts while adding a small lookup delay. Write policy matters as much as read policy: write-through updates every level and is simple but burns bandwidth, while write-back keeps dirty lines local and writes once on eviction. Spatial locality justifies block transfers, and temporal locality justifies keeping recently used lines, which together explain why hierarchies work at all.

## Key ideas
- Hierarchies registers caches RAM disks latencies capacities costs locality temporal spatial exploit levels bridge.
- Direct mapped set associative fully caches tags indexes blocks valid dirty lines organizations hit.
- Compulsory capacity conflict misses classifications LRU FIFO replacement policies penalties stalls simulate traces.
- SRAM six transistor static fast volatile DRAM capacitor refresh dense cells technologies compare.
- Virtual memory pages frames tables TLB translations faults working sets protections demand paging systems.
