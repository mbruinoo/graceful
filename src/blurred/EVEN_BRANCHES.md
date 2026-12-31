# Below √n unless a node has many heavy branches (brief notes/briefs/2026-12-31_even_branches.md)

**Theorem (unrefereed; 31 Dec 2026).** Root a tree on n nodes anywhere and take a whole number h, 2 ≤ h ≤ n. Let d be the largest number of
children with at least h nodes below them (themselves included) that any one node has. Then the nodes can be numbered 0..n−1, each number once, so that for every k

  **the k-th shortest edge has length within d·log₂ n + 176·h·(log₂ n + 2)³ of k.**

Degrees do not enter: a node may carry any number of branches with fewer than h nodes. By hand; the one tool, the Beck–Fiala rounding theorem (1981), is proved below.

**What follows.**
* *Error (log n)³, whatever the degrees:* every tree in which each node has at most d children that are not leaves (h = 2), for fixed d; more generally any
  tree in which, for a fixed h, no node has more than d branches of h or more nodes. Example: any path or binary tree with any number of legs of 2 at each node.
  The earlier bounds gave order √n here, and the earlier construction does have error √n on such trees (table in section 5).
* *What an exception looks like.* Fix a < ½. If the best error of a large tree is above n^a·(log n)⁴, then **under every root some node has more than n^a children, each with at least n^a nodes below it.** (Take h = ⌈n^a⌉.)
* **Every tree:** the exponent is still ½. As d ≤ n/h, h = √n gives back √n up to logarithms, weaker than the proved [4√n](../../notes/proofs/every_tree_B_31dec.md).
  The target of the brief, an exponent below ½ for *every* tree, is **not** reached. The constant is large: with it the bound is below 4√n only for astronomically large n; the runs are far better.

**Side result (section 6): an exact one.** A path of hubs with c₁, c₁, c₂, c₂, … legs of 2 nodes has an α-labelling, by an explicit rule.

![](../../figures/even_branches.png)

*A real case, h = 3, and errors on large trees with random tags (best of several h; [script](../../src/figs/even_branches.py)).*

## Words

| word | plain meaning | in the figure |
|---|---|---|
| spine | the nodes with at least h nodes below them (themselves included): a connected part containing the root | the three thick nodes |
| light branch | what hangs at a spine node v and has fewer than h nodes; ℓ_v of them at v, m_v nodes together | 5, 2, 4 of them |
| contact | the node of a light branch joined to the spine | first white node of each |
| time y | how many numbers are used, 0 ≤ y ≤ n | |
| low, high | the next free number from the bottom, from the top; P, Q count those used | |
| fluid | the plan, with fractions of nodes; P(y) + Q(y) = y | |
| error e(t) | edges longer than t, minus the n−1−t a graceful numbering has | |

## 1. The idea

The helm's calculation, made exact. A spine node v placed at time s gets its light branches at a **constant rate over all the rest (s, n]**. A contact at time y goes low with chance P′(y), the
speed at which low numbers are being used. *Then the lengths of the edges from v to its contacts are spread exactly evenly over [0, n−s].*
Say v is low, with number P(s). Low contacts have lengths P(y) − P(s), at density dP/(n−s): evenly over [0, P(n)−P(s)]. High contacts have lengths n − P(s) − Q(y), at density dQ/(n−s):
evenly from n − P(s) − Q(s) = n − s down to n − P(s) − Q(n) = P(n) − P(s). The two stretches fit together. (v high: exchange P and Q.) ∎

And contacts at a constant rate over times (s, n] should, in a graceful count, supply lengths n − y: also evenly over [0, n−s]. So the plan has **no error, however many such nodes there are and whenever they are placed.**
What is left: open edges of the spine (d log₂ n), and rounding.

## 2. The plan (fluid)

**Spine order** v_0, v_1, …: depth-first from the root, children in increasing order of the number of nodes below them. *At any moment at most d·log₂ n spine edges join visited to unvisited nodes*: let the path from the root to the
node just visited have m_u unvisited spine children at u; then Π(m_u + 1) ≤ n, since those children's subtrees are at least as big as the one the path goes on into; and m ≤ d·log₂(m+1) for 0 ≤ m ≤ d. ∎
The colour of a spine node (low/high) is the parity of its depth.

**Times.** v_i is placed at time s_i, s_0 = 0. At time y the light branches use the share ρ(y) = Σ m_v/(n − s_v), over the v placed so far; the spine is walked at speed 1 − ρ(y); v_i is placed when i units of spine are walked. While the walk is between i and i + 1 units it counts with the colour of v_i.
*This fits.* The nodes still to come at time y are the unwalked spine, the light branches of unplaced nodes, and m_v(n−y)/(n−s_v) for each placed v. Their sum falls at speed 1 and is n at the start, so it is n − y. Hence
(1 − ρ(y))(n − y) ≥ unwalked spine: ρ < 1 while spine is left, all of it is placed, with n − s_i ≥ 1 for each i. After the last spine node is placed ρ no longer changes, and the last unit of spine is walked until y = n. In all, **Σ_v ℓ_v/(n−s_v) ≤ Σ_v m_v/(n−s_v) ≤ 1**. (1)

**Low and high.** A light branch has a nodes of the contact's colour and b others. If contacts go low with chance π, low numbers are used at speed σ + πA + (1−π)B, where σ is the speed at which low spine nodes are walked (1 − ρ while the walked unit is low, else 0) and A, B are the sums of a/(n−s_v), b/(n−s_v).
We want this to equal π: π = (σ + B)/(σ + σ′ + 2B), with σ′ for high spine nodes, as σ + σ′ + A + B = 1. This lies in [0, 1]; if the denominator is 0 any π does, take ½. So P′ = π, Q′ = 1 − π.

**The plan for one light branch at v:** its *tag* y is uniform on (s_v, n), and its contact goes low with chance π(y).

## 3. Rounding the plan

**Beck–Fiala.** *Let real vectors a_1, …, a_m have Σ_r |a_{i,r}| ≤ B each, and 0 ≤ x_i ≤ 1. Then there are ε_i ∈ {0, 1} with |Σ_i (ε_i − x_i) a_{i,r}| ≤ B for every coordinate r.*
*Proof.* Call i floating while 0 < x_i < 1, and r active while the floating i have Σ|a_{i,r}| > B. There are fewer active r than floating i, so the floating x can be moved along a line keeping all active sums, until one more x_i is 0 or 1.
Repeat. Once r is inactive its sum changes by at most Σ|a_{i,r}| ≤ B, as no x_i moves by more than 1. ∎

**Four counts.** Let class j be the light branches with 2^j to 2^{j+1} − 1 nodes. For every j we follow (i) nodes in class-j branches with tag ≤ y, divided by 2^{j+1}; (ii) low nodes among them, divided by 2^{j+1}; and over all classes
(iii) contacts with tag ≤ y; (iv) contact edges of planned length ≤ u, where the planned length is that of section 1. Each branch contributes to (i)–(iv) four measures on [0, n] of total mass at most 1.

**Rounds.** Let M = ⌈log₂ n⌉. Halve the tag interval of every branch, M times, so its length is at most 1; then choose low or high. In each round every branch chooses between two laws whose mixture (weights ½, ½; in the last round p, 1−p) is
the law it had. The difference of the two laws, in each of the four measures, has total variation at most 2. As coordinates take the masses of all dyadic intervals (lengths 1, 2, 4, …, 2^M; M+1 levels): B = 8(M+1). So each round changes the mass of
each dyadic interval by at most 8(M+1), and that of [0, u), u whole, by at most 8(M+1)². After M+1 rounds all four counts at whole u are within

  **E = 8(M+1)³** of the plan.

Finally let the tag be the left end of the interval. That moves tags and planned lengths by at most 1. In the plan every count grows at speed at most 1, by (1) and section 1. So for the final tags all counts are within E + 2 of the plan, at every real y or u.

## 4. The numbering, and its error

**Numbering.** Sort spine nodes by s_i and light branches by tag; ties: spine first, in its order. Go through the list. A spine node takes the next free number at its end. A light branch is placed whole, contact first and parents before children, its two colours
at the two ends as chosen. A tag is at least s_v, so a branch comes after its spine node.

**Real against plan.** Before the list reaches y, the number of nodes placed is within δ = 4h(E+2) + 1 of y: classes with 2^j < h have Σ 2^{j+1} ≤ 4h, and the walked spine is right within 1. The same holds for low nodes against P(y), hence within 2δ for high nodes against Q(y).
As this holds just before and just after y, a node of an item at y has its place in real time within δ of y, and its place at its end within δ (low), 2δ (high) of the plan. So the length of a contact edge is within 4δ + 2 of its planned length.

**Counting.** Fix t, K = n − 1 − t. Let k be the real time of a node (nodes placed before it). Spine edges and edges inside light branches join a low and a high node, the parent placed at time i, the child at k > i. The length is n − 1 minus the number of low
nodes before the low end, minus the number of high nodes before the high end. So it is > t if k < K, and not if i ≥ K. With i < K ≤ k there are at most d·log₂ n spine edges and at most h edges inside a branch (branches are placed whole).
The first K nodes are the root, some contacts, and other nodes, each of these with its parent edge. Hence

  e(t) = (between 0 and d log₂ n + h) − 1 + (contact edges longer than t) − (contacts of real time < K),

for K ≥ 1; for K = 0 (t = n − 1) no edge is longer than t and e(t) = 0.

In the plan the last two counts are Σ_v ℓ_v(1 − t/(n−s_v))⁺ and Σ_v ℓ_v((K−s_v)/(n−s_v))⁺. The second is the first with t+1 for t, so by (1) they differ by at most 1. The real counts are within (E+2) + (4δ+3) and (E+2) + (δ+1) of these. Altogether

  |e(t)| ≤ d log₂ n + h + 2E + 5δ + 10 ≤ d log₂ n + 22hE ≤ d log₂ n + 176h(log₂ n + 2)³,

using δ = 4h(E+2)+1, E ≥ 64, h ≥ 2. If |e(t)| ≤ F for all t, the k-th length is within F of k, as in [reader B's section 3](../../notes/proofs/every_tree_B_31dec.md). ∎

## 5. Checks (`python3 even.py check`, `python3 even.py big million`; about 5 s and under 2 minutes)

* 145 small cases (to 170 nodes), with the evenness of section 1 recomputed at every u, and the counting identity of section 4 checked with the measured deviations.
  **Limit of this check:** at these sizes the constant E is larger than the tree, so the rounding theorem holds nothing back and the final bound is empty. Holding as many sums as possible instead (same rounds, heaviest sums first) the largest error is
  at most 4 in 52 of the 57 cases with 50 nodes or more (the worst is 19, in a case with d = 46), against up to 53 with the proof's own constants: the signs do what they should. Output `even_check.out`.
* Large trees with **random** tags and sides in place of the signs (`even_big.out`; the best of several h; the theorem does not speak about these):

| tree | n | largest \|e\| | 4√n construction, its error |
|---|---|---|---|
| path of nodes with √n/2 legs of 2 each | 10,000 / 100,173 / 1,000,000 | 8 / 15 / 28 | 99 / 316 / 999 |
| path with nodes of very unequal degree | 17,510 / 151,330 / 1,339,677 | 6 / 4 / 6 | 47 / 144 / 391 |
| binary tree, up to √n legs at a node | 10,174 / 100,087 / 1,000,095 | 13 / 31 / 57 | 65 / 206 / 746 |
| star of nodes with √n/2 legs of 2 | 10,101 / 100,173 / 1,001,001 | 13 / 31 / 114 | 49 / 157 / 499 |
| pairs of such nodes, hung at one node | 10,101 / 100,173 / 1,001,001 | 13 / 39 / 117 | 51 / 159 / 501 |
| random attachment | 10,000 / 100,000 / 1,000,000 | 38 / 98 / 258 | 100 / 325 / 1020 |
| preferential attachment | 10,000 / 100,000 / 1,000,000 | 53 / 161 / 624 | 62 / 202 / 643 |

  The fourth and fifth rows have d of order √n and still do well: the bound d log₂ n on open edges is not always paid. Preferential attachment gains little.

**Expected, written before the first run:** random tags should give an error like the square root of the number of hubs. The first run was far worse (117 where about 20 was expected): one low/high counter shared by all hubs falls in step with their
regular tags. With a counter for each hub, the figures above.

## 6. What is left, and two leads

**The brief's five worries.** (1) edges between big nodes: fine, they are spine edges, paid only while open. (2) A branch touching several big nodes: does not occur, each light branch hangs at one spine node. (3) Unequal pieces: the spine walk is interrupted at no cost; light
branches are placed whole. (4) A few huge branches and many small: fine, d is small. (5) Colours: no balance is needed, only contacts low in proportion P′. **What does break it:** a node with many heavy children, for instance √n of them with √n nodes each.
Steady rates "to the end" are then impossible for the late ones, and leaving all their edges open costs their number.

**Lead 1 (exact for equal hubs; proved here, unrefereed): hubs in pairs.** Take a path of hubs A₁B₁A₂B₂…, where A_j and B_j have c_j ≥ 0 legs of 2 nodes each. Order: A_j; then a leg of A_j, a leg of B_j, by turns; then B_j; the A's low, the B's high, each colour from its own end.
**This is an α-labelling.** (Very likely a short consequence of the classical rule for joining α-trees end to end, [referee A](../../tools/meet/referee/even_A.md); not offered as new.) *Proof.* Give an edge the slot p + q if its low end is the p-th low and its high end the q-th high node (from 0); its length is n − 1 − p − q. Let K = p₀ + q₀ be the time when pair j starts, c = c_j. For i = 0..c−1: contacts of A_j have slots K + 2i,
the outer edges of its legs K + 4i + 1, those of B_j's legs K + 4i + 3, contacts of B_j K + 2c + 2 + 2i, the edge A_jB_j K + 2c. These are K, …, K + 4c, once each; the edge B_jA_{j+1} has slot K + 4c + 1. The next pair starts at K + 4c + 2. ∎
(`pairtile.py`: 500 random cases, error 0. With one hub after the other the error is c/2. Whether this family is in print was not looked up.)
So a hub whose branches come *after* it and one whose branches come *before* it cancel, with no steady rate to the end: this is what heavy children would need.

**Lead 2 (not checked).** In the plan the same should hold for any two equal heavy branches in one block of time [0, X]: walk one forward and the other as its mirror image in time; v at time s and its twin at X − s both spread their light branches evenly over [s, X − s].
The lengths from v fill the first half of the stretch and those from the twin the second.

**Lead 3, the one to follow for every tree (a route, not a proof; since carried out, by a simpler plan, in [`BELOW_HALF.md`](BELOW_HALF.md), unrefereed).**
* *Only middle-sized pieces are in the way.* Take h = n^a with a just under ½ and cut at the nodes with more than n^a heavy children: there are at most about n^(1−2a) of them, very few. Of the pieces left, those above n^(1−a) nodes number at most n^a, so their edges to the
  cut nodes may stay open; those below n^a are light. What remains: about √n pieces of about √n nodes, in a narrow window of sizes, each hanging at one of few nodes.
* *These can be laid in a long row, with their light branches spread widely, before as well as after their spine node, contacts always at the opposite end.* Pairing by shape is then not needed: over a spread much wider than a piece, only the number of contacts of a piece and where they sit
  on average should matter. I expect an error of about √n · (piece size / spread), a power of n below √n.
* *The two ends of the row were the doubtful spot.* If light branches start at time 0, the first pieces cost about √n. If instead the first and last stretch S of the time hold spine only, a plan with bounded density exists on the grid:
  a linear program (`smooth_plan.py`, output `smooth_plan.out`) finds one with peak at most 5 times the average, for S = 0.1, 0.2, 0.25 and light share 0.2, 0.5, 0.8, on grids of 20 and 40. **Observation on those grids only.**
* *Missing:* a formula for that plan, smooth enough for a second-order estimate; an order of the pieces that is even in contacts, nodes and position at once (sort into size classes, space each evenly); and the case where low and high numbers are not used at equal
  speed, because the other parts of the tree are lopsided. The last is where I would expect trouble.

**Prior work.** The far-spread hub in the fluid limit: the helm's brief. Rounding: Beck and Fiala 1981. Theorem A and the cut: [reader B](../../notes/proofs/exact_blocks_B_31dec.md). Nearest results: section 5 of
[every_tree_B](../../notes/proofs/every_tree_B_31dec.md) ([Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331): (1−ε)n distinct lengths for every large tree, no rate;
[Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577): degrees up to order n/log n, extra numbers). Two web searches joining graceful labellings with discrepancy or Beck–Fiala rounding found nothing nearer.
