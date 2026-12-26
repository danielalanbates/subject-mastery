# Inside the Processor

In May 2004 Intel cancelled two processors it had been developing as successors to its Pentium 4 line and said its future chips would carry two processing cores instead. For about thirty years, faster computers had largely meant faster clocks, and Intel's clock rates had climbed past three gigahertz. The cancelled designs were meant to go higher still, and heat was widely reported as the reason they stopped. What is a processor's clock, why couldn't it keep speeding up, and why are several cores the answer?

Start with the parts. The central processing unit, or CPU, is the part of a computer that carries out a program's instructions. A processing core has three main parts.

The arithmetic logic unit does the calculating. It is built from adder circuits like those of the previous lesson, plus circuits for comparison and for logic operations. Given two numbers and a signal saying which operation to perform, it produces a result, and also a few single-bit flags, such as whether the result was zero or negative.

The registers are a small set of storage cells inside the processor, each holding one number, often sixty-four bits long. There are only a few dozen at most. The arithmetic logic unit takes its inputs from registers and writes its results back to them, because they are the only storage fast enough to keep up. One special register keeps track of which instruction comes next, and the next lesson follows it.

The control unit directs everything else. It reads each instruction, works out what it requires, and sends signals that open the right paths: which registers feed the arithmetic logic unit, which operation it performs, where the result goes, and whether memory is read or written.

Coordinating all this is the clock, a signal that ticks at a steady rate. On each tick, results that have settled are captured in registers, and the next step begins. A clock rate of four gigahertz means four billion ticks a second, so each tick lasts a quarter of a billionth of a second, a quarter of a nanosecond. Within that time every signal involved in a step must pass through its gates and settle. The clock rate is therefore limited by the slowest path any step can take.

Why not simply tick faster? A chip uses energy every time a transistor switches, so heat rises with the clock rate. Worse, running faster reliably requires a higher voltage, and the energy of each switching event grows with the square of the voltage. Together these make heat climb much faster than speed. By the mid-2000s chips were producing about as much heat as their small area could shed, and clock rates have stayed within a few gigahertz since.

The industry's answer was to spend the growing count of transistors differently: build several complete cores on one chip, each with its own arithmetic logic unit, registers and control unit, all running at a moderate clock. Two cores at a modest rate can do more work than one core pushed to its heat limit, but only if the work can be divided.

Here is the worked case, which shows the catch. A job takes one hundred seconds on one core. Ninety percent of it can be split among cores; the other ten percent must run step by step, perhaps because each step needs the result of the one before.

Step one: the part that cannot be split always takes ten seconds.

Step two: on four cores, the splittable ninety seconds become twenty-two and a half. The total is thirty-two and a half seconds, a speed-up of a little more than three, not four.

Step three: on sixteen cores, the splittable part takes about five and a half seconds, so the total is about fifteen and a half, a speed-up of about six point four.

Step four: with unlimited cores the splittable part shrinks toward nothing, but the total can never drop below ten seconds. The speed-up can never pass ten.

This limit is called Amdahl's law, after the computer architect Gene Amdahl, who argued it in 1967. The part of a job that cannot be divided ends up setting the pace.

Your turn. If only half of a job can be split, what is the greatest speed-up any number of cores can give? Answer before going on.

The answer is two. The undividable half takes half the original time however many cores share the rest, so the job can at best finish in half the time.

The usual mistake is to compare processors by gigahertz alone. The clock rate says how often a core ticks, not how much it does per tick. Later designs finish more instructions per tick, partly by working on several at once, so a modern core at three gigahertz can easily outrun an older one with a higher clock rate. Speed depends on the clock rate, the work done per tick, the number of cores, and how well the program uses them.

You can now name the parts of a processor and what each does, explain what a clock rate means and why it stopped rising, and estimate what extra cores can and cannot gain.

## Key ideas

- A processor core has an arithmetic logic unit that calculates, registers that hold the numbers being worked on, and a control unit that directs each step.
- The clock sets the pace, so four gigahertz means four billion ticks a second, each a quarter of a nanosecond long.
- Clock rates stopped climbing in the mid-2000s because heat rises much faster than speed, so makers put several cores on one chip instead.
- If ninety percent of a job can be split, four cores give a speed-up of only about three, and no number of cores can give more than ten.
- Amdahl's law says that the part of a job that cannot be divided limits the gain from adding cores.
- Clock rate alone does not measure speed, because the work done per tick differs between designs.
