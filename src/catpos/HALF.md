# Dropping or loosening the condition on the sides

**Found (24 Dec 2026).**
1. **A short cut lemma for every surplus** (§3): if in every stretch the marked nodes of one side get at most β ahead, and the margin is β + 16 places instead of 5, then for all large trees a usable cut always exists, by a half-page argument. The joining lemma goes through for every constant margin (checked line by line and by program). So for each fixed β the statement "every node takes every place, from some size on" follows if a finite check succeeds. No such check has been run, and at this margin it is out of reach. *Argued here, not refereed.*
2. **The half margin does not give a proof as first written here.** The wish "not on the last half of the side" passes to a piece only when the piece lies on the lower places. This was claimed for both cases in the first version of this page (same day); that claim **Fails** (§2).
3. What the scan supports is untouched:

**Conjecture H.** *There is a number N such that for every [caterpillar](../../GLOSSARY.md#caterpillar) with n ≥ N nodes, at most 3 edges per node, and no three marked nodes in a row (marked: two-neighbour nodes of the inner path, its two ends aside), every node takes every place of its side in α-labellings; only if a tree has a single two-neighbour node, that node takes exactly the even places.*

*Added by the helm, 25 Dec 2026:* **Proved for N = 14,000**, computer-assisted: [`inner_25dec.md`](../../notes/proofs/inner_25dec.md), ledger rows 267 to 273. The least N is not known; below 14,000 the statement stays a Conjecture. With bare runs of any length: the same statement holds for all trees of 16 to 31 nodes (**Observation**, one more exception, the paths of 4k + 1 nodes): [`ALLCAT.md`](ALLCAT.md).

Evidence: the random scan of §1, and referee A's complete run at 16 to 24 nodes ([report, §6](../../tools/meet/referee/wide_A.md)): among *all* caterpillars with at most 3 edges per node the only ones that miss a place, parity exception aside, are the paths of 17 and 21 nodes (an exact count, **Classical**: Cattell 2007). There is no proof plan for it at present.

## 1. Coarse scan

**The wishes can be met** ([`half.cpp`](half.cpp), random words, runs of at most 2 bare nodes, random demands, search alone):

| nodes | k | met | impossible | open (search limit) |
|---|---|---|---|---|
| 24 | 0 | 15,990 | 10 | 0 |
| 30 | 0 | 15,999 | 0 | 1 |
| 36 | 0 | 15,975 | 0 | 25 |
| 26 | 2 | 11,749 | 249 | 2 |
| 30 | 2 | 11,947 | 44 | 9 |
| 34 | 2 | 11,982 | 8 | 10 |

With k = 1 and runs of up to 3 or 5 bare nodes: none impossible at 34 nodes among 12,000 each (9 and 26 open). With runs of any length 4 were impossible at 34 nodes; the one example printed has v at the end of a long bare tail.

**The pieces fit** ([`halfcut.cpp`](halfcut.cpp), least k for which some cut meets U1, the new U2, U3, U4, U5):

| spine steps | words | needs k ≤ 1 | needs k = 2 or more |
|---|---|---|---|
| 18, 19, 20 | all without three bare nodes in a row (410,750) | all pairs | none |
| 60, 90 | 6,000 random each, pieces of 24 nodes or more | all pairs | none |

At 17 steps 12 pairs need k = 2. At 60 steps with pieces of 31 nodes or more a few pairs have no cut or need k = 3.

**Which demands are impossible for k = 0?** 60,000 random demands at each size:

| nodes | met | impossible | open |
|---|---|---|---|
| 24 | 59,963 | 37 | 0 |
| 26 | 59,984 | 16 | 0 |
| 28 | 59,995 | 3 | 2 |
| 30 | 59,998 | 1 | 1 |
| 32 | 59,990 | 0 | 10 |

*None of the 32 that the program printed is one of the tight shapes A to D* (those have a single run of bare nodes beside v; these words have several). They look like small-size accidents of one kind: in all 32 the first and the last spine node are both asked for the same half, and in 30 of them the two sides differ by 4 nodes or more. Example: the word 10101010101010101 (9 and 17 nodes), step 7, place 7, both ends in the upper half.

## 2. The half margin, and where it breaks

A tree is cut in two and the pieces are joined. The node at the cut must not land too far up its row in one piece, because the row it meets in the other may be shorter. "Not on the last 5 places" is enough only if the two rows have nearly the same length. **Wish tried instead: "not on the last M places", M(Q) = ⌊Q/2⌋ + k** for a side with Q nodes.

* *Right:* the pieces fit if ⌈Q_y / 2⌉ − k ≤ P_x, and as one side of a piece has at most twice as many nodes as the other, plus 1, this needs no condition on the sides.
* *Right:* if x is put on the **lower** places, the wish passes to x, since M(P + P′) − P′ ≤ M(P).
* *Wrong:* if x is put on the **upper** places, its first node must stay off the last M(P + P′) places, and M(P + P′) > M(P) always. With P = P′ = 20 and k = 1 that is 21 places out of 20. A constant margin passes in both cases; that is why 5 worked.
* *It cannot be avoided by choosing the other position.* If v is near the right end and is asked for place 0, then x (which does not contain v) has to be on the upper places. Such demands do arise after one or two cuts.

So a margin that grows with the side does not close under this induction. The demands themselves look true from about 32 nodes on; only this way of proving them breaks.

## 3. A cut lemma for every surplus

**Class U(β):** no three zeros in a row (end letters included), and the sides can be named E, O so that in every stretch of 2 … L − 1 the surplus (zeros on O minus zeros on E) is at most β. β = 1 is the class of [WIDE.md](WIDE.md).

**Lemma.** *Let w be in U(β), long enough that all steps named below are far from both ends. Then for every v there is a cut, or a cut of the mirror image, meeting U1, U3, U4, U5 and Q_y − P_x ≤ β + 16.*

*Proof.* Notation, table of misses and list of kills K1 to K4 as in [LEMMA2.md §1](LEMMA2.md). As there, mirror so that s ≥ c₀ + 1, where c₀ is the last cut with g ≤ 0; then −g(c₀) ≤ 1. Among the six steps c₀ − 7, …, c₀ − 2 three are on E: c, c + 2, c + 4. Take the left cuts there; s ≥ c₀ + 1 leaves v at least 3 steps to the right.
* *U1, U2.* −g grows by at most 2 per step, so 0 ≤ −g ≤ 1 + 14 = 15. For a cut on E the miss is −g + sur(y) or −g + sur(x), and the surplus of a piece is at most β + 1. Total at most β + 16.
* *K3* needs v two steps from the cut: never.
* *K4 with the step after the cut leafed* needs −g ≤ 1. Between any of the three cuts and c₀ there are at least two steps, and g grows on at least one of two neighbouring steps, so −g ≥ 2: never.
* *K1* (x = 1 … 1 0 or 1 … 1 0 0, ending at the cut) can hold for one of the three only: the first run of zeros has at most 2 steps, and the three are 2 steps apart.
* *K2, and K4 with the step after the cut bare,* say: the step after the cut is the last zero before b, not counting v and a run beside v at the far end. That is one position: one of the three only.

So at least one of the three cuts is usable. ∎

Tested with [`threecut.cpp`](threecut.cpp) on random words of 60 to 90 letters, β = 0, 1, 2, 4, 8, about 420,000 pairs each: never fewer than one of the three; the case of exactly one occurs.

### Lemma 1 for a margin j

Wishes, demands, shapes A to D and "allowed" as in [WIDE.md](WIDE.md), with "the last 5 places" replaced by "the last j places", j ≥ 5. J_j(w, v): every allowed demand of (w, v) with margin j is met.

**Lemma 1_j.** *Let w = x|y be cut after step c, v at a step ≥ c + 2, each piece with at least j + 2 nodes on each side, J_j(x, z) and J_j(y, v) true, and U1, Q_y − P_x ≤ j, U3, U4, U5. Then J_j(w, v). The mirror image holds too.*

*Proof, line by line against WIDE.md.*
1. *Position.* Turning inside out changes "not on the last j" into "not on the first j" and keeps "allowed". So t ≥ R_x may be assumed: otherwise t < R_x ≤ R_y becomes R_x + R_y − 1 − t ≥ R_x. x goes on the lower places, y on the upper ones.
2. *What is asked.* y: v on t − R_x, u "not on the last j" with a parity π, the last spine node as in w. x: z at the depth d that u gets, the first spine node as in w.
3. *Fit.* d ≤ Q_y − j − 1 ≤ P_x − 1.
4. *Wishes of w.* First spine node: its place is the same in x and in w. "Not on the first j" is the same wish; "not on the last j" is weaker in w than in x, as w has more places. Last spine node: its place grows by the size of that side of x; "not on the last j" is the same wish, "not on the first j" is weaker. *This is where a margin that depends on the size of the side breaks.*
5. *Both parities are possible inside a wish,* as each side has at least j + 2 nodes.
6. *Choice of π.* This part of the proof speaks only about parities, about which spine nodes are bare, and about the forced runs. The margin enters in one place: a wish may let the first spine node take the place 0 or 1 instead of the run (shapes C and D). "Not on the last j" allows places 0 and 1, "not on the first j" forbids both, for every j ≥ 2 with j + 2 nodes on the side. So the table of shapes is the same for all j ≥ 2 and the argument is unchanged. (The clause "miss 6 if both are free" of U2 is not used here.) ∎

*Tested from its wording* ([`lemma1j.py`](lemma1j.py), [log](tables/lemma1j.txt)): random long words, cuts that meet the conditions, places near the extremes and near R_x, all wishes; about 3.6 million allowed demands for (β, j) = (1, 5), (1, 17), (2, 18), (4, 20), always with a parity π that both pieces allow. Control: each of U3, U4 and the three parts of U5, when left out, gives failures (words with a pair of bare steps beside the cut are needed to see the first part of U5).

### What it gives: a finite check for each β

**Reduction (argued here, not refereed).** *Let j = β + 16 and N ≥ 3β + 55. If J_j(w, v) holds for all words of U(β) with N ≤ n ≤ 5N/2 + 3β/2 + 45 nodes and all v, then it holds for all n ≥ N, and every node of these trees takes every place, with the one parity exception.*

*Proof.* Take a larger n and the cut of the lemma above; it has |R_x − R_y| ≤ 15. Suppose a piece p has at most N − 1 nodes; q is the other. In a piece (nodes on O) ≤ (nodes on E) + β + 1, and (nodes on E) ≤ 2 · (nodes on O) + 1. *v on O:* p has at most (N + β)/2 nodes on O, q at most 15 more, and at most 3 · (that) + 1 in all; together n ≤ 5N/2 + 3β/2 + 45. *v on E:* p has at most (2N − 1)/3 nodes on E, q at most 15 more, and at most twice that plus β + 1 in all; together n ≤ 7N/3 + β + 30, which is less. So both pieces have at least N nodes, hence at least (N − 1)/3 ≥ β + 18 = j + 2 on each side, and Lemma 1_j applies. From J_j to the places: as in WIDE.md §1. ∎

The hypothesis may be false for a given N: demands outside the four shapes may be impossible at a large margin. Then the check says so and nothing follows. No such check has been run. For β = 2 it would start at 61 nodes or more with a margin of 18, far beyond what the present programs can do word by word; so this is a statement of principle until the margin comes down.

**Longer runs.** If up to r zeros in a row are allowed, K1 kills up to ⌈r/2⌉ of the cuts on E, so one takes more candidates and a larger margin. The tight shapes get longer runs too.

## 4. What is open

* **Surplus 2 seems to need no larger margin than 5** (**Observation**, [`margincut.cpp`](margincut.cpp)): in all words of surplus at most 2 with 20 to 22 letters, every node has a cut with U1, U3, U4, U5 and a miss of at most 5, or 6 with both pieces free. In 15,000 random words of 45 letters with pieces of 24 nodes or more the same; at surplus 3 the worst was 7, at 4 it was 8. **So surplus 2 is close to a theorem** (own page now: [SURPLUS2.md](SURPLUS2.md), with a shorter cut lemma from 98 nodes on after reader B)**:** the cut lemma for it with margin 5 is written out for n ≥ 104 ([LEMMA2.md §7](LEMMA2.md), not refereed); the base has 0 open at 31 to 42 nodes ([log](tables/wide2_mid.txt); 21 pairs needed a longer search); a cut always exists from 66 nodes on by program ([`window.cpp`](window.cpp) with `BETA=2`, [log](tables/wide2_window.txt); [`smallb.cpp`](smallb.cpp) from 73 nodes; [`fill.cpp`](fill.cpp) for 66 to 72). 43 to 65 nodes are done too, 0 open ([`wide2_tail.sh`](wide2_tail.sh)). Two readers and a second set of programs are missing.
* **Surplus 3 with margin 6, first look** (**Observation**, sample only; [log](tables/surplus3_scan.txt)): in 4,000 random words each of 45, 55 and 65 letters, pieces of 24 nodes or more, every node has a cut with a miss of at most 6, or 7 with both pieces free. That is what margin 6 allows. Open: whether all words of 31 nodes or so meet every wish at margin 6 (`RUN3=1 unify 3 16 26 33 6 4096`, running).
* A margin between β + 4 and β + 16 that keeps the case list short and the base small.
* Any induction for Conjecture H. In the scan the impossible demands ask both ends for the same half, which is also where the induction breaks.

## Words

| Handle | Plain meaning |
|---|---|
| bare step, zero | inner-path node without a leaf |
| wish | what is asked of the place of an end node of the inner path: a parity, and "not on the first M" or "not on the last M" places |
| demand, tight, U1 to U5 | as in [WIDE.md](WIDE.md) |
