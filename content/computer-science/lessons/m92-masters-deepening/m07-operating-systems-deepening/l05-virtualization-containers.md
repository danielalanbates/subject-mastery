# Virtualization and Containers

Virtualization partitions machines through hypervisor guests managed memory device emulation, while containers isolate processes namespaces cgroup resource controls shared kernel foundations. This lesson develops type one bare metal type two hosted hypervisor exit costs, container namespace isolation cgroups v2 unified hierarchies, and microVM monitors Firecracker style minimal devices boot speed. Students finish by explaining why containers replaced virtual machines cloud defaults economically, and where confidential computing encrypted memory enclaves redraw boundaries virtualization assumptions.

Type one hypervisors run directly hardware hosting guest kernels virtualized privilege rings require hardware extensions. VM exit costs transitions guest host contexts trap instruction emulation device models dominate virtualization overheads profiles. Nested paging hardware maintains guest host translation tables eliminating shadow exit storms. Paravirtualization interfaces drivers replace emulated devices optimized hypercall paths. Live migration copies memory iteratively while dirty pages converge; transfer and downtime scale with gigabytes transferred and the dirty-page rate. Type two hosted hypervisors run operating systems atop hosts convenience development tradeoffs performance isolation desktop virtualization exemplifies.

Containers namespaces partition kernel views processes mounts network user pid identifiers processes perceive. Cgroups hierarchy resource controllers CPU memory IO devices accounting limits unify v2 simplifying. Shared kernel means container escape vulnerabilities kernel exploits blast radius host compromises, isolation weaker than virtual machine hardware boundaries. Rootless containers user namespaces remap privileged identifiers unprivileged ranges reducing escape impacts. Image layers union filesystems compose base application layers copy on write sharing deployment economies realize.

MicroVM monitors specialize minimal virtual machine devices needed boot fast isolate strongly. Firecracker KVM based processes memory pre allocation snapshot restore boot times milliseconds demonstrate. Kata containers place container interfaces inside lightweight VMs combining deployment ergonomics isolation boundaries. Confidential computing SGX TDX SEV technologies encrypt guest memory enclave boundaries even hypervisor operators excluded. Attestation protocols prove enclave measurements remote parties trust decisions. Sandbox runtimes gVisor syscall interception user space kernels complete isolation spectrum layers deployers select per threat models tenant relationships.

vCPU scheduling steals time from guest accounting. Steal time metrics expose hypervisor contention invisible inside guests clocks skew migration bugs cause. vCPU pinning topologies align virtual processors physical cores NUMA memory localities latency sensitive guests rely. Overcommit ratios trade consolidation efficiency against noisy neighbor interference episodes operators monitor.

Container runtimes standardized below orchestrators. OCI runtimes runc containerd shims execute namespace setup cgroup placement images unpackings layered filesystems perform. CRI interfaces Kubernetes kubelet orchestrator layers decouple runtime choices upgrades roll without workload changes. Snapshotter plugins optimize lazy pulling large images node startup times improve registries bandwidth economies create.

Students should trace hypervisor VM exit handling costs instruction routes. Students should explain namespace views isolating process perceptions kernel objects. Students should contrast cgroup shares versus absolute quota limits semantics. Students should derive live migration convergence dirty page rates. Students should explain steal time exposing hypervisor contention guests. Students should trace runtime layers below orchestration interfaces.

Students should check that nested paging walks eliminate shadow table exits. Students should verify that user namespace remapping bounds container privileges. Students should confirm that image layers share read only bases efficiently. Students should recheck microVM boot latencies snapshot restore paths. Students should examine attestation measurement evidence enclave proofs. Students should test whether dirty page convergence permits live migration cutover. Students should sanity check escape blast radii shared kernel designs.

Students should apply these mechanisms to a multi tenant platform isolation review. They should separate kernel sharing risks from hypervisor boundary strengths. They should verify predictions against syscall surface inventories. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram namespace sets a container creates. They should calculate live migration transfer times from dirty rates bandwidth. Finally, they should explain why microVMs boot within milliseconds.

## Key ideas

- Hypervisors host guest kernels through VM exit handling.
- Nested paging walks guest host tables in hardware.
- Namespaces partition kernel views per container process.
- Cgroups account limit resources unified hierarchies.
- MicroVMs minimize devices for fast strong isolation.
