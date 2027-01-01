# Columnar Storage and OLAP Engines

Analytical engines store columns rather than rows, compressing each column by its own patterns and executing vectorized scans that read only needed attributes over billions of rows. This lesson develops how dictionary and run length encodings shrink column data, how zone maps skip blocks whose value ranges cannot match predicates, and how vectorized execution with late materialization accelerates aggregation heavy queries. Students finish by explaining why row stores waste bandwidth on analytics, and how compression and execution co design decides engine speed.

Column storage aligns each attribute contiguously, so scans touch only projected columns instead of entire row images. Dictionary encoding replaces repeated strings with integer codes, shrinking storage and turning comparisons into integer operations. Run length encoding collapses long constant runs in sorted or low cardinality columns into count pairs. Bit packing squeezes integers to their actual bit widths once ranges per block are known. Each encoding exploits a different redundancy pattern columns exhibit, and production formats layer dictionary, delta, and bit packed encodings per block adaptively.

Zone maps summarize each block with minimum and maximum values per column, letting scans skip blocks whose ranges exclude predicate values entirely. Bloom filters extend skipping to equality probes on high cardinality columns without range structure. Partition pruning at file level applies the same logic coarser, routing queries only to partitions matching time or region predicates. Skipping effectiveness depends on data clustering: sorted ingestion creates tight ranges, while random ingestion creates overlapping zones that skip nothing. Layout discipline therefore precedes query tuning in analytical performance work.

Vectorized execution processes batches of thousands of values through tight loops instead of per row interpretation, exploiting SIMD widths and cache locality once columns are decoded. Dictionary encoded execution pushes predicates and joins onto codes directly, comparing integers where strings were expected. Late materialization fetches full rows only for qualifying records after column scans filter, avoiding wide row assembly for discarded entries. Aggregation with preaggregation cubes or materialized views trades storage against scan reduction for repeated slices. The combined effect explains order of magnitude gaps between analytical column engines and row stores on identical hardware.

Disaggregation separated storage from compute in modern analytical systems. Column files reside in object storage while stateless compute clusters scale independently per query, elastically adding workers for bursts and releasing them after. Remote reads over object storage protocols cost more per byte than local disks, compensated by aggressive caching at compute nodes and prefetching scans streaming through column chunks. Morsel driven parallelism schedules fine grained work units dynamically across cores, balancing skewed joins and aggregations that static partitioning imbalances, a scheduling granularity that disaggregated engines depend on for latency hiding.

Students should explain column contiguous storage reading only projected attributes per scan. Students should trace dictionary and run length encoding exploiting per column redundancy. Students should contrast zone map skipping effectiveness under sorted against random ingestion. Students should explain vectorized batch execution accelerating aggregation heavy scans. Students should explain disaggregated storage compute separation with morsel scheduling elasticity.

Students should check that dictionary codes shrink string columns measurably. Students should verify that zone ranges skip incompatible blocks without row reads. Students should confirm that bit packed widths follow per block value ranges. Students should recheck late materialization deferring wide row assembly. Students should examine partition pruning effectiveness on time range queries. Students should test whether SIMD batch widths change aggregation throughput. Students should sanity check compression ratios against raw column sizes.

Students should apply these mechanisms to a slow reporting workload migration. They should separate storage layout gains from execution model gains in speedup attribution. They should verify predictions against scan and projection profiles. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram columnar layout with dictionary encoding and zone maps. They should calculate bytes read saved by projecting subset columns. Finally, they should explain why sorted ingestion makes zone maps effective.

## Key ideas

- Columns store contiguously so scans read only projections.
- Dictionary and run length encodings exploit per column redundancy.
- Zone maps skip blocks by value range exclusion.
- Vectorized batches execute thousands of values per loop.
- Late materialization assembles rows only for survivors.
