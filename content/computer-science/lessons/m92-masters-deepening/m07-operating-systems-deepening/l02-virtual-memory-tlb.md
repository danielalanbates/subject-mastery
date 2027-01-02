# Virtual Memory and TLB Management

Virtual memory maps process address spaces through page tables cached in translation lookaside buffers, while huge pages and address space identifiers reduce translation costs modern workloads stress. This lesson develops multilevel page table walks page faults handling demand paging on miss paths, TLB shootdown protocols maintaining coherence across cores on unmaps, and transparent huge page promotion balancing fragmentation against reach. Students finish by explaining why TLB misses can dominate runtime at large memory footprints, and how shootdown storms from virtualization exits became performance incidents operators diagnose.

Four level page tables index virtual addresses through radix trees nodes fetched memory on walks, walks visiting four memory lines per translation TLB misses incur. TLB caches hold entries per core reach covering working sets translations; reach equals entries times page size, huge pages expanding reach multiplicatively without entry increases. Page walk caches intermediate nodes truncating walks levels common locality traverses repeatedly. Address space identifiers tag entries per process avoiding flushes on context switches through core address space numbering extensions. Nested virtualization walks guest tables inside host tables, multiplying walk costs; hypervisors avoid shadow-paging exits by using hardware nested paging walks.

Shootdown protocols invalidate remote TLB entries when mappings change. Interprocessor interrupts broadcast invalidations across cores running affected threads, acknowledgement waits serializing address space changes against translation use. Lazy shootdowns defer invalidations batching unmaps at memory pressure points balancing staleness risks against interrupt storms. Large virtual machine exits and container churn amplify shootdown traffic observable performance counters expose. Kernel samepage merging and ballooning drivers reclaim pages through hypervisor coordination protocols interacting shootdown paths.

Demand paging faults resolve first touches loading pages from backing stores mapping file pages into address spaces. Demand zero pages share read only zero page until writes private copy on write semantics. Readahead and fault around clustering fetch neighbor pages anticipating sequential access fault economies use. Swap systems evict cold pages backing stores SSD tiers reclaiming memory pressure workloads exceed capacities. Transparent huge pages promote aligned regions faulting compounds returning memory when fragmentation or pressure dictates, khugepaged background scanning policies tuning promotion thresholds. Memory cgroup accounting attributes page charges fault paths operators tune limits against reclaim behaviors.

Five level paging extended reach for large address workloads. LA57 style tables add a radix level expanding virtual spaces beyond forty eight bits datacenter address footprints demanded, walk depths growing accordingly on misses. Operating systems expose enablement per process where legacy address assumptions require, compatibility boundaries documented ABIs distributions ship. Linear address mask bypass vulnerability classes expanded with wider canonical address definitions hardware validation logic updates tracked in security advisories.

Students should trace multilevel page table walks on TLB misses through radix levels. Students should explain TLB reach scaling through entry counts and page sizes. Students should contrast shootdown broadcast costs against deferred lazy invalidations. Students should derive demand paging fault resolution ordering first touch paths. Students should explain five level paging reach extensions against walk depth costs.

Students should check that page walk caches truncate repeated translations effectively. Students should verify that huge pages expand TLB reach multiplicatively. Students should confirm that shootdown acknowledgements serialize unmap visibility. Students should recheck ASID tagging avoiding flush overheads on switches. Students should examine promotion fragmentation costs in khugepaged scans. Students should test whether lazy shootdowns preserve correctness under thread migration. Students should sanity check fault latencies against major minor classifications.

Students should apply these mechanisms to a latency incident in a virtualized fleet. They should separate TLB miss costs from shootdown storms in stall profiles. They should verify predictions against hardware translation counters. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram four level page walks for a sample address. They should calculate TLB reach from stated entry counts and page sizes. Finally, they should explain why translation reach constrains large memory workloads.

## Key ideas

- Multilevel walks fetch translation nodes on TLB misses.
- Reach scales entries times page sizes multiplicatively.
- Shootdowns broadcast invalidations preserving coherence visibility.
- Demand paging resolves first touches through fault handlers.
- Huge page promotion trades fragmentation against reach.
