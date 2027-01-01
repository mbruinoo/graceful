# Brief: the finish on a real tree

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: Sonnet (a program; the plan is written).

**Why.** Every program so far tests one piece. None has carried out [the joined page](../proofs/middle_case.md) from start to end, and no graceful labelling has come out of it. One real tree, labelled by the plan, would show that the order of the work is right. It proves nothing about the constants.

**Hits in our notes.** Opening on real trees: [report](../opening_second_program.md), `src/opening2/`. Repairs: [`check_reserve`](../../tools/meet/referee/check_reserve/), [`check_reserve_B`](../../tools/meet/referee/check_reserve_B/). Large trees labelled by other ways are in the README; they are no test of this plan.

**Do.** A program of your own, from the page's text, `src/middle/`: a tree of 10⁴ to 10⁶ nodes, leaf windows first; opening; random numbers with common shift; selection (rounds or plain greedy); §6 steps 1 to 6 **in the written order**; the last windows by §6, step 7 (the full reserve is out of reach at this size: any exact method for the last rows will do, but say what it was and count the rows it had). End with an independent check of the labelling. Constants: small and free, written down.

**Trees:** random trees; one hub with many legs; the even-degree example (one node of even degree only, as in the 7-node tree); one with few hubs of middling share.

**Report** `notes/finish_on_a_tree.md`: for each tree what each step used and had; where the program had to leave the page's order, exactly. **A step that lacks room for a reason other than small size is the most valuable result:** report it at once. Status: Observation. A picture of a small case (≤ 30 nodes) if the plan runs there, as the house rules ask.

**Limit:** a few hours of work; stop at the first full success for leaf windows, then try the other trees.
