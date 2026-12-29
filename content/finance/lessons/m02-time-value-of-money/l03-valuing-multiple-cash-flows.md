# Valuing Multiple Cash Flows

When an American multistate lottery advertises a jackpot, the headline figure is not a sum anyone receives on one day. It is the total of thirty yearly payments spread over twenty-nine years, each larger than the last. A winner can instead take a single cash payment now, and that cash option is far smaller than the headline. Is the lottery shortchanging its winners, or is the headline adding up numbers that should never be added? This lesson shows how to value a stream of payments, and the answer falls out along the way.

Calculating Future and Present Value found what one future payment is worth today: divide it by the growth factor, one plus the discount rate raised to the number of years. A stream of payments is just several single payments. Once each is discounted, all are measured in the same unit, today's dollars, so they can be added. The present value of a stream equals the sum of the present values of its payments, each discounted for its own wait. Adding the payments before discounting them is like adding dollars and euros without converting.

Here is a worked case. The figures are illustrations, not financial advice. A local engineering firm offers a science museum a naming sponsorship: five thousand dollars at the end of each year for four years. The firm will pay a single sum today instead if the museum prefers. The museum's board uses a discount rate of eight percent, the return its endowment expects on investments of similar risk. What single payment today is worth the same as the four payments?

Step one, the first payment. Five thousand dollars arriving in one year, divided by one point zero eight, is worth about four thousand six hundred thirty dollars today.

Step two, the second payment, discounted for two years, is worth about four thousand two hundred eighty-seven dollars.

Step three, the third payment, discounted for three years, is worth about three thousand nine hundred sixty-nine dollars.

Step four, the fourth payment, discounted for four years, is worth about three thousand six hundred seventy-five dollars.

Step five, add. The four present values sum to about sixteen thousand five hundred sixty-one dollars. Any single payment today above that is better for the museum than the stream, and any payment below it is worse. The undiscounted total, twenty thousand dollars, overstates the stream's worth by nearly three and a half thousand dollars.

A series of equal payments at equal intervals is called an annuity. Loan repayments, many pensions and the sponsorship are all annuities. Because each payment's present value is the one before it discounted once more, the present values form a geometric series, and Mathematics shows in Geometric Sequences and Series that such a series has a short sum. In words: the present value of an annuity equals the payment, times one minus one over the growth factor for the whole term, all divided by the rate. For the museum, one over the growth factor for four years at eight percent is about zero point seven three five. One minus that is about zero point two six five. Divided by zero point zero eight, that is about three point three one two, and five thousand times that is about sixteen thousand five hundred sixty-one dollars, as before. The shortcut saves work on a loan of three hundred sixty monthly payments, but adds nothing new.

Timing within each period matters too. The museum's payments arrive at the end of each year, which makes the stream an ordinary annuity. Rent and insurance premiums are usually paid at the start of each period, which makes them an annuity due.

Now your turn. Suppose the firm paid the four installments at the start of each year instead, so the first arrives today. What is the stream worth now, at the same eight percent? Answer before going on.

Every payment arrives one year sooner, so each present value is one point zero eight times larger, and so is the total. Sixteen thousand five hundred sixty-one dollars times one point zero eight is about seventeen thousand eight hundred eighty-five dollars. An annuity due is always worth one period's interest more than the same ordinary annuity.

Payments that differ from year to year, such as a business's forecast profits, have no shortcut. Each is discounted for its own year and the results are added, as in the five steps above. The rule that holds every case together is consistency: one discount rate that matches the risk of the payments, and every payment discounted for its own number of years.

Here is the usual mistake, the one the lottery headline invites: adding payments made at different dates as if they were the same money. The thirty lottery payments are worth the sum of their present values, and that is roughly what the cash option offers, because the lottery sets the annuity by what the cash would buy in safe investments at current rates. A larger headline does not mean a larger prize. It means a longer wait.

Valuing streams underlies much of what follows. A bond is a stream of interest payments with a final repayment, as Characteristics of Debt Securities will show, and Net Present Value Rule later uses the same addition to judge whether a project is worth its cost.

You can now value a stream by discounting each payment, use and check the annuity shortcut, value an annuity due, and explain why payments at different dates must be discounted before they are added.

## Key ideas

- The present value of a stream of payments equals the sum of each payment's present value, each discounted for its own wait.
- An annuity is a series of equal payments at equal intervals, and its present value equals the payment times one minus one over the growth factor for the whole term, divided by the rate.
- At eight percent, five thousand dollars at the end of each year for four years is worth about sixteen thousand five hundred sixty-one dollars today, not twenty thousand.
- An annuity due, paid at the start of each period, is worth one period's interest more than the same ordinary annuity.
- Payments made at different dates can be added only after they are discounted to the same date.
