# The Fetch-Decode-Execute Cycle

On 30 June 1945, John von Neumann dated a document he called a first draft of a report on a computer then being planned at the University of Pennsylvania. Herman Goldstine circulated it with only von Neumann's name on it. J. Presper Eckert and John Mauchly, who were building the Pennsylvania machine unveiled in 1946 and had discussed related ideas earlier, felt their part had been erased, and historians still argue over how much of the design was whose. The central idea is not in dispute: the machine's memory would hold its instructions as well as its numbers. Why does that matter, and how does a processor actually use instructions it finds in memory?

Start with what an instruction is. A processor understands a small set of operations, such as load a number from memory into a register, add, store a register's contents in memory, and jump to a different instruction. Each instruction is encoded as a number. Some of its bits name the operation and are called the operation code; the rest say what to operate on, such as a register or a memory address. These numbers are machine instructions, and a program, as the processor sees it, is a list of them.

The stored-program idea is that these instruction numbers sit in the same memory as the data, in numbered cells whose numbers are called addresses. The Pennsylvania machine had to be rewired for each new problem, which could take days. With stored programs, a new program is just new numbers loaded into memory. And because instructions are data, one program can read, create or translate another, which is what makes compilers and operating systems possible. Turing's universal machine of 1936 already had this shape on paper: the description of the machine it imitated sat on the same tape as the data.

The processor runs a program by repeating three steps. Fetch: read the instruction at the address held in the program counter, the register that keeps the place, and move the counter on to the next instruction. Decode: the control unit splits the instruction into its operation code and its operand and sets up the paths it needs. Execute: carry it out, in the arithmetic logic unit or by reading or writing memory. Then fetch again.

Here is the worked case, on a tiny made-up machine. It has sixteen memory cells, numbered zero to fifteen, and every instruction is eight bits long. The first four bits are the operation code and the last four bits are an address. Code one means load the number at that address into the accumulator, the machine's single working register. Code two means add the number at that address to the accumulator. Code three means store the accumulator at that address. Code zero means halt.

Memory holds twenty-two in cell zero, thirty-nine in cell one, fifty-six in cell two, zero in cell three, thirty-seven in cell six and five in cell seven. The program counter starts at zero.

Step one: fetch cell zero, which holds twenty-two, or zero, zero, zero, one, zero, one, one, zero. The counter becomes one. Decode: the operation code zero, zero, zero, one means load, and the address zero, one, one, zero is six. Execute: the accumulator now holds thirty-seven.

Step two: fetch cell one, thirty-nine, which is zero, zero, one, zero, zero, one, one, one. The counter becomes two. Decode: add, address seven. Execute: thirty-seven plus five puts forty-two in the accumulator.

Step three: fetch cell two, fifty-six, which is zero, zero, one, one, one, zero, zero, zero. The counter becomes three. Decode: store, address eight. Execute: cell eight now holds forty-two.

Step four: fetch cell three, which holds zero. Decode: halt. The machine stops.

In four cycles the program has added two numbers from memory and saved the result. A jump instruction would put a new address into the program counter instead of letting it count up, and that is how real programs repeat steps and choose between paths.

Your turn. Cell six holds thirty-seven, which we treated as data. Suppose a mistake sent the program counter to cell six. What would the processor do? Answer before going on.

Thirty-seven is zero, zero, one, zero, zero, one, zero, one. The processor would decode it as operation code two, add, with address five, and add whatever is in cell five to the accumulator. Nothing in the cell marks it as data.

That is the usual mistake: believing the processor knows which memory holds instructions and which holds data. It does not. A number is an instruction only because the program counter pointed at it. This is the power of the stored-program design and also a danger. An attacker who can slip numbers into memory and steer the counter to them can make a machine run instructions it was never meant to run, a threat the security module returns to.

Real processors add a great deal to this picture. They fetch one instruction while decoding the one before and executing the one before that, a technique called pipelining, and they run billions of cycles a second. But every instruction still passes through fetch, decode and execute.

You can now describe the cycle step by step, encode and decode a simple machine instruction, and explain why storing programs as data made computers flexible.

## Key ideas

- A processor runs a program by fetching the instruction the program counter points to, decoding it into an operation and an operand, and executing it, over and over.
- Machine instructions are numbers whose bits give an operation code and what to operate on, such as a register or a memory address.
- The stored-program idea, set out in von Neumann's draft report of June 1945, keeps instructions and data in the same memory.
- On the made-up machine, twenty-two decodes as load from cell six and thirty-nine as add from cell seven, so the program stores forty-two in cell eight.
- A processor cannot tell instructions from data, so a number is an instruction only because the program counter reaches it.
- Storing programs as data lets one program load, write or translate another, which made compilers and operating systems possible.
