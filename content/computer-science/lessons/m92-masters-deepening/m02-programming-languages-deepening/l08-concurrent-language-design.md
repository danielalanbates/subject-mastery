# Language Design for Concurrent and Distributed Programs

Concurrent language design encodes synchronization disciplines in types and ownership rules so that data races, deadlocks, and protocol violations become compile time errors where possible. This lesson develops how ownership and borrowing prevent data races statically, how session types prescribe communication protocols between endpoints, and where actor models and structured concurrency trade guarantees for flexibility. Students finish by explaining why Rust can ban data races without garbage collection, and which distributed bugs types still cannot prevent.

Ownership systems assign each value exactly one owner whose scope controls lifetime and mutability. Borrowing rules permit multiple immutable references or one mutable reference, never both, enforced by the borrow checker without runtime cost. Send and Sync marker traits propagate thread safety obligations through generics, so unsafe concurrency requires explicit unsafe blocks reviewers audit. Lifetimes tie reference validity to owner scopes statically. The result is data race freedom by construction for safe code, a theorem the systems programming community now relies on for multithreaded kernels and browsers.

Session types type communication protocols directly. Each endpoint of a channel carries a type describing messages it must send and receive in order, so protocol violations become type errors. Multiparty session types extend pair protocols to roles in distributed algorithms, with global types projecting to local endpoint types per participant. GeneratedGV and similar frameworks verify deadlock freedom for typed programs statically. Adoption friction centers on dynamic topologies and failure handling, where sessions assume counterparties follow protocols that crashes violate.

Actors and structured concurrency take opposite structured paths. Actor systems encapsulate state behind mailboxes with asynchronous messages, trading shared memory races for ordering and delivery uncertainties that supervision trees manage. Structured concurrency scopes child tasks to lexical blocks whose completion is awaited before scope exit, eliminating detached task leaks and bounding cancellation propagation. Both models express production architectures, actor supervision in telecom swaps and structured scopes in modern async runtimes. Language support decides which guarantees are default versus convention.

Linear types add resource discipline beneath ownership. Linear variables must be used exactly once, preventing duplication or accidental dropping of channels, files, and locks whose duplication breaks protocols. Session types themselves descend from linear logic, where propositions consume resources upon communication, giving endpoint types their ownership semantics foundations. Deadlock freedom still exceeds race freedom guarantees: two correctly typed locks acquired in opposite orders deadlock despite sound borrowing, so locking discipline or session structure must be designed in, not merely typed locally.

Students should explain ownership borrowing rules excluding data races statically. Students should trace session type propagation prescribing endpoint communication order. Students should contrast multiparty global types projecting to local roles. Students should explain structured concurrency scoping task lifetimes lexically. Students should distinguish data race freedom from deadlock freedom in typed concurrency guarantees.

Students should check that borrow checker rejects simultaneous mutable references. Students should verify that session mismatch errors catch protocol violations at compile time. Students should confirm that structured scopes await children before block exit. Students should recheck actor ordering uncertainty against message delivery guarantees. Students should examine cancellation propagation through structured task trees. Students should test whether type directed deadlock freedom holds in generated protocols. Students should sanity check race freedom claims against unsafe block audits.

Students should apply these mechanisms to a redesign of race prone server code. They should separate static guarantee gains from restructuring costs in adoption logic. They should verify predictions against race detector findings after migration. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram a session typed request response protocol endpoints. They should calculate ownership transfers through a borrowing graph. Finally, they should explain why data race freedom needs no runtime checks.

## Key ideas

- Ownership and borrowing exclude data races statically.
- Session types prescribe communication protocol order.
- Multiparty types project global protocols to local roles.
- Actors trade races for delivery uncertainty.
- Structured concurrency bounds task lifetimes lexically.
