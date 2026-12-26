# Operating Systems

In November 1961 a group at the Massachusetts Institute of Technology led by Fernando Corbató demonstrated the Compatible Time-Sharing System. Until then, using a large computer usually meant handing a deck of punched cards to an operator and waiting hours for printed results, because the machine ran one job at a time. Corbató's system let several people at typewriter terminals use one computer at once, each seeming to have it alone. The program that made this possible was an early operating system. How can one processor serve many programs, and what else must such a program manage?

An operating system is the program that controls the hardware and shares it among other programs. Its central part, the kernel, starts when the machine boots and stays in charge. It shares out processor time, memory, storage and devices, and it gives people a way to direct it all.

First, time. A processor core runs one stream of instructions at a time, so the kernel gives each running program, called a process, a short turn, a time slice, and then switches to another. Each switch saves the outgoing process's registers, including its program counter, and restores those of the next, so each process resumes exactly where it stopped. But how does the kernel get control back from a program that never offers it? A hardware timer interrupts the processor at regular intervals and forces a jump into the kernel, which then decides who runs next. Without that timer, one runaway program could keep the processor forever.

Here is the worked case, with made-up numbers and the cost of switching ignored. Three programs arrive together. Program P needs twenty-five milliseconds of processor time, program Q needs ten, and program R needs forty. The kernel gives turns in order, ten milliseconds each.

Step one: P runs from zero to ten milliseconds, leaving fifteen. Q runs from ten to twenty and finishes at twenty.

Step two: R runs from twenty to thirty, leaving thirty. P runs from thirty to forty, leaving five.

Step three: R runs from forty to fifty, leaving twenty. P needs only five more milliseconds and finishes at fifty-five.

Step four: R runs alone from fifty-five to seventy-five, and finishes.

The short job, Q, finished at twenty milliseconds, long before the others. Short slices let quick, interactive work, such as answering a keystroke, get through promptly even while a long job runs. Real systems use slices of a few milliseconds to a few tens of milliseconds, and switch so often that everything seems to run at once.

Your turn. Suppose the slice were fifty milliseconds instead, so each program runs until it finishes. When does Q finish? Answer before going on.

P runs first and finishes at twenty-five, so Q runs from twenty-five to thirty-five. Q finishes at thirty-five instead of twenty. Long slices waste less time on switching but make short jobs wait. Every switch costs a little time to save and restore registers, so slices cannot be made as short as we like.

Second, memory. The kernel gives each process its own range of addresses, called virtual memory, and the hardware translates those addresses into real locations in main memory. Two programs can each use the same address number without colliding, and neither can read or overwrite the other's data, because its addresses lead only to its own part of memory. When main memory runs short, the kernel can move little-used parts of a process out to storage and bring them back when they are needed.

To keep these protections in place, the processor itself has two modes. In kernel mode, code may do anything. Ordinary programs run in user mode, where instructions that touch devices or change memory settings are refused. To read a file or send data over a network, a program makes a system call, a request that switches the processor into kernel mode at a fixed entry point, where the kernel checks the request and carries it out.

Third, files. A disk offers only numbered blocks. The kernel's file system turns them into named files in folders, keeps track of which blocks belong to which file, and records who may read or change each one. Deleting a file often just marks its blocks as free, which is why deleted data can sometimes be recovered.

Fourth, devices. Every keyboard, screen, network card and printer works differently. A device driver is a piece of software, usually supplied by the device's maker, that translates the kernel's standard requests into that device's own commands, so programs can print or save without knowing the hardware.

Finally, the operating system provides the interface people use: a graphical desktop with windows and icons, a touch screen, or a text command line.

The usual mistake is to think the operating system is that interface. The desktop or home screen is only one program running on top of the kernel. It can be replaced, or can crash and restart, while the kernel goes on doing everything else.

You can now explain how an operating system shares the processor with time slices and timer interrupts, keeps programs apart in memory, turns disk blocks into files, drives devices, and presents an interface.

## Key ideas

- An operating system's kernel controls the hardware and shares processor time, memory, storage and devices among programs.
- A hardware timer interrupt returns control to the kernel, which switches processes by saving and restoring their registers.
- With ten-millisecond slices, jobs needing twenty-five, ten and forty milliseconds finish at fifty-five, twenty and seventy-five, so the short job finishes first.
- Virtual memory gives each process its own addresses, so programs cannot read or overwrite one another's data.
- Programs run in user mode and ask the kernel for protected services through system calls, while file systems and device drivers hide the details of disks and devices.
- The desktop or command line is only the interface, one program running on top of the kernel.
