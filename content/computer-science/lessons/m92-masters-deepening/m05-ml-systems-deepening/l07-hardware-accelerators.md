# ML Hardware Accelerators

Machine learning accelerators specialize silicon for dense linear algebra and memory bandwidth, spanning GPUs, tensor processors, wafer scale engines, and photonic research devices each trading programmability against efficiency. This lesson develops systolic array dataflows moving activations through weight stationary compute grids, memory hierarchy effects where SRAM capacity decides tiling feasibility, and interconnect fabrics scaling accelerator collectives. Students finish by explaining why FLOPS marketing diverges from achieved utilization, and how workload arithmetic intensity decides hardware fit before procurement.

GPU architectures generalize millions of lightweight threads across streaming multiprocessors with tensor cores executing matrix multiply accumulate instructions at reduced precision rates multiples of scalar throughput. Warp divergence, occupancy limits, and global memory bandwidth bound achieved utilization well below peak specifications on irregular workloads. Tensor processing units organize systolic arrays where data pulses rhythmically through processing elements holding weights stationary, near memory compute minimizing operand movement energy. Wafer scale engines integrate entire models on single silicon, crossing reticle boundaries through high bandwidth on wafer fabrics. Each design point trades programmability maturity against efficiency specialization.

Memory hierarchy dominates realized performance. High bandwidth stacked memory delivers terabytes per second feeding tensor cores, on chip SRAM buffers stages tiles operand reuse decides. Arithmetic intensity operations per byte moved against roofline ceilings determines compute bound versus bandwidth bound regimes per kernel. Sparse acceleration pursues structured sparsity patterns hardware can skip at benefit while unstructured sparsity taxes indexing overheads. Precision formats from float32 through bfloat16, float8 variants, and integer quantization shift roofline positions downward in bytes per operation.

Interconnect scaling closes systems. NVLink domains connect accelerators at hundreds of gigabytes per second inside nodes, InfiniBand and Ethernet fabrics extend collectives across racks with topologies torus and dragonfly minimizing diameter costs. Collective algorithms ring, tree, and recursive halving trade latency against bandwidth per message sizes. Rack scale memory pooling disaggregates capacity from compute sockets. Procurement evaluation therefore benchmarks end to end training steps on target models rather than peak specification sheets, utilization gaps between hardware generations proving workload dependent repeatedly.

Analog and in memory computing explore post digital efficiency frontiers. Crossbar arrays perform matrix vector multiplications in the physics of resistive devices, currents summing Ohm's law contributions directly, with device variation and drift posing calibration challenges digital precision avoids. Photonic accelerators encode operands in light amplitudes propagating through interferometric meshes, energy per operation promises contested against conversion overheads at boundaries. Chiplet architectures compose dies from multiple processes and suppliers, interconnect standards determining whether disaggregation gains overcome packaging losses at system level.

Students should derive roofline bounds from arithmetic intensity against bandwidth ceilings. Students should trace systolic dataflows moving activations through stationary weight arrays. Students should contrast tensor core precision rates against scalar throughput peaks. Students should explain collective algorithm selection against interconnect topology costs. Students should evaluate analog accelerator calibration challenges against digital precision baselines.

Students should check that achieved utilization falls below peak specifications measurably. Students should verify that memory bandwidth binds low intensity kernels predictably. Students should confirm that SRAM tiling sizes fit hardware buffer capacities. Students should recheck sparse acceleration overheads against structured patterns. Students should examine collective latencies across fabric topologies. Students should test whether precision reductions sustain accuracy per task. Students should sanity check training step times against roofline predictions.

Students should apply these mechanisms to an accelerator procurement evaluation. They should separate peak specification gaps from achieved workload utilization. They should verify predictions against benchmark training steps on representative models. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram systolic dataflow through a processing element grid. They should calculate roofline bounds from stated intensity and bandwidth values. Finally, they should explain why peak FLOPS mislead procurement.

## Key ideas

- Tensor cores specialize dense matrix multiply accumulate rates.
- Systolic arrays keep weights stationary near compute.
- Memory bandwidth bounds low arithmetic intensity kernels.
- SRAM tiling decides operand reuse feasibility.
- Collectives scale through fabric topology choices.
