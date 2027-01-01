# Consensus and Paxos Raft Deep Dive

Consensus requires distributed replicas to agree on an ordered log despite crashes and message delays, and Paxos with its Raft simplification made that agreement implementable in production systems. This lesson develops how Paxos ballots and quorums guarantee safety under asynchronous networks, how leader election and log replication coordinate ordinary operation, and why availability partitions force CAP tradeoffs that consensus protocols expose rather than solve. Students finish by explaining why majorities matter more than messages, and how a minority partition must refuse writes to protect the log.

Consensus safety rests on quorum intersection. Any two majorities of acceptors overlap in at least one node, so competing proposals cannot both gather majorities carrying conflicting values at the same ballot sequence. Paxos roles separate proposing, accepting, and learning, with two phase rounds establishing chosen values before learning spreads decisions. Ballot numbers ordered by proposer identity prevent prepared promises from being undercut. Liveness needs eventually stable leaders and partial synchrony assumptions, because pure asynchrony makes deterministic consensus impossible by the FLP result, a boundary every deployment engineers around with timeouts.

Raft restructures Paxos for comprehensibility without changing the quorum core. Leader election by term numbers keeps at most one leader per term, log matching properties ensure replicated logs agree prefix by prefix, and leader completeness guarantees elected leaders hold all committed entries. State machine safety follows from those invariants rather than from ballot archaeology. Followers append entries and commit through leader counters, while membership changes use joint consensus quorums overlapping old and new configurations. Production systems from etcd to CockroachDB deploy Raft with these invariants monitored directly.

Partitions expose the availability price. A minority partition cannot gather majority quorums, so Paxos and Raft refuse writes there, preserving consistency at availability expense per CAP. Clients in minority partitions experience unavailability rather than divergent truth, a deliberate contract. Cross datacenter deployments extend quorums geographically with latency costs to commit acknowledgement measured in WAN round trips. Engineering choices among single datacenter consensus with async replicas versus geo consensus trade survival guarantees against commit latency explicitly, with data placement following the choice.

Membership changes and leader leases refine operational safety further. Joint consensus configurations overlap old and new majorities during transitions so no committed entry can be lost between membership epochs. Leader leases trade clock synchronization assumptions for read scaling, letting followers serve linearizable reads while leases hold, with clock skew bounds monitored as safety parameters. Pre vote phases in Raft prevent disrupted partitioned servers from inflating terms and forcing unnecessary elections on rejoin, a liveness refinement production matured through incident experience rather than theory.

Students should prove quorum intersection preventing conflicting majorities at one sequence. Students should trace Paxos ballot ordering preventing promise undercutting. Students should explain Raft log matching invariants guaranteeing leader completeness. Students should contrast minority partition write refusal against CAP availability tradeoffs. Students should explain joint consensus overlap preserving committed entries during membership change.

Students should check that majorities always intersect in shared acceptors. Students should verify that prepared ballots constrain later proposals safely. Students should confirm that Raft terms elect at most one leader. Students should recheck joint consensus overlaps during membership changes. Students should examine FLP impossibility boundaries for async determinism. Students should test whether partition minorities refuse writes under chaos drills. Students should sanity check commit latencies against quorum round trips.

Students should apply these mechanisms to a multi region database architecture review. They should separate consistency guarantees from availability loss tolerances in partition scenarios. They should verify predictions against fault injection results. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram Paxos phases for one chosen value across three acceptors. They should calculate quorum sizes for stated cluster configurations. Finally, they should explain why majorities prevent conflicting decisions.

## Key ideas

- Quorum intersection prevents conflicting consensus decisions.
- Ballots order proposers so promises cannot be undercut.
- Raft invariants simplify Paxos without weakening safety.
- Minority partitions must refuse writes to stay safe.
- Asynchrony bounds deterministic consensus liveness theoretically.
