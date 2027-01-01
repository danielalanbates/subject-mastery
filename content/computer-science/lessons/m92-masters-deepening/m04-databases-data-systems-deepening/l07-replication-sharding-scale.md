# Data Replication and Sharding at Scale

Scaling databases combines replication for availability and read capacity with sharding that partitions write load and storage across nodes, each dimension introducing placement and rebalancing hazards. This lesson develops consistent hashing limiting key movement under node changes, range versus hash partitioning tradeoffs against query locality, and online resharding procedures migrating splits without downtime. Students finish by explaining why one hot shard can throttle a thousand node cluster, and how virtual nodes smooth load that physical partitioning concentrates.

Replication first multiplies copies through primary replica or quorum configurations covered by earlier consistency lessons. Sharding then splits the keyspace so writes and storage distribute across independent shard groups, each typically replicated for fault tolerance. Range partitioning keeps adjacent keys together, preserving range scans and clustering locality while inviting hotspots when insertions concentrate at the growing edge. Hash partitioning spreads load uniformly while destroying range locality and scatter gathering range queries across all shards. Composite schemes hash within ranges or shard by tenant identifiers to combine locality with balance, the production norm in multi tenant systems.

Consistent hashing places keys and nodes on a ring where assignments move minimally when membership changes. Virtual nodes per physical server spread ring ownership finely, smoothing load variance that few physical points would concentrate. Bound load factor algorithms within consistent hashing variants cap ownership imbalance by transferring key ranges when nodes exceed load thresholds. Rendezvous hashing computes placement from node key scores without ring state. Resharding tools split hot ranges online by copying and dual writing new partitions, cutting over reads after catch up replication converges.

Hot partitions emerge from skew no placement algorithm eliminates. Celebrity accounts, trending hashtags, and end of range timestamps concentrate traffic beyond shard capacity while neighbors idle. Adaptive splitting detects sustained hot ranges and subdivides them, while cache layers absorb read hotspots without reshaping data. Request routing with load shedding protects hot shards during overload by queue limits and shed signals clients retry elsewhere. Capacity planning therefore tracks hottest shard utilization as the scaling ceiling metric, not cluster averages that hide the constraint.

Shard key selection decides fate before algorithms tune anything. Monotonic keys such as timestamps or auto increment identifiers concentrate inserts on the current range edge, recreating hotspots under every placement scheme until splitting chases the moving edge. Low cardinality keys shard worse, since few distinct values cannot distribute across many owners regardless of hashing quality. Composite keys prefixing tenant identifiers with entity keys isolate noisy tenants while preserving per tenant locality, the pattern multi tenant platforms converged on after learning shard key lessons operationally.

Students should explain consistent hashing minimal key movement under node membership changes. Students should contrast range partitioning locality against hash partitioning load uniformity. Students should trace online split migration through copy catch up and cutover phases. Students should explain hot partition capacity ceilings separate from cluster average utilization. Students should explain monotonic shard keys concentrating inserts on range edges.

Students should check that virtual nodes smooth ownership variance measurably. Students should verify that range splits preserve query locality after migration. Students should confirm that hash scattering taxes range queries across shards. Students should recheck load factor bounds during membership churn. Students should examine tenant based sharding isolating noisy neighbors. Students should test whether adaptive splitting relieves sustained hotspots. Students should sanity check cutover correctness through dual read comparisons.

Students should apply these mechanisms to a multi tenant SaaS scaling review. They should separate placement balance achievements from hotspot ceilings in capacity forecasts. They should verify predictions against shard utilization distributions. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram consistent hashing ring movement on node addition. They should calculate key migration fraction from shard count changes. Finally, they should explain why the hottest shard sets cluster capacity.

## Key ideas

- Sharding distributes writes storage and load by keyspace.
- Range partitions preserve locality while inviting hotspots.
- Hash partitions balance load while scattering ranges.
- Consistent hashing moves few keys on membership change.
- Virtual nodes and load caps smooth ownership variance.
