# Garbage Collection and Memory Semantics

Garbage collection reclaims unreachable heap objects automatically by tracing live reachability from roots, trading reference counting simplicity for cycle collection and pause behavior that language semantics must specify. This lesson develops mark sweep reachability and its stop the world costs, generational and concurrent collectors trading throughput against latency, and memory model guarantees that decide whether publication through references is safe under weak hardware ordering. Students finish by explaining why an unreachable cycle defeats reference counting, and how a collector can collect concurrently while the mutator runs without corrupting the heap it sweeps.

Reference counting reclaims objects when their incoming pointer counts reach zero, immediately and locally. Cycles leak by construction, since mutually referencing objects hold each other's counts positive forever. Tracing collectors instead compute reachability from roots through the object graph each cycle, reclaiming all unreachable structures including cycles. Mark sweep traces then frees or compacts, with the trace pause brief enough in optimized implementations to hide inside frame budgets. Finalization adds hazards: resurrection during finalizers and ordering guarantees complicate semantics that languages must define or restrict.

Generational collectors exploit infant mortality. Most objects die young while few survive into old generations, so frequent minor collections sweep only nursery space cheaply, with surviving objects promoted by tenuring thresholds. Card marking tracks old generation pointers into young space so minor collections find cross generational roots without scanning everything. Concurrent collectors mark during mutator execution with write barriers maintaining invariants, distributing pause costs into small increments or eliminating them. Latency sensitive services tune collector generations and heap sizing as performance engineering equal in importance to algorithm choice.

Memory semantics bind collection to correctness. Weakly ordered hardware lets stores become visible out of program order, so a fully constructed object published through a reference may appear partially initialized to other threads without synchronization. Happens before relations from locks and volatiles order publication safely, while data races void guarantees that collectors and compilers both rely on. Region based and ownership based memory disciplines offer compile time alternatives for domains where tracing pauses are intolerable. Language choice here is a choice among correctness, latency, and programmer burden tradeoffs made explicit.

Collector interaction with application allocation patterns decides real performance. Large humongous objects bypass nursery assumptions and fragment old generations, requiring region based evacuation strategies that paging style collectors handle dynamically. Allocation profiling reveals whether pauses stem from promotion rates, marking thread contention, or humongous allocation churn, each with distinct tuning responses. Production services therefore treat collector logs as primary telemetry alongside application metrics, since heap sizing misjudged by gigabytes routinely costs more latency than algorithmic inefficiency in the same codebase.

Students should explain reachability tracing reclaiming unreachable cycles reference counting leaks. Students should trace generational promotion exploiting infant mortality object lifetimes. Students should contrast stop the world marking pauses against concurrent barrier maintained collection. Students should explain happens before publication ordering under weak memory models. Students should explain humongous allocation fragmentation effects on collector tuning.

Students should check that cyclic structures unreachable from roots get reclaimed. Students should verify that minor collections touch only nursery generations. Students should confirm that write barriers maintain marking invariants concurrently. Students should recheck finalizer resurrection hazards against language restrictions. Students should examine card marking costs in pointer dense heaps. Students should test whether publication races expose partial initialization. Students should sanity check pause distributions against latency service objectives.

Students should apply these mechanisms to a latency spiking service. They should separate collector pause costs from mutator allocation pressure in tail latency. They should verify predictions against garbage collection logs and allocation profiles. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram mark sweep phases over a small object graph with cycles. They should calculate nursery promotion rates from stated survival fractions. Finally, they should explain why cycles defeat reference counting inherently.

## Key ideas

- Tracing collectors reclaim unreachable cycles reference counting leaks.
- Generational collection exploits young object mortality.
- Concurrent marking distributes pause costs through barriers.
- Finalizers hazard resurrection against ordering guarantees.
- Weak memory publication needs happens before synchronization.
