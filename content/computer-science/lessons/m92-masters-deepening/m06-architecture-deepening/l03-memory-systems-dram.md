# Memory Systems: DRAM and Persistence

Memory systems deliver capacity and bandwidth behind caches through DRAM row buffer organizations, persistent memory tiers blurring volatile storage boundaries, and error correction protecting silent corruption at scale. This lesson develops DRAM bank row activation trading row locality against refresh overheads, HBM stacked bandwidth scaling accelerators, and persistent memory programming models where crash consistency ordering decides durability. Students finish by explaining why memory bandwidth walls dominate processor roadmaps, and how persistence domains redraw storage hierarchies.

DRAM reads activate rows into sense amplifier buffers, row hits serving subsequent accesses in open rows without activation penalties cycling rows closed costs. Bank parallelism interleaves requests across chips and ranks aggregating bandwidth through concurrent row activations. Refresh periodic charges tax both bandwidth and latency budgets, retention scaling algorithms adjusting intervals temperatures. Memory controllers schedule requests reordering for row locality against fairness across cores, FR FCFS policies balancing bulk efficiency against starvation. Row hammer disturbance errors flipping bits under dense activations forced Rowhammer mitigations target refresh management evolution.

High bandwidth memory stacks dies through silicon vias delivering terabyte bandwidths accelerators require, capacity per stack constraining model residency forcing partitioning discussed ML systems lessons. CXL memory pooling attaches capacity expansion devices coherent fabrics share dynamically, utilization gains against added latency hops. Persistent memory modules byte addressable durability blur disk memory boundaries, programming models ordering flushes with cache line writebacks and fences ensuring crash atomicity groups. Storage class memory roadmaps oscillate commercially as costs per bit chase DRAM discounts.

Error correction guards silent data corruption epidemiologically important at fleet scale. ECC memories detect correct single bit errors correcting most while double errors logged for machine check handling. Chipkill organizations survive device failures through interleaved parity across chips. Patrol scrubbing proactively corrects latent errors before accumulation exceeds correction capability. Fleet telemetry rates of correctable errors predict failures informing proactive DIMM replacement policies datacenters automate. Memory reliability engineering thus quantifies error budgets arithmetically rather than assuming perfect bits beneath software checksums.

Computational storage pushes analytics toward data residency. Storage devices execute operators internally filtering records before transfer across host interfaces, bandwidth savings scaling with selectivity ratios reductions achieve. Near data processing in memory banks offloads pointer chasing and graph traversals where host round trips dominate costs, programming models exposing offload granularities conservatively. Datacenter fleet economics track total cost per delivered operation across memory hierarchies, procurement mixing capacity bandwidth and locality placements per workload class rather than uniform memory provisioning.

Students should explain DRAM row buffer hits against activation penalties through bank organization. Students should trace memory controller scheduling balancing row locality against fairness. Students should describe persistent memory ordering flushes ensuring crash consistency groups. Students should analyze ECC organizations correcting errors at fleet scale. Students should explain computational storage filtering selectivity before host transfer.

Students should check that row hit rates predict effective bandwidths. Students should verify that refresh overheads scale with temperature retention. Students should confirm that pooled memory latency budgets hold under fabric hops. Students should recheck flush ordering guarantees across power failures. Students should examine scrubbing rates against latent error accumulation. Students should test whether chipkill survives single device loss events. Students should sanity check bandwidth utilization against controller scheduling traces.

Students should apply these mechanisms to a memory bound service scaling investigation. They should separate capacity shortfalls from bandwidth saturation in latency growth. They should verify predictions against bandwidth counters and row hit telemetry. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram DRAM bank row organizations against access streams. They should calculate refresh overhead fractions from stated intervals. Finally, they should explain why bandwidth walls dominate roadmap planning.

## Key ideas

- Row buffers reward locality against activation penalties.
- Bank parallelism aggregates bandwidth through concurrency.
- Stacked HBM feeds accelerators at capacity costs.
- Persistence ordering decides crash consistency guarantees.
- ECC and scrubbing budget silent corruption at fleet scale.
