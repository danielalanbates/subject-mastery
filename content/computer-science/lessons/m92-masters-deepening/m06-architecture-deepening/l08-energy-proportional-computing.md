# Energy Proportional Computing

Energy proportional computing aims performance per watt scaling linearly with utilization, eliminating idle power waste server fleets historically burned at near full draw regardless load. This lesson develops dynamic voltage frequency scaling exploiting cubic power frequency relations, race to idle versus pace execution strategies under leakage currents, and dark silicon constraints where transistor budgets exceed power delivery for simultaneous activity. Students finish by explaining why servers idled at thirty percent efficiency for decades, and how utilization proportional design changes consolidation economics.

Idle inefficiency origins sit in static power components provisioned peak capacity regardless demand. Voltage frequency scaling reduces dynamic power cubicly with frequency via voltage co adjustment, operating points selected by performance per watt curves workloads traverse. Race-to-idle heuristics execute bursts at high frequency, near but not necessarily at the energy-optimal point, then sleep deeply, winning when deep-sleep savings exceed the extra energy of running fast rather than pacing. Modern processors integrate per core power domains gating clocks and power rails in microseconds matching utilization phases. Fleet idle fractions measured production telemetry exposed consolidation headroom virtualization exploited aggressively.

Dark silicon formalizes power delivery ceilings. Transistor counts scaled beyond simultaneously activatable fractions under thermal design power caps, architecture specialization activating subsets per phase. Heterogeneous big little cores schedule bursty threads efficient little cores general work big cores. Near threshold computing pursues logic at minimum energy voltages where delay variability reliability costs explode. Toolchains quantify utilization proportional gaps per deployment, energy dashboards joining performance counters watt metrics operators optimize jointly.

Sustainability accounting extends design objectives beyond operational efficiency. Embodied carbon manufacturing dominates lifetime footprints for short lived accelerators refresh cycles trading utilization gains against replacement emissions. Carbon aware scheduling shifts workloads temporally geographically toward renewable availability where latency permits, grid signals driving placement decisions. Data center power usage effectiveness metrics track facility overheads cooling ratios improving through liquid cooling adoption density rises force. Energy proportional silicon thus joins fleet level carbon accounting hardware road maps now publish alongside performance specifications.

Operating system governor policies mediate silicon capability. Performance governors pin maximum frequencies sacrificing efficiency for latency certainty in interactive classes, powersave governors lag utilization signals risks undershoot bursts incur. Schedutil style utilization driven governors couple scheduler load estimates to frequency requests with update latencies firmware transitions impose. Cloud instance placement exploiting governor behavior becomes workload engineering, batch tolerant jobs deliberately scheduled onto efficiency curves latency critical services avoid.
 Utilization counters exported per core make governor policies auditable in production fleet telemetry.
Students should derive voltage frequency power scaling cubic relationships operationally. Students should trace race to idle versus pacing execution under leakage tradeoffs. Students should explain dark silicon fractions under power delivery ceilings. Students should analyze heterogeneous core scheduling matching threads to efficiency classes. Students should explain governor policies mediating utilization frequency responses.

Students should check that dynamic power scales cubically with frequency adjustments. Students should verify that idle draw fractions expose consolidation headroom. Students should confirm that leakage favors bursty execution at active phases. Students should recheck big little scheduling gains per workload class. Students should examine near threshold variability costs against energy savings. Students should test whether carbon aware placement preserves latency service levels. Students should sanity check utilization proportional gaps against fleet telemetry.

Students should apply these mechanisms to a cloud region efficiency program review. They should separate silicon proportionality gains from facility overhead reductions. They should verify predictions against measured utilization power curves. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram power performance curves across frequency operating points. They should calculate dark silicon fractions from stated power budgets. Finally, they should explain why idle servers wasted energy historically.

## Key ideas

- Voltage scaling cubically reduces dynamic power draw.
- Race to idle wins when leakage dominates low frequency execution.
- Power ceilings leave fractions of silicon dark simultaneously.
- Heterogeneous cores match threads to efficiency classes.
- Embodied carbon extends accounting beyond operational watts.
