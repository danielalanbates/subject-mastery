# Designing with Factors of Safety

United States airworthiness rules for airliners, in Title fourteen of the Code of Federal Regulations, part twenty-five, apply a factor of safety of just one point five to the largest loads an aircraft is expected to meet in service. A crane hook or an elevator cable typically carries a far larger factor. Why would the machine that carries hundreds of people through the sky get the smaller margin?

A factor of safety is the ratio of a part's capacity to the demand placed on it. It exists because every number in a design is uncertain. Material strength varies from piece to piece. Loads are estimates. Calculations simplify the real geometry. Parts wear, corrode and crack over time. The factor covers all of these at once. The right size for it depends on two questions: how much is uncertain, and how bad a failure would be. Airliners get a low factor because their loads are studied in great detail, their materials are tightly controlled, their structures are tested at full size, and they are inspected on a strict schedule. Weight matters enormously in flight, so every unneeded kilogram of margin costs fuel for decades. Lifting gear, by contrast, meets loads that are hard to predict, is sometimes misused, and can drop a load on people below, so its factors are larger.

The subtle point is that a factor of safety means little until you say what it is measured against. A factor taken on average strength hides the weak pieces. A factor taken on a low, rarely exceeded strength already accounts for the spread. Modern practice therefore uses a characteristic strength, often the value that only about one test in twenty falls below. For strengths that follow a normal, bell-shaped spread, that value is the mean minus about one point six four five standard deviations.

Here is the worked case, a made-up steel frame for rooftop equipment, held to a concrete roof by anchors. Each anchor must resist an expected wind uplift of eight thousand newtons. Five test anchors pulled out of concrete at eighteen, eighteen, twenty, twenty-two and twenty-two thousand newtons.

Step one, the average. The mean is twenty thousand newtons. Measured against the mean, the factor of safety is twenty divided by eight, or two and a half. That sounds comfortable.

Step two, the spread. The values sit two thousand newtons above or below the mean, or exactly on it. Squaring those deviations, adding them and dividing by one less than the number of tests gives four, so the standard deviation is two thousand newtons.

Step three, the characteristic strength. Twenty minus one point six four five times two gives about sixteen thousand seven hundred newtons. Against that value the factor is about two point one. That is the honest margin: even a weak anchor from this batch should still carry about twice the demand.

Step four, compare a second product with the same mean but a standard deviation of five thousand newtons. Its characteristic strength is about eleven thousand eight hundred newtons, and the factor drops to about one point five. Both anchors average twenty, but the inconsistent one is far less safe.

Step five, the cautions. Five tests are a small sample, and the true spread could be larger than five results suggest, so design standards apply larger statistical allowances to small samples. Concrete breaking out around an anchor is brittle and gives no warning, while a steel rod stretching first is ductile, so brittle failure modes deserve a larger margin. The demand itself should include load factors of the kind Types of Loads on Structures described. Real anchors and loads must be checked by a qualified engineer against the governing building code and the anchor maker's approved data.

Here is the usual mistake. People quote the factor of safety on the average strength and forget the spread. Two products with the same average and very different consistency look identical on that basis, yet one has nearly a third less true margin. A related mistake is to treat the margin as spare capacity for the user. The rated load is the limit, and the margin belongs to the uncertainties.

Now a check. A third anchor averages twenty-four thousand newtons with a standard deviation of four thousand. Is it safer than the first? Answer before going on. Slightly. Its characteristic strength is twenty-four minus one point six four five times four, about seventeen thousand four hundred newtons, giving a factor of about two point two against eight thousand, compared with about two point one for the first anchor. Its higher average is mostly eaten by its wider spread.

A factor of safety also guards only against the failure mode it was calculated for. An anchor with a large margin against pulling out can still fail by fatigue under repeated gusts, the mechanism traced in Root Cause and Failure Analysis. The statistics used here come from the same ideas as the Statistics lesson Measures of Spread and Standard Deviation.

You can now explain why margins differ between industries, compute a characteristic strength from test results, and judge a factor of safety by what it is measured against.

## Key ideas
- A factor of safety is capacity divided by demand, sized to how uncertain the design is and how serious a failure would be.
- United States airliner rules apply a factor of one point five to limit loads because loads, materials and inspection are tightly controlled.
- A characteristic strength, often the mean minus about one point six four five standard deviations, accounts for the weaker pieces in a batch.
- Two products with the same average strength can have very different true margins if their spreads differ.
- Brittle failure modes, small test samples and severe consequences all call for larger margins.
