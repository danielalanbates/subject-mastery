# Edge and Fog Computing Systems

Edge computing moves computation and storage toward data sources and users at the network periphery, trading datacenter scale economies for latency, bandwidth savings, and offline operation. This lesson develops how edge placement decisions follow latency budgets against wide area round trips, how tiered fog architectures split work among device, edge, and cloud layers, and how orchestration manages fleets of heterogeneous, intermittently connected nodes. Students finish by explaining why a video analytics pipeline cannot stream raw video to the cloud, and which workloads genuinely belong at the edge rather than merely closer.

Latency physics drives placement first. Light propagation and serialization through cloud regions impose tens to hundreds of milliseconds that interactive control loops, augmented reality rendering, and industrial safety systems cannot tolerate. Local inference at cameras, vehicles, and factory gateways closes loops within milliseconds because computation sits within the same broadcast domain as sensors. Bandwidth economics reinforce placement: raw video, telemetry, and lidar streams exceed uplink budgets by orders of magnitude, so edge filtering compresses, aggregates, and forwards exceptions rather than the firehose. Disaster and rural connectivity gaps add an autonomy requirement where edge nodes must operate disconnected for hours.

Tiered architectures assign work by timescale and data gravity. Device tier handles sensing and immediate actuation under hard deadlines. Edge tier aggregates across local devices, runs models too large for endpoints, and caches content near users with content delivery networks as the commercial archetype. Regional tier bridges edge clusters to cloud control planes with intermediate aggregation. Cloud tier retains global training, long term storage, and fleet wide analytics. Placement mistakes appear as duplicated capability at every tier or stream processing stranded at the wrong layer, both visible in cost accounting.

Orchestration across edge fleets is the operational crux. Thousands of heterogeneous nodes with intermittent connectivity receive model updates, configuration, and security patches through rollout systems that tolerate weeks of partial convergence. Federated learning trains models across edge data without centralizing raw records, exchanging gradients under differential privacy budgets. State migration follows clients between edge sites during mobility, with session handoff protocols preserving ongoing interactive workloads. Observability must degrade gracefully: edge telemetry batches and compresses because continuous streaming would consume the bandwidth edge placement exists to save.

Security posture shifts with placement. Edge nodes physically expose hardware to tampering that datacenter cages prevent, so remote attestation, measured boot, and encrypted storage become requirements rather than options. Compromised edge nodes must not inherit cloud credentials powerful enough to pivot inward, motivating scoped tokens and short lived certificates issued per device. Attack surface accounting therefore belongs in placement decisions: every edge tier added for latency multiplies managed endpoints whose patching discipline decides fleet security.

Students should explain latency budgets forcing computation toward sensors and users at the periphery. Students should trace tiered work assignment across device, edge, regional, and cloud layers. Students should contrast bandwidth savings from edge filtering against raw stream forwarding costs. Students should explain fleet orchestration under intermittent connectivity and heterogeneous hardware. Students should explain attestation and scoped credentials bounding compromised edge node blast radius.

Students should check that control loops meet deadlines only at local tiers measurably. Students should verify that edge filtering reduces uplink volume by stated orders of magnitude. Students should confirm that federated training converges without raw data centralization. Students should recheck rollout convergence across intermittently connected fleets. Students should examine session migration preserving interactive workloads between sites. Students should test whether model update staleness degrades edge inference accuracy. Students should sanity check placement decisions against end to end latency measurements.

Students should apply these mechanisms to a smart factory vision deployment. They should separate latency requirements from bandwidth economics in tier placement. They should verify predictions against pilot line measurements. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram tiered processing from camera through edge gateway to cloud training. They should calculate round trip latency budgets for a stated control loop. Finally, they should explain why raw video cannot reach the cloud economically.

## Key ideas

- Latency physics forces time critical loops to the edge.
- Bandwidth economics favor local filtering over raw forwarding.
- Tiers assign work by timescale and data gravity.
- Orchestration must tolerate intermittent heterogeneous fleets.
- Federated learning trains without centralizing raw data.
