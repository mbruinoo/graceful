# Re-number the smaller tree, then insert

**The question.** [README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) rules out an induction that puts one leaf (or a true pair) into the line it is handed. Allow one thing more: first change the line of the *smaller* tree T′, keeping the tree and keeping v on slot 0. How large must such a change be, and is there a property that feeds itself?

A line of T′ is **p-ready** if a leaf can go in at node p ([sorted-gap rule, README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). A **j-step** takes a line of (T′, v) to another line of the same (T′, v), at most j brackets changing place.

**What was found.**

1. **Three brackets are enough to get out of the zigzag trap, in every search that finished.** Start at the star, put in single leaves in an order of our choice, and use j-steps between inserts.
   With j = 3 every rooted tree with a node v of largest degree is reached, except two paths (5 and 9 nodes, v in the middle): exhaustive to 12 nodes. It also reaches the thin trees that kill towers of leaves and pairs: legs 50, 7, 1 (59 nodes), paths 50, 9 and 40, 12. (§3)
   With j = 2 and v of degree 3 or more: no miss to 15 nodes, one tree undecided of 67,500 at 16. **On paths j = 2 fails** (legs 40 and 8, exact).
2. **But no fixed j can serve every p by plain j-steps (§2).** *Argued for all sizes; not refereed.* There are trees G_b on 2b + 4 nodes, v of largest degree, in which the lines ready at one node and the lines ready at another are never joined by j-steps unless j ≥ b − 2. (Computed for b = 3, 5, 7, 9, 11: exactly j = b + 1.) So no property R of lines, however strong, gives "from an R line, every p can be reached by steps of bounded size", however many steps are allowed.
   Reason: a node with many leaves is **frozen** under small steps.
3. **A closed statement that needs no property at all, C(5):** *for every tree with v of largest degree and no leaf on v, some leaf y exists such that every line of T − y reaches one ready for y by 5-steps.* **Observation**, all trees on 7 to 14 nodes. If it held at all sizes the conjecture would follow. **I expect it to fail later**: C(2), C(3), C(4) fail from 7, 8, 12 nodes on, and about 1 % of the lines have no 3-step at all, at every size looked at. (§4)
4. **Why j = 2 dies and j = 3 lives: a count.** On paths a line has about 1.3 neighbours for j = 2 and about 5 for j = 3, *whatever the size*. That is below and above what a connected giant needs. For j = 3 one component holds .96 to .99 of the lines (.4 to .5 in some cases, mostly equal legs), and a tip-ready line is 1.3 to 1.6 steps away on average. (§5)

5. **One more move repairs the hubs, as far as looked (§4b).** Let a step also lift *one node with all its leaves, together with the leaves of v,* and lay them down again. With that and 3 other brackets, **one component serves every p**, for all trees T′ on 10 to 13 nodes (one exception each at 8 and 9), and on G_b and its relatives to 19 nodes and more. *Observation.*
6. **A property that feeds itself, in the data: "home" (§4c).** Home(T, v) = the largest component for these hub steps with 4 other brackets. *For every tree T that is not a star and every v of largest degree there is a leaf y not on v and a line in home(T − y) from which inserting y lands in home(T).* **Observation**, all T on 6 to 13 nodes, 0 exceptions; .9998 or more of *all* inserts from home land in home at 9 to 12 nodes. It would imply the conjecture. This is the strongest candidate left. It has not been tried on large trees.

**So the exact missing step** (§6): nothing found here says *why* the line one holds is in the large component. Everything positive above is a search result, not a rule. The negative in 2 is the one all-sizes statement.

What I expected first is in [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/renumber/expected.md). No literature search was made; no claim of novelty.

---

## 1. The coarse scan

All lines of all rooted trees (T′, v), v of largest degree, all p ≠ v with deg p + 1 ≤ deg v (`scan.cpp`).

| nodes of T′ | cases (T′, v, p) | none ready | share of ready lines: mean | median | smallest |
|---|---|---|---|---|---|
| 8 | 113 | **1** | .51 | .50 | .125 |
| 9 | 301 | 0 | .46 | .43 | .056 |
| 10 | 807 | **1** | .41 | .38 | .095 |
| 11 | 2,171 | 0 | .35 | .32 | .093 |
| 12 | 5,849 | 0 | .31 | .28 | .043 |
| 13 | 15,791 | 0 | .27 | .25 | .053 |

The two cases with none are the known exceptions of E: `(((()()))(())[])` with 14 lines and `(((()()))((()()))[])` with 15 (`[]` is p). In both, p is a leaf hanging on v, and the other branches of v are a small star on a stem, plus one more short branch. They are not far from ordinary cases: just few lines and an unlucky p.

**j-steps, all lines:**

| | 10 | 11 | 12 | 13 |
|---|---|---|---|---|
| rooted trees | 145 | 338 | 811 | 1,970 |
| all lines of the tree joined, j = 3 | 34 | 40 | 51 | 55 |
| j = 4 | 126 | 267 | 564 | 1,026 |
| j = 5 | 144 | 333 | 787 | 1,912 |
| j = 6 | 145 | 338 | 811 | 1,966 |
| share of (line, p) that reach a ready line, j = 1 | .45 | .39 | .35 | .30 |
| j = 2 | .72 | .67 | .63 | .58 |
| **j = 3** | .963 | .957 | .953 | .948 |
| j = 4 | .9986 | .9989 | .9990 | .9991 |
| most steps needed, j = 3 / 4 | 9 / 5 | 12 / 8 | 18 / 10 | 25 / 14 |

**Named moves**, share of (line, p) that reach a ready line (`named.cpp`):

| move | 9 | 11 | 12 |
|---|---|---|---|
| fold loops and unfold otherwise (§30), up to 2 / 3 / 4 nodes | .42 / .49 / .63 | .32 / .35 / .42 | .28 / .29 / .34 |
| transfers between two nodes, any number at once (§31) | .44 | .34 | .30 |
| take a leaf off and put it back elsewhere (the clone and sibling moves of §28, §29) | .48 | .36 | .31 |
| two brackets | .74 | .67 | .63 |
| two brackets + leaf off and in + transfers | .81 | .73 | .68 |
| re-hang up to 3 / 4 nodes | .89 / .99 | .83 / .99 | .79 / .99 |
| three brackets | .96 | .96 | .95 |

* Each named move alone adds little to the ready lines one starts with, and less with size.
* Folding *without* a bound joins everything, but only because every line folds to the star.
* Complement and reverse never apply by themselves: they send slot 0 to slot N, and v has to stay.
* A step to another tree and back through one two-bracket step each way ([§33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) is a 4-step.

**Smallest j that works for all trees:** for "all lines joined" 3, 5, 5, 5, 6, 6, 6, 7 at 6 to 13 nodes. It must grow, by the next section.

## 2. Hubs freeze: no fixed j serves every p

```
 G_b            v ---- b leaves            slots of c, b odd
                |                          w-ready lines:  among 2, 4, b+1     (low)
                w ---- l                   l-ready lines:  b+3, b+5, .., N-1   (high)
                |                          and a step that moves c must move at least b-2 brackets
                c ---- b leaves            N = 2b+3, nodes on slots 0 .. N
```

**Freezing (argued).** *Let c ≠ v have D brackets, and let every other node except v have at most e. A step that changes the slot of c changes at least D − e brackets.* Say c goes from slot x to slot x′. Any bracket at x that stays is afterwards a bracket of the node now on x. That node is not v and not c, so it has at most e brackets. ∎ In G_b: D = b + 1, e = 3, so at least b − 2.

**Theorem (argued, not refereed).** *Let b ≥ 5 be odd. In every line of G_b with v on 0 that is w-ready, slot(c) ≤ b + 1. In every l-ready line, slot(c) ≥ b + 3. So j-steps with j < b − 2 never join the two kinds.* Both kinds exist (F3 below; and c = N − 1, w = N, l = 1).

Write c, w, l for the slots too, B for the b slots of leaves of c, A for those of v.

*All lines of G_b.* v's brackets have lengths A ∪ {w}. All lengths together are 1..N, and so are all slots. Take both lists and cross out A ∪ {w}: the lengths |c − y| (y in B), |w − c|, |w − l| are exactly the numbers in B ∪ {c, l}. So y → |c − y| on B, c → |w − c|, l → |w − l| permutes B ∪ {c, l}. In B this splits into a set P ⊂ [1, c − 1] with y in P ⇔ c − y in P, a chain kc → … → 2c → c, and a chain of m numbers from some q down to l. The sizes give b = |P| + (k − 1) + (m − 1). Going up from l the chain is l, l + c, l + 2c, … or, when l < c, l, c − l, 2c − l, …. What is left must match: {|w − c|, |w − l|} = {kc, q}.
*Parity:* for b odd, c is even. (Add slot × degree over all nodes: the sum has the parity of 1 + 2 + … + N, which is also the sum of all slots. All degrees but those of v, on 0, and c are odd.)

**(i) c ≥ b + 2 is never w-ready.** Then 2c > N, so k = 1.
1. |w − c| = c would give w = 2c > N. So |w − l| = c and |w − c| = q. If w = l − c, then q = 2c − l with l > c, so the chain has the first form and q ≥ l > c > 2c − l: no. So w = c + l and q = l, with l < c. The first form gives m = 1. The second gives 2l = (m − 1)c, so l = c/2; but c/2 is its own partner, so that form does not exist there. So **B = P and w = c + l**. As b is odd, c/2 is in B. And c is even, so c ≥ b + 3.
2. Let s be a sorted gap and d = N + 1 − (number of brackets over it): brackets of length ≥ d cross s, shorter ones do not. w-ready means w = s − d or w = s + d − 1.
3. *w = s − d.* All of c, l, B, w lie below s, so only brackets of v cross. The number d is a length. It would belong to v's bracket to slot d, but d < s. Contradiction.
4. *w = s + d − 1, s > c.* w–c and w–l cross, with lengths l and c, so d ≤ l. Take x in [d, s − 1]. If x is in A, v–x is long but does not cross. If x is in B, length x belongs to the bracket of c − x, which does not cross. So [d, s − 1] ⊂ {l, c}: d = l, c = l + 1, w = 2c − 1 ≤ N, c ≤ b + 2. Contradiction.
5. *w = s + d − 1, s ≤ c.* w–c does not cross, so l < d. Look at the leaf on c/2: its bracket has length c/2 and crosses iff c/2 < s. So c/2 lies in [d, s − 1] or in [s, d − 1].
   * In [d, s − 1]: the slot s − 1 is not in A (as in 4). If it is in B, its bracket crosses, so c − (s − 1) ≥ d, while s + d − 1 = c + l gives c − (s − 1) = d − l. So it is l or c; but l < d ≤ s − 1 < c. Contradiction.
   * In [s, d − 1]: the slot d − 1 is not in A. If it is in B, length d − 1 is short, so the bracket of c − (d − 1) does not cross: c − (d − 1) ≥ s, but c − (d − 1) = s − l. So d − 1 is l or c. If l: s = c, but s ≤ c/2. If c: s = l ≤ c/2, and the same argument for slot c − 1 needs c − 1 ≤ c − l, so l = 1 = s and all slots 2..c − 1 lie in B: c − 2 ≤ b. Contradiction. ∎

**(ii) c ≤ b + 1 is never l-ready.** The same bookkeeping leaves a short list. Call the forms of the chain to l *up* (q = l + (m − 1)c) and *folded* (l < c, l ≠ c/2, q = (m − 1)c − l; then l and c − l are not in P, so |P| ≤ c − 3).
* *w = (k + 1)c, |w − l| = q.* Up: 2l = (k + 2 − m)c, and l is no multiple of c (those are taken), so k − m is odd and m ≤ k + 1. Folded: m = k + 2. Put b = |P| + k + m − 2 into (k + 1)c ≤ N = 2b + 3: this gives (k − 1)(c − 4) ≤ 1 (up, m = k + 1; folded) and (k − 1)(c − 4) ≤ −1 (up, m ≤ k − 1). So k = 1, or c = 4, or c = 2.
* *|w − l| = kc, |w − c| = q.* Up: w = l + kc and m = k. Folded: 2l = (m − k)c, so l = c/2, no. With l > c: (k − 1)(c − 4) ≤ 0. With l < c: (k − 2)(c − 4) ≤ 0, or l = c/2 and (k − 2)(c − 4) ≤ 2. The only extra pair with c even is k = 3, c = 6, l = 3, where |P| = b − 4 is odd although 3 is not in P: no. For k = 2, c > 4 and l = c/2 the same parity rules it out.
* For k ≤ 2 and c > 4 the size of P then forces c = b + 1: F1 to F4. For c = 2 and c = 4, P is a subset of {1} or {1, 2, 3}, and its parity fixes it: F5 to F0.

| | c | w | l | B |
|---|---|---|---|---|
| F1 | b+1 | 2c | c/2 | 1..b without l, and 3c/2 |
| F2 | b+1 | 2c | any l < c, not c/2 | 1..b without l, and 2c − l |
| F3 | b+1 | N | b+2 | 1..b |
| F4 | b+1 | N | 1 | 2..b−1, 2c, c+1 |
| F5 | 2 | 2k+2 | 2k−b, (b+1)/2 ≤ k ≤ b | 4, 6, .., 2k and l+2, l+4, .., w−l |
| F6 | 2 | l+b+1 | odd, 3 ≤ l ≤ b+2 | 1; 4, 6, .., b+1; l+2, .., l+b−1 |
| F7 | 4 | 2b+2 | 2 | 1, 3, 6, 8, .., 2b |
| F8 | 4 | 2b+2 | 1 or 3 | 2, 4−l; 8, 12, .., 2b−2; 8−l, 12−l, .., w−l |
| F9, b = 2k+1 | 4 | N | 5 | 1, 2, 3; 8, 12, .., 4k; 9, 13, .., 4k+1 |
| F0, b = 2k−1 | 4 | N | 1 | 2; 8, 12, .., 4k; 5, 9, .., 4k−3 |

These are 2b + 8 lines; together with (i) the count agrees with a plain listing of all lines at b = 5, 7, 9, 11 (37, 98, 314, 1,145). l-ready means l = s − d or l = s + d − 1.

* *c = b + 1, s ≤ c.* w–c does not cross and is at least c long, so d > c, and s + d − 1 > c. In F1, F2, F4 l < c. In F3 its length is c + 1, so d ≥ c + 2 > l. And s − d < 0.
* *c = b + 1, s > c.* No leaf bracket of c to the left crosses. Leaf 1 (F1, F3, F2 with l ≠ 1) gives d ≥ c; leaf 2 (l = 1) gives d ≥ c − 1, and s = d + 1 > c gives d ≥ c again. So s + d − 1 > l in every case and s = d + l; then d, .., s − 1 are l slots in a row, at or above c, none in A ∪ {w}. F1, F3: too few such slots. F2, l ≥ 2: only c and 2c − l, not neighbours. F2, l = 1: d = c or 2c − 1; the leaf on 2c − 1 crosses with length c − 1, or w–c crosses with length c: too short. F4: d = c, c + 1 or 2c; crossing brackets of length 1, c, c + 1: too short.
* *c = 2, s ≥ 3.* Leaves y > 2 of c: y ≥ s ⇔ y ≥ d + 2. If l = s + d − 1, then w–l does not cross, so w − l < d ≤ l − 2; but w − l = b + 2 (F5) or b + 1 (F6). If l = s − d: no y of B in [d + 2, d + l − 1], and [d, s − 1] avoids A ∪ {w}. For l ≥ 5 there is no room; l = 3 gives d = 1, s = 4: then all brackets must cross, and c–1 does not (F6), or slot 1 is in A (F5). For l = 1 (F5), d + 1 is not in B, so d = w − 1, s = w, and w–c crosses with length d − 1.
* *c = 2, s ≤ 2.* s = 2, l = s − d: all brackets must cross; no. s = 2, d = l − 1: w–l does not cross, so w − l < l − 1 ≤ b + 1; no. s = 1, d = l: w − l < l leaves F6 with l = b + 2, but slot 3 < l is in A.
* *c = 4.* If s ≤ 4, w–c does not cross, so d > 2b − 2; too long for l ≤ 5. So s ≥ 5. l = s + d − 1 needs l = 5, d = 1: all brackets cross; no. So d = s − l and [d, s − 1] avoids A ∪ {w}; leaves y > 4: y ≥ s ⇔ y ≥ d + 4. F7: d = 3, s = 5, and 4–6 crosses with length 2. F8, l = 1 and F0: no leaf of c on d + 1, d + 2, d + 3, so d is the last slot before w, s = w, and w–c is too short. F8, l = 3: d + 3 not a leaf leaves d = 3, but the bracket 1–4 has length 3 and does not cross s = 6. F9: d = 1, s = 6: not all cross. ∎

*Checks.* `listcheck.py`: the ten families are the full list, b = 5 to 29. `gb.py`: none of them l-ready, every odd b to 61. `hubcheck.py`: all lines at b = 5 to 11, (i) holds. `hubslot.py`: slots of c in ready lines, from a listing that knows nothing of the formulas.

**The threshold is really about b**, not b − 2: the least j for which one component serves every p is

| b | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| least j | 4 | 3 | **6** | 0 | **8** | 3 | **10** | 0 | **12** | 3 |

For even b a few lines serve everything. For odd b parity keeps c even, and the two halves separate.

**A smaller example of a stuck line (argued).** v with b leaves and a child x, x with a child c, c with b leaves; 2b + 3 nodes, N = 2b + 2. The same bookkeeping gives exactly three lines for b ≥ 2: c = 1; c = b + 1; and

`Z:  x = N, c = 2, leaves of c on 1, 4, 6, .., 2b, leaves of v on 3, 5, .., 2b + 1.`

Z differs from the other two in at least floor(3b/2) of the 2b + 2 brackets. For b even Z is not x-ready, the other two are. (Checked for b = 2 to 59, `zcheck.py`.) So **C(j) without a choice of leaf fails for every j**: some lines cannot reach a ready line by bounded steps.

**What it does not say.** It does not touch E. It does not touch inductions that *choose* the leaf: in G_b one takes a twin leaf of a hub first, and the sibling lemma (§28) helps when its twin comes off alone.

## 3. Order of leaves free: the survivor

**Reach(j)**: the lines got from the single edge by single-leaf inserts and j-steps, v on slot 0 throughout.

Exact, every line (`reach.cpp`); rooted trees that have a line but none in Reach(j):

| nodes | v of degree ≥ 3: j = 0 | 1 | **2** | 3 | v of largest degree: j = 1 | 2 | **3** | share of all lines in Reach: j = 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 4 | 2 | **0** | 0 | 4 | 2 | 1 | .32 | .67 | .935 |
| 10 | 18 | 7 | **0** | 0 | 8 | 2 | **0** | .20 | .59 | .934 |
| 11 | 56 | 11 | **0** | 0 | 12 | 2 | **0** | .11 | .50 | .925 |
| 12 | 180 | 34 | **0** | 0 | 27 | 1 | **0** | .06 | .43 | .918 |

* The misses for j = 2, 3 and v of largest degree are all paths. For j = 3: legs 4, 4 (9 nodes) and 2, 2 (5 nodes).
* *Larger, a search that keeps at most 60 lines a tree* (`up.cpp`, cannot say NO), j = 2, v of degree ≥ 3: found for all 3,485, 9,302, 24,976 rooted trees at 13, 14, 15 nodes and 67,499 of 67,500 at 16.

**Thin trees** (`spid.cpp`, v the centre):

| legs | nodes | leaves and pairs only (§32) | j = 1 | j = 2 | j = 3 |
|---|---|---|---|---|---|
| 14, 6, 1 | 22 | NO | NO | found | found |
| 15, 5, 1, 1 | 23 | NO | | found | |
| 24, 7, 1 | 33 | | NO | found | |
| 50, 7, 1 | 59 | | | found | found |
| 52, 6, 1 | 60 | | | found | |
| 60, 7, 1 | 69 | | | found | |
| 40, 5, 1, 1 | 48 | | | found | |
| 20, 20, 19 | 60 | | | found | |
| path 8, 3 | 12 | | | found | found |
| path 40, 8 | 49 | | | **NO** | found |
| path 24, 17 | 42 | | | | found |
| path 40, 12 | 53 | | | | found |
| path 50, 9 | 60 | | | NO | found |

NO is exact: every set of lines was closed completely. Everything inside the box "legs at most 40 and 8" is found with j = 3 except 2, 2 and 4, 4. With single leaves only, legs 13, 6, 1 already have no tower. For 94, 7, 1 the search with 100 lines per spider ran out; undecided.

**Bushy attack trees** (15 kinds, `../pdfind/fam.py`; `target.cpp` adds the missing leaves one at a time, smallest branch first when it can; found or open, never NO):

| nodes | j = 2 | j = 3 |
|---|---|---|
| 20 | 24 of 30 | 30 of 30 |
| 30 | 20 of 30 (14 s each) | **15 of 15** (slowest 110 s) |
| 40 | 8 of 30 (20 s each) | 7 of 15 (220 s each; the other 8 ran out of time, at 32 to 39 nodes) |

With j = 2 the search often stops for lack of lines, not of time, above all on trees whose inner nodes all have degree 3. That is no NO (few lines are carried along), but I would not bet on j = 2 for bushy trees either.

## 4. The tournament of properties

Wanted: R with (i) every (T′, v) has an R line, (ii) an R line reaches a ready line, (iii) after the insert we can get back to R.

| property R | what happens |
|---|---|
| **any line**, every p, fixed j | **Fails** for every j (§2, line Z) |
| **any property**, every p, fixed j | **Fails** for every j (§2, G_b) |
| one line ready at every p at once | **Fails** at 5 nodes; at 13 nodes 1,805 of 1,970 trees have none |
| one component of the 2-step graph serves every p | **Fails** at 6 nodes; 276 of 1,970 at 13 |
| the same, 3-steps | **Fails** at 8 nodes; 3, 3, 3, 3, 2, 7 trees at 8 to 13 |
| the same, 4-steps | **Fails** at 8 nodes; 1, 1, 0, 0, 0, 1 trees at 8 to 13; and G_b |
| *the largest* component of the 3-step graph serves every p | **Fails** at 8 nodes; 72 of 1,970 at 13 |
| **any line, some leaf y**: C(j) | table below; C(5) stands to 14 nodes |
| a line from which some leaf comes off alone, some leaf y: C′(j) | (iii) is then free, as an insert gives such a line; table below |
| in Reach(3), some leaf y | stands (§3); not a property one can see on the line |

C(j): *for every T with v of largest degree and no leaf on v there is a leaf y so that every line of T − y reaches, by j-steps, one ready for y.* (A leaf on v can always go in last, on the last slot.) Trees T with no such y (`closed.cpp`, exact):

| nodes of T | trees | C(2) | C(3) | C(4) | C(5) | C′(3) | C′(4) |
|---|---|---|---|---|---|---|---|
| 9 | 10 | 10 | 4 | 0 | **0** | 1 | 0 |
| 10 | 21 | 19 | 3 | 0 | **0** | 2 | 0 |
| 11 | 50 | 50 | 21 | 0 | **0** | 11 | 0 |
| 12 | 119 | 119 | 102 | 1 | **0** | 51 | 0 |
| 13 | 298 | 298 | 268 | 7 | **0** | 212 | 3 |
| 14 | 731 | 731 | 705 | 62 | **0** | 641 | 15 |

C(j) is the cleanest form of the step: the hypothesis is just "T − y has a line". The first failure of C(4) is `((()())(()())(()())(()))`. The pattern of the table says each fixed j dies a few nodes after the last; asking that a leaf comes off alone buys about one node.

## 4b. Lifting a hub

An **H(j)-step**: choose a node x of the first line and a node x′ of the second. Brackets of *leaves* of x, x′ and v are free (a length may change place at no charge if it belongs to such a leaf before and after). At most j other brackets change place. It is not a bounded step, but it is easy to describe: the inner nodes hardly move, the leaves of one hub and of v are dealt again.

*H(j): for every (T′, v), v of largest degree, one component of the graph of H(j)-steps holds a ready line for every p that has one.* Trees T′ without such a component (`LIFT=1 out/cover`), next to the plain j-steps:

| nodes of T′ | trees | plain j = 2 | plain j = 3 | H(2) | **H(3)** | H(4) | H(3), largest component only |
|---|---|---|---|---|---|---|---|
| 8 | 29 | 7 | 3 | 2 | 1 | 0 | 1 |
| 9 | 63 | 15 | 3 | 1 | 1 | 0 | 1 |
| 10 | 145 | 26 | 3 | 0 | **0** | 0 | 0 |
| 11 | 338 | 60 | 3 | 3 | **0** | 0 | 0 |
| 12 | 811 | 125 | 2 | 3 | **0** | 0 | 0 |
| 13 | 1,970 | 276 | 7 | 4 | **0** | 0 | 1 |

* The two exceptions of H(3): `((()())(())(()))`, 3 lines, and `(((()()))(())(()))`, 13 lines. For H(4) there is none from 8 to 13 nodes.
* *Hub families*, where plain steps need j as large as the hub (`fam.py` B, C, D at 10, 12, 14, 16, 18, 19 nodes; `tied.py`, 7 to 17 nodes; G_b for b = 5, 7, 9, 11): H(3) holds on all of them, and G_b needs only H(2).
* Not tested: bushy trees beyond 13 nodes that are not hub families, and thin trees, where H(j)-steps are hardly more than j-steps. By §5 the giant component should be there for thin trees too.


## 4c. Home to home

**Home** of (T, v): the largest component of the graph of steps on all its lines. The statement: *T not a star, v of largest degree ⇒ some leaf y not on v and some line of home(T − y), ready for y, whose insert lies in home(T).* The degree of v never changes, so the chain goes down to the star. Unlike "in Reach", home is defined from T alone, and all three points (i) to (iii) of the tournament are asked for at once.

Trees T with no such leaf (`home.cpp`, exact):

| nodes of T | 6 to 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|
| trees (not the star) | 47 | 62 | 144 | 337 | 810 | 1,969 |
| plain 3-steps | | 3 | 6 | 20 | 47 | |
| plain 4-steps | | 0 | 0 | 3 | 3 | |
| hub steps, 3 other brackets | 0 | 0 | 1 | 1 | 1 | 1 |
| **hub steps, 4 other brackets** | **0** | **0** | **0** | **0** | **0** | **0** |

* The exceptions of the third row at 10, 11 and 12 nodes are paths with one leaf on v (legs 8, 1; 9, 1; 10, 1); at 13 nodes it is `(((()()())(()()()))()()())`.
* With 3 other brackets, for *every* p rather than some leaf: of 5,849 cases (T′, v, p) at 12 nodes, home is ready at every p, and in 4 cases every insert lands outside; 3 of 2,171 at 11. Share of all inserts from home that land in home: .988, .993, .995, .997, .997 at 8 to 12 nodes.
* With 4 other brackets: at 12 nodes home is ready at every p, no p has every insert outside, and .99997 of all inserts land in home. The only (T′, v, p) with home not ready, at 6 to 12 nodes, are the two of §1 that have no ready line at all.
* What §5 suggests (not proved): for long thin trees the lines outside home stay a positive share, so "every insert lands in home" will not become true. "Some insert does" only gets easier as the number of ready lines grows.

## 5. Why: counting neighbours

To choose j brackets there are about N^j ways, and putting them back with the same lengths asks for j coincidences of size 1/N each. So the number of j-steps from a line of a thin tree should not depend on N. **Observation** (`pathcc.cpp`, every line; v inside a path or centre of a spider):

| legs | nodes | lines | neighbours, j = 1, 2, 3 | no neighbour, j = 2, 3 | largest component, j = 2, 3 | mean steps to a tip-ready line, j = 3 |
|---|---|---|---|---|---|---|
| 9, 4 | 14 | 1,021 | .5, 1.4, 4.9 | .24, .016 | .02, .98 | 1.1 |
| 11, 4 | 16 | 4,800 | .4, 1.2, 4.7 | .33, .021 | .01, .96 | 1.5 |
| 13, 4 | 18 | 37,072 | .4, 1.3, 5.9 | .29, .011 | .003, .98 | 1.3 |
| 10, 7 | 18 | 42,225 | .4, 1.3, 5.1 | .28, .012 | .002, .98 | 1.3 |
| 9, 9 | 19 | 56,177 | .3, .9, 3.1 | .40, .060 | .001, .41 | 1.5 |
| 7, 5, 3 | 16 | 70,296 | .7, 2.1, 8.1 | .13, .003 | .30, .997 | 1.3 |
| 8, 7, 1 | 17 | 106,704 | .4, 1.3, 5.4 | .28, .010 | .003, .99 | 1.6 |

* With about one neighbour each, the graph falls into crumbs; with five, one giant component appears. That is the difference between j = 2 and 3 on paths. The trees with three legs sit near the edge for j = 2.
* Tip-ready lines are .12 to .24 of all lines here (equal legs count twice), so a walk in the giant component meets one at once.
* **The price:** a share of about 1 % of the lines has no 3-step, and this share does not go away with size. So for any fixed j I expect lines without any j-step on long thin trees, and then C(j) has to fail. *Expected, not proved.*

## 6. The exact missing step

* **What would close the induction:** a condition on a line that can be *read off the line*, that forces a j-step towards a ready line, and that the insert restores. Being in the giant component does this in every case looked at, but it is a statement about the whole set of lines.
* **What it cannot be:** a condition that serves every p with bounded steps (§2). It must name the leaf. With steps of bounded size, hubs must be filled by twins (§28); otherwise they have to be lifted whole (§4b).
* **Next.** (a) Home to home (§4c) on trees of 20 to 40 nodes, where home can only be sampled; and why an insert should stay home. If L and L′ differ in j brackets and both take a leaf at p in the *same* gap, the grown lines differ in at most j brackets when p is on the same slot in both, in at most j + 1 when not. (Argued: a bracket that stays crosses the gap in both lines or in neither, so it grows alike in both; the new bracket is the possible extra one. Checked on 3.2 million random pairs, `liftcheck.py`.) So it is enough to understand steps that keep a sorted gap. (b) C(j) with j growing slowly, say like log n: nothing here speaks against it, and by §5 it is what the count suggests. For the conjecture that is as good as a fixed j.
* The difficulty is not the size of the step but that the coincidences of §5 are only there on average.

## 7. Commands

```sh
cd src/renumber; mkdir -p out; pip install networkx
for p in scan lonely cover named closed reach up famj spid pathcc target home; do g++ -std=c++17 -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done
for n in 8 9 10 11 12 13; do out/scan $n; done; out/scan 13 1 6            # section 1 (second number 1: v of largest degree; third: print stuck lines)
for n in 9 11 12; do out/named $n; done; for n in 8 10 12 13; do out/lonely $n; done
python3 fam.py A | out/famj; python3 fam.py B 18 | out/famj | python3 top.py 3   # section 2
SHOW=1 out/famj "(((()()()()())())()()()()())"; python3 hubslot.py 11; python3 gb.py 61; python3 listcheck.py 29; python3 gb.py 9 show; python3 hubcheck.py 11; python3 zcheck.py; python3 liftcheck.py   # the last one belongs to section 6
for j in 0 1 2 3 4; do out/reach 12 $j; done; out/up 16 2 60 1             # section 3; the last one 5 min
out/spid 0 3000 1 14 6 1; out/spid 2 1000 1 50 7 1; ALL=1 out/spid 3 1000 1 40 8; out/spid 2 20000 1 40 8
python3 ../pdfind/fam.py all 30 1 1 | out/target 3 30 3000 40 200
for n in 8 9 10 11 12 13; do out/cover $n 1 3; out/closed $n; done         # section 4
for n in 8 9 10 11 12 13; do LIFT=1 out/cover $n 1 3; done; python3 fam.py C 18 | LIFT=1 out/famj | python3 top.py 2; python3 tied.py | sort -u | LIFT=1 out/famj | python3 top.py 2   # section 4b
for n in 5 6 7 8 9 10 11 12; do out/home $n 3; out/home $n 4; done; for j in 3 4; do LIFT=0 out/home 11 $j; done   # section 4c
out/pathcc 13 4; out/pathcc 8 7 1; DEG=60 DIST=60 out/spid 3 400 1 18 11   # section 5
```

`target` and `spid` with a clock or a cap vary a little from run to run.
