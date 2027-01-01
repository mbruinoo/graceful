# Fresh eyes: what can be put back into every labelling (1 January 2027)

Brief: [fresh eyes](briefs/2027-01-01_fresh_eyes.md). One session on the stronger model. All three theorems below are **passed by [referee A](../tools/meet/referee/fresh_eyes_A.md) (1 Jan), then reader B and a fresh reader: Proved in the clean page** [`fixed_rules_B`](proofs/fixed_rules_B.md). Programs: [`src/fresh_eyes/`](../src/fresh_eyes).

## Result first

An induction is handed a labelling it did not choose. This page asks which steps work on *whatever* labelling is handed over, when the step moves the old numbers by a fixed rule (old number x becomes φ(x)).

* **A step that always works, and is large (Theorem A, stretch).** Take any graceful labelling of any tree T′ with v on 0. Multiply every number by 3 (or any odd k) and fill the numbers between with new nodes, by a recipe read off the tree and not off the labelling. The result is graceful, v still on 0. It cuts a tree of this form on n nodes down to about n/k in one step.
* **Small steps of this kind are almost nothing (Theorems B and C).** Let the smaller tree have m nodes and the step add s, with m ≥ 3s + 3. If the rule keeps the edge lengths different in every graceful tree on m nodes, then it is a shift or a mirror image. After a shift, the new nodes can hang only at nodes whose numbers are within s of an end. At v that means exactly a piece with an α-labelling in which v is next to the gap; **if v is to stay on 0, exactly s leaves on v.**
* So between "leaves on v" and "make the tree at least about a third larger" no fixed number rule that leaves v on 0 does anything except add leaves on v ([referee A](../tools/meet/referee/fresh_eyes_A.md) added the condition on v). This is consistent with, but does not explain, what [exceptions §6](exceptions.md) measured to 14 nodes (no small piece goes back into every labelling): that section tests ready labellings and opens slots chosen from the labelling, which these theorems do not cover.
* **What it does not do.** It proves no new tree class from nothing (T′ must have a labelling with v on 0), and it does not rule out steps that look at the labelling before choosing the move, such as opening a slot that is known to be ready.

Brief's order of success: (a) Theorem A, with the class stated by what it cuts off; (b) Theorems B and C. They are about a different kind of step from [§32](../README.md#32-the-zigzag-trap-no-tower-of-leaves-and-pairs): §32 lets the hypothesis choose the labelling and bounds the chain; here one step must accept every labelling.

![a 4-node tree stretched by 3 into an 11-node tree, each with its linear diagram](../figures/fresh_eyes.png)

([script](../src/figs/fresh_eyes.py); it re-checks both labellings. Each edge of the small tree becomes three edges of the same colour. Orange: three leaves on the middle copy. Green: one child for each copy, crossed over.)

## Words

| word | plain meaning | small example |
|---|---|---|
| number rule φ | the old node numbered x gets the new number φ(x); φ depends on the sizes m and N only | "add 2 to everything" |
| shift, mirror | φ(x) = c + x; φ(x) = c − x | |
| m, s, N | nodes of the smaller tree T′; nodes added; N = m + s | figure: 4, 7, 11 |
| class of a pair | the distance between its two old numbers | {2, 5}: class 3 |
| stretch by k = 2h+1 | old node x goes to kx; its copies get kx − h, …, kx + h | figure: 3 goes to 8, 9, 10 |
| copy r of y | the node numbered k·g(y) + r | blue 8 is copy −1 |
| recipe π | for an edge from y up to its parent x: copy r of y hangs on copy π(r) of x | green: −1 → −1, 0 → 1, 1 → 0 |
| α-labelling, gap | some gap between two neighbouring numbers has every arc above it ([glossary](../GLOSSARY.md#alpha-labelling)) | 0–2, 1–2: gap between 1 and 2 |
| exceptional pair | two edges of different lengths that no graceful tree on m nodes holds together | {0, e} and {e, m − 1} |

## 1. Theorem A: the stretch

Let k = 2h + 1. Let T′ be a tree on m ≥ 2 nodes with a graceful labelling g, g(v) = 0. Let H be a tree on h + 1 nodes with a graceful labelling in which the node called v has 0. For every node y ≠ v of T′, with parent x, take a map π_y from {−h, …, h} to itself such that the 2h + 1 differences r − π_y(r) are exactly −h, …, h in some order; if x = v take π_y = 0.

Build T: H, and for each y ≠ v of T′ the copies (y, r), −h ≤ r ≤ h; join (y, r) to (x, π_y(r)), and to v if x = v.

**Claim.** f(y, r) = k·g(y) + r, with H keeping its own numbers 0 … h, is a graceful labelling of T, with v on 0. T has k(m − 1) + h + 1 nodes.

*Argument.* H uses the numbers 0 … h; the copies of y use the k numbers around k·g(y); together 0 … k(m − 1) + h, once each. H has the lengths 1 … h. Let the edge yx have length D in g. Its k copies have lengths |k(g(y) − g(x)) + r − π(r)|. The bracket is ±kD plus a number between −h and h, and kD > h, so the lengths are kD + (r − π(r)) or kD − (r − π(r)) throughout. Since −h, …, h is the same set with the signs turned round, either way they are kD − h, …, kD + h. Over D = 1, …, m − 1 these fill h + 1 … k(m − 1) + h once each. Every new node has one edge towards v, so T is connected. ∎

The point is the symmetry of −h … h: **the recipe never needs to know which end of an edge has the larger number**, which is the one thing the induction does not tell us.

**What it lets us cut off.**

* *Leaves (all π = 0).* Let T have a connected part T′ containing v such that every node u ≠ v of T′ with c(u) children in T′ has exactly 2h·c(u) further children, all leaves, and v has at least 2h·c(v) + h further children, all leaves. If T′ has a labelling with v on 0, so does T. (More leaves on v are free, README Lemma 6.) For h = 1: two extra leaves for each child.
* *Copies (all π one-to-one).* T is H and k trees hung on v, where at each node the k copies may be crossed over. With π constant at some nodes and one-to-one at others, as in the figure, the k branches are not equal.
* Number of recipes per edge: 3, 31, 675, 25,231 for k = 3, 5, 7, 9; one-to-one: 2, 6, 28, 244 (`check.py maps 4`).
* T′ is arbitrary, a long thin spider for instance. Whether a given T could also be reached by leaves and pairs was not examined, so no claim is made that it could not.

**Method and nearest results.** Blowing each number up to a block of k is the method of Koh, Rogers and Tan ([notes](papers_read_5.md)) and of Burzio and Ferrarese. In those, the blocks are themselves copies of one graceful tree that fills the lengths between multiples of k. Here the blocks carry no edges except at v; the copied edges fill all lengths themselves, and each may follow its own recipe. **In this notebook the window argument and the leaf form were already there:** [README §15](../README.md#15-composition-fattening-and-explicit-rules-for-spider-families), Theorem 13 (fattening) and core fattening, from a growth placement to a growth placement. What Theorem A adds: any graceful labelling with v on 0 will do, and each edge may have its own recipe. Elsewhere we have not found it in what we have read. Nearest unread: [*A substitution theorem for graceful trees and its applications*](https://gnosis.library.ucy.ac.cy/handle/7/54500), which a search describes as joining graceful trees that need not be identical. Two web searches only.

## 2. Which two edges can live in one graceful tree

**Lemma 1.** Let L = m − 1, and let P, Q be two pairs of numbers from 0 … L of different lengths. Some graceful tree on 0 … L has both as edges, except when {P, Q} is {0, e}, {e, L} for some e, or {0, 1}, {1, L − 1}, or {1, L − 1}, {L − 1, L}.

*Argument.* Write P = {a, a+p}, b = a + p, Q = {c, c+q}, d = c + q, q < p.

1. *Q inside P* (a ≤ c, d ≤ b). One staircase (README §2) passes from {0, L} to P to Q.
2. *Otherwise,* by mirror image, c < a; then d < b.
3. *d ≠ a.* Work on c … b, put M = b − c: join c to b; join c + x to c for 0 < x < M, except that c + p is joined to b instead, as is c + (M − p) = a. Lengths: x gives x, except that x = p gives M − p and x = M − p gives p; if p = M − p both are the one edge P. So 1 … M − 1 once each, and M. It holds P; it holds Q = {c, c + q} because q ≠ p and q ≠ M − p (d ≠ a). Then join b + 1, …, L to c (lengths M + 1 … L − c), and 0, …, c − 1 to L (lengths L − c + 1 … L).
4. *d = a, c > 0.* Use a staircase for the lengths L … p + 1, ending with 0 … c − 1 and c + p … L used. Join a to b by P (b ≥ c + p is used, and a < c + p is not, as q < p). Join c to a by Q, and c + 1, …, c + p − 1 except a to c. The last step and Q give the lengths 1 … p − 1.
5. *d = a, c = 0, b < L, a ≥ 2.* Join 0 to every l except 1, p, b; add {1, b+1}, P and {p, p+1}. Lengths: l, then b, p, 1. Node b hangs on a, node 1 on b + 1, node p on p + 1 (which is not b).
6. *d = a = 1, c = 0, b = p + 1 ≤ L − 1.* Join 0 to every l except p, p + 1; add P = {1, p+1}. Missing: the length p + 1 and the node p. Let z = L − 1 − p. If z ≥ p, add {p, 2p+1}. If 2 ≤ z < p, replace {0, z} by {z, L} (length p + 1) and add {p − z, p} (length z). If z = 1 this is the exception {0, 1}, {1, L − 1}.
7. *The exceptions are real.* {0, L} is in every graceful tree, which gives the triangles. With {0, 1}, {1, L−1} the length L − 1 must be {0, L−1} or {1, L}, and either closes a loop. ∎

## 3. Theorem B: small rules are shifts

**Theorem B.** Let φ send 0 … m−1 to different numbers in 0 … N−1, N = m + s, so that for every graceful tree on m nodes the new edge lengths |φ(x) − φ(y)| are all different. If m ≥ 3s + 3, then φ is a shift or a mirror image.

*Argument.* Let A be the set of values of φ; s numbers of 0 … N−1 are missing from it. Write b(y) for the old number with φ(b(y)) = y. Suppose m ≥ 2s + 6 as well; this leaves only s = 0, m = 3, 4, 5; s = 1, m = 6, 7; s = 2, m = 9, which are settled by listing all φ (`rules2.cpp`).

1. *Count.* For a distance δ, let R(δ) be the number of pairs in A at distance δ. There are N − δ pairs in 0 … N−1, and each missing number spoils at most two: R(δ) ≥ m − s − δ. For δ ≤ s + 2 this is at least 4.
2. *One class per distance.* If two pairs of A are at the same distance δ and come from old pairs of different classes, those old pairs must be exceptional (Lemma 1), or a graceful tree would hold both with equal new lengths. Draw the exceptional pairs as links between old pairs: for 2 ≤ e ≤ L − 2 one separate link, and one chain {1, L} – {0, 1} – {1, L−1} – {L−1, L} – {0, L−1}. If at least 4 old pairs fell into at least two classes, all links between different classes would be there, which contains either one pair linked to three others or a loop of four. There is neither. So for δ ≤ s + 2 all pairs at distance δ come from one class D(δ), and since that class has m − D(δ) pairs, R(δ) ≤ m − D(δ). With 1: D(δ) ≤ s + δ.
3. *D(j) = jD for j ≤ s + 2,* where D = D(1). True for j = 1. Suppose it holds up to j ≤ s + 1. The number of y with y, y + j, y + j + 1 all in A is at least N − (j + 1) − 3s = m − 2s − j − 1 ≥ 1. For such y, b moves by ±jD and then ±D, so D(j + 1) is (j + 1)D or (j − 1)D. For j = 1 the second is 0, impossible. For j ≥ 2 the second would put the distances j − 1 and j + 1 both into class (j − 1)D, so R(j − 1) + R(j + 1) ≤ m − (j − 1)D ≤ m − j + 1; but it is at least 2(m − s) − 2j. That gives m ≤ 2s + j + 1 ≤ 3s + 2, excluded.
4. *D = 1.* By 2 and 3, (s + 2)D ≤ 2s + 2.
5. *No holes, no turns.* So two values of φ at distance δ ≤ s + 2 come from old numbers at distance exactly δ. List A as y₁ < y₂ < … . Neighbours are at most s + 1 apart, and y_{i+1} − y_{i−1} ≤ s + 2. So b moves by exactly the gap each time, and never turns back: a turn would make the old distance |g − g′| and not g + g′. Hence b runs one way from y₁ to y_m, over a distance y_m − y₁ ≤ m − 1. So A is m neighbouring numbers and φ is a shift or a mirror image. ∎

**How sharp.** **Observation** (program, all m from 3 to 15, using Lemma 1): the conclusion holds for every s < ⌊(m−1)/2⌋ and fails at s = ⌊(m−1)/2⌋. Failing there is clear by hand for s ≥ 1: open a gap of s numbers in the middle. An edge not over the gap then has length at most ⌊(m−1)/2⌋ = s, and one over it at least s + 1. So the true wall is at N about 3m/2; the argument gives 4m/3. At the wall other rules appear, for instance x → 3x mod 11 for m = 8 (0 3 6 9 1 4 7 10), so not every large rule is a plain stretch.

**Two sides told apart.** **Observation** (all graceful trees on m ≤ 9 nodes): if the rule may use one map for v's side and another for the other side, there is still nothing but shifts and mirrors for s = 0 from m = 3, s = 1 from m = 6, s = 2 from m = 8. No argument for all sizes.

## 4. Theorem C: what a shift can take in

Let T contain a connected part T′ with m nodes, and let s < m be the number of other nodes. Suppose T has a graceful labelling in which T′ has the numbers g + i for some graceful labelling g of T′ (0 ≤ i ≤ s); put j = s − i. (A mirror image of T reduces the mirror case to this.)

**Theorem C.** (1) Every node u of T′ that carries a new edge has g(u) ≤ s − 1 or g(u) ≥ m − s. (2) If all new edges at T′ are at v and g(v) = 0, then the s new edges form a tree P through v, and P has an α-labelling in which v is the largest number below the gap. Conversely any such P can be added to every graceful labelling of T′ with v on 0. (3) v has 0 in T exactly when i = 0, and then P is s leaves on v.

*Argument.* T′ uses all lengths 1 … m − 1, so new edges have lengths m … m + s − 1. Measured so that T′ sits on 0 … m−1, the new nodes are on −i … −1 and m … m+j−1. Two new nodes on the same side are closer than s < m, so a new edge joins the low part to the high part, or a new node to T′. From m − 1 + t (1 ≤ t ≤ j) down to g(u) the length is at least m only if g(u) ≤ t − 1 ≤ s − 1; from −t up to g(u) only if g(u) ≥ m − t ≥ m − s. This is (1). For (2): with g(v) = 0, every new edge joins a number in −i … 0 to one in m … m + j − 1. Take out the m − 1 numbers between, and add i: P is on 0 … s, its lengths are 1 … s, all arcs are above the gap between i and i + 1, and v is on i. Each step can be read backwards; this direction is the joining rule of Kotzig and of Koh, Tan and Rogers (**Classical**). (3): if i = 0, v is alone below the gap, so every edge of P is at v. ∎

**Together.** A fixed rule that adds s ≤ (m − 3)/3 nodes, works in every graceful tree on m nodes, and hangs something on a node u ≠ v, works for a particular T′ only if *every* labelling of T′ it is handed has u within s of an end. One labelling with v on 0 and s ≤ g(u) ≤ m − 1 − s kills it.

## 5. Where it stuck, and what it says to try

* The stretch needs branches that repeat k times (exactly, or crossed over, or as leaves). A tree with no repetition is not of this form for any k, so the stretch alone is not an induction for all trees.
* Theorems B and C say where not to look: a step for thin trees cannot be "fixed rule, small piece". It must read the labelling first (as "ready at p" does), or be large.
* The open middle: rules adding about m/2 nodes or more that are neither a gap in the middle nor a stretch, such as x → ax mod N. For N ≥ 2m − 1 and a prime to N these always keep the lengths different, since aD and ±aD′ agree mod N only if D = D′. What trees they can be completed to, without knowing the labelling, is not known to us. That is the one lead worth a unit.

## 6. Checks

* `check.py pairs 24`: the construction of Lemma 1 built and tested for every pair, m ≤ 24. `rules.cpp`, `./rules 10`: the exceptional list agrees with a listing of all graceful trees, m ≤ 10.
* `check.py stretch`: 3,000 random cases of Theorem A (k = 3, 5, 7; 5 to 60 nodes), all graceful.
* `rules2.cpp`, `./rules2 15` and `SIDE=1 ./rules2 9`: the lists behind §3.
* `check.py glue 9`: for every piece with s ≤ 8 edges and every node v of it, what can be placed outside a block of s + 3 numbers agrees with Theorem C (2) and (3). At 8 edges, 331 of 423 places of v serve; one keeps v on 0.
* One writer, one session; the only second program is the overlap of `rules.cpp` with `rules2.cpp` and `check.py`.

Build outside the repository: `g++ -O2 -o BIN rules2.cpp`, likewise `rules.cpp`, `counts.cpp` (`BIN 12`).

## 7. The five ideas, and what became of them

The order of the brief was kept. The five ideas below were written into this file before the stocktake, exceptions, dead ideas, `tools/meet` or any later README section was opened (the list of README headings and CLAUDE.md had been seen).

* **I1 Fails** at 6 nodes: both sums are 0 for the path of 6. Both vanish for every tree when n is 3 mod 4. At 10 nodes 5 trees of 106 have both 0 (`counts.cpp`).
* **I2 Fails** at 8 nodes: `((()())((()())))`, with copies counted once. It was already dead in the [stocktake](rules_stocktake.md) (the "drawings" row).
* **I3** was not in the dead list, but its construction was in README §15: became Theorem A.
* **I4** not pursued: each pair needs its children above on one node and below on the other, so it has to know the labelling, which the odd k avoids.
* **I5** became Theorems B and C.

### As written at the start (unchanged)

(Read at this point: the brief, README sections 1 and 2, nothing else.)

* **I1, signed sum.** Root T; each non-root node is paired with the edge to its parent. S(T) = sum over all graceful
  labellings of sgn(nodes -> numbers) * sgn(edges -> lengths). Swapping equal branches does not change the sign, so nothing cancels
  for a cheap reason except the mirror x -> n-1-x; a second version also multiplies in the up/down sign of every edge.
  Hypothesis: S(T) is not 0. In anticommuting variables S is a product over the tree, so a leaf acts by one fixed operator.
  *Breaks first:* the mirror kills both versions for n = 3 mod 4; a small tree with accidental 0.
* **I2, counts never drop.** N(T) = number of graceful labellings up to symmetry of T. Hypothesis: every tree T has a leaf l with
  N(T) >= N(T-l). *Breaks first:* a small tree with few labellings all of whose leaf-deletions have many.
* **I3, stretch by k.** Multiply every number of a labelling of a smaller tree by k (every ready labelling will do, root on 0) and fill
  the remainders with new nodes in mirror pairs kx+j, kx-j, whose edges have lengths kD+j, kD-j. Each layer j may follow its own pattern on the
  same numbers. Cuts n to about n/k in one step. *Breaks first:* the trees reached are too symmetric; or it is a known product.
* **I4, halving.** f = 2g + e, e in {0,1}: a tree on 2m nodes is m pairs; lengths 2D and 2D+1 share a node of the larger tree.
  Hypothesis about trees in which every node has an even number of children. *Breaks first:* the up/down condition at each pair.
* **I5, impossibility.** Widen the spider argument: a step that puts a bounded piece in and moves the old numbers by a rule that is
  monotone except at boundedly many places. *Breaks first:* the stretch I3 is not of this kind, so the theorem may miss what matters.

