# Brief: checks of "every tree, error n^ε" (31 Dec 2026)
**Page:** [`SMALL_POWER.md`](../../src/blurred/SMALL_POWER.md), which rests on [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md) ([referee A: stands](../../tools/meet/referee/depth_log_A.md); reader B at work). If both hold, this is the largest result of the notebook on this line, so it gets the full treatment. **Prior work:** its section 8; a [search](2026-12-31_small_power_search.md) runs beside this.
**Referee A** (Sonnet, now, taking DEPTH_LOG as true), in this order:
1. *Lemma 1 (cutting) and the identity (1):* by hand and by program on all small trees and many large ones: two edges at most from every part, both into the set of the part above; what if both edges of a part end at the same node, or at the same node of S; parts of one node; a set that is a whole part.
2. *Section 4, point 5:* go through DEPTH_LOG sections 2 to 5 line by line with "set" for "node" and list every place where a node is counted as 1. In particular (2), (3), (6), (7)(b), |F|μ_F at most n′, and the density arguments in "The count" (several nodes at one moment, k of them, times M).
3. *Section 5:* the telescoping sum; the last stretch; Z; the top set; nodes of a set that are placed at one moment but take up to 3k numbers.
4. *Where k enters:* once, or once per layer.
5. *The colours:* that low and high are used equally although colours may be very uneven (a star).
6. Unnamed cases: star, path, all nodes in the top set, k near n, n small.
7. A program from the text for one long path and one uneven tree: numbers used once, error from the edges, against the writer's table.
**Reader B** (the stronger model), after DEPTH_LOG's reader B is done: one self-contained page `notes/proofs/small_power_B_31dec.md` that proves the theorem for every tree from beginning to end (sets from the start, fixed depth as a special case, the tools proved on the page), by hand, own check. Then a **fresh reader** (the stronger model, one who has seen none of it) reads that page alone. Only then a status.
**Ends:** a verdict; anything fatal goes to the writer at once.
