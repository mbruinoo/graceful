# Referee lobster_A: lobsters with enough leaves

**Result.** The theorem holds. I found no gap in the argument, in Steps 3 and 4 included, and every labelling I built from it with my own code is graceful.
Three things change in the wording, and one thing gets stronger:

* **One sentence is false as worded.** The opening says the labelling "even has a gap with every arc above it" for every lobster with an arm on each spine node. With a spine of **one** node and three or more arms
  it has not: the smallest case is one node with three arms of one leaf (7 nodes), and up to 14 leaves on the node do not help. It is right for two or more spine nodes. Theorem 1 itself is not affected.
* **Stronger, by hand:** with one arm on each of two spine nodes, Theorem 2 is *exactly* the least number of leaves, on each node separately. The write-up has this as an Observation from 71 cases; a short argument is in §3.
* **An explicit "enough"** is given below; the write-up only says that a number exists.
* **The leaf condition is not just an artefact, if the gap is wanted.** The smallest lobsters where every spine node (two or more) has an arm *and* a leaf, but no labelling with such a gap exists, have 14 nodes. For plain "graceful" nothing shows that leaves are needed.

Under review: [`src/lobster/WRITEUP.md`](../../../src/lobster/WRITEUP.md). I did not read any other referee's report on it. My programs are in [`work_lobster_A/`](work_lobster_A/). I did not check its literature section.

| Part | Verdict |
|---|---|
| Step 0, rings nest | **NO GAP FOUND** |
| Step 1, starting line | **NO GAP FOUND** |
| Step 2, handing over | **NO GAP FOUND** |
| Step 3, a loop exists | **NO GAP FOUND**; a simpler choice of starting points in §2 |
| Step 4, three nodes | **NO GAP FOUND**; two things left unsaid are supplied in §2 |
| Theorem 1 | **NO GAP FOUND** |
| Theorem 2 | **NO GAP FOUND**; for one arm each it is the exact least (§3) |
| Armed node left at the end | **NO GAP FOUND**. "The gap is lost" is too pessimistic for one arm: the gap survives |
| Opening paragraph, "even has a gap" | **FALSE** for a spine of one node with three or more arms (7 nodes); right from two spine nodes on |
| "Is Theorem 2 least for one arm each?" (Observation) | true, and now argued by hand (one reader so far) |
| Table "how many leaves are enough" | correct as upper bounds, mostly far too high (§4) |

## 1. What is actually proved

A *group* is one of: one node without arms; two neighbours that both have arms; three neighbours, the outer two with arms. A *ring* is a line of a group with the first spine node on the end slot, the last one beside the gap, and every arc over the gap.

**Statement.** Let a lobster have a spine that can be cut into such groups. In a group of two or three write

* k = number of arms in the group, g = greatest common divisor of their sizes, M = largest size divided by g;
* N = the larger of (sum of sizes on x1)/g and (sum of sizes on the other nodes of the group)/g;
* **B = (g + 1)(N + 1)(2M² + 1)^(k − 1)**.

If x1 and the last node of each such group have at least B leaves, and the middle node of a group of three at least (N + 1)B, the lobster is graceful, with a gap with every arc above it. So C = (N + 1)B serves all nodes. (B is my number; the write-up proves only that some C exists. B is huge and not meant to be good.)

* **Two nodes with the same number m of arms:** (sum of sizes on x2)/g − m leaves on x1 and (sum on x1)/g − m on x2 are enough (Theorem 2).
* **Every spine node has an arm, two or more spine nodes:** groups of two and three always suffice, for even and odd spines, and the gap is kept. The end node is a convenience here, not a need.
* **The left-over end node** replaces a last group. One arm: any number of leaves, *and the gap is kept*. m ≥ 2 arms: 5m − 4 leaves, graceful, no gap claimed.
* **One spine node only:** only the end-node rule applies. Graceful with 5m − 4 leaves; no gap in general.
* The write-up's example (one arm with 1 or 2 leaves and at least one leaf on every spine node) is stated for an even number of spine nodes. By the end-node rule it holds for odd numbers too.

"Depends only on nearby arms" is right: B uses the arms of one group.

## 2. Step by step

**Step 0.** The inner ring, n nodes, goes into the gap. Outer arcs grow by n, inner ones keep 1 to n − 1, and the last outer spine node is n slots from the far end of the filled gap, where the inner x1 sits. The joining edge passes over the whole inner ring, so also over its gap. The inner last node is beside the new gap. A group of one node with no leaves also works.

**Steps 1, 2.** Every arc runs from left of the gap to right of it, before and after a hand-over, since a leaf stays on its slot and its old and new parent are on the same side. So the gap survives. A leaf given up is always a leaf: positions 0 (the edge x1x2) and those of the arm centres are avoided. The new parent is right too: ups take leaves left of the gap to an arm of x1, downs take leaves right of it to an arm of x2.

**Step 3.**

* *Never stuck:* checked with the end points. Below 0 with only downs left we are at x₀ + (downs left) ≥ x₀ + (least h) ≥ 0. Above 0 with only ups left we are at x₀ − (ups left) < 0. Position 0 itself never occurs.
* *No position twice:* a repeat gives a balanced part (a′, b′). If it is not a multiple of (a, b), it cuts the space of solutions in something smaller, also with one arm each, where that space is a single line and the condition leaves only zero. If it is a multiple by a proper fraction, the denominator divides every size. Both cases closed.
* *Two arms on one node:* f₁ = f₂ is not a multiple of the balance equation, because that one also contains a down. Fine.
* *Inside the available leaves:* all positions lie strictly between −(largest h) and (largest f), so p = largest h and q = largest f are enough.
* *Simpler ending, with explicit numbers.* Take all f, h as multiples of g + 1 and start the g loops at −1, −2, …, −g. Each loop stays in its own remainder class modulo g + 1, never 0. So the loops cannot meet each other, 0, or an arm centre, and "very close together" is not needed.
* *Explicit f, h.* Put c = (sizes on x1, minus the other sizes)/g, R = 2M² + 1, T = R^(k−1). Take zᵢ = T·V (ups) or T·W (downs), with W, V the two sums; add yᵢ = c₁R^(i−2) for i ≥ 2 and y₁ = −Σcᵢ R^(i−2). Then Σcᵢzᵢ = 0. A part c′ balances only if its T-part and its y-part vanish separately, and
  the y-part is a number written in base R with digits c₁c′ᵢ − c′₁cᵢ of size at most 2M², so all digits are 0 and c′ is a multiple of c. All zᵢ are positive and below (N + 1)T; times g + 1 this is B.

**Step 4.** The down c is right: a centre c slots before x2 gives length P − c − j. Two things are not said:

* *How deep it goes.* The c-moves pile up below 0, down to about the sum of all of them, not just the largest. Those positions must still be leaves of x2, on slots 1 to p. This only asks for more leaves on x2 (the factor N + 1 above), and p is free, so nothing breaks.
* *Where the new leaves of x3 and x2 go.* Leaves of x3 beside the gap, leaves of x2 just before x3. Neither changes f, h or c, so all three leaf numbers are free upwards.

After the c-moves only ups and h-downs are left and the argument of Step 3 applies unchanged. Without arms on x2, the walk only climbs back from below and ends at x₀ < 0.

**Theorem 2.** Post number n near and post number f far have lengths that differ by g + 1 per step, and the next bunch fills the g lengths between two of them on either side. The arm posts are far posts number b₁/g, (b₁ + b₂)/g, … and near posts u, u − a₁/g, …; all different, none equal to x1 or x2, because every size is at least 1. This is where equal numbers of arms are used: an arm of size 0 would put two arms on one post.

**End node.** The numbers s and y − s swap their lengths. The y − s fall and the s rise from arm to arm, so they never repeat; s is skipped at most m − 1 times, since each skip is a difference of two centres. Let S be the sum of sizes, n = K + m + S. Largest s below the smallest half: K > 3m − 3. Largest half below the smallest y − s:
K > 5m − 5 for odd n, K > 5m − 6 for even n. So 5m − 4 is right. The recipe itself first failed lower down (last failures seen at K = 4, 7, 10, 15 for m = 2, 3, 4, 5, sizes to 5 or 3).

## 3. One arm each: Theorem 2 is exactly the least

*Claim.* Let x1 carry one arm of a leaves and x2 one of b leaves, g their greatest common divisor. A ring exists **if and only if** x1 has at least b/g − 1 leaves and x2 at least a/g − 1. (By hand; one reader so far, me.)

* Any ring of two nodes comes from the starting line by handing over: hang every arm leaf back on x1 or x2, and the line is the starting line. So there is one up f and one down h, with af = bh.
* From below 0 an up ends below f; from above 0 a down ends above −h. So all positions lie strictly between −h and f. On the f + h numbers from −h to f − 1, the rule "up if below 0, down otherwise" is a rotation. Its loops are the remainder classes modulo e = gcd(f, h).
* Since af = bh, f = e·b/g and h = e·a/g, and each loop has (a + b)/g moves. We need a + b moves, so exactly g loops. The class of 0 is forbidden. So e ≥ g + 1 and f ≥ b + b/g.
* The slots after x2 hold K1 leaves, one arm centre and b leaves given away, and must reach position f. So K1 + 1 + b ≥ b + b/g, which is K1 ≥ b/g − 1. The same for x2. ∎

Check: exact search, arms up to 5 leaves, one leaf (or more) too few on one node, up to 5 more than needed on the other: 508 cases, no ring; 25 of 25 at the bound. The rotation by brute force for a, b ≤ 12 agrees.

This is about *rings*. The whole tree with two spine nodes and one arm each is a caterpillar and has a gap labelling always (**Classical**, Rosa). So here the condition is a price for being able to go on along the spine.

## 4. Is the leaf condition needed?

**Observation**, all lobsters whose spine nodes all carry an arm, up to 17 nodes (9,746 spine words up to reversal; exact search; 17 words at 17 nodes undecided):

| | Words | A gap labelling exists |
|---|---|---|
| Inside (Theorem 2 pairs, at most one end node), gap claimed | 1,967 | all; all built by the recipe as well |
| Inside, end node with 2 or more arms, no gap claimed | 51 | all; the recipe's own line is graceful |
| Outside | 7,728 | 6,510 yes, 1,201 no, 17 undecided |

So most lobsters outside still have one, but not all. The smallest without:

| Spine | Smallest without any gap labelling | Nodes |
|---|---|---|
| 1 node | three arms of 1, no leaf | 7 |
| 2 nodes | arm 1 and no leaf; three arms of 1 (or arms 2, 2) and no leaf | 10 |
| 3 nodes | arms 1; 1, 2; 1, no leaves | 12 |
| 2 nodes, **each with a leaf** | arm 1 and one leaf; four arms of 1 (or arms 3, 3) and one leaf | 14 |

* In the 10-node row, leaves on the *second* node alone do not help (0 to 12 tried); one leaf on the *first* node does.
* One leaf per spine node was enough in all 119 words up to 13 nodes with two or more spine nodes; it fails for 2 of 125 at 14, 7 of 229 at 15, 14 of 433 at 16.
* All these trees are graceful anyway (all trees to 35 nodes are, by Fang's computation, as the write-up cites). The condition is a price for the gap, not known to be needed for gracefulness.
* Single nodes: eight sets of three to five arms, 0 to 14 leaves, no gap labelling in any of the 120 cases.

**Exact values for the write-up's table** (`triples.py`; least C so that C leaves on every node of the group give a ring for all arms in the row; more leaves can always be added):

| Arms | Two in a row: write-up / exact | Three, middle armed | Three, middle bare |
|---|---|---|---|
| 1 per node, up to 2 leaves | 1 / 1 | 5 / **1** | 1 / **0** |
| 1 per node, up to 3 leaves | 2 / 2 | 8 / **2** | 2 / **1** |
| up to 2 per node, 1 leaf | 2 / **1** | 9 / **1** | 2 / **1** |
| up to 2 per node, up to 2 leaves | 5 / **3** | 21 / **1** | 5 / **1** |

Three in a row is much cheaper than the walks suggest: 1 against 21 in the last row. That is worth following: the bound may come from the order of the moves (all c-moves first), not from the trees.

## 5. By hand, or by search

* **By hand:** Steps 0 to 4, Theorem 1, Theorem 2, the end node, and in this report B and §3.
* **By search:** the "how many leaves are enough" table, "two arms each need far fewer", the 71 cases (now replaced by §3), the whole section "What was tried first", and all of §4 here. None of it is used in the theorems.
* **Not checked by me:** the attempt tables, the literature table, "smallest member not found there". For the 36-node example I checked only that it has 36 nodes and satisfies Theorem 2.

## 6. My checks of the construction

`test_build.py`, own code; the tree is made from the parameters alone and compared with the labelling (lengths 1 to n − 1 once each, same tree with the spine marked, gap where claimed).

| Check | Cases | Wrong |
|---|---|---|
| Theorem 2 exactly at the bound: 1 arm (sizes to 14), 2 arms (to 6), 3 arms (to 3), every order | 2,355 | 0 |
| the same with extra leaves (pairs where the draw added none are counted in the row above) | 2,087 | 0 |
| Theorem 2, up to 6 arms, sizes to 280, common divisor 1, 2, 3, 7 and more | 300 | 0 |
| Theorem 1 with my explicit f, h: walk closes, stays within B | 81 pairs, 19 triples | 0 |
| those lines built and tested, up to 16,649 nodes (52 pair lines over 60,000 leaves not built) | 110 and 38 | 0 |
| end node, 0 to 6 arms, at 5m − 4 and above | 2,100 | 0 |
| whole lobsters, 1 to 40 spine nodes, all kinds of groups, 0 to 3 arms per node | 1,500 (1,284 with the gap) | 0 |
| controls: one leaf added, or moved to a neighbour | 513 | all caught |

```sh
cd tools/meet/referee/work_lobster_A && g++ -O2 -o exact exact.cpp
python3 test_build.py 1            # 1 min
python3 below_bound.py 5 5; python3 rotation.py; python3 endmin.py; python3 oneside.py
python3 small.py 15 3000000 0 1    # all words to 15 nodes; to 17: python3 small.py 17 1000000 1 2
python3 allone.py 8 9 10 11 12 13 14 15 16
python3 triples.py 2 2 5 3000000   # M m CMAX LIMIT
```
