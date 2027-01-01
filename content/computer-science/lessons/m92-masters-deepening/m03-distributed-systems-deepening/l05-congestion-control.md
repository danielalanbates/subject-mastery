# Network Congestion Control at Scale

Congestion control keeps shared links stable by adjusting sending rates from feedback signals, foremost the packet loss and delay observations that TCP and QUIC algorithms interpret as congestion estimates. This lesson develops AIMD dynamics converging to fairness, delay based signals in Vegas and BBR style model driven control, and datacenter realities where incast bursts and shallow buffers break Internet assumptions. Students finish by explaining why probing for available bandwidth inevitably overshoots until loss signals the limit, and how pacing replaces burstiness that acknowledgment clocks used to smooth.

Additive increase multiplicative decrease evolves windows per round trip toward equitable shares. Each successful acknowledgment grows the congestion window smoothly, each loss event halves it, and the sawtooth trajectories of competing flows converge toward fairness under synchronized loss assumptions. Reno style loss on timeouts wastes bandwidth recovering from zero, while fast retransmit and selective acknowledgment repair holes without window collapse. CUBIC reshapes increase curves for high bandwidth delay products where linear growth reaches capacity too slowly after deep loss events. Receiver advertised windows and pacing rates bound the sender side independently in modern stacks.

Delay based control reads queueing directly. Vegas compares expected throughput from base round trip time against actual, holding queues near empty at the cost of competing poorly against loss based flows that fill buffers. BBR models bottleneck bandwidth and round trip propagation as measurable state, pacing at estimated bandwidth with small inflight caps, shifting control from loss reaction to model prediction. Copa and TIMELY variants optimize delay targets for datacenter fabrics. Algorithm choice therefore encodes fairness assumptions about which signals count as congestion evidence.

Datacenters break Internet premises instructively. Incast bursts from many senders to one receiver overflow shallow switch buffers in microseconds, while retransmission timeouts dwarf fabric latency. ECN marks packets at queue thresholds so receivers signal congestion before drops, enabling DCTCP controllers to keep queues shallow with proportional response. Receiver driven schemes like Homa grant scheduling to large flows and rate limit small ones, collapsing tail completion times. Each design assumes fabric features, buffer depths, and marking policies that public Internet paths cannot promise.

QUIC moved congestion control into user space with richer signals. Monotonic packet numbers separate loss detection from retransmission ambiguity, per stream flow control isolates application stalls from transport windows, and spin bits expose delay observability through NATs that hide acknowledgment timing. Userspace deployment iterates algorithms at application release cadence instead of operating system upgrade cycles, which is how BBR style controllers reached Internet scale within years. The tradeoff relocates kernel bypass and encryption costs into every endpoint implementation, a deployment economics question as much as a control theory one.

Students should derive AIMD convergence toward fairness under synchronized loss. Students should trace fast retransmit recovery avoiding timeout window collapse. Students should contrast delay based Vegas holding against BBR model based pacing. Students should explain ECN proportional marking enabling datacenter shallow queue control. Students should explain QUIC packet numbers separating loss detection from retransmission.

Students should check that additive increase reaches fair shares asymptotically. Students should verify that multiplicative decrease bounds queue overshoot after loss. Students should confirm that base round trip estimates track propagation delay minima. Students should recheck pacing spacing against acknowledgment bunching. Students should examine ECN mark thresholds against DCTCP response curves. Students should test whether buffer depth assumptions predict loss based flow dominance. Students should sanity check throughput against bandwidth delay product sizing.

Students should apply these mechanisms to a cross continent bulk transfer complaint. They should separate congestion control limits from path capacity ceilings in transfer performance. They should verify predictions against packet captures and queue telemetry. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram AIMD sawtooth trajectories for two competing flows. They should calculate window evolution over stated loss epochs. Finally, they should explain why loss based control must overshoot to probe capacity.

## Key ideas

- AIMD sawtooths converge competing flows toward fairness.
- Fast recovery avoids timeout collapse after packet loss.
- Delay signals hold queues shallow at fairness cost.
- Model based pacing predicts bandwidth instead of reacting.
- Datacenter fabrics need ECN and receiver driven designs.
