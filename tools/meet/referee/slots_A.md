# Referee A on `src/slots`: balance rule, tails, crowds, marked joining, and the 19-node Conjecture

**The Conjecture is false at its own starting size.** One branch on 19 nodes breaks it: `((()((()())(()())))(()((()())(()()))))`. Its root carries two equal branches and every node has at most 3 edges. Balance allows slots 0, 2, 4, 6, 8, 10, 12; the root reaches 0, 4, 6, 8, 12. **Slots 2 and 10 are impossible**, and it is no tail. My tree search and SAT (three solvers) agree.
**With "from 20 nodes on" it survives so far.** I searched all branches at 20 nodes (676,157) and at 21 nodes (1,563,372): 41 tails each, nothing else (Observation).
**The four all-sizes arguments hold: no gap found.** One remark after Lemma 1, about Rosa's parity condition, is wrong and should go; nothing rests on it.

| Item in [`WRITEUP.md`](../../../src/slots/WRITEUP.md) | Verdict |
|---|---|
| Lemma 1, balance rule | **NO GAP FOUND**; exactly equivalent to "the lengths add up" (§1) |
| Its use for the slots of a root | **NO GAP FOUND**; one word to add: the edge above the root is not counted |
| Remark "Rosa's parity condition is contained in it" | **FALSE** as argued, for trees (§1) |
| Explanation of the missing middle of bare legs on 5, 9, 13, … nodes | **NO GAP FOUND** |
| Lemma 2, tails | **NO GAP FOUND**; one wording repair (§2) |
| Lemma 3, a crowd freezes the root | **NO GAP FOUND** (§3) |
| Marked joining rule | **NO GAP FOUND**; needs a convention for a single node, and it is exact for a joined line, not for a whole marked set (§4) |
| Lemma 4, wide node (added later) | **NO GAP FOUND**, for k = 0 and k > 0 (§6b) |
| Its consequence: a tree of diameter 4 has a line with a gap exactly when it is a caterpillar | **NO GAP FOUND**; the "when" half is Classical (Rosa), as they say |
| Tables of §1 and §3 | reproduced: all branches to 16 nodes, at most 3 edges to 18 nodes, every number compared is equal (§5) |
| Conjecture, N(3) = 19 | **FALSE**; smallest counterexample above, 19 nodes, the only one of that size (§6) |
| H(D) "for every D, from some size N(D) on" | not touched; it needs N(3) ≥ 20 |

By the notebook's rule, "Proved" also needs the second referee.

Reviewed: the write-up as of commit [`8d393a56`](https://github.com/mbruinoo/graceful/blob/8d393a56/src/slots/WRITEUP.md). Its later §6 was added afterwards; Lemma 4 (wide node) is refereed in §6b below, the rest of that section is not.

## 1. Balance rule

**My derivation.** Let n = f + g, with f and g nodes on the two sides of the gap, places counted from the outside. Every edge crosses the gap. So its ends have labels i and n − 1 − j, and its length is n − 1 − i − j. The lengths 1 … n − 1 add up to n(n − 1)/2. Summing over the n − 1 edges gives

(n − 1)² − Σ deg(v)·place(v) = n(n − 1)/2, so **Σ deg(v)·place(v) = (n − 1)(n − 2)/2**.

Write x(v) = place(v) − (side size − 1)/2. Each edge has one end on each side, so the degrees on each side add up to n − 1. The middles therefore contribute (n − 1)(f − 1 + g − 1)/2 = (n − 1)(n − 2)/2, and what is left is **Σ deg(v)·x(v) = 0**. On each side the places are 0 … (size − 1), once each, so Σ x(v) = 0 there. Subtracting gives **Σ (deg(v) − 1)·x(v) = 0**.

* **Equivalence.** Every step can be reversed, given that places are used once each and every edge crosses the gap. The write-up's form says exactly that the lengths have the right *sum*. It does not say that they are different, so it is necessary and not sufficient.
* **Leaves** have factor 0 and drop out one by one. Their places still count: they are what the other nodes leave free.
* **Direction.** Place grows towards the gap, so "positive towards the gap" is right on both sides. Turning a line inside out changes every sign, so the allowed slots are symmetric.
* **Two nodes:** both are leaves, the sum is empty. **A single node:** it has 0 edges, so it is not a leaf and has factor −1, but it stands in the middle of its side: −1 · 0 = 0. **An empty side** happens only there and adds nothing. No exception is needed.
* **Use for a root.** "Number of edges" must mean edges *inside the branch*. The write-up's word list counts the edge above the root for "at most D edges", so Lemma 1 should say that it does not. A slot is ruled out only when no way of placing *all* the other nodes gives sum 0. That is how the tables count (§5).

**The remark on Rosa's parity condition does not work for trees.** It says: if all degrees are odd, divide by 2, and the number of odd terms "depends on the numbers of edges alone".
* If all degrees of a tree are odd, the degrees on one side add up to n − 1, which is odd, so both sides have an *odd* number of nodes. Distances from the middle are then whole numbers, even or odd depending on the place. So the number of odd terms depends on the places. In the 6-node tree with two adjacent nodes of degree 3, distances 0, 0 and 1, −1 both give sum 0, with no and with two odd terms.
* Among the 300 branches to 14 nodes with only odd degrees, balance never forbids every slot (Observation).
* Rosa's condition is about graphs in which every degree is *even*; no tree is one. **Repair: delete the bullet.**

**Bare legs.** All inner nodes have factor 1. The side without the ends sums to 0 by itself. On the root's side all distances sum to 0 and so do the inner ones, hence the two ends do too. With the root in the middle, the other end would be there as well. No gap.

**Test.** Every line of every tree on 2 to 14 nodes, 304,847 lines up to symmetry: 0 violations.

## 2. Tails

Let b have one branch, with root c, and let b stand on slot 0. Sum 0 joins the two outermost nodes, so b's only edge goes to place 0 of the other side: c is there. Take b away: the places on b's side drop by 1, every remaining sum drops by 1, and the sums 1 … n − 2 become 0 … n − 3. All edges still cross the gap, and c is on slot 0. Backwards the same. Inside out gives the last slot. For longer tails, repeat. If c is a single node, the convention "a single node has slot 0" is used. **No gap.**

*Wording.* "c is on the last slot" means the far end of the *line*. In the write-up's own words, places are counted from the outer end of a node's own side, so c is on slot 0. Say "c is at the other end of the line".

Test: 20,299 branches with one branch at the root, to 14 nodes: 0 wrong.

## 3. The crowd

Nodes: b, x and the L leaves on one side (f = L + 2); z, w, x′ on the other (g = 3). Factors: w has L + 1, b and x have 1.
* The distances of b and x are different values between −(L + 1)/2 and (L + 1)/2, so together at most (L + 1)/2 + (L − 1)/2 = L in size. The distance of w is −1, 0 or 1, and L + 1 > L forces 0.
* w is joined to all of the other side: sums 1 … L + 2. Left are 0 and L + 3 = n − 2, for the edges b–z and x–x′. Sum 0 needs both ends at place 0; sum n − 2 needs both beside the gap.
* So b is on 0 or f − 1. Both give a correct line. **No gap**, L ≥ 1.

The sentence "for L ≥ 2 balance alone would allow more slots" is right: put w in the middle and b and x opposite each other. Search, L = 1 to 20: exactly the two end slots, every time.

## 4. Marked joining

**What "comes off alone" says in sums.** Deleting y lowers by 1 the sum of each edge whose end on y's side lies further in. The sums must become 0 … n − 3. So exactly the edges with a larger sum than y's must drop. This is the write-up's criterion, in both directions.

**The joined line.** X keeps its places and sums 0 … |X| − 2. The edge b–c has sum (f(X) − 1 − d) + (g(X) + d) = |X| − 1. The sums of C grow by |X|. c is on the side opposite to b. Then:
* y in X: edges of C have larger sums and lie further in, as needed. b–c has a larger sum, so its end on y's side must lie further in: c always does; b does exactly when y is outside b.
* y in C: edges of X have smaller sums and lie further out, as needed. b–c has a smaller sum: b always lies further out; c does exactly when y is inside c.

**No gap.** Two things to write down:
* **A single node.** If X or C is one node, that node is a leaf of the joined line and always comes off alone. The rule is right there only with the convention "a single node comes off its own part alone".
* **"Exact".** The rule is exact for *one joined line*. The marked set it gives for a branch is only a lower bound, as the write-up's own counts show (143 of 167, 350 of 465). "There is an exact joining rule for the marks" in the opening should say so.

Test: every pair of lines on up to 7 nodes (random 1,500 pairs per size pair where there are more), every admissible b and c, deletion done from the definition: 14,172 joined lines, 79,257 leaves, 57,492 of them come off alone, 0 wrong.

## 5. The tables

My search goes tree by tree and places nodes, taking the sum with the fewest candidates first ([`slots.hpp`](work_slots_A/slots.hpp), [`all.cpp`](work_slots_A/all.cpp)). The worker's runs through lines. Each line found was checked again from labels, lengths and gap. To 14 nodes I also ran through *every* line without stopping early; same sets.

| nodes, all branches | branches | full | no slot | only the middle missing | S = balance |
|---|---|---|---|---|---|
| 12 | 4,766 | 3,051 | 285 | 360 | 3,090 |
| 13 | 12,486 | 8,715 | 564 (22 by balance) | 785 | 8,817 |
| 14 | 32,973 | 25,049 | 1,089 | 1,666 | 25,116 |
| 15 | 87,811 | 71,641 | 1,988 (44 by balance) | 3,295 | 71,899 |
| 16 | 235,381 | 203,312 | 3,579 | 6,508 | 203,427 |

Also equal: trees with no gap line on 7 to 13 nodes 1, 2, 5, 11, 22, 44, 82 (14 nodes: 147); 6 of the 360 explained by balance; 427 of 5,213 missing slots; bare paths differ from balance only at 6 nodes (root next to an end) and 9 (middle), checked to 14; 32 stems on 7 to 14 nodes. `((())(())(()))` with L more leaves on the root has no slot for L = 1 to 12; the write-up lists 1 to 6, 8, 10.

*Two printed branches have a bracket missing:* `((())(())(())` in §2 and the first of the 3 leftovers in §3, which should read `((((((()))())(((()))))((())))(()()))`.

## 6. The Conjecture

At most 3 edges at a node. "Pairs" are (branch, slot) that balance allows and search refuses. Every one is in [`leftovers.txt`](work_slots_A/leftovers.txt) (13 to 21 nodes).

| nodes | 13 | 14 | 15 | 16 | 17 | 18 | **19** | **20** | **21** |
|---|---|---|---|---|---|---|---|---|---|
| branches | 2,179 | 4,850 | 10,905 | 24,631 | 56,011 | 127,912 | 293,547 | 676,157 | 1,563,372 |
| one branch at the root, both ends missing | 27 | 31 | 36 | 41 | 41 | 41 | 41 | 41 | 41 |
| the rest | 107 | 92 | 59 | 34 | 10 | 3 | **1** | 0 | 0 |
| pairs | 226 | 218 | 157 | 119 | 94 | 86 | 84 | 82 | 82 |

The worker's 34, 10, 3 and 41 are confirmed, and the 3 branches at 18 nodes are the same. The 41 tails are 32 over the listed stems and 9 over stems that balance forbids slot 0 (16 to 19 nodes).

**The counterexample.** Root with two copies of: a node with one leaf and a node carrying two nodes with two leaves each. The root's side has 13 nodes: root, 2 leaves, the 2 nodes c, 8 leaves. The other side has 6 nodes, all of degree 3. Degrees are odd everywhere except at the root.
* *By hand:* the side of 6 adds 0. So (distance of b) + 2·(distances of the two c) = 0, and b can only have an even distance. That removes the odd slots, and it leaves slots 2 and 10 open (the two c at distances adding up to ±2).
* *By search:* 2 and 10 are refused. Finished tree search; cadical and minisat with no symmetry assumption; glucose with leaves on one node ordered ([`sat.py`](work_slots_A/sat.py), another encoding). SAT also refuses 1, 3 and 5, as it must, and finds 0, 4 and 6. I have no argument by hand for 2 and 10.

**Second method on all refusals.** 557 questions at sizes up to 18 (one of each mirror pair) and 124 at 19 to 21: SAT refuses every one.

**Tries in families, to 26 nodes.** Every search finished, nothing left open. "Exceptions" are not = balance; each is a tail on a smaller branch.

| family | sizes | branches | exceptions |
|---|---|---|---|
| every node has 0 or 2 branches (like the counterexample) | 23, 25 | 451, 983 | 0 |
| the same with at most one node of one branch | 22 | 3,264 | 0 |
| one side of degree 3 throughout, root on the other | 22, 25 | 208, 618 | 0 |
| two equal branches at the root | 23, 25 | 451, 983 | 0 |
| three-legged spiders and bare paths, every root | 22 to 26 | 715 to 1,222 | 1 per size, a tail |
| tails on every branch of 5 to 14 nodes with two at the root | 22 | 4,847 | 38, tails |
| random | 22, 24, 26 | 3,000, 2,000, 1,000 | 0 |

The worker's 3 leftovers with one or two nodes added and every size-20 tail with an extra leaf are inside the complete runs at 19 to 21 nodes.

**What to write.** "From 20 nodes on" is again a number read off a trend (3, 1, 0, 0). The 19-node case shows how such a rule breaks: a very regular tree, with one side all of degree 3, long after irregular ones have stopped failing. The form with an unnamed N(D) is the safer Conjecture.

## 6b. The wide node (Lemma 4)

c stands on place r of a side of f nodes; the other side has g; k nodes there are not joined to c.

**Counting the edges.** The line has f + g − 1 edges, c has g − k of them, so f − 1 + k belong to the other nodes of c's side. c's sums lie in the stretch r … r + g − 1 and leave k of its values free. So the other edges are *exactly* r with small sums (below r), f − 1 − r with large sums, and k in the middle. The write-up says "k more arcs" without this count; it is right.

**Small sums.** Such an edge starts at a place below r. Of these r places, let k₁ be the number of middle edges that start there. Each place carries at least one edge and it cannot be a large one, so at least r − k₁ different places carry a small edge. Their places add up to at least 0 + … + (r − k₁ − 1), the r small sums to r(r − 1)/2. The other ends therefore add up to at most k₁r − k₁(k₁ + 1)/2, which is at most k₁r (for k₁ > r directly). With h₁ different places other than 0 there, h₁² ≤ h₁(h₁ + 1) ≤ 2k₁r. For k₁ = 0 all other ends are at place 0.

**Together.** Large sums are the same turned inside out. √(2k₁r) + √(2k₂(f − 1 − r)) ≤ √(2(k₁ + k₂)(f − 1)) is Cauchy's inequality. A neighbour of c that is not a leaf has a second edge, whose other end is not c. So it is one of: the two end places, h₁ + h₂ further places, k ends of middle edges. This gives h ≤ 2 + k + √(2k(f − 1)). **No gap.** That the graph has no cycle is not even needed in this form; the k = 0 text uses it, correctly, to give each node one edge.

**Diameter 4.** Every node on the other side is a neighbour of the centre, so k = 0 and h ≤ 2. Two inner neighbours and the centre are then all the inner nodes, on one path: a caterpillar. **No gap.**

**Test** ([`wide_check.py`](work_slots_A/wide_check.py), my own tables, every node of every tree tried as c; 32,507 trees on 2 to 16 nodes, 497,379 choices of c). The formula never forbids a tree that has a line with a gap. My own exact form of the count (by trying all placements of the small and large sums, k ≤ 2) forbids 25 of the 44 trees without a line at 12 nodes and 59 of the 147 at 14 and 124 of the 432 at 16, as in the write-up. The 98 trees of diameter 4 on 7 to 13 nodes and the 58 on 14 that are no caterpillars have none.
* *Reach, to say plainly:* to 14 nodes the square-root formula forbids *only* the diameter-4 trees (25 at 12, 58 at 14). The exact count adds one tree at 14, the centre with 5 legs of 2 and one leg of 3.
* That family with p legs of 2: my search finds no slot for the centre for p = 3 to 8, and slots 1 and 2 for p = 2. The formula forbids it from p = 6 on, as they say.

## 7. By hand, or by search

* **By hand, all sizes:** the balance rule; which slots it forbids; the bare-leg remark; Lemma 2; Lemma 3; Lemma 4 and its consequence for diameter 4; the marked joining rule for one joined line.
* **By search only:** all counts in §1 and §3; that balance is reached at a given size; that tails miss *only* the two ends; the 41 and the 32; slots 2 and 10 of the counterexample; every percentage in §4 and §5 of the write-up.
* **Not checked by me:** marked percentages, share of glued lines, pairs, builder tables, 4 or more edges at a node, literature.

## 8. Commands

```sh
cd tools/meet/referee/work_slots_A; O=/tmp/slotsA; mkdir -p $O
g++ -O3 -march=native -fopenmp -o $O/all all.cpp; g++ -O3 -march=native -fopenmp -o $O/roots roots.cpp; pip install python-sat
$O/all 2 14 99 every > $O/ev.txt      # every line, balance tested on each: 3 s
$O/all 13 16 99 need > $O/nd.txt      # 1.5 minutes on 4 cores
$O/all 2 19 3 need > $O/d3.txt; $O/all 20 20 3 need > $O/d3_20.txt   # 1.5 minutes; about 4 minutes; 21 nodes about 9 minutes
./leftovers.sh $O/d3.txt $O/d3_20.txt; python3 checks.py $O/ev.txt $O/d3.txt
python3 sat.py '((()((()())(()())))(()((()())(()()))))' 2; python3 sat.py -f $O/d3.txt 13
python3 wide_check.py $O/ev.txt
python3 fam.py full 23 | $O/roots 0; python3 fam2.py rand 22 3000 1 | $O/roots 0
```
