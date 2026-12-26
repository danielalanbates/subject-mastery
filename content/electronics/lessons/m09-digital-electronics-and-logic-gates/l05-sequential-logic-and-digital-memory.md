# Sequential Logic and Digital Memory

Every circuit in the last four lessons forgets. An adder shows the right sum only while its inputs are held, and the answer vanishes the moment they change. Yet a pocket calculator remembers the first number while you type the second. Connect the output of a gate back to an input, though, and something new appears. How can a loop of two ordinary gates remember which of two buttons was pressed last, long after both are released?

The ingredient is feedback, but of the opposite kind from the op-amp module. There, negative feedback pulled the output toward a balance point. Here, positive feedback pushes a circuit away from the middle and holds it hard against one extreme or the other. A circuit with two such stable states can store one bit.

Build it from two Nor gates, each with two inputs. Connect the output of the first gate to one input of the second, and the output of the second to one input of the first. The free input of the first gate is called reset, the free input of the second is called set, and the output of the first gate is the stored bit. Recall the Nor rule: any input at one forces the output to zero, and only two zeros give a one.

Walk through it, starting from a stored zero with both buttons released. Step one: press set, making it one. The second gate now has a one on an input, so its output falls to zero. Step two: that zero feeds back to the first gate, whose inputs are now reset at zero and the returned zero, so the stored bit rises to one. Step three: that one feeds back to the second gate and holds its output at zero by itself. Step four: release set. The second gate still sees the one coming back from the first, so nothing changes. The circuit holds a one with no input asking it to.

This circuit is called a set-reset latch. A latch is any circuit that holds a value through feedback. Pressing set and reset together is not allowed: both outputs are forced to zero, and if both are released at the same moment, the circuit may land in either state.

Now a check. The latch holds a one. Someone presses reset briefly and releases it. What is stored? Answer before going on. Reset is one, so the first gate's output falls to zero. That zero reaches the second gate, which now sees two zeros and outputs one. That one feeds back to the first gate and holds it at zero after reset is released. The latch now stores a zero, by the mirror image of the same steps.

A set-reset latch has a practical job. The metal contacts of a push button bounce, striking and parting several times within a few thousandths of a second, so a counter wired straight to a button may count three presses for one. A button that touches one contact when pressed and another when released, wired to set and reset, cures this. The first touch flips the latch, and the bounces that follow only repeat a command it has already obeyed.

Most digital memory uses one data input and a control signal instead of separate set and reset lines. A data latch copies its data input to its output while an enable signal is one, and freezes the last value when enable falls to zero. The edge-triggered flip-flop is stricter. It ignores its data input except at the instant a control signal called the clock rises from zero to one. At that edge it captures the data, and until the next rising edge the stored bit cannot change, whatever the data input does.

The usual mistake is to treat these two as the same. A data latch is transparent: while enabled, every wiggle at its input passes straight through. A flip-flop takes one snapshot per clock edge. Suppose the data input of a flip-flop rises to one just after a rising edge and falls back to zero just before the next. The flip-flop never stores that one, while a data latch enabled during that time would have passed it straight through.

The clock is a steady square wave, and every flip-flop in a processor captures its input on the same edge. Between edges, combinational logic such as adders has time to settle and any brief flickers die out. At three gigahertz, three billion edges a second, the logic between flip-flops must settle in about a third of a billionth of a second. Groups of flip-flops make larger parts. Eight sharing a clock form a register that holds a byte. Four wired so that each one flips when the one before it falls from one to zero make a counter that runs from zero to fifteen and starts again.

Memory chips use the same principles with smaller cells. Static memory stores each bit in a tiny cross-coupled latch of about six transistors and keeps it as long as power is applied. Dynamic memory stores each bit as charge on a tiny capacitor behind one transistor. That packs far more bits onto a chip, but the charge leaks away, so every bit must be read and rewritten every few hundredths of a second. Both kinds lose their contents when the power goes off.

You can now explain how positive feedback lets two gates store a bit, trace a set-reset latch through set and reset, and tell a transparent latch from an edge-triggered flip-flop.

## Key ideas

- Sequential logic depends on past inputs as well as present ones, and positive feedback around gates creates two stable states that store a bit.
- In a set-reset latch of two cross-coupled Nor gates, a pulse on set stores a one, a pulse on reset stores a zero, and with both released the latch holds its state.
- A data latch is transparent while enabled, but an edge-triggered flip-flop captures its input only at the rising edge of the clock.
- Groups of flip-flops sharing a clock form registers and counters, and the clock period must allow the logic between them to settle.
- Static memory holds each bit in a small latch, while dynamic memory holds it as charge on a capacitor that must be refreshed.
