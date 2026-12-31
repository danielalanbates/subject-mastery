# Querying Data with SQL

In 1974 Donald Chamberlin and Raymond Boyce, working at IBM's San Jose laboratory on Edgar Codd's relational idea, described a language they called SEQUEL, short for structured English query language. Another company already held that name as a trademark, so it became SQL, now said either as sequel or letter by letter. It was standardized in the United States in 1986 and is still the common language of relational databases. The lesson on programming paradigms called database query languages declarative: you state the result you want and the system decides how to get it. What does such a request look like, and how does one short sentence filter, sort, combine and summarize thousands of rows?

A query in this language reads almost like English. In its simplest form it says: select these columns, from this table, where this condition holds. Later parts can add grouping and sorting. The query never says which rows to visit first or which index to use. A part of the database called the query planner works that out, and it can change its method as the data grows without anyone rewriting the query.

Here is the worked case, a made-up neighborhood tool library with two tables. The members table has a member number, a name and a neighborhood. There are four members: Ruth and Keiko from Eastside, and Tomas and Dev from Riverside. The loans table has a loan number, the borrower's member number, the tool and the days it was kept out. There are six loans. Ruth borrowed a drill for three days, a saw for twelve and a ladder for one. Keiko borrowed a ladder for nine days and a sander for eight. Tomas borrowed a drill for two. Dev has borrowed nothing yet.

Step one, filter. Ask for the loans where the days kept out are more than seven. The database tests each of the six rows against that condition and keeps three: the saw for twelve days, the ladder for nine and the sander for eight. Filtering never changes the table. It only decides which rows go into the answer.

Step two, sort. Add an instruction to order the result by days, largest first. The three rows come back as saw, ladder, sander. Without a sort instruction, the database promises no order at all, even if the rows happen to come out the same way every time you try.

Step three, combine. The loans table holds only member numbers, so to see names you join the two tables, asking for every pairing of a loan with a member where the loan's member number equals the member's number. This is the foreign key from the lesson on tables, put to work. The saw pairs with Ruth, and the ladder and the sander pair with Keiko.

Step four, summarize. Now group all six loans by member name, and for each group ask for a count of loans and a sum of days. Ruth has three loans totaling sixteen days. Keiko has two totaling seventeen. Tomas has one, of two days. Functions such as count, sum, average, smallest and largest that turn a group of rows into one value are called aggregates. Notice that Dev does not appear at all, because the join kept only members with a matching loan. A variant called an outer join keeps unmatched rows too, so Dev would appear with zero loans.

The usual mistake is to forget the matching condition in a join. If you ask for loans and members together without saying that the member numbers must agree, the database does exactly what you said: it pairs every loan with every member. Four members times six loans gives twenty-four rows. Group those by name and every member, Dev included, appears to have borrowed six tools for thirty-five days. The query runs without complaint and the answer is nonsense. A quick guard is to predict the row count before you run a join. Joining each loan to its one borrower can never produce more rows than there are loans.

Now a check. Using the same six loans, group by neighborhood instead of by member. How many loans and how many total days does each neighborhood have? Answer before going on.

Eastside covers Ruth and Keiko, so it has five loans and sixteen plus seventeen, thirty-three days. Riverside has Tomas's single loan of two days, because Dev has none. The question needed both tables, since neighborhoods live in members and days live in loans, so the join came first and the grouping second.

Why is the declarative style worth so much here? Because the same question can be answered in very different ways. To find one member's loans, the planner could scan every loan, which takes linear time. Or it could use an index on the member number, a balanced tree or hash table like those in the data structures module, and jump straight to the matching rows. For two joined tables it can choose which to read first and how to match them. A query written once keeps working, and usually keeps getting fast answers, as six loans grow to six million.

You can now read a query in plain words, predict which rows a filter keeps, see how a join follows a foreign key, compute grouped counts and sums by hand, and check a join's row count before trusting it.

## Key ideas

- SQL, developed at IBM from 1974 and standardized in 1986, is declarative: a query states the result wanted and the query planner chooses how to compute it.
- A filter keeps only the rows that meet a condition, and only an explicit sort instruction guarantees an order.
- A join pairs rows from two tables where a foreign key matches a primary key, and an outer join also keeps rows with no match.
- Grouping with aggregates such as count and sum gave Ruth three loans and sixteen days and Keiko two loans and seventeen days.
- Leaving out a join's matching condition pairs every row with every row, turning four members and six loans into twenty-four rows.
