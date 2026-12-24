# Dropping or loosening the condition on the sides

**Found (24 Dec 2026).**
1. **A short cut lemma for every surplus** (§3): if in every stretch the marked nodes of one side get at most β ahead, and the margin is β + 16 places instead of 5, then for all large trees a usable cut always exists, by a half-page argument. So for each fixed β the statement "every node takes every place, from some size on" would follow from a finite check. No such check has been run for that margin. *Argued here, not refereed.*
2. **The half margin does not give a proof as first written here.** The wish "not on the last half of the side" passes to a piece only when the piece lies on the lower places. This was claimed for both cases in the first version of this page (same day); that claim **Fails** (§2).
3. What the scan supports is untouched:

**Conjecture H.** *There is a number N such that for every [caterpillar](../../GLOSSARY.md#caterpillar) with n ≥ N nodes, at most 3 edges per node, and no three marked nodes in a row (marked: two-neighbour nodes of the inner path, its two ends aside), every node takes every place of its side in α-labellings; only if a tree has a single two-neighbour node, that node takes exactly the even places.*

Evidence: the random scan of §1 only. There is no proof plan for it at present.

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

**What it gives.** Lemma 1 of WIDE.md with the margin j = β + 16 in place of 5 (each piece then needs at least β + 18 nodes on each side) would carry the claim J from pieces to the whole. So for each β: *if every allowed demand with margin β + 16 is met for all sizes in some interval from N to about 3N, it is met for all n ≥ N.* Two things to check before using this: that Lemma 1 goes through word for word, and that the list of tight shapes stays the same for the larger margin. Whether such an N is within reach is unknown; for β = 1 the margin 5 of WIDE.md is far cheaper, and LEMMA2.md is the price for it.

**Longer runs.** If up to r zeros in a row are allowed, K1 kills up to ⌈r/2⌉ of the cuts on E, so one takes more candidates and a larger margin. The tight shapes get longer runs too.

## 4. What is open

* A margin between β + 4 and β + 16 that keeps the case list short and the base small.
* Any induction for Conjecture H. In the scan the impossible demands ask both ends for the same half, which is also where the induction breaks.

## Words

| Handle | Plain meaning |
|---|---|
| bare step, zero | inner-path node without a leaf |
| wish | what is asked of the place of an end node of the inner path: a parity, and "not on the first M" or "not on the last M" places |
| demand, tight, U1 to U5 | as in [WIDE.md](WIDE.md) |
