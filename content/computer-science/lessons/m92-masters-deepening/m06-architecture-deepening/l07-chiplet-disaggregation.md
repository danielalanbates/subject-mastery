# Chiplet and Disaggregated Hardware

Chiplet architectures compose processors from multiple dies optimized per function, disaggregating monolithic integration into mix and match components connected through advanced packaging. This lesson develops yield economics favoring smaller dies with defect rates scaling quadratically, heterogeneous integration combining logic memory and analog dies per process optimal nodes, and disaggregated server designs pooling memory and accelerators rack wide. Students finish by explaining why splitting a chip can raise total performance despite interconnect penalties, and which workloads pay disaggregation latencies unwillingly.

Yield mathematics drives disaggregation first. Defect density per area makes large monolithic dies yield exponentially scarce, known good die testing discarding defects before packaging multiplies effective yield. Smaller dies optimize processes per function: logic on leading nodes, SRAM optimized caches, analog interfaces mature processes, memory stacks specialized fabs. Packaging costs interposers and bonding consume savings partially, crossover die counts models compute per product generation. Known good die economics reshaped industry roadmaps as reticle limits approached, monolithic scaling walls becoming physical facts roadmaps routed around.

Heterogeneous integration standards enable ecosystems. UCIe die to die protocols standardize physical interfaces packagers from multiple vendors compose interoperably. Design reuse economies let hyperscalers assemble processor variants mixing compute cache and IO chiplets reconfigured per deployment generation. Firmware discovers topology maps presenting unified logical processors operating systems schedule across physically partitioned resources. Supply chain resilience motives distributed fabrication geographically after disruptions exposed single fab concentration risks. Advanced packaging capacity now gates accelerator supply as bindingly as wafer starts do. Roadmap risk assessments therefore track packaging slots alongside fab allocations in capacity planning reviews. Yield learning curves per die size update quarterly against ramp data from production lines.

Rack scale disaggregation extends composition to servers. Memory pooling fabrics attach capacity independent compute trays, utilization gains from independent scaling against latency penalties measured per access pattern. Accelerator pools share expensive devices across tenants scheduling queues fairness policies govern. Optical interconnect research targets rack bandwidth walls copper reaches approach. Workload placement engines match latency sensitivity classes to locality tiers, disaggregation benefits concentrating where capacity stranded ratios exceed latency penalties quantifiably.

Packaging technologies bound disaggregation gains physically. Two dimensional interposers route dies side by side with wiring density limits interposer size caps, while three dimensional stacking bonds memory atop logic through hybrid bonding vertical connections. Thermal density rises with stacking, heat extraction through lids and cold plates constraining power density chips monolithic designs spread laterally. Floorplanning tools co optimize placement thermals and interconnect lengths jointly, packaging becoming architecture disciplines monolithic integration never required separately.

Students should derive yield scaling against die area defect densities. Students should trace known good die testing economics before packaging assembly. Students should explain heterogeneous process optimization per chiplet function. Students should analyze rack disaggregation latency penalties against utilization gains. Students should explain stacking thermal constraints against interconnect density gains.

Students should check that smaller dies improve effective yield exponentially. Students should verify that interposer packaging costs offset monolithic savings partially. Students should confirm that UCIe interoperability enables multi vendor compositions. Students should recheck topology discovery presenting unified processors to systems. Students should examine memory pooling utilization gains against fabric latencies. Students should test whether accelerator pooling improves fleet utilization measurably. Students should sanity check total cost models against monolithic baselines.

Students should apply these mechanisms to a datacenter server generation plan. They should separate yield economics from disaggregation latency costs in architecture choices. They should verify predictions against vendor packaging roadmaps and workload placements. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram die partitioning across logic cache and IO functions. They should calculate yield gains from stated defect densities. Finally, they should explain why splitting dies can raise performance.

## Key ideas

- Defect densities punish monolithic die areas exponentially.
- Known good dies improve effective yield before packaging.
- Heterogeneous processes optimize each function separately.
- Standards let chiplets compose across vendors.
- Disaggregation trades utilization against locality latency.
