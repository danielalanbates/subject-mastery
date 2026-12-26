# Objects and Classes

In the early 1960s, at the Norwegian Computing Center in Oslo, Kristen Nygaard and Ole-Johan Dahl were writing programs that simulate systems made of many similar parts acting at the same time. Their second language, Simula 67, introduced two ideas that many programming languages of the mid-2020s still use: the class and the object. In 2001 the two shared the Turing Award, computing's best-known prize, for that work. The problem they faced is easy to state. Suppose a simulation tracks a hundred buses. If each bus's passenger count sits in one list, its capacity in another, and the functions that change them are scattered across the program, nothing stops one part of the program from putting ninety people on a bus built for forty. How can a program keep data together with the rules that govern it, and make many similar things without writing each one out?

The answer comes in two parts. An object is a bundle of data together with the functions that act on that data. The data items are called fields, and the functions are called methods. A bus object holds its own route, passenger count and capacity, and it offers methods such as board and alight. A class is the description from which objects are made: it says which fields every object of that kind has and which methods it offers. Making an object from a class is called creating an instance. Think of a printed form and the copies people fill in. The form says which boxes exist; each filled-in copy holds its own entries.

The bundle is useful because of a promise called encapsulation: code outside an object changes the object's data only by calling its methods. That gives every rule a single home. If the only way to add passengers is the board method, then the capacity rule lives in board, and no other part of the program can break it.

Here is a worked case, made up for the purpose. A class named bus has three fields, route, passengers and capacity, and two methods. Board takes a number of waiting people, lets on as many as fit, and reports how many are left behind. Alight takes a number of people and subtracts them, never going below zero.

Step one: create two objects from the class. Bus seven has route seven, capacity forty and no passengers. Bus twelve has route twelve, capacity sixty and no passengers.

Step two: ask bus seven to board thirty people. Thirty fit, so its passenger count becomes thirty. Ask bus twelve to board fifty; its count becomes fifty.

Step three: ask bus seven to board fifteen more. The method finds that thirty plus fifteen would be forty-five, more than forty. It lets on ten, reports five left behind, and the count becomes forty.

Step four: ask bus seven to let eight people alight. Its count becomes thirty-two.

Now a check. After all four steps, how many passengers does bus twelve hold? Answer before going on.

Fifty. Every action in steps three and four was addressed to bus seven, and each object keeps its own copy of the fields. A method always works on the particular object it was called on, which many languages refer to inside the method by a word such as this or self. The class wrote the rules once; the two objects carry separate data.

That points to the usual mistake: confusing the class with its objects. The class holds no passengers. It is a description, like the blank form, and changing one object does not change the class or any other object. The reverse error also happens: writing a separate, near-identical description for every bus, which throws away the reason classes exist. One class serves a hundred buses, and a fix to board reaches all of them at once.

Objects build on the last two lessons. The methods are ordinary functions, with parameters and return values; board takes a number of waiting people and returns how many were left behind. What is new is that each method also has the object's own fields to work with, so the caller does not have to pass them in. And the set of methods is the object's interface in the sense of the first module: other parts of the program rely on what board promises, not on how it counts. If the bus company later allows ten standing passengers above the seated capacity, only the board method changes, and every piece of code that calls it keeps working.

The same pattern fits anything a program must track many of: bank accounts, players in a game, files in a folder, orders in a shop. Each kind becomes a class, each individual thing an object, and each rule about what may change becomes a method. Simula's designers met this need in simulation, but it turned out to be a way of organizing almost any large program.

You can now read a class as a description of fields and methods, trace method calls on separate objects, and explain why routing every change through methods keeps an object's rules in one place.

## Key ideas

- An object bundles data, called fields, with the functions that act on it, called methods.
- A class describes which fields and methods its objects have, and each object made from it is an instance holding its own values.
- Encapsulation means outside code changes an object's data only through its methods, so each rule, such as a bus's capacity, lives in one place.
- When bus seven, with thirty of forty seats taken, is asked to board fifteen, its board method lets on ten and leaves five behind, while bus twelve keeps its own fifty.
- A class holds no data of its own objects, so changing one object leaves the class and every other object unchanged.
- Classes and objects came from Simula, designed by Dahl and Nygaard in Oslo in the 1960s for simulation.
