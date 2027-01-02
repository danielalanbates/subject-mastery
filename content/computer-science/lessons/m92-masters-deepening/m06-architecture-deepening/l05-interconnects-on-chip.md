# Interconnects and Networks on Chip

Networks on chip organize many core communication through routed packet fabrics topologies balancing hop counts against router complexity and energy per bit. This lesson develops mesh torus and concentrator topologies scaling bisection bandwidth with core counts, deadlock avoidance through virtual channels and dimension ordered routing, and quality of service mechanisms arbitrating latency critical against throughput traffic classes. Students finish by explaining why shared buses collapse at the core counts for which fabrics replaced them, and how congestion hotspots localize through routing choices.

Bus based interconnects serialize transactions arbitrated centrally, bandwidth fixed regardless core proliferation, becoming bottleneck beyond dozens of agents. Crossbar switches offer dedicated paths scaling quadratically cost in ports constraining radix. Networks on chip distribute switching routers per tile routing flits hop by hop, bisection bandwidth scaling with topology cuts. Mesh grids localize neighbor communication at low energy per hop while long distance traffic accumulates router traversals. Torus wraparound links halve diameters at corner congestion complexities. Concentrated meshes attach multiple cores per router balancing router counts against port utilization.

Deadlock threatens cyclic resource dependencies routers waiting buffers held routing progress. Virtual channels partition buffers into lanes routed independently breaking cycles through channel dependency ordering. Dimension ordered routing in meshes eliminates cyclic dependencies by monotonic dimension progress, adaptive routing reintroducing deadlock risks requiring escape virtual channels guarantees. Credit based flow control matches buffer availability sender side preventing drops under lossless protocols. Wormhole switching allocates channels flit by flit holding paths through packets reducing header latency at head blocking costs.

Quality of service arbitrates heterogeneous traffic latency sensitive coherence messages against bulk DMA streams. Strict priority lanes starve throughput traffic under sustained critical load, weighted round robin arbitration balancing guarantees. Deadline aware routing and reservation mechanisms from industrial fabrics enter datacenter chiplet interconnect standards. Traffic throttling at sources via token buckets prevents congestion collapse where retries amplify offered load beyond capacity. End to end latency distributions measured router counters expose hotspot localization guiding placement decisions and topology customizations per product. Counter telemetry retention policies then decide diagnostic resolution available after incidents close.

Die to die interconnect standards extend fabrics across chiplets. UCIe specifications standardize physical layers and protocols bonding dies from multiple vendors into packages with bandwidth densities on chip fabrics justify. Advanced packaging interposers and hybrid bonding shrink reach millimeters where signaling energies drop orders against board level links. Coherence across chiplet boundaries reuses NUMA like placement problems inside packages, firmware topology maps guiding operating systems scheduling locality decisions increasingly.

Students should compare bus crossbar and mesh scaling limits against core counts. Students should trace deadlock formation through cyclic channel dependencies in routing. Students should explain virtual channels breaking dependency cycles resource partitioning. Students should analyze quality of service arbitration balancing critical against bulk traffic. Students should explain chiplet die interconnect standards extending fabrics across packages.

Students should check that bisection bandwidth scales with topology cuts. Students should verify that dimension ordered routing prevents cyclic waits. Students should confirm that credit flow control prevents buffer overflows. Students should recheck adaptive routing escape channel guarantees. Students should examine hotspot localization through router counter telemetry. Students should test whether priority lanes starve throughput traffic measurably. Students should sanity check hop latency distributions against topology diameters.

Students should apply these mechanisms to a many core processor architecture review. They should separate topology scaling limits from routing policy effects in congestion behavior. They should verify predictions against simulation traces and counter data. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram mesh routing paths with dimension ordered traversal. They should calculate bisection bandwidth for stated tile counts. Finally, they should explain why buses collapse under core scaling.

## Key ideas

- Routed fabrics replace shared buses at core scale.
- Topology cuts bound bisection bandwidth scaling.
- Virtual channels break cyclic buffer dependencies.
- Dimension order routing prevents deadlock structurally.
- Arbitration balances critical against throughput traffic.
