# Referee A: every place of every node, the wider caterpillar class (Theorem U)

**DRAFT, runs still going (marked RUNNING below). So far: no counterexample; one step of Lemma 1 is wrong as written and is repaired in one line.**

| Item of the brief | Verdict |
|---|---|
| Lemma 1 (one cut) | **gap (small, repaired)**: one sentence in the case "tight at the far end" is false; see §1 |
| Tight shapes A to D | **holds**; the list is sound by hand and complete from 31 nodes on, as far as my base goes |
| From the claim to the theorem | **holds** |
| Lemma 2, all sizes | **holds**; my own program, no state without a cut; the reduction to finitely many cases is complete, argument in §3 |
| Lemma 2, small pieces, 65 nodes on | RUNNING |
| Base 31 to 64 nodes | RUNNING |
| 16 to 30 nodes | **holds**, my own search, nothing missing but the parity exception |
| The class as worded and as coded | **the same** (§5) |

My programs are in [`work_wide_A/`](work_wide_A/). They were written from the text of [`WIDE.md`](../../../src/catpos/WIDE.md). I looked at the first lines of `unify.cpp`, `small.cpp` and `tight.py` only after my own versions of those checks were written (to explain a count, §4).

## 1. Lemma 1, line by line

Right as written: the turn to t ≥ R_x (U1); d ≤ Q_y − 6 ≤ P_x − 1, and with margin 6 the choice of the parity of u; the wishes that come for free because the other piece has at least 7 nodes on the side; "every parity is allowed in x" when x is free, or z is bare and the first letter is 0; "exactly one" when z has a leaf and x is not free; the count D(w) = D(x) + D(y); the flip of t when v stands on the near extreme place (R_y − 1 − R_x lies strictly between 0 and R_y − 1).

**Gap.** Case "(y, v) tight at the far end, v on its far extreme place, x not free". The text says: "If x is not free, w is tight in the same shape, and the last argument applies." That is false when z is bare. Then z is itself a marked node of w, away from the run at the end, so w is not tight. U3 lets this in when the first letter is 0, for example x = 0 1 1 … 1 0.
*Repair.* In that case x has no node with two neighbours at all (its two end letters are 0 and all others 1), so by remark (ii) every parity is allowed in x. Take the parity that makes the sum right in y (u has a leaf by U5, so it is one of the nodes counted). Nothing else changes.

*Wording.* (a) "The mirror image holds too" needs v at a step ≤ c − 1. (b) In U5 "tight" must mean the shape alone, without looking at the wish; the proof uses it so.

**Literal test** ([`lem1.cpp`](work_wide_A/lem1.cpp)): for every usable cut and every allowed demand, is there a parity (turned inside out or not) for which both smaller demands are allowed at every depth y may return? Samples at 28 to 40 nodes: 0 failures.

## 2. Tight shapes and excluded demands

*Sound (by hand).* With v on place 0: shape A, the sums 0, 1, 2 force step 1 on 0 and the run on 1, 1. B: 0, then 1. C: step 2 on 0, and the sum 1 needs a neighbour of step 2 on place 1; that is step 1 only if its wish allows place 1; for r = 2 the sum 2 is then either step 1 on place 2 or the second bare node on 1. D: v on 0 needs a neighbour on 0. The last column of the table is right in each case, and the last place follows by turning inside out.

*Complete.* The proof needs only that every *allowed* demand is met. That is what the base shows (§4), so completeness of the list at a size is the same as "0 open" there. This replaces `tight.py` at 31 and 32 nodes.
No excluded demand was ever met by a labelling, in any program (each one stops to say so).

## 3. Lemma 2

**All sizes** ([`win.cpp`](work_wide_A/win.cpp)). 11,722 windows (the same number as in the text), 1,985,027,586 states, **none without a cut**; the difference R_x − R_y needed is at most 5.

*Is "finite check implies all sizes" argued completely?* In the text it is nearly so; what I used, and what reader B can copy:
1. g(c) = R_x − R_y grows by 0 or 2 with each letter, and two steps further by at least 2. So there is a last c₀ with g ≤ 0, there g is 0 or −1, and the next letter adds to side R. Only cuts with |c − c₀| ≤ 4 are tried.
2. The window is the 8 letters before and the 8 after c₀. If a far part had fewer than 5 letters, that side of the cut c₀ would have at most 12 letters, so at most 12 nodes on side R and 24 in all; the other side then has at most 13 on side R and at most 13 + 27 in all: n ≤ 64. So n ≥ 65 is enough. (The text asks for 3 letters and gets n ≥ 63; its count is also right.)
3. Q_y − P_x is −g plus the surplus of y or of x, or minus it, end letters included. So U1 to U5 need of a far part only: its end letter, whether it has an interior 0 other than v, its surplus, and, if v is there, v's side, whether v is a leaf or bare, and whether the shape is still tight.
4. Surpluses at or below −14 may be treated as −14: where the surplus is added, a smaller one only helps; where it is subtracted, the condition already fails, since −g ≥ 0 and the window adds at most 1.
5. The far states are found by letting them grow letter by letter until nothing new comes (1,812 states), and the class is checked across the two seams (no 000, no stretch above 1).

I compared this reduced rule with the literal rule on 100,000 random words of 65 to about 120 nodes (9,793,874 pairs, 176,289,732 comparisons): 0 differences, and no state outside the list.

**Small pieces** ([`pre.cpp`](work_wide_A/pre.cpp)). RUNNING.

## 4. The base

RUNNING (31 to 34 nodes: 0 open).


## 5. The class

[`class.py`](work_wide_A/class.py) tests the two conditions on the trees themselves (all trees from `networkx`, inner path, marked nodes) and compares with the words: 27, 52, 102 trees at 12, 14, 16 nodes, both ways. No tree gives a word with 000 except by three marked nodes in a row, as the word of a tree starts with 1 or 01. Words that start with 00 occur only as pieces, and the base contains them.

## 6. Own lead: where does "every place" first fail outside the class?

All caterpillars with at most 3 edges per node, in or out of the class ([`lead.cpp`](work_wide_A/lead.cpp)): 16 to 24 nodes.

* **The first failure is the path of 17 nodes**: an end of the path cannot stand on place 4 of 0 … 8, the middle of its side (complete search). The next is the path of 21 nodes (middle place 5 of 0 … 10).
* It fails for every path of 4k + 1 nodes, by an exact count, not a count mod 2. Both ends are on the side with 2k + 1 places. Add up all edge sums: every inner node counts twice, the ends once. That gives (place of one end) + (place of the other end) = 2k. If one end stands on place k, so must the other: impossible. (**Classical**: paths are settled completely by Cattell 2007, Theorem 2; ledger row in LITERATURE.md.)
* So condition 1 cannot simply be dropped. **Observation** (16 ≤ n ≤ 24): these paths are the *only* caterpillars with at most 3 edges per node with a missing place, apart from the parity exception. The surplus condition seems to belong to the proof, not to the truth.
* *New idea needed there:* the exact sum. For any tree of this kind, (sum of the places of the nodes with 3 neighbours) − (sum of the places of the leaves) is a fixed number. With many leaves it says nothing; on long bare stretches it does. A demand for pieces like that has to carry it.
* The bottom picture of `figures/catpos_wide.png` (11010111101011111, 30 nodes): every node takes every place there (450 of 450).
