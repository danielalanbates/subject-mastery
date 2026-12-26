# Combinations

The odds of winning the Powerball jackpot, a multistate American lottery, are one in 292,201,338. That figure is not an estimate. Under the rules in use since 2015, a ticket picks five different white balls from sixty-nine and one red ball from twenty-six, and the order of the white balls does not matter. Everything in the figure comes from counting selections, and this lesson takes that counting further than the first look at it.

The lesson on counting, permutations and combinations defined the combination. A combination is a selection where order does not matter, and the number of ways to choose k objects from n, spoken "n choose k", is the number of ordered arrangements divided by k factorial. The division works because each unordered selection of k objects appears in k factorial different orders. In factorials, n choose k is n factorial over the product of k factorial and the quantity n minus k, factorial.

For computing by ear, never multiply out the big factorials. Most of each one cancels. Sixty-nine choose five is sixty-nine times sixty-eight times sixty-seven times sixty-six times sixty-five, five factors in all, divided by five factorial, which is one hundred twenty. That works out to 11,238,513 ways to choose the white balls. The red ball is a second stage with twenty-six choices, and by the product rule the ticket count is 11,238,513 times twenty-six, which is 292,201,338. One ticket matches exactly one of them.

Real selections usually come with conditions, and conditions are where counts go wrong. Here is the worked case. A club has four seniors and three juniors, seven members in all. How many three-person committees include at least one junior? Step one: count all committees with no condition. Seven choose three is seven times six times five over six, which is thirty-five. Step two: count the committees that break the condition, those with no junior at all. They use only seniors, so there are four choose three, which is four. Step three: subtract. Thirty-five minus four is thirty-one committees with at least one junior. Step four: check by cases. A committee has exactly one, two or three juniors, and these cases share nothing. Exactly one junior means one of three juniors and two of four seniors: three times six, which is eighteen. Exactly two juniors means three choose two juniors times four seniors: three times four, which is twelve. All three juniors is one committee. Eighteen plus twelve plus one is thirty-one. Step five: the two methods agree, so the answer is thirty-one.

The usual mistake looks quicker. Choose one junior to guarantee the condition, three ways, then fill the other two seats from the remaining six members, which is six choose two, or fifteen. Three times fifteen is forty-five, far more than thirty-one. The error is double counting. Take the committee with juniors Ruth and Sam and one senior. It is counted once with Ruth as the guaranteed junior and Sam as a filler, and again with the roles swapped. The guaranteed junior is an ordering the committee does not have. When a condition says "at least one", subtract the committees with none, or split into exact cases.

Now a property every combination has. Seven choose three is thirty-five, and seven choose four is also thirty-five. That is no coincidence. Every way of choosing three members for the committee is also a way of choosing the four members left off it. Pair each committee with its leftover group. Different committees have different leftover groups, and every group of four is the leftover of exactly one committee. That pairing is a bijection, from the lesson on functions in depth, so the two sets of selections have the same size. In general, n choose k equals n choose the quantity n minus k. Choosing what to keep is the same as choosing what to leave out.

The argument is a combinatorial proof. It shows two counts are equal by showing they count the same thing, or by pairing their objects, with no algebra at all. The factorial formula agrees, since swapping k and n minus k only swaps the two factorials in the denominator. But the pairing explains why. Symmetry also saves work. Sixty-nine choose sixty-four looks enormous, yet it is sixty-nine choose five, the same 11,238,513 as the white balls. Always compute with the smaller of k and n minus k.

Your turn. A pizza shop offers eight toppings. How many different pizzas have exactly six different toppings? Answer before going on.

Choosing six toppings to put on is the same as choosing the two to leave off, so eight choose six equals eight choose two. That is eight times seven over two, which is twenty-eight pizzas. Computing eight choose six directly gives the same answer with far more cancelling.

You can now compute combinations by cancelling before multiplying, count selections under an "at least" condition by subtraction or by exact cases, avoid the guaranteed-member trap, and prove the symmetry of combinations by pairing.

## Key ideas

- The number of ways to choose k objects from n is n factorial over k factorial times the quantity n minus k, factorial, and should be computed by cancelling before multiplying.
- A Powerball ticket chooses five of sixty-nine white balls and one of twenty-six red balls, so there are 11,238,513 times twenty-six, or 292,201,338, tickets.
- From four seniors and three juniors, thirty-one three-person committees include at least one junior, found as thirty-five minus four.
- Guaranteeing a member and then filling the rest double counts, giving forty-five instead of thirty-one.
- n choose k equals n choose the quantity n minus k, because each selection pairs with the leftover objects, a combinatorial proof by bijection.
