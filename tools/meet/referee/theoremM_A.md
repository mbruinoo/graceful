# Referee A: Theorem M, 0 on every node that is no leaf (2 January 2027 UTC)

Read: [the page](../../../notes/zero_middle_case.md), [opening_B](../../../notes/proofs/opening_B.md), [middle_case_B](../../../notes/proofs/middle_case_B.md), [supplies_B](../../../notes/proofs/supplies_B.md) §§3 to 6, README §15. One AI reader. No paper was fetched or opened (Folz included). My [enumeration](theoremM_check/shapes.py) was written before I opened `src/glue/middle_zero/`.

## Verdict

**Not passed as written: one gap, in route C.** The shift by one (§1, "W is inside") cannot be carried out for some small m: a place has to be paid separately and no node has a spare. I found no counterexample to the **statement** of Theorem M. Rows 4 to 7 of §3, Lemma F, "what the runs rest on" and the order of the constants hold. One declaration about spares (point 2) must be written in.

## 1. The gap: the shift by one

*Tree.* All nodes have 1 or 3 neighbours, except that one leaf is replaced by a bare path of 4 nodes t, v, q1, q2, with t the new leaf and q2 next to the old branch node q3. Then W = {v, q1, q2}, no node is busy (route C), and the even lists apply. Q must leave v through q1, since t is a leaf. This is "W is inside", t is not in W, and the sum over W is odd (v on 0, q1 on right 0, q2 on left 1, N even). So m = 2.

*The recipe.* v pays place 1 with t on right 1; a filler takes left 1; q2 takes left 2 and pays place 2. Now q3 should go on right 1, which t holds. By the path rule, place 3 is paid separately, by a spare of a branch node on left u ≤ 0.3·3. Only u = 0 qualifies, which is v, and both its neighbours (t, q1) are placed. **There is no spare.**

*In general* t holds right m−1, and Q's own right numbers reach m−1 about m places later. The page's count "at least 0.1ℓ−2 branch nodes" is for places from about 2ℓ on; at places near 2m the only candidates are q_i with i > m and left number at most 0.3h. [`shift.py`](theoremM_check/shift.py), with W = {q0..q_m}: of the m below 200 with an odd sum, 9 fail (m = 2, 5, 6, 9, 10, 13, …, the largest 22), 91 go through. W small is exactly when parity matters, so this is not a corner that can be given up.

`routes.py` does not see it: it draws m from 1..5199 in 60 runs and lets every node after m serve as a branch node.

*Possible way out, not checked:* drop Q when a short start of §2 exists (there is no feeder, so f would be the first node of a far path), and let far paths pay from there. A naive patch (a far centre in place of the empty filler) runs into a chain of further separate payments for m = 2.

*Smaller, same paragraph:* the last node of Q may be a leaf, so "all later nodes of Q have odd degree at least 3" needs "but the last". At m = 1 the filler's number is t's own; no filler is needed there and the step works.

## 2. Spares must be declared sites

* **x₁ (route B, step 6).** "If it is in W, the parity of v₁ is chosen for it, and it counts as a start site" reads as conditional. It must be unconditional, and x₁ must be in the closure of step 1. Otherwise x₁, a neighbour of a node near v, may be a site already (degree above D*, a cut, a feeder), or a busy node or next to one; and it is in no ball and no fed component, which item 8 and steps 2 to 5 of the finish need. Declared a start site (low, local number about L), all of that is fine.
* **y (B1).** "A neighbour that is neither a leaf nor bad" may be busy or in E, so it need not be usable. Make y a start site too.
* **Route C, "W is inside".** "Each has a spare": the neighbour off Q may be a site (degree above D*, or a cut), and nothing keeps Q away from E. Declare these spares high start sites; their offsets then differ by up to about 12ℓ, not 5ℓ.

The declaration is not idle: in my search, with v = f whose neighbours are two leaves and a node of degree 2 followed by another, there is no start whose spare is certain not to be a site (a leaf, or the far centre's).

## 3. What was attacked and holds

| item | result |
|---|---|
| row 4 (edges lost behind a changed neighbour) | holds. High sites: 20·µn·3/H ≤ 0.63δ. Low sites in A, B: the count "2·5·2" omits the degrees (up to D*), but it is still a constant, so below ωH |
| row 5 (hits of used numbers) | holds; a contact has one mobile end, so its bound is below the one already counted. 218δ is enough |
| row 6 (windows) | holds. h in the one-hub pass is bad, hence low and on local 0; small nodes can not be bad |
| row 7 (classes in Lemma C) | holds, given a grid of blocks carried to itself by y → C−y (and in C also by y → y+X). Numbers and lengths of one class share one draw, so nothing is used twice |
| rows 1, 2 (read because 4 to 7 lean on them) | hold: the reflection keeps each edge's length since the neighbours stand at 1 minus the old number; every density of the moves is continuous inside (0, 1) and, times a mass at most 1/8, has slope below 8 |
| "what the runs rest on" | holds: N ≡ \|W\|+1; each node of W other than the bad node spoils at most one of its neighbours |
| Lemma F | holds, both cases. In (ii) the busy nodes differ for different x, and a node of P other than z meets at most one, else a cycle |
| (7′) | the sum can always be set. "This is odd" is about the local number; the number itself is X + local and X may be odd. Say "of the other parity" |
| order of the constants | no circle found: µ after δ, g after µ, α before λ, D* after θ |
| divisor rule | consistent. A long path at the **middle** of D(a,b): only its far end, a leaf, is excluded; its inner nodes and w are claimed and are not of the form D′. A path at a **leaf** of a star: the first branch node on the way back is the star's centre (or, if the star had one leaf, the other centre), and the leaf rule gives "yes" there if those can carry 0. The example a = 2, b = 1 is right (5 is prime) |

## 4. The shapes, enumerated again

[`shapes.py`](theoremM_check/shapes.py) shares no code with `starts.py`. It asks a question only when a start needs the answer, and uses only edges between a left and a right node, one far centre with its spare, f on left 0 to 3, places up to 9.

| run | parity ignored: shapes, without a start | parity judged: slices of 200 finished, shapes, without a start |
|---|---|---|
| A, B1 | 514, 0 | 6; 10,376; 0 |
| B2 | 1,342, 0 | 5 (1 timed out); 49,777; 0 |
| B3 | 919, 0 | 3 (2 timed out); 3,643; 0 |

(Counts move by a few from run to run.) **Observation.** With parity ignored the check is complete: no shape is left out. **With parity it is a sample, not a complete check** (about 3% of the slices in 45 minutes; timed-out slices are unread). It takes the spare as in point 2: any unplaced neighbour, and one of even degree settles the parity. With a spare required to be certainly no site, shapes without a start appear at once.

I also re-ran `starts.py` with a counter: its rule "no leaf before a non-leaf" drops no branch without an answer. Its counts are the page's. `check.py` I did not run.

## Not checked

Lemma O2 and the middle case where the page says they stand word for word; the pages on contacts and reserve; any size N(η).

`sh theoremM_check/run.sh` (about a minute; add `parity` for the slices).

## The repair (2 January 2027 UTC)

Read: [the repair note](../../../notes/zero_middle_repair.md) and the lines marked [R] in [the page](../../../notes/zero_middle_case.md). Same AI reader as above.

### Verdict

**The repair passes.** The gap of §1 above is closed and the spares of §2 above are declared. I found no new gap. The verdict on the theorem's page as repaired: no gap found in what was attacked in either round; "Not checked" above still stands.

### The free-shift lemma

Holds. Pressed by hand:

* **The move.** r is joined to q_(k−1) and takes the number meant for q_k, so it pays place k−1. Each later edge then pays one more than before, with only q_k, q_(k+2), … moved. No number and no place is left over.
* **The sum.** c₁ = 0 removes N. q_k is counted in c_j for j = k, k−2, …, down to 2 or 3, that is ⌊k/2⌋ times, so the sum is c₂+…+c_m.
* **The pairing.** c_k = 1 at a disallowed k ≥ 2 forces q_(k−1) into W, so c_(k−1) and c_(k+1) differ. A run of ones of length 1 would have no one beside it, and in a longer run than 2 an inner one has two. So every run has length 2, the ones are even in number, and the sum is even. This uses that W is all the nodes of even degree, all on Q, and that k = 1 is always allowed (r = t).

### Section 2 and step 5

Hold. With x₁, y and the spares paid from Q declared before the closure, a node that is no site has at most one site beside it, and no placed node is left outside a fed component or a ball. The far centre's spare stays in its ball. The places below 12ℓ depend on Q alone, since prepaid places are at least X. The counts allow it: 40S leaves at least 7S after 11 feeders are dropped.

*One sentence worth adding, not a gap:* v₁, and so x₁'s number, is fixed with the start, before the ordinary sites are numbered. Nothing stands in the way: no prepaid place can fall on slot v₁, as those are at least X+Λ′.

### My own test

[`repair.py`](theoremM_check/repair.py), my program, about 5 seconds (**Observation**):

* The lemma on 217,596 sets W with m ≤ 16 (108,981 with an odd sum): a free shift exists, and **every** allowed k with c_k = 1 makes the numbers' sum even.
* Route C carried out to place 12ℓ (ℓ = 1000), payments only from spares of Q: my failing tree (m = 2, shift at k = 1, first separate place 2ℓ), every m below 200 with all of q₀…q_m of degree 2 (which includes m = 2, 5, 6, 9, 10, 13, …, 22), m = 500, 998, 999, and 400 random W. 801 runs: every place once, no hole in either end, sum over W even, at most 18 separate payments. It places numbers on Q and abstract far paths, not on a whole tree.

I also re-ran the writer's [`run.sh`](../../../src/glue/middle_repair/run.sh) (2½ minutes): the counts are the note's, none without a start, and the control leaves 612 shapes without one. I read `parity_second.py` and found its reduction sound (a W node outside the start is free; otherwise all other nodes have odd degree). It uses my search for a start, so it is not independent of `shapes.py`; it does replace my incomplete parity slices with a complete run.
