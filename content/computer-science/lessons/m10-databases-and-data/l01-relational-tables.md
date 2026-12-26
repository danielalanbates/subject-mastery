# Relational Tables and Schemas

In June 1970 Edgar Codd, a researcher at IBM's laboratory in San Jose, California, published a paper called A Relational Model of Data for Large Shared Data Banks. At the time, a program that read a company's records had to know how they were laid out in storage and follow links from one record to the next. Change the layout and the programs broke. Codd proposed that people should see data only as tables and ask for what they want, leaving storage to the system. He received the Turing Award in 1981, and databases built on his idea still hold much of the world's business data. Why does it help to keep data in many small tables linked together, rather than in one big sheet?

First, the words. A relational database stores data in tables, which Codd called relations. Each row holds one thing, such as one student or one lesson. Each column holds one kind of fact about every row, such as a name or a date. The schema is the database's declared design: which tables exist, what columns each has, what type of value each column may hold, and how the tables connect. The database enforces it.

Here is the worked case, a made-up music school that keeps its bookings in one spreadsheet. Each row is a lesson, with the date, the student's name and phone number, the teacher's name and the teacher's room. Teacher Okafor, in room twelve, appears in three of the six rows. That sheet hides three traps.

Step one: an update goes wrong. Okafor moves to room fourteen, and a clerk changes two of the three rows. Now the sheet says Okafor is in two rooms at once, and nothing tells you which is true. The fact was stored three times, so it could disagree with itself.

Step two: an insertion is impossible. The school hires a new teacher, Lindqvist, in room nine. Lindqvist has no lessons yet, and every row in the sheet is a lesson, so there is nowhere to record the new teacher without inventing a fake booking.

Step three: a deletion destroys too much. A student who had one lesson cancels it. Deleting that row also deletes the only record of the student's phone number.

Step four: split the sheet so that each fact lives in one place. A teachers table has a row for each teacher: an identification number, a name and a room. A students table has a row for each student: a number, a name and a phone. A lessons table has a row for each lesson: a number, a date, a student number and a teacher number. Now Okafor's room is written once, so changing it once changes it everywhere. Lindqvist gets a row in the teachers table with no lessons needed. Cancelling a lesson removes one lessons row and leaves the student alone.

Keys hold the split tables together. A primary key is a column whose value picks out exactly one row of its table, like the teacher number. It must be unique, it must never be missing, and it should never change. A foreign key is a column in one table that holds primary key values from another, like the teacher number inside each lesson. The database can also check every link: if someone tries to book a lesson with teacher number nine and no teacher nine exists, it refuses. This guarantee is called referential integrity. Organizing tables so that each fact is stored once, with the thing it describes, is called normalization.

The usual mistake is to use a name as the key. It looks natural, but names are neither unique nor permanent. The school in fact has two students called Sam Lee. With names as keys, a lesson booked for Sam Lee could belong to either one, and if a student changes their name, every lesson that mentions it must change too, which brings back the update trap from step one. A made-up number carries no meaning, so it never needs to change, and the database can guarantee that no two rows share one.

Normalization is not mainly about saving space. The split version of this small school actually has more cells than the single sheet, because each lesson now carries two numbers. The gain is that the data cannot contradict itself.

Now a check. The school wants to record which instrument each teacher teaches, and each teacher teaches exactly one. Which table gets the new column? And what changes if some teachers teach several instruments? Answer before going on.

The instrument is a fact about a teacher, so it goes in the teachers table, one value per teacher row. If a teacher can teach several, a single column would force you to cram a list into one cell or repeat the teacher's row, and both bring back the old traps. Instead, add a fourth table whose rows each pair one teacher number with one instrument. Okafor teaching piano and violin becomes two short rows. Tables like this, made of two foreign keys, are how relational databases record many-to-many connections.

Keys connect back to earlier modules. Looking up a row by its primary key is fast because databases build an index on it, usually a balanced tree like those in the data structures module, or a hash table. You can now take a messy sheet, spot where one fact is stored more than once, split it into tables linked by primary and foreign keys, and explain what each split prevents.

## Key ideas

- A relational database stores data in tables whose rows are individual things and whose columns are kinds of facts, and its schema declares the tables, columns, types and links in advance.
- Storing one fact in several rows causes update, insertion and deletion anomalies, such as a teacher listed in two rooms at once.
- A primary key uniquely and permanently identifies each row, and a foreign key holds another table's primary key to link the two.
- Names make poor keys because they repeat and change, which is why databases use made-up identification numbers.
- Normalization stores each fact once with the thing it describes, and many-to-many links get their own table of paired keys.
- The database enforces referential integrity by refusing any foreign key value that matches no existing row.
