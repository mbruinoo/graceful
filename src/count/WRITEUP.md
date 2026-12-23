# Counting ready lines: a share cannot work, a count might

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`r_A`](../../tools/meet/referee/r_A.md), [`r_B`](../../tools/meet/referee/r_B.md)). README §38 says which parts are **Proved**, with the repairs, and which are not.

**Question.** [`src/home`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/home/WRITEUP.md) ended with: count the ready lines of a smaller tree and show the count is never zero. Can that be done?

**What was found.**

1. **A sharper candidate, W3.** *Let v be any node of degree 3 or more in a tree that is not a star with centre v. Then in some graceful line with v on slot 0, some leaf not on v comes off alone.* v need not have the largest degree. **Observation**: all such trees on 5 to 15 nodes (24,975 at 15). It would imply the conjecture, since every tree but a path has such a v. At degree 2 it **fails** (7 nodes, `((()())(()()))`). (§1)
2. **Leaves on v are free.** *Argued for all sizes, not refereed:* a new leaf on v, or on p, never lowers the number of ways to insert at p. So W3 only has to be shown for v of degree 3, and for v of degree 4 or more with no leaf on it. Also, each ready line found for a small tree settles infinitely many larger ones. (§2)
3. **No lower bound for the *share* of ready lines can work.** In one family the share is 1/⌊N/2⌋ and exactly **one** line is ready at every size (argued). So a proof by "most lines", or by an average with an error term, cannot cover all cases. After item 2 has removed the free leaves, the least *count* does grow in the data. (§3)
4. **Hanging a bare path of 3 or 4 nodes on any node never lowered the count.** 0 drops in 33,881 cases with 3 nodes, 11,021 with 4. A path of 2 drops rarely, a single leaf often. **Observation**; no reason found. (§4)
5. **No small transfer matrix.** Seven kinds of line state were tried, up to 520 states at 9 nodes. None gives an exact recursion. One class does have an exact count: a fixed tree with any number of leaves on v. (§5)

**The missing step** is unchanged in kind, but smaller: W3 for v of degree 3, and for v with no leaf. §7 says what is lacking.

No literature search was made; no claim of novelty. Expectations written before the runs are in [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/expected.md).

**Words.** N = number of brackets. T′ is the smaller tree, y the leaf to be added, p its parent, T = T′ + y. A line is *ready* at p if a leaf can go in at p by the [sorted-gap rule, README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md): the brackets over gap g are exactly the k longest, and p sits on slot g − (N − k + 1) or g + N − k. **I(T′, v, p)** counts triples (line of T′ with v on 0, node of p's kind, gap that serves it). Taking y off undoes the insert, so I also counts the pairs (line of T, leaf of y's kind that comes off alone). In tree names `[]` marks p.

## A worked example: the one ready line

T′ is v with two leaves and one path v, u, p. N = 4. There are two lines:

```
 A     0-4  0-3  0-2  1-2        u on 2, p on 1      lengths 4 3 2 1
 B     0-4  2-4  0-3  0-1        u on 4, p on 2      lengths 4 2 3 1
```

*A.* Look at the gap between slots 1 and 2. All four brackets pass over it, so k = 4. It serves slots 1 and 2, and p is on 1. Open the gap; the new leaf goes on slot 2:

```
 line of T     0-5  0-4  0-3  1-3   new: 1-2      lengths 5 4 3 2 and 1
```

*B.* Two gaps are sorted. Gap 1|2 (brackets 4 and 3) serves slot 4 only. Gap 2|3 (brackets 4, 3, 2) serves slots 1 and 4. p is on 2, so B is not ready.

Now put more leaves on v. More lines of type B appear, but A stays the only ready one, for ever (§3).

## 1. Zero cases

Exact, all lines, all rooted trees, every v (`rows.cpp`). Here y is **given** (every p ≠ v).

| nodes of T′ | deg v = 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|
| 10 | 39 of 2,013 | 25 of 1,743 | 1 of 790 | **0** of 425 |
| 11 | 65 of 5,686 | 33 of 4,991 | 1 of 2,308 | **0** of 1,277 |
| 12 | 99 of 16,099 | 47 of 14,278 | 2 of 6,737 | **0** of 3,800 |
| 13 | 148 of 45,671 | 73 of 40,967 | 1 of 19,609 | **0** of 11,251 |
| 14 | 222 of 129,975 | 118 of 117,540 | 1 of 57,044 | **0** of 33,180 |
| 15 | 341 of 370,698 | 170 of 337,822 | 2 of 165,796 | **0** of 97,598 |

* **E4: for v of degree 4 or more, largest or not, every p has a ready line.** **Observation**, T′ on n ≤ 15.
* At degree 3 with v of largest degree the only zeros are the two known exceptions of E, `(((()()))(())[])` and `(((()()))((()()))[])`. With a larger hub elsewhere there is a family of zeros: `((()^k)(())[])` (a hub of k leaves, a path of 2, a leaf p) has none for every even k from 4 to 60. For odd k from 3 up the count grows by 1 every third odd k. **Observation**, k ≤ 61.

**W3 asks only for *some* y** (`weak.py`; T on n nodes, not a star):

| nodes of T | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| trees with deg v ≥ 3 | 11 | 29 | 74 | 193 | 500 | 1,316 | 3,484 | 9,301 | 24,975 |
| exceptions | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| least count, deg v = 3 | 1 | 1 | 4 | 4 | 5 | 5 | 8 | 8 | 10 |
| least count, deg v ≥ 4, no leaf on v | – | – | 6 | 19 | 7 | 51 | 19 | 97 | not run |

(Count = I summed over the kinds of y.) At degree 2 exceptions go on: 1 to 5 trees at every size from 9 to 15.

W3 carries nothing about the largest degree, and T − y has the same v with the same degree. That makes it a cleaner statement to induct on than E.

## 2. Free leaves

**Lemma 1 (argued, not refereed).** *I(T′ + leaf on v, v, p) ≥ I(T′, v, p), and I(T′ + leaf on p, v, p) ≥ I(T′, v, p).*

*Leaf on v.* Add the bracket 0-(N + 1). It is the longest, and it passes over every old gap. A gap with the k longest brackets over it now has the k + 1 longest. N and k both grew by 1, so N − k is the same and the gap serves the same slots. Different lines and gaps stay different: remove the bracket again.

*Leaf on p.* Insert the leaf y into the gap that serves p; it lands on slot g with a bracket of length d. Say p is to its left. Every longer bracket passes over y and no shorter one does. Now take the gap just to the right of y. Exactly the brackets passing over y lie over it, that is, all those longer than d. So it is sorted, and it serves p again: it asks for length d + 1, one step further out. Different starts give different results, since y can be read off beside the gap. ∎ (The second part is the sibling lemma, [README §28](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), used for counting.)

**Consequences.**

* **W3 holds for all trees if it holds for (a) deg v = 3 and (b) deg v ≥ 4 with no leaf on v.** Otherwise v has degree 4 or more and a leaf. Take the leaf away: the degree is still at least 3, the tree is still not a star, and its count is no larger.
* The same for E4: it is enough to treat deg v = 4 or no leaf on v (other than p), and p without leaves.
* **An infinite class, computer-assisted:** let deg v ≥ 4, p ≠ v. Take away the leaves of p, and leaves of v as long as its degree stays at least 4 (keep p). If at most 15 nodes remain, some line of T′ is ready at p. This is Lemma 1 plus the table in §1.

*Checks.* Every (T′, v, p) with T′ on 6 to 12 nodes: 0 drops for either kind of leaf (`mono.py`). On random lines up to 121 nodes: 221,115 sorted gaps kept, 21,261 double inserts, 0 failures (`check.py`).

**A leaf anywhere else can lower the count.** From 12 to 13 nodes with deg v ≥ 4: 1,271 of 38,000 cases. The worst is a hub growing from 3 to 4 leaves, count 36 to 6. So "a leaf elsewhere never hurts" **fails**; it already does from 6 to 7 nodes: `(()()()[()])` has count 4, `(()()()[(())])` has 2.

## 3. Share and count

**Lemma 2 (argued, not refereed).** *Let T′ be v with m leaves and one path v, u, p. Then N = m + 2, T′ has ⌊N/2⌋ lines with v on 0, and exactly one of them is ready at p.*

*Lines.* Leaves of v have length equal to their slot. So the two other brackets must have, as lengths, the slots of u and p. The bracket v-u has the length of its slot. So the bracket u-p has length p: u = 2p, with 2p ≤ N.

*Ready ones.* Count lines of T, with y on p, where y comes off alone. As before, the lengths of u-p and p-y are the slots of p and y in some order. If they are p and y, then u = 2p and p = 2y. Then u-p is longer than p-y but does not pass over y, so y does not come off. If they are y and p, then y = 2p and u = 3p. The bracket of y has length p. Leaves of v on the slots strictly between p and 2p would be longer than it without passing over y. Those slots hold only leaves of v, so there are none: p = 1. This gives 0-3, 1-3, 1-2 and the leaves of v, and there y does come off. ∎ (Agrees with the tables from 4 to 15 nodes.)

Here y is the only leaf not on v, so choosing y does not help.

**What the shares do in general**, v of largest degree, all p with deg p < deg v:

| nodes of T′ | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| mean share | .46 | .41 | .35 | .31 | .27 | .24 | .21 |
| least share | .056 | 0 | .093 | .043 | .052 | .021 | .042 |
| least count | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| **least count, no spare leaf on v** | 1 | 0 | 5 | 15 | 27 | 23 | 45 |

* **What has the least share:** v with two or three leaves and one long branch, p next to v on that branch: `(()()[(((()())(()())))])`. At 14 nodes it is a bare path, `(()()[(((((((((())))))))))])`. p is shallow, the tree is thin near v, and v has spare leaves.
* **What has the least count without spare leaves:** often equal small stars around v, p a leaf of v: `((()()())(()()())(()()())[])`. The two exceptions of E are the smallest of that kind.
* **The local law.** Per line there are about 3.6 insert places not at v (deg v ≥ 3; 3.9 at 9 nodes, 3.6 at 14; least for any tree 2.1). They are spread over the nodes, so the share per node is about 3.6/(n − 1). Each leaf on p multiplies it by about 1.6, each other child of p by about 1.5, each neighbour of v by about 0.66. Depth does not matter. This explains .70 of the variance of the log at 14 nodes; the typical miss is a factor 1.3. (`model.py`)

## 4. Which additions never lower the count

T′ with one thing hung on a node q, every q (`hang.py`):

| hung on q | T′ | cases, deg v ≥ 4 | drops | cases, deg v = 3 largest | drops |
|---|---|---|---|---|---|
| bare path of 2 | 7 to 12 | 49,359 | 26 | 53,022 | 13 |
| **bare path of 3** | 7 to 11 | 14,896 | **0** | 18,985 | **0** |
| **bare path of 4** | 7 to 10 | 4,386 | **0** | 6,635 | **0** |

* The median gain at the largest size is 9, 24 and 59 times for deg v ≥ 4. The least gain for 3 nodes is about 1.5 times.
* Rigid hub trees with hubs of 8, 11, 14 and 17 leaves, exact (`hangbig.py`): 101 pairs decided, 0 drops, 4 undecided.
* If this held at all sizes, E4 would only have to be shown for trees in which no bare path of 3 or more nodes hangs. I have no injection, and the path law ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) says one cannot simply hang the path on the line one holds.

## 5. Exact recursions

**What is exact.** L(T) · (mean number of leaves of y's kind that come off alone) = I(T′, v, p). It turns "T′ has ready lines" into "T has lines", but the unknown factor sits on the wrong side. Lines of T in which y does not come off alone are not seen by T′.

**No state tried closes the recursion** (`lin.py`). If a state of (line, p) decided how many lines of T it accounts for, weights w would exist with L(T) = sum of w(state). A least-squares fit over all (T′, p) must then have no remainder. It always has one:

| state | states at 9 nodes | variance left |
|---|---|---|
| slot of p | 8 | .17 |
| slot, number of inserts at p | 55 | .14 |
| slot, longest and shortest bracket at p | 146 | .14 |
| slot, brackets over the two gaps beside p | 233 | .11 |
| slot, degree of p | 48 | .16 |
| slot, degree, longest bracket, inserts | 520 | .08 |
| number of inserts at p | 9 | .18 |

There are 1,730 equations at 9 nodes, so 520 states failing is a real NO for these states. It says nothing about others.

**The class that is exact: any number of leaves on v.** **Lemma 3 (argued, not refereed).** *Fix a tree C with root v. The lines of C + m leaves on v are the placements of the nodes of C on slots 1..N such that the lengths of the brackets not at v are, as a set, the slots of the nodes not next to v.* A leaf of v has the length of its slot, and so does every neighbour of v; everything else has to balance by itself. So the only state is the greatest slot used by C, and the count for m + 1 is the count for m plus the placements that reach slot N + 1. The bracket rule for y does not depend on N either, so the same holds for I. (61 cases checked against the tables, 0 wrong.) These are whole-number points in finitely many cones, which is why such counts grow like a power of m and not faster.

## 6. Where a random model expects trouble, and what was there

*The model.* Lay down nodes at random and ask for all lengths different: about (0.1 N)^N labelled lines, up to a power of N. Divide by the symmetries. One hub with a share a of the nodes has about (aN)! of them. This gives less than one line for a = .8 up to several hundred nodes, for a = .7 up to about 90. So trees with one dominating hub away from v are where the model says zero.

*The truth there.* The counts are tiny but not zero:

* `(((()^k))()()[])`, deg v = 4: count 2, 3, 1, 2, 1, 2, 1, 2, … for k = 2 to 59. **For every even k ≥ 8 there is an explicit line** (argued, not refereed). N = k + 6; p on N − 1, the stem on N − 3, the hub on 1, y on N/2, the leaves of v on N and N − 2, the hub's leaves on all other slots. *Why:* the brackets 0-N, 0-(N−1), 0-(N−2), 0-(N−3), 1-(N−3), y-p have lengths N, N − 1, N − 2, N − 3, N − 4, N/2 − 1. The hub reaches slot 1 + d with length d, for all other d, and the slot left out, N/2, is y's. A hub bracket passes over slot N/2 exactly when it is longer than N/2 − 1. So y comes off alone.
* `((()^k)()()[])`: 4, 1, 4, 1, 3, 2, 3, 2, 4, 2, … growing by about 1 per 6 leaves to k = 59.

**Attacks on E4** (deg v = 4, 5, 6): 9,000 random trees with 1 to 4 inner nodes and big hubs, 18 to 34 nodes: 8,982 have a line, 18 undecided, 0 NO (`rnd.py`, `hub.cpp`). Random trees with hubs holding .55 to .9 of the nodes, 20 to 41 nodes (`dang.py`, `sat.py`): 149 have a line, 9 undecided, 0 NO.

**Attacks on W3** (deg v = 3): 2,412 trees with 1 to 3 hubs, up to 49 nodes: 2,304 have a line, 108 undecided, 0 NO (`w3hub.py`, `again.sh`, `wlist.py`; 13 of the 108 stopped at the solver's limit, 95 were not reached by the last run). Random trees on 18 to 34 nodes: 145 have a line, 4 undecided, 0 NO (`wsat.py`; 106 of the 145 without planted hubs). The undecided ones are mostly the larger trees with three hubs, so that is where a counterexample would have room.

The counter `hub.cpp` and the solver `sat.py` share no code, and both reproduce the known zeros.

## 7. What this means for E and PD, and what is missing

* **E.** "v of largest degree" is not what matters. Degree 4 is enough for every y (E4), degree 3 for some y (W3), as far as computed.
* **PD.** Lemma 1 for v agrees with PD4 ([README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)): both say trouble needs v of degree 1 to 3. E4 is the one-leaf part of PD4, now to 15 nodes for T′. Nothing here touches the demand that *one* line serves all leaves.
* **Closed off.** (a) Any positive lower bound for the share, or for a count that grows with N, over all trees (Lemma 2). (b) "A leaf elsewhere never hurts." (c) The seven recursions of §5.
* **Exactly missing:** a reason why I > 0 for deg v = 3, or for v without leaves. Lemma 1 works because v sits on the end slot, and p sits beside a gap that is already sorted. For any other node q neither is given.
* **Worth trying next.** (i) §4 for paths of 3: look for a map that changes the line, with the 1.5-fold cases as the test. (ii) W3 for deg v = 3 when the rest is one big hub plus a small tree: the counts are small and regular in k, so all k may be provable at once, as for the explicit line in §6.

## 8. Expected and found

| expected | found |
|---|---|
| least share keeps falling, least count does not grow because of leaves on v | right; the least count is exactly 1 for ever |
| without spare leaves the least count doubles per node | grows, but unevenly |
| a leaf elsewhere lowers the count in under 1 % | wrong: 3.3 % at 12 nodes |
| no small transfer matrix | right for the seven tried |
| zeros only for deg v ≤ 3 | right to 15 nodes |
| one-hub families at deg v = 4 hit zero at some size | wrong to k = 59 |
| W3 has rare zeros at degree 3 | none found |

## 9. Commands

```sh
cd src/count; mkdir -p out; for p in rows hub feat; do g++ -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done      # sat.py needs ortools
for n in 3 4 5 6 7 8 9 10 11 12 13 14 15; do out/rows $n > out/r$n; done      # 15 nodes: about 4 minutes on 3 cores, the rest under a minute together
python3 an.py 13; python3 mins.py 14; python3 mono.py 12; python3 weak.py 12; python3 weak.py 12 x; python3 model.py 14; python3 check.py
python3 hang.py 11 3; python3 hang.py 10 4; python3 ops.py 11 2; for F in 1 2 3 4 5 6 7; do python3 lin.py 9 $F; done
echo '(((()()()()))()()[])' | out/hub; echo '(((()()()()))()()[])' | SHOW=1 out/hub      # exact count; CAP and LIM bound it
python3 rnd.py 1 3000 4 | CAP=1 LIM=3000000 out/hub; python3 dang.py 1 14 25 40 4 | python3 sat.py 12 0 1
python3 w3hub.py 3 3 6 0 1; python3 wsat.py 1 400 18 34 3 10; python3 wsat.py 77 300 18 28 3 10 free
```

Scratch store, kind `ready`: one row per (T′, v, p), every v to 13 nodes, v of largest degree at 14; full tables for 14 and 15 nodes as `count/rows14.txt.gz` and `count/rows15.txt.gz`.
