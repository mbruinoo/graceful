# Leaves in any amounts: the error is about √(number of inner nodes) (reader B, 31 Dec 2026)

**Theorem B.** Let a tree on n ≥ 2 nodes have N nodes that are not leaves. Its nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within 61·√(N·log₂ n) + 56·(log₂ n + 2)² of k.**

Nothing is assumed about the shape, nor about how many leaves hang where. By hand; no step rests on a program.

**Why it matters.** The bounds for every tree, [4√n](every_tree_B_31dec.md) and [K·n^(6/13)](exponent_down_B_31dec.md), count all nodes; here the leaves cost only (log n)². With N = √n the error is about n^(1/4); with N ≤ (log n)³ it is of order (log n)².
Up to logarithms it is the better bound whenever N is below n^(12/13). With these constants it drops below 4√n from about n = 2²⁸ on, there for N up to about 2,000.

**Theorem A** (section 4) is the exact version for inner nodes held in two blocks at the ends of the line: a clean condition under which every number and every length is used exactly once, in fractions. Then the error is at most 8(⌈log₂ n⌉+1)² + 1.

**Reader B's check:** passed. [`EXACT_SPLIT.md`](../../src/blurred/EXACT_SPLIT.md) is correct up to small repairs (section 6). The ideas are its writer's: matching the two lines of leaves in step order, the cut by leaves in rounds, Theorem A.
**New here:** the constants 61 and 56 (the original has an unnamed K); trees where nothing is left to walk are covered; a remark on where the factor √(log n) comes from. No status is set here.

![](../../figures/shared_leaves.png)

*From the writer's page. Top left: two inner nodes share a stretch, and together their leaves use every length once. Top right and below: a real tree numbered this way.*

## 1. Tools

Numbers are given out from both ends: *low* nodes take 0, 1, 2, …, *high* nodes n−1, n−2, …. *Time* = how many are given out. The *tag* of an edge is the time its child is placed, its *slot* is n−1−length. A *hub* is a non-leaf that has leaves. λ = log₂ n.

From [below_half_B](below_half_B_31dec.md), proved there:

* **Counting** (Lemma 1). In any order of placing, the error is at most 1 + (most low–high edges, parent placed first, open at one time) + (edges given up) + max over x of |#slots < x − #tags < x| over all other edges. *Open*: parent placed, child not yet. In the last group a child may come before its parent.
* **Filling** (Lemma 2). Steps 1..S, S ≥ 1; *boxes* J, stretches of consecutive steps, with weights w_J ≥ 0. There are z_i ≥ 1 with z_i = 1 + z_i·Σ_{J∋i} w_J/Z_J, Z_J = Σ_{i∈J} z_i. So step i lasts z_i and holds one node of its own, every box is used up at a constant rate over its whole length, and Σz = S + Σw.
* **Order** (Lemma 3). Vectors in R^d with entries at most 1 in size and sum 0 can be ordered with all partial sums at most d in size.
* **Signs** (Lemma 4). Vectors in R^d in a given order, entries at most 1 in size, can be given signs with all partial sums at most 2d in size.

From [even_branches_B](even_branches_B_31dec.md), section 3:

* **Rounding.** Every item chooses one of its options, given with weights that sum to 1. If each option puts a total mass at most B into the rows, the choices can be made so that every row ends within 2B of its weighted value.

**Two stretches.** Plan as if both ends were used equally: at time y, y/2 numbers are given out at each end. A hub "at time s" has planned number s/2 from its end.

*Shared.* A low hub at s and a high hub at t each spread the same number m of leaves evenly over the times between s and t; the low hub's leaves go high, the high hub's go low.
Slot of a low–high edge = sum of the two places. The low hub's leaf at time y has slot (s+y)/2, the high hub's (t+y)/2: they fill the halves [s, (s+t)/2] and [(s+t)/2, t], each with density 2m/|t−s|. **That is exactly the law of the tags**, whichever hub is first, and both ends are used equally all the time.

*Lone.* A hub at s spreads m leaves evenly over [s, e], e the end of time, half of them to each end. At the other end: slots (s+y)/2, from s to (s+e)/2. At its own end: lengths (y−s)/2, so slots from (s+e)/2 to e. Density m/(e−s) throughout, again the law of the tags. ∎

## 2. Cut, order, sides

Let n ≥ 3 (n = 2 is trivial), T′ the tree of the N non-leaves, rooted; L = n − N leaves. X = √N, E = √(N/λ), Y = √(Nλ). Note X = Y/√λ, E = Y/λ, N/E = Y.

**Cut.** If N ≤ λ, put all of T′ into U; then u := |U| = N ≤ Y. If N > λ, work in rounds. A round has a threshold ω = C/E, where C is the number of leaves not hanging at U when it starts (C = L at first). Go up from the bottom of T′; whenever the part at and below a node, without what is already cut away, has more than X nodes or carries more than ω leaves, put the node into U and cut the part away.
If afterwards fewer than C/2 leaves, but not none, are not at U, do another round.

* *Leaf cuts:* the parts cut in one round are disjoint, each with more than C/E of the C leaves: at most E per round.
* *Node cuts:* only in the first round, at most N/X = X. After it no component of T′ − U has more than X nodes, and later ones are parts of these.
* *Rounds:* the r-th starts with fewer than L/2^(r−1) leaves and at least one: at most λ+1 rounds.

So **u ≤ X + E(λ+1) = X + Y + Y/λ**. From now on C is the final number of leaves not at U. The components of T′ − U are the *pieces*; **each has at most X nodes and at most ω leaves, ω ≤ 2C/E** (ω = 0 if C = 0). Every piece except the one with the root of T′, if there is one, hangs by its top node, the *contact*, at a node of U.
Let there be k pieces with S = N − u nodes in all; m̄ = S/k ≥ 1, c̄ = C/k.

**Order and sides** (if S ≥ 1; an entry "over ω" is 0 when ω = 0). By Lemma 3 with (nodes/X, leaves/ω) minus the mean: after j pieces

  the number of nodes is j·m̄ ± 2X, of leaves j·c̄ ± 2ω. (1)

Two-colour each piece; one colour is low, the other high; which one is free. By Lemma 4 with d = 3 and the vectors (contact ±1; low minus high nodes, over X; leaves at low minus at high hubs, over ω): **the three differences are at most 6, 6X, 6ω after whole pieces, and 7, 7X, 7ω at every moment.** (2)

## 3. Plan, rounding, count

**Boxes.** Steps are the S nodes of the pieces, piece by piece in this order, parents first. Line up the leaves of the low hubs in step order, and those of the high hubs in step order, and **match the u-th of one line with the u-th of the other**. A match is a shared stretch: a box of weight 2 from the earlier hub's step to just before the later hub's (never empty: the hubs have different colours). Unmatched leaves get lone stretches: boxes from their hub's step to the end.
The leaves at U get a lone stretch over all steps. Lemma 2 gives z. Let n′ = n − u. Then Σz = S + (number of leaves) = n′; step i begins at S_i = Σ_{j<i} z_j.

*If S = 0* there is nothing to fill: all leaves are at U, and each hub spreads its leaves evenly over [0, n′], half to each end; n′ = L.

In both cases the plan is **exact**: at every moment the rates of nodes and leaves add up to 1. U is placed first, all low, so u is added to low numbers and to times: low place p means the number u + p, time y means u + y.

**The pieces begin evenly.** Let b_i be the number of leaves at hubs in steps before i, and c_U the number at U. Of the leaves at U, c_U·S_i/n′ are planned before S_i. A match with both hubs before i is planned wholly before S_i, one with both hubs at i or later wholly after; one with a hub on each side has between 0 and 2 leaves planned before S_i, and 1 is counted in b_i. Lone leaves planned before S_i belong to hubs before i.
Let A and B count the leaves before i in the two lines, the first being the longer line, and let M₀ be the number of matches. Then |min(A,M₀) − B| matches cross step i, and (A−M₀)⁺ lone leaves have their hub before i. If A > M₀ these add up to (M₀−B) + (A−M₀) = A−B; otherwise to |A−B|. So

  (1 − c_U/n′)·S_i = (i−1) + b_i ± |A−B|, and 1 − c_U/n′ = (S+C)/n′ = k(m̄+c̄)/n′. (3)

At the first step of piece j+1, (1) and (2) give a right side j(m̄+c̄) ± (2X+8ω). With κ = k/n′ ≤ 1, piece j+1 begins at time

  (j ± Δ)/κ, Δ = (2X+8ω)/(m̄+c̄) ≤ 2X + 16Y, (4)

since m̄ ≥ 1 and ω ≤ 2kc̄/E ≤ 2c̄·N/E = 2c̄Y. So between κy − Δ and κy + Δ + 1 pieces, and at least κy − Δ − 1 contacts, have begun before time y; by (2) **the high contacts before y number κy/2 ± (Δ/2+4), and so do the low ones.** (5)

**Rounding.** A leaf's options are (time cell [c, c+1), end), weighted by the plan. The option has a representative time τ in its cell and stretch, with planned slot ŝ; other times of the cell have planned slots within ½ of ŝ. Rows: the dyadic intervals of cells, for four counts: all leaves by time, low leaves by time, high leaves by time, leaf edges by ŝ.
With n < 2^M, M ≤ λ+1, an option meets at most 4(M+1) rows, a prefix is at most M intervals, so **every prefix count at a whole number is within ρ = 8M(M+1) of its planned value.** Now go through steps (at S_i) and leaves (at τ) in order of time, steps first in ties; each takes the next free number at its end.

**Real against plan.** Before an item of planned time y there are

* y ± (ρ+2) items: leaves ± (ρ+1), and the steps begun exceed the planned amount of step nodes by at most 1;
* **y/2 ± δ low ones and y/2 ± δ high ones, δ = 3.5X + ρ + 2**: leaves are planned half and half, and by (2) low and high steps differ by at most 7X.

**The count.**

*Child in U:* given up, at most u.

*Inside the pieces:* low–high edges, parents first, pieces walked one after the other: fewer than X open.

*Leaf edges.* A planned slot moves by at most 2δ, or u + δ if the hub is in U (planned at place u, really a number below u); so by at most u + 2δ. This also holds for two low or two high nodes: a planned length is ≥ 0, and |a−b| moves no more than a−b. Planned slots and tags have the same law by section 1, up to a shift by 1 (slots end at n−1, tags at n), and density at most 1.
So #slots < x is at most the planned amount below x plus ρ + (u+2δ) + 1.5, and #tags < x at least the same amount less 2ρ + 4; likewise the other way. Difference at most **5ρ + u + 7X + 10**.

*Contact edges.* The parent has a number below u. A high contact of time y has a slot between y/2 − δ and y/2 + δ + u; a low one has length between y/2 − δ and y/2 + δ + u, so slot n−1 minus that. Let h = n′/2.
By (5), slots below x: from high contacts at most κ·min(x+δ, h) + Δ/2 + 4, from low ones at most κ·(x+δ+u+1−n+h)⁺ + Δ + 8, where u − n + h = −h. Together at most κx + δ + 1 + 1.5Δ + 12. In the same way at least κx − δ − u − 1.5Δ − 12.
Tags below x: κx up to u + ρ + 3 + Δ. Difference at most **3.5X + 2ρ + u + 2.5Δ + 19**.

**Sum.** Error ≤ 1 + X + u + (5ρ+u+7X+10) + (3.5X+2ρ+u+2.5Δ+19) ≤ 3u + 16.5X + 40Y + 7ρ + 30 ≤ 43Y + 3Y/λ + 19.5X + 7ρ + 30.
As λ ≥ log₂ 3, the first three terms are at most 61Y; and 7ρ + 30 ≤ 56(λ+1)(λ+2) + 30 ≤ 56(λ+2)². (If S = 0 only u ≤ X+Y+Y/λ or u ≤ Y, and the leaf edges, matter.) ∎

**Remark: the factor √(log n)** comes from u ≤ X + E(λ+1), and no better choice of U removes it while the proof asks for ω ≤ 2C/E. Take a star of hubs, most with 1 leaf, the others with ⌈a^i⌉ leaves, i = 1, 2, …, up to √n leaves, a = 1 + 4/E, E ≥ 8, N ≤ n^(1/4).
If c > 1 is the largest count not at U, then C ≤ N + c(E/4+1), and c ≤ ω ≤ 2C/E gives c ≤ 8N/E. So all hubs with more than 8N/E leaves must be in U, and these are of order E·log n many (if N has room for them). Then u + N/E is at least of order √(N log n). To do better, the *plan* has to treat hubs of very different sizes separately. *A lead, not tried.*

## 4. Theorem A: inner nodes in two blocks at the ends

**Setting.** The non-leaves (the *core*) are numbered gracefully in themselves by 0..N−1 and cut at p, *solidly*: the s edges inside the two parts have the lengths 1..s, the edges across have s+1..N−1. The part below p stays on 0..p−1, the other q nodes move up by L to the top. The L leaves need the L numbers between and the lengths s+1..s+L.
Count a leaf's number as y = 0..L−1 from the start of the free block, and its length as z = 0..L−1 from s+1.

* Core node a at the low end: length p+y−a, so **z = y + o**, offset o = p−1−a−s.
* Core node n−1−j at the high end: length q+L−1−j−y, so **z = L−1−y + o**, offset o = q−1−j−s.

**Theorem A.** Let the low end have a node with offset 0 and l₀ leaves, the high end one with offset 0 and h₀ leaves. For the others let c be the number of leaves and o the offset, |o| < L whenever c > 0. If

  Σ_{other low nodes} c|o|/(L−|o|) ≤ h₀ and Σ_{other high nodes} c|o|/(L−|o|) ≤ l₀,

then the leaves can be shared out in fractions so that every number and every length is used exactly once.

*Proof.* A low node with offset o takes all y for which z = y+o is in range: L−|o| of them. For o > 0 left are y = L−o..L−1 and z = 0..o−1; for o < 0, y = 0..|o|−1 and z = L−|o|..L−1. In both cases z = L−1−y, the rule of the high node with offset 0, sends the first exactly onto the second.
A high node with offset o takes y = o..L−1 (o > 0; left are y, z = 0..o−1) or y = 0..L−1−|o| (o < 0; left are y, z = L−|o|..L−1), and z = y, the rule of the low node with offset 0, fits.
So each other node, with weight L−|o|, and the zero node of the *other* end, with weight |o|, make a full exact split. Take it with the factor c/(L−|o|). The zero nodes have, by the condition, l₀ and h₀ minus the two sums ≥ 0 left; spread these evenly over all y, which is exact. Each split with factor f places fL leaves, and L are placed in all, so the factors add up to 1. ∎

**From fractions to a numbering.** Let M = ⌈log₂ n⌉. *An exact split gives an error of at most 8(M+1)².* (Section 3 of [`ONE_PLAN.md`](../../src/blurred/ONE_PLAN.md), with the wording mended.)
Unknowns x[h,b] ≥ 0: the share of number b that is a leaf of h. Rows: one per h; and each dyadic interval of numbers, and of lengths. An unknown is in at most D = 2(M+1) dyadic rows. While f > 0 unknowns are fractional, keep fixed: the h-rows with a fractional unknown (each has two: at most f/2) and the dyadic rows with more than 2D fractional unknowns (fewer than f/2). So one can move along a line until one more unknown is 0 or 1.
A row let go changes by less than 2D, and a prefix is at most M+1 intervals: every prefix count is off by at most ρ′ = 4(M+1)². Every h has its number of leaves. Hand out the free numbers in the order of the numbers hit; a leaf moves by at most ρ′ places and stays between the two blocks. So at most (t+ρ′)+ρ′ lengths are ≤ t, and at least t−2ρ′. ∎
If lengths are absent or doubled by F in all, add F.

**Without the condition,** spread every node's leaves evenly over all y. A node with offset o sends the share |o|/L of its leaves outside the wanted lengths, so the misses (lengths absent or doubled, in total) are at most 2·(average of |o| over the leaves).

**When it must fail.** There are as many edges as lengths, so what is short somewhere is in excess elsewhere: misses ≥ 2·(shortage).

* *Leaves far from the middle.* If all offsets are ≥ 0, then z ≥ o, so z < t needs a node with offset < t: **misses ≥ 2(t − leaves on nodes with offset < t)** for t ≤ L. A huge star on number 0 of a path of 20 or 40 nodes: offset 9 or 19, so misses ≥ 18 or 38.
* *One end empty.* All leaves at the low end, offsets ≥ 0. Then Σz = Σy + Σco. Summed over t = 1..L+N, the shortages min(t, L) − #(z < t) add up to Σco, so one of them is at least Σco/(L+N): **misses ≥ 2Σco/(L+N)**. (For t > L it says that so many leaves use lengths which the core already has.)

**A core anywhere on the line.** An edge of length ≥ n−t joins a number below t to one of the top t. So for every t: **misses ≥ 2(t − core edges of length ≥ n−t − leaves on core nodes within t of an end).** (Within t: distance < t.) Leaf-heavy nodes must sit near the ends.

## 5. Checks

[`check.py`](check_exact_split_B/check.py) and [`thm_a.py`](check_exact_split_B/thm_a.py), written from this page, not from the writer's or the referee's programs; [`run.sh`](check_exact_split_B/run.sh), about 95 s; [output](check_exact_split_B/run.out). ρ is larger than any tree that can be run, so **every inequality of sections 2 and 3 is tested with its own constants and the measured rounding error in place of ρ**, with simple roundings (evenly spaced, or random).

| what | result |
|---|---|
| all rooted inner trees of 1–5 nodes with 0–3 leaves at each: 12,179 numberings, 69 with S = 0 | no failure |
| 1,600 random trees, 2–40 inner nodes, 7 shapes, 7 leaf laws; 248 with S = 0 | no failure |
| 49 trees each for N = 60, 150, 400, n from 120 to 863,819 | no failure; slot and tag laws agree to 10⁻⁶·n; error at most 0.22 of √(N log₂ n) + (log₂ n+2)² |
| the same at N = 300, one step left out: no order / no signs / one line matched backwards | error 263, 245, 92 where the full plan gives 35, 6, 25 |
| Theorem A in exact fractions on the final line: 400 splits of caterpillar cores; 178 with s ≥ 1, from all solid cores to 6 nodes | every number and length exactly once |
| the 400 numbered by a simple rounding | error at most 4 (n at most 144) |

**What the check caught.** In my first version only "all" and "low" leaves were counted in the rounding; then high ones are off by 2ρ, not ρ, and a star with random rounding broke the bound for real numbers. Hence the fourth row, and 56 where I had 42. The original, with an unnamed K, is not affected.

**Machine-only steps:** none. **Not tested:** the rounding at its true constants; the two lower bounds of section 4 and the remark of section 3 were only proved; the writer's tables were not rerun.

## 6. Repairs, and the answer to [referee A](../../tools/meet/referee/split_A.md)

A's verdict: stands, small repairs. I agree, and found no further gap.

| A's point | here |
|---|---|
| No steps when all of T′ is in U | **Right.** Written into section 3 for S = 0 in general, as A asks. In my runs S = 0 came up only with N ≤ log₂ n; the proof does not need that |
| Theorem A: the inside edges must have lengths exactly 1..s | This is what "solid" says in `ONE_PLAN.md`; now said in the setting |
| ω = 0 | Said in section 2 |
| Crossing matches ≤ 7ω; unmatched rest ≤ 6ω; K = 14 | Right. One can count both at once: together they are exactly \|A−B\|, hence 6ω at the start of a piece, 7ω inside |
| Node cuts happen in the first round only | Right, and the original did not give this reason; written in |

Mine: (a) the matching puts leaves *before* their hub; the counting lemma allows that only outside the parent-first group, now said; (b) for a hub in U the slot shift is u + δ, for the others 2δ; (c) in `ONE_PLAN.md` a dyadic row is kept while it has more than 2D fractional unknowns, counted, not weighed (the writer says so too).

## 7. Prior work

* [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) ([notes](../papers_read_6_liu.md)): with at least 10^1500 edges per inner node the tree is graceful. Theorem B speaks about every number of leaves.
* [even_branches_B](even_branches_B_31dec.md), h = 2: error d·log₂ n + 112(log₂ n+2)² if no node has more than d children that are not leaves, any leaf counts. Theorem B is for inner trees with many children at a node.
* Methods: rounding, Beck and Fiala 1981; order, Steinitz 1913, Grinberg and Sevastyanov 1980; signs, Bárány and Grinberg 1981; read marks in [`LITERATURE.md`](../../LITERATURE.md).
* Nearest results on the line: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) and [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), see [`lit_nearly_31dec.md`](../lit_nearly_31dec.md). I looked through the ledger's section on the line for few inner nodes and found nothing nearer; no new search was made.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| inner node, N; hub | a node that is not a leaf; one that has leaves | 5 of the 23; the four coloured ones |
| low, high | numbered from the bottom, from the top | 1 and 7 low, 18 and 14 high |
| time, tag, slot | how many numbers are given out; when an edge's child is placed; n−1−length | |
| shared stretch | a low and a high hub placing equally many leaves in the same stretch of time | top left |
| lone stretch | one hub spreading its leaves evenly to the end, half to each side | |
| U, piece, contact | nodes cut out; what is left; a piece's top node | black; the coloured stars; 18, 7, 1, 14 |
| box | a stretch of steps over which some leaves are spread evenly | |
| core, solid | the inner nodes, when their numbers are fixed first; its short lengths inside the two blocks, the long ones across | core 0, 16, 1, 15, 2: lengths 16, 15, 14, 13 |
| offset | how far a core node's lengths are shifted against the wanted ones; 0 next to the free block if s = 0 | |
| misses | lengths absent or doubled, in total | graceful: 0 |
