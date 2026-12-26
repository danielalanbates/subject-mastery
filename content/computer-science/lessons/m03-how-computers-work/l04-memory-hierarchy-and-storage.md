# The Memory Hierarchy and Storage

Grace Hopper, the programming pioneer, liked to hand audiences pieces of wire just under thirty centimeters long, about eleven point eight inches. Each was as long as the distance light travels in a billionth of a second, a nanosecond, and she used them to show why sending a signal over any distance takes time. A processor that ticks several times every nanosecond feels that limit. Memory chips a few centimeters away cannot answer within one tick, and a disk is enormously farther away in time. Why, then, is a computer's memory not one big, fast store, and how does it come close to acting like one?

Start with the levels, from the processor outward.

Registers, inside the core, answer within a single tick, but there are only a few dozen of them. Next comes cache: small, fast memory on the processor chip that keeps copies of recently used data from main memory. A modern chip has several levels of cache, from tens of kilobytes per core that answer in about a nanosecond to tens of megabytes shared among cores that take several times longer. Then comes main memory, typically several to tens of gigabytes on separate chips, taking on the order of a hundred nanoseconds. Main memory stores each bit as charge in a tiny capacitor that leaks, so it must be refreshed constantly. Registers, cache and main memory are all volatile: they lose everything when power is cut.

Last comes storage, which is nonvolatile, keeping data without power. A solid-state drive answers in tens of microseconds, hundreds of times slower than main memory. A hard disk drive takes several milliseconds, tens of thousands of times slower than main memory. Moving down the hierarchy, each level is larger and cheaper per byte but slower. Moving up, each level is faster but costlier and smaller.

How do the two kinds of storage hold data? A hard disk stores bits as tiny regions of a magnetic coating, magnetized one way or the other, on platters spinning thousands of times a minute. A head on a moving arm floats just above the surface to read and write them. To reach data, the arm must swing to the right track and then wait for the right spot to come around. At seven thousand two hundred turns a minute, one turn takes about eight and a third milliseconds, so the wait averages about four milliseconds before the arm's own travel is added. A solid-state drive has no moving parts. It stores bits as electric charge trapped in the cells of flash memory, and it reaches any cell electronically. Each cell wears out after a limited number of rewrites, so the drive spreads its writes evenly across all its cells.

Why does a hierarchy work at all? Because programs are predictable in a particular way, called locality. Data used once is likely to be used again soon, as when a loop touches the same counter a million times. Data stored near something just used is likely to be used next, as when a program reads a list from start to end. So the hardware keeps recently used data in cache, and it fetches a whole block of neighboring bytes at once. When the data the processor wants is already in cache, that is a hit. When it is not, that is a miss, and the processor must wait for main memory.

Here is the worked case. Suppose a cache answers in one nanosecond, and a miss adds a further one hundred nanoseconds to reach main memory.

Step one: at a hit rate of ninety-five percent, every access costs the one nanosecond of checking the cache, and five percent of accesses add one hundred more. Five percent of one hundred is five, so the average is six nanoseconds.

Step two: at a hit rate of ninety-nine percent, one percent of one hundred adds one, so the average is two nanoseconds.

Step three: compare. Raising the hit rate by just four points makes the average three times faster. The misses dominate, which is why so much engineering goes into keeping the right data in cache.

Your turn. With the same speeds, what is the average access time at a hit rate of ninety percent? Answer before going on.

Ten percent of one hundred is ten, plus the one nanosecond for the cache, so eleven nanoseconds, nearly twice as slow as at ninety-five percent.

The usual mistake is to confuse memory with storage. When a phone is sold with two hundred fifty-six gigabytes, that number is storage, the nonvolatile drive that keeps photos and apps. Its main memory is far smaller, typically eight to twelve gigabytes as of the mid-2020s, and it holds only what is running now. Running out of storage means no room for files. Running short of main memory means programs slow down or are closed, a problem the operating system manages, as the next lesson explains.

When you open a program, its instructions and data are copied from storage into main memory, and from there pieces flow into cache and registers as the processor needs them. The hierarchy lets a computer offer the size of its largest level at close to the speed of its fastest.

You can now rank the levels by speed, size, cost and volatility, explain how hard drives and solid-state drives store bits, and compute an average access time from a hit rate.

## Key ideas

- The memory hierarchy runs from registers and cache through main memory to storage, each level larger and cheaper per byte but slower than the one above it.
- Registers, cache and main memory are volatile and lose their contents without power, while solid-state drives and hard disks keep their data.
- A hard disk stores bits magnetically on spinning platters and must wait for the arm and the platter, while a solid-state drive stores charge in flash cells with no moving parts.
- Caches work because of locality: programs tend to reuse recent data and to use data stored near it.
- With a one-nanosecond cache and a hundred-nanosecond miss penalty, hit rates of ninety-five and ninety-nine percent give average access times of six and two nanoseconds.
- Memory and storage are different, so a phone's two hundred fifty-six gigabytes is storage, not main memory.
