# Referee A: Theorem T (three or more giant piles)

2 January 2027 UTC. Page attacked: [`zero_giant_piles.md`](../../../notes/zero_giant_piles.md), §§2 to 6 (§7 not read as a target). Model: Sonnet. Programs: [`theoremT_check/`](theoremT_check/), [`run.sh`](theoremT_check/run.sh) (run in pieces here, each under 9 minutes). No paper opened, no download, no search.

## Verdict

**No counterexample. The argument does not stand as written; for k = 3 it stands with the mends below, as far as these checks go. For k ≥ 4 the linear size (H depends on k only) is not established.**

1. **§5, point 3 fails in one family** (mended). The exchange of p and u lands in a row that can not be labelled with the page's choices.
2. **"2h, or 2h−1 or 2h+1" is not a free choice** (mended). It must go down: 2h−1 (or 2h−k).
3. **Row "s low, more" does not fit the sizes of §2** (mended). P+11l is above M when l is mid.
4. **§5, point 4 is silent** when the neighbour to be shifted lies on the way to p or u (mended).
5. **Further piles** need numbers above T, not merely "near 0" (mended by one word).
6. **§6 with k ≥ 4: the cost in leaves of p is not counted** (open; quadratic size follows, linear needs a new paragraph).

The list of positions in §4 is complete, §6 for k = 3 is sound, and with the mends every shape of §4 that I built was labelled.

## Words

| handle | meaning |
|---|---|
| w0, w1, w2, … | the nodes of Q counted **from q**: w0 = q on 0, w1 = M+1 (a top), w2 = −1 (a low), … |
| core | Q and the ways to p and u, with their numbers; no other branches |
| labelled | the free numbers and free lengths can be matched by leaves at 0, P, U (exact matching), using at most a constant times T leaves of p and u |
| flux | how many units single steps must carry across a class |

## Item by item

| brief's point | verdict |
|---|---|
| 1. positions (own list: ways apart; one passing the other; a fork; each with s = q, low, top) | **sound**, nothing missing |
| 1. rows, numbers against lengths, upper row | **mended** (items 2, 3 above) |
| 2. single steps apart, U = P+1, last row, P even | **mended** (item 2). P even: sound, same results as P odd |
| 3. §5 points 3 and 4, can the exchange loop | no loop. Point 3 **mended**, point 4 **mended** |
| 4. §6, exact sizes, the one leaf, P even | **sound** for k = 3 |
| 5. H depends on k only | k = 3 **sound**; k ≥ 4 **not established** |
| 6. left-over children on Q, odd number | **sound** (a lone child on Q costs the size of its node's class, which is small). Second-kind children pair too: the child takes c, its own child c/2 |

### Item 1: §5 point 3

*The case.* One pile hangs one node beyond w1 (the near pile). The other is reached from q or from another low node through one node with a branch (row "low, 1") or two nodes (row "low, ≥ 2") (the far pile). §4 works: p = near pile (row "top, ≥ 1" supplies), u = far pile "needs nothing" (93 and 133 of 150 random choices). Now let W off Q be the far pile's node alone. §5 says: exchange p and u. Then p is the far pile and supplies with P+l+t, l (or a branch e = l), and u hangs beyond w1.

*What happens.* u's number 1 against a length of about T must be carried by single steps across the small classes, where l and P+l+t stand. Bare core: **0 labelled** in 120 tries, both with one and with two nodes on the far way. With a leaf at each way node (needed, else those nodes are in W and point 1 applies), leaves on a half or a generic free number as §3 says: **0 of 3000** from q, **3 of 2999** from w2. U = P+1, the obvious other number: 0 of 150 in the orientation that works before the exchange.

*Mend.* Do not keep the row. Put the far pile on P and reach it by "small", and let the **near** pile supply through u's row "top" (first inner node s−P−t). Far way of two nodes: 150 of 150 from q, 129 of 150 from w2; one node: 13 and 11 of 150, so labellings exist but the numbers need a rule. P's parity is free, which is what point 3 wants. The author's `three.py` already chooses who supplies by u's row, not by p's, against the words "if p does not, u does".

The same rows are unlabelled as first namings (8 role shapes of 1088); there the other naming works, and the page should say which to take. With it, every one of the 528 trees of "ways apart" has a working naming.

### Item 2: which way "owed" goes

*Smallest display:* s = w2, way x1 = P+l+t, x2 = l, x3 = 2l+δ, then p; u next to w1. Labelled for every δ from −40 to −1, **for no δ from 0 to 40**. A number and a length of one small class, with the upper row already blocked at class l+t, stop the run of steps that comes down from T. The same holds for three nodes x, x−h, 2x−h straight after h = l (the pair l, l). With 2h−1 (one node at a time) among the choices, all shapes up to six inner nodes are labelled except those of item 1. `three.py` uses 2h−1. Parity: "2h against 2h−1" in point 1 becomes 2h−1 against 2h−2.

### Item 3

§2 has mid from 30r and large 300r, and s−P = T+1 is "large". Then P+11l ≥ P+330r is above M = P+T. Say T ≥ 12 l (`three.py` takes mid 20r to 25r).

### Item 4: point 4

The neighbour r of x_(k−1) that takes a number of Q may be the first node of the way to p or u, and the text only separates "pile" from "not a pile". *Mend, by hand:* after the shift r is an end node; read the ways again with s = r. A pile can be next to r only when k ≥ m−1, and for k = m−1 r sits on the innermost top, which is a row of the tables; k = m is the exchange with q. So no row "low, 0" is ever asked for. `three.py` rereads in this way. The lemma itself I ran over all degree patterns with m ≤ 12 ([`shift_lemma.py`](theoremT_check/shift_lemma.py)): 530,712 with an odd sum, each has a shift. The page's indexing (x counted from v) is right.

### Item 5: further piles

Several piles at one top (k−1 piles next to v, v next to q), u alone stepping, 200 random choices each:

| numbers of the further piles | k = 4 | k = 5 to 8 |
|---|---|---|
| above T, each more than double the last | 200 | 200 |
| below T, each more than double the last | 0 | 0 |

So "near 0" must say "above T". Any d below 40T: 197 down to 110.

### Item 6: linear size for k ≥ 4

§6: a pile at g takes stretches at a cost of **2g leaves of p each**. For further piles g is at least T (item 5), and the number of stretches a large further pile needs grows with the number of used classes, that is with the rest, because the free numbers are "avoid O(rest) values out of P", hence spread out. With all piles about H times the rest, the cost is of order rest², and p has H times rest. So as written one gets H(k) times rest **squared**. This matters for the join with Theorem MP, which wants "giant" = H times the rest.

A run of the author's program (four piles of 5,000 times the rest, rests to 80 nodes, random trees) labelled all; these sizes and shallow ways do not reach the bound, so it decides nothing.

*Route to a mend (a sketch, not written, not tested):* keep all free numbers in a bounded number of windows of width O(rest), and pair **all** single left-over children by the Q trick (c at g, g−c at g′, cost |g−g′|) instead of halving. Then the long unused stretches are boundedly many. I did not check the widths through a deep branch. Putting the further piles on P+d ("no cost for p") does **not** work with d below T: 0 of 200 for every k tried.

## Smaller things to say on the page

* Thirds and fifths, if used, want P prime to 3 and 5 (T takes this silently from Theorem P). Fixed numbers h and 2h have equal thirds (P §5): with 2h−1 that does not arise along a way.
* Fork, row "all other", distance ≥ 3: only the first one or two numbers are given. I tried "small", free, and near l; every shape was labelled by some reading.
* "small i": which i is not said. My programs drew it at random.
* P even and a node with an odd number: there is no half. Choose the number even, or let the child cost steps.

## What was run

All **Observation**. Random choices are retried, so "labelled" shows that a labelling of the row's kind exists, not that every choice works.

| program | what | result |
|---|---|---|
| [`exact.cpp`](theoremT_check/exact.cpp) | exact search: rests of 3, 4, 5 nodes, three piles of at least 2, every v that is no leaf, N ≤ 24 | 26,299 cases, none without a labelling |
| [`rows.py`](theoremT_check/rows.py) | every row and fork, s = w0 to w5, up to six inner nodes (forks: distances 1 to 5, a and b to 5), P odd and even | ways apart 1080 of 1088 (the 8 are item 1); passing 441 of 441; forks 980 of 980 |
| [`full.py`](theoremT_check/full.py) | whole trees: a shape, random branches, then §6 as written to exact pile sizes; verified from the edges alone | 200 of 200. W even: dealt out (one miss, a taken middle number, by chance); W odd: refused 216 times, as §5 says |
| [`parity_swap.py`](theoremT_check/parity_swap.py), [`parity_mend.py`](theoremT_check/parity_mend.py), [`parity_branches.py`](theoremT_check/parity_branches.py) | item 1 | above |
| [`manypiles.py`](theoremT_check/manypiles.py), [`further_cost.py`](theoremT_check/further_cost.py) | items 5, 6 | above |

Not run: the free shift inside a whole tree; W steering (point 1) as the page does it (I drew until the parity came out even); k ≥ 4 in general position.

I wrote my programs from the page and opened `three.py` only after the rows had run. Where it differs from the page (who supplies; 2h−1 only; smaller mid) matches items 1 to 3: its 400 of 400 and 24 of 24 support the program, not the written case list.

## My own lead (a fifth)

[`lead_one_rule.py`](theoremT_check/lead_one_rule.py): whenever some pile hangs beyond a top (w1, w3, w5), **one rule** replaces both tables: that pile is u and supplies (s−P−t, then owed), and the other way is merely "small". 475 of 480 shapes; the five misses all have one node to p and two or more to u. A page built on this has one row for tops and needs the tables only when both ways leave from q or low nodes.

## Guess against result

Guess before reading §4 closely: a missing position (40%), a sign or class slip in a row (60%), §6 sound (80%). Result: no missing position; the slips are in the choices left open (items 1, 2), not in the subtractions; §6 sound for k = 3, uncounted for k ≥ 4.
