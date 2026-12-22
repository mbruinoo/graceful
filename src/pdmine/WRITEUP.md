# What PD lines have in common: two candidates for an induction hypothesis

**PD.** *For every tree T and every node v of largest degree there is a graceful line with v on slot 0 from which every leaf, up to symmetries fixing v, comes off, alone or in a true pair, leaving a graceful line.*
A line like that, for any v, is called a **P line** here. Trees are written as nested brackets, v outermost. "Spare" = a leaf on v. X^j = j copies.

**What was found.**

1. **HUB3, the candidate that survived everything and has a step.** *Every tree has a graceful line in which each node with 3 or more leaves has a clean single or a clean pair among its own leaves.* It implies the conjecture. The clone lemma turns a HUB3 line of T into one of T with two more leaves on such a node,
   so it is enough to know it for trees with **at most 4 leaves on every node**. **Observation**: all trees on 3 to 16 nodes, and all 967 trees with 3 or 4 leaves on every leaf-bearing node to 21 nodes; 240 of 240 random trees on 18 to 26 nodes with at least three nodes of 3 or 4 leaves (§1).
2. **PD4: the condition on v is weaker than "largest".** *Every v of degree 4 or more has a P line, whatever the rest of the tree.* **Observation**: all trees to 17 nodes (72,791 pairs at 17), and no counterexample in attacks to 33 nodes. "Degree at least 4" survives adding a leaf anywhere; "largest degree" does not (§2).
3. **With one big star, PD4 is a finite question for each core.** Fix a tree and hang j more leaves on one of its nodes. The set of j for which there is a P line is, from some point on, **periodic** (argued for every such family, not refereed). A single good line with a clean set of k leaves on the big star settles j, j + k, j + 2k, … at once.
   299 such families are settled this way for every j from 6 on (§3).
4. **PD4 steps down by one leaf or one pair, with one family of exceptions.** For v of degree 4 or more, some P line loses a leaf or a true pair *not on v* and leaves a P line of the smaller tree. **Observation** to 17 nodes: the only exceptions are X(s, j) = `(()^s((())(()^j)))` with j even:
   v with s spares and one neighbour carrying two stars of 1 and j leaves. The leaf can even be chosen by a fixed rule (§4).
5. **A clone lemma for whole branches.** If one or two equal branches sit in a graceful line in the right way (condition F), every one of their nodes can be replaced by t copies side by side, for every t, and the line stays graceful. Argued for all sizes, not refereed (§5).
6. **The best one-line merger of 1 and 2 is dead.** CP(5) = "one P line that can be cloned at every node with 5 or more leaves at once" would have reduced PD4 to trees with at most 6 leaves per node. No miss on any tree to 15 nodes; it **Fails** at 16 (§3).
7. **Leaf and pair inserts alone do not reach everything**, even with v of any degree along the way: 3, 9, 35, 107, 310, 919, 2,729 pairs are missed at 9 to 15 nodes. With v of degree 4 or more: 0, 0, 0, 2, 0, 4, 11 (§6).
8. **Three shapes of line that are always there to 15 nodes** when v has degree 4 or more: the *two* longest brackets both hang on v; the shortest bracket ends in a leaf; both at once (this one checked to 16). A dozen other shapes are killed (§7).

**What is still missing.** For HUB3: a step that changes the *shape* of the tree, not only the number of leaves; for trees with at most 2 leaves on every node HUB3 is plain gracefulness. For PD4: a reason why some P line has the step. A P line of the smaller tree does not always extend; what is observed is that *some* does.

Nothing here is refereed. Expected results, written first, with what came out: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/expected.md). Killed sentences: [`kills.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/kills.txt). Novelty has not been checked against the literature.

---

## 1. HUB3

A set D of leaves is **clean** if every bracket passes over exactly as many nodes of D as it has shorter brackets of D below it in length ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). A clean single or pair can be doubled where it stands, and every other clean set stays clean
(the clone lemma, Proved in [`src/f2`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/f2/WRITEUP.md) §1).

```
 node w with 3 leaves, one of them clean        w with 5 leaves
   w ... a ... b ... c          double twice      w ... a a a ... b ... c      still a clean single on w,
             (a clean)          --------->                                     every other node's clean set untouched
```

**The step.** Let T have a node with 5 or more leaves. Take two of them off: the node still has at least 3. A HUB3 line of the smaller tree has a clean single there (clone it twice) or a clean pair (clone it once). The result is a graceful line of T, all other clean sets survive, and the doubled set
still contains a clean set of the same size at that node. So it is a HUB3 line of T. By induction, HUB3 for trees with at most 4 leaves per node gives HUB3 for all trees. ∎ (not refereed)

Credit: this is SS₃ of [`src/f2`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/f2/WRITEUP.md) with its two conditions dropped. There v has two spares and *every* leaf-bearing node has at least 3 leaves; here there is no v, and nodes with 1 or 2 leaves are allowed and nothing is asked of them.

| Statement | Status | Smallest counterexample |
|---|---|---|
| HUB3 | **Observation**, all trees on 3 to 16 nodes ([`hub.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/hub.cpp)) | – |
| HUB3, 3 or 4 leaves on each leaf-bearing node | **Observation**, all 967 such trees to 21 nodes ([`kern.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/kern.py), [`hubsat.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/hubsat.py)) | – |
| HUB3, random trees on 18 to 26 nodes, at least three nodes with 3 or 4 leaves | 240 of 240 found ([`hubatt.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/hubatt.py)) | – |
| HUB2: the same for nodes with 2 or more leaves | **Fails** at 13 | `((()())(()())(()())(()()))`, the only one to 14 nodes; two more at 15, three at 16 |
| HUB3 with v on slot 0, v of degree 3 or more | **Fails** at 17 (none to 14) | `((()()())(()()())(()()())(()()()))`; with v free it has one, and with five leaves on each star too |
| HUB3 with v on slot 0, v of degree 2 | **Fails** | one pair among those at 14 |
| HUB3 and P in the same line | **Fails** at 12, for v of degree 4 | `(()()()((())(()()()())))` |

**Any leaf will do, to 14 nodes.** For *every* leaf class of T there is a HUB3 line that loses that leaf, alone or with a partner, and leaves a HUB3 line which is itself reached from the single edge the same way: no miss at 3 to 12 and at 14 nodes (3,159 trees), one tree at 13, `(()()()()((())(()()()())))` ([`h3.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/h3.cpp)). **Observation**, 14 nodes.

## 2. Which v? (lead d)

Rooted trees with no P line, by the degree of v ([`all.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/all.cpp), [`cond.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/cond.py)); the totals agree with the record to 14, and 15 is new:

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| rooted trees | 20 | 48 | 115 | 286 | 719 | 1,842 | 4,766 | 12,486 | 32,973 | 87,811 |
| no P line | 1 | 1 | 5 | 6 | 14 | 16 | 34 | 44 | 83 | 105 |
| of these, v of degree 3 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 3 | 8 | 3 |
| of these, v of degree 4 or more | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

* **PD4 at 16 and 17 nodes.** 26,792 and 72,791 pairs with v of degree 4 or more: a line for every one, found by [`beam.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/beam.cpp) and re-checked as P lines by [`stepchk.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/stepchk.cpp).
* **Attack: a huge hub away from v.** 1,664 trees on 18 to 25 nodes: 1,655 found, 9 left open by the finder; the exact search ([`exact.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/exact.py)) finished on 6 of those and found a line each time. So 3 are undecided.
* **Attack: every core.** v with three small branches (at most 8 nodes together) and a star of 9, 10, 12 or 13 leaves near v: 718 of 718 trees to 22 nodes have a line.
* **Random trees**, v of degree 4 or more but not largest: 150 of 150 at 20 nodes, 149 of 150 at 24 (one open), 150 of 150 at 28 ([`rnd4.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/rnd4.py)).
* **The scarcest family known**, `(()(())(()(()))(()^j))`. Its exact number of P lines at j = 3 to 24 (12 to 33 nodes): 19, 12, 4, 3, 4, 4, 4, 4, 2, 3, 5, 3, 2, 3, 4, 3, 3, 3, 4, 3, 2, 3, while its graceful lines grow from 987 to 8,530. I expected a zero by j = 25; there is none to 24, and §3 says why.

Conditions that are not enough: *v at least as large as all its neighbours* **Fails** at 12 nodes for degree 2, `((())(((((())(()()))))))`, and at 13 for degree 3, `(()()((())(()()()()()())))`.

## 3. One big star

**Setting.** Fix a tree T₀ (the core), a node v and a node w. T(j) is T₀ with j more leaves on w. Which j have a P line?

**Claim (argued, not refereed).** From some j on, the answer is periodic in j. The same holds with "graceful line" in place of "P line".

*Why.* A line of T(j) is fixed by the slots of the core nodes, a fixed number of unknowns: the new leaves simply take all the other slots. Everything asked can be said with these unknowns, m, "+", "<" and "for every length L":

* *each length once*: for every L from 1 to m−1, exactly one of these holds: L is the length of a core bracket (and of only one), or exactly one of the slots w − L, w + L exists and is not a core slot;
* *y comes off alone or with z*: a rule about which of the brackets of length L, L+1, L+2 pass over y and z ([`src/pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md) §1); the bracket of length L is a core bracket or goes from w to w ± L.

Statements of this kind are Presburger arithmetic (whole numbers with + and < only). The sets of j they can describe are exactly the sets that become periodic (Presburger 1929, Ginsburg and Spanier 1966; quoted from memory). ∎

So for each core, "a P line for every j" is a question a finite computation can settle. The claim gives no bound on when the period starts or how long it is. It is about *one* star: with two big stars the lines are no longer fixed by boundedly many slots.

**The certificate: a cloneable line.** Take a P line and a clean set D of leaves of w. If the line with D doubled is again a P line, then so is every further doubling. So one line settles j, j + |D|, j + 2|D|, …

*Why.* Read the brackets from short to long and write for each how many of y, z it passes over: 0, 1 or 2. Whether the pair comes off depends only on which numbers stand next to each other or two apart. Doubling D repeats the entries of D's brackets on the spot.
A repeat makes no new neighbours. It can only push an allowed neighbouring block "0 2" to distance two, which is forbidden, and that shows at the first doubling. Leaves of w are served by D itself, which stays clean. ∎ (for pairs that use no leaf of D; [`clonep.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/clonep.cpp) also allows such pairs, and there the later doublings were tested:
about 560,000, none bad)

**What it settled.**

* Every core of "three small branches at v, at most 8 nodes together, and a star of j leaves on v or one step further" (296 families): cloneable lines at j = 6 and 7, with |D| = 1 or 2. One family, `(()(()())(()(()))(()^j))`, needs |D| = 4 for j even and has such lines at j = 6 and 8. So all 296 have a P line for every j ≥ 6.
* This explains the flat counts of the scarcest family in §2: 2 to 5 lines at every size, never zero.
* Three more, the ones that kill CP(5) and CP(6) below: a P line for every j ≥ 5. The thinnest is `((((())())(()^j))()()())` with 9, 15, 4, 3, 8, 4, 2, 1 lines at j = 5 to 12.
* Attack: every core of 8 to 11 nodes with v of degree 4 or more, and 10 or 11 more leaves on any one node other than v ([`starcores.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/starcores.py)): 3,164 of 3,164 trees have a P line.

**CP(b), the uniform version.** *One P line with v on slot 0 in which every node with b or more leaves, v included, has a clean set of 1 or 2 of its own leaves, and which stays a P line when all these sets are doubled together.* If CP(b) held for trees with at most b + 1 leaves per node, it would hold for all, and PD4 with it. Pairs missed, v of degree 4 or more ([`cpb.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/cpb.cpp)):

| nodes | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|
| pairs | 202 | 524 | 1,390 | 3,695 | 9,929 | 26,792 |
| b = 3 | 1 | 3 | 5 | 11 | 15 | |
| b = 4 | 0 | 1 | 1 | 6 | 3 | |
| b = 5 | 0 | 0 | 0 | 0 | 0 | **3** |

At 16 nodes: `(((())())(()()()()())(()()())())`, and with a star of 6 `((((())())(()()()()()()))()()())` and `(((())())(()()()()()())(()())())`, which kill b = 6 as well (all P lines checked). Clean sets of 4 repair the last two but not the first, nor the same core with a star of 7 at 18 nodes. **The number of leaves from which cloning works depends on the core.**
On trees with two to five big stars, 17 to 31 nodes, CP(5) was found for 127 of 138, the rest undecided; on all 84 trees with 5 or 6 leaves on every leaf-bearing node to 22 nodes it holds. So several big stars do not hurt it; small unequal branches beside one star do.

## 4. One step down

*Claim.* v of degree 4 or more. Some P line of T loses a leaf or a true pair that does not hang on v and leaves a P line for the same v.

* All trees to 15 nodes, by going through all lines ([`step.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/step.cpp)): the only exceptions are X(s, j), j even, s ≥ 3: j = 2 from 10 nodes, j = 4 from 12, j = 6 at 14 and 15.
* 16 and 17 nodes: a finder first, all lines for the rest ([`steploop.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/steploop.sh), [`exactstep.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/exactstep.sh)): the only exceptions are j = 2 and j = 4.
* **A fixed rule for the leaf:** *take any leaf not on v that has a sibling leaf; if there is none, any deepest leaf.* Every choice the rule allows works, except on X(s, j): checked exactly at 11 to 14 nodes and at 16 (26,792 trees, 2 exceptions, both X) ([`rulechk.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/rulechk.cpp), [`ruleloop.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/ruleloop.py)). At 17 nodes 71,790 of 72,791 trees are settled in favour of the rule; the other 1,001 were left open by the finder.
  Without the rule ("any leaf") there are more exceptions, and in all of them the chosen leaf has no sibling.
* The step still works inside the smaller class "P, and slot m−2 also hangs on v", to 15 nodes, with the same exceptions. Inside "P, and the shortest bracket ends in a leaf" there are more, from 9 nodes, `(()()((()))((())))`.

This is one step, not a chain: the smaller P line found need not have a step of its own. Chains are §6.

## 5. A clone lemma for whole branches

D = all nodes of one or more whole branches of a graceful line. A bracket is **outer** if one end is in D (it ties a branch to the rest) and **inner** if both are. For a bracket B let r(B) be the number of shorter brackets with an end in D, and c(B) the number of nodes of D strictly under B.

**Condition F.** The inner brackets fall into pairs of lengths l, l+1; and c = r for every bracket, except that the longer one of each pair has c = r − 1.

**Lemma (not refereed).** Under F, replace every node of D by t neighbouring copies. Hook an outer bracket's fixed end to all t copies, and the two ends of an inner bracket copy by copy in *reverse* order. The result is graceful, for every t.

*Why.* All new lengths are different because each old length gets its own block:

* A bracket outside D passes over c nodes of D and grows by (t−1)c = (t−1)r. An outer bracket of length l becomes t brackets of lengths l + (t−1)r, …, l + (t−1)r + t−1.
* An inner bracket hooked in reverse gives lengths l + (t−1)c + 2i, i = 0 … t−1, which jumps by 2. Its partner, one longer and with c one *smaller than its r*, has the same c, so gives l + 1 + (t−1)c + 2i. Together they fill 2t lengths in a row.
* So each bracket of D adds t−1 lengths to everything longer, which is exactly the shift (t−1)r. The blocks follow each other without gap or overlap. ∎

The smallest example, two legs of 2 nodes on v ([`fatpic.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/fatpic.py)); D = slots 1, 2, 3, 5, inner brackets 2 and 3:

```
 6 slots:   5: 0-5   4: 0-4   3: 2-5   2: 1-3   1: 0-1                  (v on 0; legs 0-1-3 and 0-5-2, a spare on 4)
 t = 2:     9: 0-9   8: 0-8   7: 0-7   6: 3-9   5: 1-6   4: 4-8   3: 2-5   2: 0-2   1: 0-1
```

* **Checked** from the definition: 157,220 sets of one or two equal branches with F, all lines to 11 nodes, t = 2, 3, 4, no exception ([`fat.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/fat.cpp)). The converse **Fails**: 177 sets work for these t without F.
* **Two different branch types at a node:** blowing up one leaves the other an F-set (198,172 cases to 10 nodes, none broken).
* **Two levels: Fails.** The clean set of a node *inside* D is lost in all 404 cases, smallest `(()(())(()))`, 6 nodes ([`nest.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/nest.cpp)). So the move is an induction on multiplicity at one place. It does not give "finitely many trees for each depth".
* **Do F-sets exist?** v of degree 3 or more on slot 0, a node w with b equal branches: at 14 nodes, none missing for b ≥ 4; for b = 3, 18 of 217 (branches of 2 nodes) and 2 of 24 (3 nodes) are missing.
* **FAT(5), a candidate:** *for v of degree 3 or more, one line in which every branch type with 5 or more copies on v has one or two copies forming an F-set.* It would bring every tree down to at most 6 equal branches on v. Seven branch types with 5 copies (to 21 nodes): all found.
  Of 51 larger mixtures 44 are found and 7 undecided after 40 s, none refuted ([`fsat.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/fsat.py), [`fchk.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/fchk.py)). With 4 copies it **Fails**: `((())(())(())(()))`, 9 nodes.

## 6. What leaf and pair inserts reach (lead b)

Start from the single edge. At each step hang one leaf or one true pair, and every line on the way must be a P line. **v may have any degree along the way**, which is the difference from the earlier count in [`src/pdstep`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdstep/WRITEUP.md) §3. Pairs (T, v) that have a P line but are never reached ([`reach.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/reach.cpp)):

| nodes | ≤ 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| missed, any v | 0 | 3 | 9 | 35 | 107 | 310 | 919 | 2,729 |
| of pairs with a P line | | | | | 4,732 | 12,442 | 32,890 | 87,706 |
| missed, v of largest degree | 0 | 1 | 0 | 4 | 11 | 19 | 77 | 279 |
| missed, v of degree ≥ 4 | 0 | 0 | 0 | 0 | 2 | 0 | 4 | 11 |
| P lines reached | | 1,243 | 4,225 | 15,421 | 53,212 | 190,967 | 657,359 | 2,315,806 |
| P lines in all | | 1,481 | 5,415 | 22,392 | 90,583 | 397,536 | 1,720,414 | 7,890,819 |

* The share of P lines reached falls from 84% to 29%, but the trees with v of high degree stay covered. At degree 5 the first three misses come at 15 nodes: `(()()()()((())(()^6)))`, `(()()()()((()())(()^5)))`, `(()()()()((()()())(()^4)))`. At degree 6 or more there is none to 15.
* Adding "glue two lines at a throat" as a move changes nothing. Allowing clean sets of 3 or 4 leaves helps: at 14 nodes the misses for v of largest degree go from 77 to 41.
* **One line from which everything comes off, all the way down: Fails** at every degree sooner or later. First failures: degree 5 at 11 nodes, `(()()()((()))(()(())))`, 6 at 12, 7 at 13, 8 at 14 ([`level.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/level.cpp)).

So an induction by leaves cannot carry a single line down in all directions. It must be allowed to choose the line after the leaf, as in §4.

## 7. The tournament of shapes (lead a)

Each sentence reads: *every (T, v) has a P line with …* Exact, all trees to 15 nodes ([`feat.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/feat.cpp)).

| Shape of the line | v of largest degree | v of degree ≥ 4 |
|---|---|---|
| **the two longest brackets both hang on v** | **Fails** at 5 and 7, no other miss to 15 | **Observation** to 15 |
| **the shortest bracket ends in a leaf** | **Fails** at 6, 7, 10, no other miss to 15 | **Observation** to 15 |
| both of these | – | **Observation** to 16 |
| all but at most 2 brackets pass over one gap | **Observation** to 15 | **Fails** at 13, `(()(())(()())(()()()()()))`; at most 3: Observation to 15 |
| even depths on one side of a gap, odd on the other, up to 2 nodes | **Observation** to 15 | not tabulated |
| all but at most 1 bracket pass over one gap | **Fails** at 8, `((())(())(()()))` | |
| a throat | **Fails** at 5, `((())(()))` | |
| the brackets on v are the longest ones | **Fails** at 5 | |
| all neighbours of v in the far half | **Fails** at 5 | |
| half of the leaf classes come off alone | **Fails** at 5 | |
| neighbours of v in order of branch size | **Fails** by 7 | |
| all cycles of π at most 3 / at most 4 | **Fails** at 8 / at 9 | |
| sorted pairs only | **Fails** at 10 (as in [`src/pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md) §1) | |
| the three longest brackets on v | | **Fails** at 12, `(()(())(()())(()()()()))` |

I do not expect the two rows with a fixed number of exceptions ("at most 2 brackets", "2 nodes") to hold for large trees.

**The hard shape (lead c).** 8,000 stored lines on 19 nodes with v among several branches of 3 or more nodes and no spare, against 120,175 other lines with v of degree 3 to 5 ([`hardlook.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdmine/hardlook.py)). The groups were not matched for degree or number of spares, so this is a description, not a cause:

| average | hard shape | others |
|---|---|---|
| slot of v's neighbours (1 = far end) | .84 | .87 |
| slot of the nodes two steps from v | .29 | .21 |
| slot m−2 also hangs on v | 56% | 91% |
| brackets that miss the best gap | 1.9 | 1.4 |
| shortest bracket ends in a leaf | 49% | 60% |

Without spares there is no free leaf to take the second longest bracket, and the clean two-sided picture (v's side near, its neighbours far) blurs.

## 8. What to try next

1. **HUB3 with a shape step.** Combine leaf cloning with the loop move of [`src/pdstep`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdstep/WRITEUP.md) §1 or with §5, to reach trees with at most 4 leaves per node from smaller ones.
2. **PD4 with one big star is now a finite question for each core.** Bound the period, or show that every core has a cloneable line; then only trees with two or more big stars, and thin trees, are left.
3. **Explain X(s, j).** It is the only obstruction to the one-step claim. For j odd, and for j = 6 with 5 or more spares, the step is there.

## 9. Commands

`mkdir -p out; for p in all reach level step stepchk rulechk own hub h3 fat nest feat topchk cpb clonep cleanp; do g++ -O3 -march=native -w -pthread -o out/$p $p.cpp; done; ./mklines.sh; pip install networkx python-sat`. `out/trees` and `out/plines` are built from [`tools/meet/referee/work_glue_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B), `../pdfind/beam` from `beam.cpp` there.

| Run | Gives | Time |
|---|---|---|
| `out/all N`, N = 3 to 15; `python3 cond.py N` | §2 table | 15: 3.5 min |
| `out/reach N sp` (`spg` glue, `spcg` larger clean sets) | §6 table | |
| `out/level N`; `out/step N 4` (`FILT=t`, `l`, `tl`) | §6, §4 | |
| `./steploop.sh FILE ROUNDS SEC`, `./exactstep.sh`; `python3 ruleloop.py OUT ROUNDS SEC EXACTN FILES` | §4 at 16, 17 | 5 to 30 min |
| `out/hub N`; `out/h3 N`; `python3 kern.py A B > F; ./hubpar.sh F 4 -free -t 60` | §1 | 1 to 5 min |
| `./cpb.sh N 4`; `./cploop.sh FILE ROUNDS SEC 5`; `./cpar.sh FILE JOBS -b 5 -t 60`; `out/lines < TREES \| out/clonep t`; `python3 starcores.py C J..` | §3 | 15: about 12 min |
| `out/fat N`; `out/nest N`; `B=5 ./fpar.sh FILE 4 -b 5 -t 40`; `python3 fatpic.py` | §5 | 1 to 3 min |
| `out/feat N`; `python3 hardlook.py FILE K` | §7 | |
| `python3 mk.py` | this file from `writeup.src` | |

`pd.h` is from [`src/pdstep`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdstep/WRITEUP.md); the finder and the exact search are from [`src/pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md).
