# Replication Consistency and Causal Models

Replication copies data across nodes for availability and locality, and consistency models define which copies clients may observe, from linearizable sequences to causal orders with eventual convergence. This lesson develops linearizability as real time order equivalence, causal consistency preserving cause effect ordering with availability benefits, and session guarantees that make partitioned systems usable per client. Students finish by explaining why eventual consistency can show yesterday's write after today's, and which applications genuinely need stronger models than causal ordering.

Linearizability demands every operation appear to take effect instantaneously at a point between invocation and response on a single copy. Reads then never return stale values after acknowledged writes complete anywhere, matching single node intuition at distributed cost. Sequential consistency relaxes real time order across clients while preserving per client program order. Causal consistency preserves ordering only where operations are causally related through read from or shared state dependencies, permitting concurrent divergence elsewhere. Each weakening buys availability under partitions and latency under distance, the CAP tradeoff expressed as consistency menu choice.

Causal tracking uses dependency vectors or timestamps recording what each write observed. Vector clocks summarize per replica histories compactly for small replica counts, while dotted version vectors handle concurrent writes without false dependencies. Servers delay visibility of writes until causal predecessors arrive, converging replicas without coordination on total order. Conflict resolution for concurrent writes remains application logic: last writer wins discards data silently under clock skew, while multi value registers preserve siblings for application merge decisions. Systems like Dynamo style stores expose these choices in tuning knobs clients must understand.

Session guarantees layer client centric promises over weaker bases. Read your writes, monotonic reads, and writes follow reads within a session let individual clients experience coherent histories while global convergence lags. Sticky session routing approximates these guarantees with load balancer affinity, though failover breaks sessions. CRDTs retake convergence into data types whose merge operations commute, guaranteeing eventual consistency with strong mathematical properties for counters, sets, and registers. Consistency model selection is therefore workload specific engineering, not ideology.

Anti entropy and read repair close convergence gaps operationally. Background digest exchanges compare replica hash trees to find divergent ranges without transferring full datasets, while read repair writes fresher values back during reads that encounter stale siblings. Version metadata pruning bounds causal history growth through dotted vectors and conservative truncation behind acknowledged checkpoints. Convergence monitoring therefore tracks digest mismatch rates and repair traffic as health signals, since silent divergence otherwise surfaces only through client visible conflicts.

Students should define linearizability through real time invocation response order equivalence. Students should trace causal dependency tracking through vector timestamps between replicas. Students should contrast concurrent write resolution strategies from last writer wins against multi value preservation. Students should explain session guarantees layering client coherence over eventual convergence. Students should explain anti entropy digest comparison repairing divergent replica ranges.

Students should check that linearizable reads never return pre write values after acknowledgement. Students should verify that causal delivery delays writes until predecessors arrive. Students should confirm that last writer wins discards concurrent updates silently. Students should recheck vector clock growth with replica counts. Students should examine CRDT merge commutativity guaranteeing convergence order independently. Students should test whether session routing preserves monotonic reads across failover. Students should sanity check staleness windows against replication lag measurements.

Students should apply these mechanisms to a globally replicated shopping cart service. They should separate per session coherence needs from global ordering requirements. They should verify predictions against replica lag and conflict rate records. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram causal histories with concurrent writes merging at replicas. They should calculate staleness bounds from replication lag distributions. Finally, they should explain why causal consistency preserves availability under partitions.

## Key ideas

- Linearizability matches single copy timing intuition globally.
- Causal consistency preserves dependency order only.
- Vector histories track what each write observed.
- Conflict resolution belongs to applications under weak models.
- Session guarantees make eventual systems client coherent.
