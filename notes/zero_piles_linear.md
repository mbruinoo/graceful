# 0 on a named node: many piles, and a linear size for two (2 January 2027 UTC)

**Theorem G is Proved, as [Theorem MP](proofs/theoremG_B.md), which replaces §§1 to 5 here. Theorem P′ has no referee.**

Brief: [many piles, and a linear size](briefs/2027-01-02_zero_piles_linear.md). Items 1 and 2 are closed; item 3 for two piles in the positions of Theorem P; one pile with a linear size is open.

## Answer first

> **Theorem G** (complete argument, one author, no referee). *There are constants k₀ and C. Let a tree have q nodes that are no leaves. If all piles but the k₀ largest have together at least C·q leaves, then **every node that is no leaf can carry 0**.*

There is no exception, and no condition on where v is, on the k₀ largest piles, or on parity. *Example:* any tree with q nodes, with between 2C and 20C leaves added at each of them, q ≥ 2k₀.

> **Theorem P′** (argument; it rests on [Theorem P](zero_many_piles.md), which has no referee yet). *In the three cases of Theorem P, two piles with at least c·r leaves each are enough, r the number of other nodes, c one constant for all trees.*

**What is left of the case "few non-leaves"** (§7). *For every H there is D so that in a tree with n ≥ D·q nodes that Theorem G does not cover, there are between 1 and k₀ piles, each at least H times as large as all the rest of the tree together.* So the exceptions D(a,b) live where they must: at one or two giant piles. Open there: one pile with a linear size; two piles in the positions P leaves out; three or more giant piles, where no exception was met in an exact sample (§7).

![A tree with three piles, v on 0, and its linear diagram](../figures/zero_piles_linear.png)

*A real tree* ([script](../src/figs/zero_piles_linear.py), found by search with the start prescribed). Blue, the start: v on 0, its neighbour w on N = 21, one more neighbour of each, on 1 and 19. They have lengths 21, 20, 19. The number 20 was left free for y, a node with a pile *anywhere* in the tree; its leaves on 2, 3, … take the next lengths (orange). That is the whole idea.

**Why it works.** Theorem F puts 0 on a pile because the longest lengths need very many leaves at the end. But only the first three must touch v. After that a pile elsewhere can take over, if one number next to the end is kept free for it.

**Method and credit.** The machine is that of Theorem F: F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§9 to 12 (not opened for this unit; I worked from [our proof page](proofs/few_nonleaves_number_B.md), "F" below). The conjecture and its exceptions are Van Bussel's (2004). The free-shift lemma is from [the middle case](zero_middle_repair.md), the classes mod P from [two piles](zero_many_piles.md). New here: the start with a free-standing pile, the helpers (§4), and the finite list of §3. *Prior work:* no new search in this unit, no paper opened.

**Weakest points, for a referee:** §3, sites next to the start; §4, the parity count; §5, row 3.

## 1. Theorem F mapped

| step of F | what it asks of the start | with v on 0 |
|---|---|---|
| §§2, 3 (one or two giant piles) | the pile itself on 0; the rest is numbered relative to it | **does not survive**. §7 |
| §5.2, the first 2²⁰ longest lengths | a pile on 0 pays them | the pile y on N−1 or 1, after three edges at v and w (§3) |
| §5.2, lengths to scale 2³⁰λ | two piles, one at each end, on fixed places | y and a second one, y′; this costs one spare neighbour (§3) |
| §5.2, later scales | sites on places given by the scale | unchanged |
| §5.1, all nodes on numbers 0 mod 4 | leaves above 4P hang at 0 | **broken**: v, w, t₁, t₂ stand side by side. Repaired by helpers (§4) |
| §5.3, closing, one place per component | the closed set begins with a path of 3 nodes; each edge has an end on w or on an extra node | begins with the start, at most 12 nodes; "w" becomes "a high node of the start" |
| §§5.4 to 5.6, tasks, spreading, donors | equally many inputs and outputs of each remainder | true after conversions (§4) |
| §6, putting back | children in pairs x, p−x and halves p/2, so p is 0 mod 4 | pairs at other p by helpers (§4) |
| §7, exact counts | all parents on 0 mod 4 | the others are used up first (§4) |

## 2. Words

Words of F (pile, site, deficit, input, output, depth, side L and H, low, high, donor, group, closed, task, coordinate) as there.

| word | meaning | example |
|---|---|---|
| place | low i: the number i; high i: N−i. An edge from low i to high j has deficit i+j | w on high 0 |
| start | a few nodes near v with fixed places, and the place of y | blue in the picture |
| y, y′ | the first two sites that pay; the one low, the other high | y on 20 |
| spare s | a further neighbour of a start node; it pays the one deficit that y′ takes away from y | |
| W | the nodes of even degree | v, t₁, t₂ and the pile with 5 leaves |
| loose | not on a number 0 mod 4 | |
| helper | a loose site inside, used to change remainders | |
| conversion | a leaf at a helper: its number and its length have depths with different remainders mod 4 | helper on a+1, leaf a+4t, length 4t−1 |
| giant | at least H times the rest of the tree | |

## 3. The start

**What is needed.** Say low 0..l−1 and high 0..h−1 are in use (one place may be empty) and deficits 0..D−1 are paid. A site y on high place p pays D, D+1, … with leaves on low l, l+1, … if D = l+p. A site y on low p needs D = h+p.

**The second pile.** Let y be high, p. Put y′ on low m, a place that y skips. Then deficit m+p is missing, and only an edge between two other nodes can pay it: a spare s, next to a start node on low i, goes to high m+p−i. (y low: everything mirrored; s hangs at a high node.) From deficit 2¹⁰ on, in each scale [σ, 2σ), the low one of y, y′ pays the lower half with high leaves, the high one the upper half with low leaves, as in F; the leaves of scale σ lie in high [σ−m, 1.5σ) and low [1.5σ−m, 2σ). Nothing meets.

**Table 1.** A–B is an edge with its deficit.

| | low | high | edges | spare at |
|---|---|---|---|---|
| S1 | v 0, t₂ 1 | w 0, **y 1**, t₁ 2 | vw 0, wt₂ 1, vt₁ 2 | v, t₂ |
| S2 | v 0, **y 1**, t₂ 2 | w 0, t₁ 1 | vw 0, vt₁ 1, wt₂ 2 | w, t₁ |
| S3 | v 0, b 1, **y 2**, d 3 | t₁ 0, w 1, c 2, c′ 3 | vt₁ 0, vw 1, wb 2, bc 3, bc′ 4, cd 5 | c |
| S4 | v 0, b 1, **y 2**, b′ 3 | t₁ 0, w 1, c 2 | vt₁ 0, vw 1, wb 2, bc 3, wb′ 4 | w |
| S5 | v 0, t₂ 1, d 2, d′ 3 | t₁ 0, w 1, r 2, **y 3**, e 4 | vt₁ 0, vw 1, wt₂ 2, t₂r 3, rd 4, rd′ 5, de 6 | d |
| S6 | v 0, t₂ 1, l 2 | t₁ 0, w 1, r 2, **y 3**, r′ 4 | vt₁ 0, vw 1, wt₂ 2, t₂r 3, rl 4, t₂r′ 5 | t₂ |

**Parity.** In a graceful labelling the numbers of W add up to an even number. Also N ≡ |W|+1 mod 2. Take w a neighbour of v that is no leaf, t₁ another neighbour of v, t₂ another neighbour of w, no leaves where possible.

1. *W has a node outside v, w, t₁, t₂.* S1 or S2, whichever has a spare (one has, as the tree is connected). If that node of W is the spare, move m by one if needed. If not, it will be given an odd number in §4, if needed.
2. *W lies in {v, w, t₁, t₂}.* All other nodes have odd degree: leaves, or at least three neighbours.

| W | use | spare |
|---|---|---|
| contains t₁ and t₂ | exchange the names w and t₁, t₂ := another neighbour of the new w. The old t₂ is now outside: point 1 | |
| ∅, w, t₁, {w,t₁}, {w,t₂} | S1 | v has ≥ 3 neighbours |
| v, t₂, {v,t₁}, {v,t₂} | S2 | w has ≥ 3 |
| {v,w,t₁} | S1; if v and t₂ have no further neighbour, exchange w and t₁ first | then t₂ is no leaf |
| {v,w}, v has another neighbour x that is no leaf | x is the new w, the old one t₁: then W = {v,t₁}, S2 | x |
| {v,w}, else | the tree lies behind w. If some neighbour b of w has a neighbour c ≠ w that is no leaf: S3. If not, w has three neighbours b, b′, b″ that are no leaves: S4 | c; w |
| {v,w,t₂} | S2 if w or t₁ has a further neighbour. If not, the tree lies behind t₂: if some neighbour r of t₂ has a neighbour d ≠ t₂ that is no leaf: S5; if not, t₂ has three such r: S6 | w, t₁; d; t₂ |

   *Each sum is even by one line.* Example {v,w}, S3: |W| = 2, so N is odd; w has N−1.

**Sites next to the start.** Let A be the colour of §5. We want all low nodes of the start in A, the high ones outside; if it is the other way round, do everything reflected, with v on N, and reflect at the end (the sum over W stays even, as |W|·N is even). y and y′ are in A. If y is next to a node of the start, its edge could have a deficit that is already paid. So take y next to no start node. *If that is impossible,* all but boundedly many sites in A are next to the start, so one node g of the start, at most 4 edges from v, has very many of them. Then use another start: the path Q from v to g and on to one of these sites, y; y not in W if there is a choice. Place Q in zigzag: low 0, high 0, low 1, …. Its last node y goes on paying, as all places and deficits before it are used. If W lies on Q and the sum is odd, the [free-shift lemma](zero_middle_repair.md) repairs it: a neighbour off Q takes the place of one node of Q, the later nodes of that end move up by one, and no place or deficit is left open. (If W does not lie on Q, point 1.) The spare hangs at g, on the side opposite to y, where it must be. ∎

## 4. Loose nodes

Loose are: nodes of the start, y, y′, s, helpers, and one node of W if point 1 asks for an odd number. The reference numbers a, b = a+Q are 0 mod 4, and so is Q. Depth keeps its remainder mod 4 at every parent that is not loose (F (4)). Four facts make loose nodes harmless.

**(a) Pairs.** *Let p ≠ 0 be a loose coordinate and η a helper with η ≡ p mod 4, η ≠ ±p. Two children c, c′ of p and two leaves of the helper can take*

> c = x, c′ = p−η−x, leaves p−x and η+x; lengths p−x, x+η, p−η−x, x.

The same four sizes. With x ≡ 0 mod 4 also c′ ≡ 0 mod 4, so below c and c′ everything goes as in F, halves and quarters included. Equal sizes for all x would need p = 0, η = 0 or p = ±η. Two leaves, or a leaf and another child, need no helper: x, p−x with the leaf on p−x. So *an even number of children can be put back at a loose node*; the cost is at most one leaf of a helper for each child that is no leaf, at most q in all.

**(b) Conversions.** A leaf at a low helper on a+p, p ≡ 1 mod 4, turns an input of depth t into an output of depth t−p on side L, of depth t+p on side H: the remainder falls or rises by 1. So for each list of four differences (unused inputs minus unused outputs, by remainder) with sum 0, n such leaves can balance it, for every n that is large enough and has the right parity.

**(c) The right parity is there.** *If the sum over W is even, and every loose site but the helpers ≡ 1 has an even number of leaves left, then after balancing the helpers ≡ 1 have together an even number left* (so each can be left with an even number). *Proof.* Count odd numbers minus odd lengths among all entries used so far. (Only loose nodes stand on odd numbers.) It is even: 0..N and 1..N have equally many odd ones, and the unused ones are balanced. An edge is odd if just one end is; so the count is, mod 2, the sum over the nodes x on odd numbers of 1+(edges at x so far). The children left out at x are even in number. So this differs from the sum of 1+deg x by the leaves x has left. And the sum of 1+deg x is the number of nodes of W on odd numbers, which is even. ∎ (An odd number of leaves left at another loose site is made even first: one leaf of it goes to a free place, like a conversion.)

**(d) Using up the loose sites.** They have even numbers of leaves left, possibly giant. In [M, Q−M], before F §7.1, take a block of consecutive depths and F's arrows i → i−d (M. Hall's method, F §7.2): a pair at a high parent with coordinate d takes L_i → H_(i−d) and H_(i−d) → L_i. Nothing there needs d ≡ 0 mod 4 if the block is taken in all four remainders together. On each side the same depths are used as inputs and as outputs, so what is over at the ends of the block, and one depth inside, is matched by donors within each remainder, a bounded number of leaves each. Then a second block for the low ones, with the names of the outputs exchanged. After that only parents on a+4i, b+4i are left, and [M′, Q−M′] is unused in both lists: F's Lemma 6 as it stands.

## 5. Proof of Theorem G

F §§4 to 8 with the changes below. Constants in this order, each large (δ small) after the earlier ones: λ, J, B, K, δ, k₁, k₀ = k₁+50, C. None is worked out.

1. **Sites** (F §4.2). V: all nodes with at least K leaves; Θ: leaves at V without the k₀ largest piles; Θ ≥ (C−K)q. V₁ is the part of V in the colour that has at least half of V, V₂ the other. w_r(X) is the r-th largest pile of X.
   * If Σ_(r>50) w_r(V₁) ≥ δΘ: sites V, A the colour of V₁.
   * If not, |V₂| ≥ k₁: otherwise V₂ and the 50 largest of V₁ are at most k₀ piles, and the others have less than δΘ. Sites: V₂ and the 50 largest of V₁; A the colour of V₂; the other piles of V₁, below δΘ leaves together, belong to U. As at most 100 ≤ k₀ piles are left out, Σ_(r>50) w_r(V₂) ≥ (1−δ)Θ.

   So k ≥ k₁ sites, about half of them or more in A; |U| ≤ (K+1)q+δΘ; and the piles of A without the 50 largest have at least δΘ, resp. Θ/2, leaves. *No upper bound for a pile is used.* F needed one only to get k large.
2. **Smaller tree** (F §4.3). Spanned by the sites, the start, s, and the odd node of W if there is one. At start nodes, sites and this node: if the number of children left out is odd, keep one of them, and then F's rule (2) at it. So loose nodes have an even number of children left out. The ends of shortened edges are not loose. Still h ≤ 400k.
3. **Ends** (F §§5.2, 5.3), in original units, all deficits to 6T+r+3, N = 4⌊N/4⌋+r. Deficits below 2³²λ by y, y′ and the start (§3); later ones as in F, suppliers on numbers 0 mod 4, each remainder of the deficit for itself. Suppliers keep one remainder mod 480 that y, y′, s and the start avoid, in place of "3 mod 12". Extra nodes outside A have z in one class mod 480; the odd node of W is an extra node (in its range, or with z one larger), placed first. F's table of ranges stands with "y–w, deficit p" read as "site–high start node on place g, deficit p+g, or length |p−g|"; g is at most a constant. In F's step 3 the places are given by increasing g, then z: so p+g increases and p−g decreases strictly, as with z. *Clusters* in place of groups: the eight sites of a group and three helpers ≡ 1, 2, 3 mod 4, each helper on a+(a free number), in a window away from donors and groups. All coincidences exclude boundedly many values for each, as in F. The smallest pile of cluster j is at least w_(22j+50), so the capacities of the groups, and the piles of the helpers of each kind, add to at least c·(δΘ or Θ/2), c from λ only. This is more than 10⁸(|U|+q+h) by the choice of δ and C.
4. **Rest of the smaller tree** (F §§5.4, 5.5). Tasks as in F, for each remainder. Beyond the ends equally many inputs and outputs are demanded, but not in each remainder: an edge at a loose node has its output in another remainder than the input of its new node. Balance this by conversions (b); there are at most 10h. Each conversion gets its own random share, as a component does, and places its input there; its output is at most 4R away. So the averaging step holds with larger constants: a sum of independent terms, at most 3|C′| or 1. Then F §5.6 for four remainders. So: *Lemma 3 holds, with unused a+[I, Q−I] and [I, Q−I], and helpers with half of their piles left.*
5. **Putting back** (F §6). Lemma 4 with (a) at loose nodes; its four forms are four more in the count; Z = 10⁷(ν+2q+I+1). Groups and schedule unchanged.
6. **Exact counts** (F §7). First (d), then Lemma 6.

v is on 0 (or on N; reflect). ∎

## 6. Two giant piles: linear size

[Theorem P](zero_many_piles.md) works with numbers mod P: x and P−x are one *class*, the pile on 0 or the one on P takes what is left of a class. Its n₀ depends on the rest R at three places. Each goes away.

1. *The arm.* Without anything left over, its nodes get 2h, 4h, 8h, …: too many fixed numbers. **Three such nodes in a row can get x, x−h, 2x−h**, x free: the lengths are x−h, h, x, and the next edge owes the class of the last node, as the recipe wants. So at most 2h, 4h occur, and the list of fixed forms αG+β is one finite list for all trees. So are C and the number of values of P that are excluded.
2. *Free numbers.* What is fixed by a free number before the next one is chosen (fractions left over, one or two doubled nodes) is placed together with it: a bounded number of forms, none equal as forms (P, §5). So each free number excludes at most c′·r values out of more than P/5. Choose free numbers also farther than a constant from 0 and P; then no length above P occurs at them, and only boundedly many leaves have to be paid back.
3. *Forced leaves.* At most one for each class in use, so at most c′·r at each pile.

So a, b ≥ c·r is enough. Depth of the branches costs nothing, as classes do not shrink. ∎ The positions are those of P and no others.

*Why this does not reach one pile.* There is no P to reflect at. A child pair x, h−x shrinks the numbers, so a deep branch needs Folz's paths with debts (F, Lemma 1), which ask that numbers be multiples of a high power of 2. With v fixed on N that fails for most N at the nodes below v.

## 7. What is left

*Proof of the statement in "Answer first".* Take the k₀ largest piles out; the rest has at most (C+1)q nodes. If the smallest pile taken out is less than H times the rest, give it back; the rest grows by a factor of at most H+1. Repeat. If all came back, n ≤ (H+1)^(k₀)(C+1)q < D·q. ∎

| giant piles | state |
|---|---|
| 1, next to v | fixed rest **Proved** ([Theorem Z](proofs/theoremZ_B.md)); linear size open |
| 1, farther from v | [in work](zero_distance_finish.md) for a fixed rest |
| 2 | P′ in the cases of P; the other positions open also for a fixed rest |
| 3 to k₀ | open. **Observation** (a sample, not exhaustive): 3 or 4 piles of at least 2 leaves, 3 to 7 further nodes, N ≤ 24: in every tree and v tried, v carries 0 (exact search, counts in §8) |

**Lead: three giant piles.** With two of them on coordinates 0 and Q, a third on coordinate 1 is a helper: its leaves move one step between the two lists. For a core of bounded size this should repair any bounded difference, also where two piles alone fail. What I did not manage: the difference at a depth can be 2 for a long stretch (when two parts of the core are still unconnected), and one helper crosses each depth once on each side. If v, the piles and the ways between them are placed so that it stays at most 1, this case is done for bounded cores, and §6 makes it linear.

**One pile, linear:** the kernels of Theorem Z are few; what is missing is a version of F's Lemma 1 that starts from two fixed nodes, p on 0 and v on N, for every N.

## 8. What was checked

[`src/glue/piles_linear/run.sh`](../src/glue/piles_linear/run.sh), about 4 minutes, one thread. All **Observation**; no step of the argument rests on a program.

| program | what | result |
|---|---|---|
| [`starts.py`](../src/glue/piles_linear/starts.py) | §3: random trees with W chosen around v; the start by the text; then tested from the edges: places, deficits 0 to 4000 paid once each by start, s, y, y′, and the sum over W | 17,618 trees, all pass; each of S1 to S6 at least 83 times, the free shift start 5,000 times |
| [`moves.py`](../src/glue/piles_linear/moves.py) | §4: (b) with (c); (a) with whole branches put back at nodes of every remainder; (d) with piles of 2 to 800 leaves | 154 trees balanced, parity always as in (c); 277 forests, 140,638 numbers; 300 double blocks, a donor spends at most 52 leaves |
| [`two_linear.py`](../src/glue/piles_linear/two_linear.py) | §6 carried out, each labelling tested from its edges. It loads `build.py` of Theorem P and changes three places in memory | 100 trees, 300 to 3,001 nodes outside the piles, arms to 300, each pile at least 40 (40 trees: 20) times the rest; at most 6 values of P tried |
| [`three_piles.py`](../src/glue/piles_linear/three_piles.py) | exact search, 3 or 4 piles | 889 different trees with v, N = 8 to 24: always yes |

*Not checked by program:* §5 as one piece. The sizes are out of reach, as they are for Theorem F.

## 9. Guess against result

*Guess, written after reading the pages named in the brief, before any program or proof of this unit.*

| guess | result |
|---|---|
| item 2 true for every v, no exception; the start needs v, w, t₁, t₂ and a site on the free number 1 or N−1 (80%) | yes; but the *second* site costs a spare neighbour, and sites next to the start need their own start. Both I had not seen |
| loose numbers repaired by a few loose sites; parity by a short list by hand (75%) | yes; six starts and the free-shift lemma |
| item 3: only finitely many kernels matter, so linear follows from fixed rest (55%) | for two piles yes, where P holds; for one pile not shown |
| (not guessed) | the condition "no pile above 100Λq" of F can be dropped: only the k₀ largest piles are set aside |
