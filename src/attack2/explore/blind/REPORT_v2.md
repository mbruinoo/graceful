# Fresh eyes 2 (one 30-point object + checker; plain-source version), key points (7 Dec)

* Recognised graceful trees. Counts 1, 2, 4, 12, 40, 164, 752, 4020, 23576 for 2..10 points.
* Moves found: mirror; slide (move one link, allowed iff it rejoins the two halves; connects ALL valid lists of each length up to 9); append a dead end at 0 (always); delete a dead-end point anywhere; and a move not in our toolkit: **contract the length-1 link** (merge its two points), allowed under the same distinct-lengths condition.
* Lists with no shortening move of any of these kinds: 0, 0, 0, 2, 2, 28, 156, 1070, 7398 for lengths 1..9 (31% at 9).
* The 30-point object allows no shortening at all. With slides it was taken down to the single edge: 28 shortenings (one of them a contraction) and 37 slides, never more than 4 slides between two shortenings.
* Its guesses: slides connect all placements of a given size; any placement can be shrunk after a bounded number of slides; the stuck share tends to 1, so structure must come from slides, not from peeling.
