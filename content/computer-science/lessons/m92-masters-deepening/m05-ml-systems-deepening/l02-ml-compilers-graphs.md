# ML Compilers and Graph Optimization

Machine learning compilers transform declarative computation graphs into optimized kernels for specific hardware, fusing operations, scheduling memory, and lowering through intermediate representations shared across devices. This lesson develops operator fusion eliminating intermediate memory traffic, XLA and TVM style lowering pipelines from high level graphs to device instructions, and autotuning searches over tiling schedules per hardware target. Students finish by explaining why eager execution wastes memory bandwidth frameworks compilers reclaim, and how operator graphs make hardware portability tractable.

Computation graphs record tensor operations as nodes with shapes and types, frontends building them from model definitions in PyTorch, JAX, and TensorFlow dialects. Intermediate representations such as StableHLO standardize operations across frontends, backends lowering dialects to LLVM, CUDA, or accelerator specific instruction sets. Graph passes fuse elementwise chains into single kernels eliminating global memory round trips dominating eager execution. Layout assignment chooses row major or blocked tensor layouts per operation consumer, transpose eliminations saving bandwidth where layouts reconcile. Algebraic simplifications fold constants and propagate shapes before code generation begins.

Scheduling search decides performance after semantics fix. Tiling loop nests for cache hierarchies, unrolling vectors, and assigning work to threads define kernel variants autotuners benchmark per device. TVM Ansor style search learns cost models from measured trials, schedule spaces searched by evolutionary mutation guided by learned predictors. XLA production compilation applies heuristic fusion and layout plus autotuned convolution algorithms selected per shape. Compilation latency trades against execution gains, cached compiled artifacts keyed by shape signatures amortizing autotuning across deployments. Dynamic shapes reintroduce recompilation boundaries engineers manage through padding buckets.

Memory planning integrates with scheduling. Buffer assignment reuses allocations across non overlapping lifetimes, peak memory minimizing intervals scheduling transformations to shorten tensor lifetimes. Gradient checkpointing decisions from training parallelism lessons appear in compiler dialect annotations researchers pass through. Distributed lowering annotates collective operations synchronizing layouts across devices. Compiler correctness is verified through numerical tolerance comparisons against reference implementations, fusion reassociation changing floating point accumulation orders deterministically documented rather than hidden.

Quantization lowering extends compiler scope into numerics. Weight and activation quantization to eight bit integers with per channel scales cuts memory traffic and enables integer tensor cores, calibration datasets estimating ranges activations actually reach. Quantization aware training simulates rounding during optimization so accuracy losses shrink versus post training rounding of trained weights. Mixed precision schedules keep master weights in high precision while operations execute low precision formats, loss scaling preventing gradient underflow in the tensor core regimes compilers target.

Students should trace graph lowering from frontend dialects through intermediate representations to device code. Students should explain operator fusion eliminating intermediate global memory traffic. Students should describe autotuning search over tiling schedules with learned cost models. Students should contrast eager execution overheads against compiled graph performance. Students should explain quantization calibration preserving accuracy under reduced precision.

Students should check that fused kernels preserve numerical outputs within tolerances. Students should verify that layout choices minimize transpose volumes empirically. Students should confirm that buffer reuse reduces peak memory allocations. Students should recheck autotuned schedules against heuristic defaults. Students should examine shape specialization recompilation triggers in serving. Students should test whether algebraic simplification preserves semantics under reassociation. Students should sanity check compiled throughput against roofline estimates.

Students should apply these mechanisms to a slow inference service migration review. They should separate graph compilation gains from kernel autotuning gains in speedup attribution. They should verify predictions against profiled operator breakdowns before and after. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram graph lowering stages from frontend to device kernels. They should calculate fusion savings from stated intermediate tensor sizes. Finally, they should explain why graphs enable portable optimization.

## Key ideas

- Graphs record operations for whole program optimization.
- Fusion eliminates intermediate memory traffic between operators.
- Layout assignment reconciles tensor formats across consumers.
- Autotuned schedules search tiling spaces per hardware.
- Buffer planning reuses memory across tensor lifetimes.
