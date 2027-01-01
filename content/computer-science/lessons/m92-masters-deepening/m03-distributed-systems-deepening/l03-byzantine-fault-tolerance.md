# Byzantine Fault Tolerance and Threshold Signatures

Byzantine fault tolerance keeps consensus correct even when some replicas lie, equivocate, or collude, at quorum sizes and communication costs crash tolerance never pays. This lesson develops how three f plus one replicas derive from quorum intersection under arbitrary faults, how PBFT phases prepare and commit with view changes replacing faulty leaders, and how threshold signatures compress certificate aggregation for scale. Students finish by explaining why one lying replica breaks majority logic that crashes cannot, and how blockchain consensus inherited these bounds.

Crash fault tolerance assumes faulty nodes stop, so majorities of two f plus one suffice. Byzantine nodes continue speaking, voting both sides of decisions to split quorums, so honest majorities must intersect in honest nodes. With n equals three f plus one, any two quorums of two f plus one replicas intersect in at least f plus one nodes, at least one honest, preventing conflicting certificates. View change protocols preserve prepared decisions across leader replacement by transferring quorum certificates into new views. Byzantine agreement thus costs a third more replicas and quadratic messaging in classic protocols, the price of arbitrary adversaries.

PBFT organizes normal operation into pre prepare, prepare, and commit phases with all to all broadcasts achieving agreement in three rounds under partial synchrony. View changes collect prepared certificates from two f plus one replicas before new leaders propose, ensuring decisions survive leader corruption. Checkpoint protocols bound log growth through garbage collection at stable checkpoints. Throughput limits from quadratic communication motivated tree based dissemination, threshold signature aggregation, and churn tolerant variants. Performance tests show wide area Byzantine consensus feasible at hundreds of nodes with modern aggregation, narrowing the gap that kept BFT academic for decades.

Threshold signatures turn quorum certificates into single portable proofs. Shamir sharing splits signing keys so any t of n shares produce one valid signature, while no t minus one shares leak the key. Aggregate certificates let light clients verify quorum decisions without contacting every replica, enabling bridges and checkpoints in blockchain systems. HotStuff and its descendants pipeline leader rounds with threshold signatures per phase, achieving responsiveness under partial synchrony assumptions weaker than PBFT era timing. Throughput scaling now reaches mempool distribution limits before consensus cryptographic costs in many deployments.

Permissionless blockchains relaxed the membership assumption BFT inherited. Nakamoto consensus replaces known replica identities with proof of work or stake weighted sybil resistance, achieving probabilistic finality through chain accumulation rather than quorum certificates. Modern proof of stake finality gadgets reintroduce BFT quorums among validators for accountable safety, where conflicting finalizations cryptographically incriminate equivocating validators. The spectrum from permissioned PBFT through accountable proof of stake to Nakamoto longest chain variants maps trust assumptions against openness, with finality guarantees weakening as membership opens.

Students should derive three f plus one replica bounds from honest quorum intersection requirements. Students should trace PBFT phases preparing and committing decisions identically. Students should explain view changes transferring prepared certificates to replacement leaders. Students should show threshold signatures compressing quorum certificates into portable single proofs. Students should contrast permissionless probabilistic finality against permissioned quorum finality.

Students should check that quorums intersect in at least one honest replica. Students should verify that equivocators receive conflicting prepared votes detectably. Students should confirm that view changes preserve committed decisions across leaders. Students should recheck threshold reconstruction requiring exactly t shares. Students should examine pipelined rounds overlapping communication phases safely. Students should test whether checkpoint garbage collection bounds log growth. Students should sanity check throughput scaling against messaging complexity curves.

Students should apply these mechanisms to a consortium ledger design. They should separate adversary assumptions from performance budgets in protocol selection. They should verify predictions against testbed fault injection campaigns. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram PBFT phases across four replicas with one faulty. They should calculate quorum intersection sizes for stated f values. Finally, they should explain why lying replicas need larger quorums.

## Key ideas

- Byzantine faults break majorities sized for crashes only.
- Honest quorum intersection prevents conflicting certificates.
- View changes carry prepared decisions to new leaders.
- Threshold signatures aggregate quorums into single proofs.
- Pipelining and aggregation restore wide area throughput.
