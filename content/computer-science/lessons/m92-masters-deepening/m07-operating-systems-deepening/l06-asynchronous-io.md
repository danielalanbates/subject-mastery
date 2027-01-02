# Asynchronous IO and Kernel Bypass

High throughput IO moved from blocking syscalls queues toward shared ring asynchronous submission io_uring style designs and kernel bypass frameworks polling NIC queues user space. This lesson develops poll readiness epoll scaling edge triggered semantics, io_uring SQ CQ ring submission completion batching, and DPDK SPDK bypass stacks eliminating kernel mediation costs. Students finish by explaining why thread per connection models collapsed under connection counts, and how polling CPU burn trades latency against energy budgets data centers tune.

Blocking IO threads suspend kernel wait queues per descriptor operations wake completions. Select poll scan descriptor sets linearly costs connections thousands degrade. Epoll maintains interest lists kernel readiness maps scaling events active connections only. Edge triggered notifications fire transitions only handlers must drain sockets nonblocking loops readiness storms avoid. Level triggered semantics repeatedly notify while ready simpler handlers slower paths. Event loops single thread multiplexing thousands connections state machines application logic allocates.

io_uring ring buffers shared kernel user memory submissions completions queue pairs without syscalls per operation. Submission queue entries describe operations files buffers asynchronous execution kernel workers processes. Completion queue entries harvest results batched reaping amortizing transitions. Linked operations chain sequences dependencies file pipelines express. Registered buffers fixed files remove pin reference costs repeated operations. SQPOLL kernel threads poll submissions autonomy user polling loops wakeup economies tune. Security restrictions distributions impose kernels configurations vulnerabilities ring semantics raised.

Kernel bypass DPDK binds NIC queues userspace drivers poll mode packet processing libraries. Hugepage buffers packet pools zero copy pipelines forwarding millions packets per core. SPDK NVMe user space block drivers queue pairs submission polling completions storage bypass. RDMA verbs hardware transports route memory semantics bypass kernels network stacks registers. Polling busy loops burn cores idle energy thermal budgets power caps datacenter operators tune governor policies. Hybrid interrupt moderation adaptivity schemes poll under load sleep idle thresholds balance.

Asynchronous interfaces predate ring designs. POSIX AIO threaded kernel completion models portable semantics mediocre performance histories pushed ecosystems event loops. BSD kqueue and macOS notification mechanisms generalize across files and descriptors, unifying events into queues that efficient BSD and macOS servers use. Windows IOCP completion ports scalable asynchronous threads completion packets queueing designs server frameworks target. Linux io_uring is a synthesis of heritage interface lessons learned.

NVMe queue pairs mirror ring submission at device level. Submission completion rings between host drivers devices doorbell registers occasionally notify hardware, batched queues maximize parallelism flash media arrays aggregate. Multiqueue block layers map filesystems threads queues devices balances spreads.

Students should trace epoll readiness notification paths edge versus level modes. Students should explain shared ring submission bypassing per operation syscalls. Students should contrast kernel mediated IO against DPDK userspace polling stacks. Students should derive linked operation dependency chains io_uring pipelines. Students should contrast completion port queues against readiness notifications structurally. Students should explain device queue pairs mirroring host ring submissions.

Students should check that edge triggered handlers drain nonblocking sockets completely. Students should verify that CQ harvesting batches completion processing efficiently. Students should confirm that registered buffers remove per operation pinning costs. Students should recheck polling governor settings energy latency tradeoffs. Students should examine SQPOLL autonomy wakeup savings loops. Students should test whether bypass stacks preserve packet ordering invariants. Students should sanity check throughput per core incumbent comparisons.

Students should apply these mechanisms to a gateway redesign under connection growth. They should separate readiness notification costs from processing demand costs. They should verify predictions against event loop saturation profiles. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram epoll versus poll scaling behavior. They should calculate completion batching savings syscall counts. Finally, they should explain why polling trades energy for latency.

## Key ideas

- Epoll scales readiness notifications active connections only.
- Edge triggers fire transitions requiring drain handling.
- Shared rings submit complete operations without syscalls.
- Completion batching amortizes transition overheads harvests.
- Bypass stacks poll devices userspace drivers directly.
