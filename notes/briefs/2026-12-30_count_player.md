# Brief: play by the number of ways to finish (30 Dec 2026)

**Model:** Sonnet (programs and measurement along a known route). **Time:** two to three hours. **Files:** `src/countplay/`, `figures/`, `src/figs/`.

**Serves** `notes/target.md` through the longest-first game: a strategy that can be stated for all sizes. The missing step is a quantity that says which move is good.
[`src/learned/WRITEUP.md`](../../src/learned/WRITEUP.md): models trained on won / lost judge 91 percent of positions rightly and lose nearly every game at 18 nodes and more; the early moves hardly matter and the middle does.

**Idea.** Won / lost is a coarse signal. Use F(position) = the number of ways to finish the labelling, whole tree known. If a formula G close to log F could be written down, and some move never let G fall below a bound, that would be a
strategy (the method of conditional expectations; Erdős and Selfridge, Classical). F itself always has such a move: the sum of F over the moves is F.

**First, twenty minutes:** our notes and the literature for this idea (counting graceful labellings, sequential sampling with estimated counts, Knuth's tree-size estimate, conditional expectations for labellings). Put the hits at the top of the write-up.

1. Exact F for positions of trees of 10 to 16 nodes met in random play that never enters a dead position; include positions with F = 0.
2. Before fitting, write down the crude count: for the lengths left, the number of (waiting node, free end) pairs, times a correction for repeats. How close is it to log F? Then fit few-number formulas (the free places one edge-length away from
   waiting numbers was the strongest fact for the learned player), then a model of any size as the upper mark.
3. Play without take-backs on random and awkward trees at 14, 18, 25, 40, 60, 100 nodes, 40 each: crude count, best short formula, the model. Same tables as the learned player's, so that they compare.
4. If one plays at 40 and more: where does log G fall fastest, and does the least value over a game stay away from zero as trees grow? Draw one game with G beside each row.
5. A fifth of the time for your own lead.

**Expected by the helm, before the run:** the crude count beats the learned player at 18 nodes and still fails at 40; a short formula gets half the trees at 25.

**Ends** if no formula or model does better than the learned player's 3 of 40 at 18 nodes, or if its wins at 40 stay at zero after one round of repair. Report in five lines with one picture. Observations only.
