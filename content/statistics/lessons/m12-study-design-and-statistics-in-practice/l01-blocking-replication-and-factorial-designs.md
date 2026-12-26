# Blocking, Replication, and Factorial Designs

In 1926 Ronald Fisher, then the statistician at the Rothamsted agricultural research station in England, attacked a rule that most scientists took for common sense: ask nature one question at a time. In a paper on the arrangement of field experiments he called that view wholly mistaken, and argued that nature answers best a carefully planned questionnaire. Fisher also promoted eugenics. His case rested on three ideas, gathered in his 1935 book The Design of Experiments: replication, blocking and factorial design. Why should asking several questions at once give clearer answers?

Start with replication, which means applying each treatment to several independent experimental units, the things that receive a treatment. Replication does two jobs. It lets the scatter among units given the same treatment measure chance variation, the within-group variation that module nine's analysis of variance needs. And it shrinks the standard error of each treatment mean, by the square root of the number of units, so real differences stand out from that scatter.

Next comes blocking. A block is a group of units that are alike in some way that affects the outcome but is not under study, such as plots in one corner of a field or samples processed on one day. The experimenter randomizes treatments within each block, so every comparison is made between similar units. Differences between blocks then drop out of the comparisons instead of swelling the error. The matched pairs of module seven were the smallest possible blocks: two units, one per treatment.

Finally, a factorial design runs every combination of the levels of every factor. That is where Fisher's questionnaire pays off, as a worked case with made-up numbers shows.

Step one: the design. An engineer studies the strength of concrete slabs, measured in megapascals. One factor is a hardening additive, used or not. The other is curing temperature, cool or warm. That makes four combinations. The engineer makes two slabs of each, eight in all, mixing on two days. Each day is a block: it produces one slab of every combination, in random order.

Step two: the results. Averaged over the two days, the cool slabs without additive reach thirty megapascals and the cool slabs with it reach thirty-four. The warm slabs without additive reach thirty-six, and the warm slabs with it reach forty-eight.

Step three: the additive's main effect. Compare all four slabs with additive against all four without. With additive, the average of thirty-four and forty-eight is forty-one; without, the average of thirty and thirty-six is thirty-three. The main effect is eight megapascals.

Step four: the temperature's main effect. The warm slabs average forty-two and the cool slabs thirty-two, a main effect of ten. Notice that every slab served in both comparisons. Each main effect rests on four slabs against four, though only two slabs share any one combination.

Step five: the interaction. When cool, the additive adds four megapascals; when warm, it adds twelve. The additive's benefit is eight megapascals larger in warm curing. That is an interaction, as module nine defined it: the effect of one factor depends on the level of the other.

Step six: the one-question-at-a-time rival. Suppose instead the engineer tested the additive in cool curing, finding a gain of four, and then tested warm curing without additive, finding a gain of six. Adding the two gains predicts forty for warm slabs with additive. The truth is forty-eight. The one-at-a-time plan missed the best combination's real strength and could not even detect the interaction.

And the blocks? If the cement delivered on the second day was weaker, every slab that day lost strength alike. Because each day held all four combinations, that loss cancels from every comparison above.

The usual mistake is pseudoreplication, a term the ecologist Stuart Hurlbert introduced in 1984. It means treating repeated measurements as if they were independent units. Testing one slab five times is not five replicates; it measures the testing machine's precision, not slab-to-slab variation. Ten fish in one tank given a new feed are not ten replicates of the feed, because anything odd about that tank affects all ten. The unit of replication is the unit to which the treatment was independently assigned. Count those, or the standard errors will be too small and the p-values too optimistic.

Your turn. Suppose the four combination averages had instead been thirty for cool without additive, thirty-four for cool with it, thirty-six for warm without it and forty for warm with it. Is there an interaction, and would the one-at-a-time plan have predicted the best combination correctly? Answer before going on.

There is no interaction. The additive adds four megapascals at both temperatures, and warm curing adds six whether or not the additive is used. The one-at-a-time prediction of thirty plus four plus six, forty, is exactly right. The factorial design still wins, because each main effect rests on four slabs against four from the same eight slabs. With no interaction, a factorial costs nothing; with one, it is the only plan that sees it.

The number of combinations grows quickly. Three factors at two levels need eight, and six factors need sixty-four. Experimenters then run a carefully chosen fraction of the combinations, a fractional factorial design, accepting that some interactions can no longer be told apart.

You can now explain what replication, blocking and factorial design each contribute, find main effects and an interaction from four combination averages, and spot pseudoreplication.

## Key ideas

- Replication applies each treatment to several independent units, which measures chance variation and shrinks each treatment mean's standard error by the square root of the number of units.
- Blocking groups similar units and randomizes treatments within each block, so differences between blocks drop out of the comparisons.
- A factorial design runs every combination of factor levels, so each main effect uses all the units and interactions can be seen.
- In the made-up concrete case, the additive adds four megapascals when cool and twelve when warm, an interaction that a one-at-a-time plan would miss by predicting forty instead of forty-eight.
- Pseudoreplication treats repeated measurements of one unit, or units sharing one treatment application, as independent replicates and makes results look more certain than they are.
