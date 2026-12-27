# One end of the spine on 0 or 1, the other end from about a quarter on (Statement A′ with slope 0.26)

**Theorem A′-26.** *Let w be a word without 0 0 0: a caterpillar with at most 3 edges at every node and no three bare spine nodes in a row. Let it have n ≥ 27 nodes, and let G be the size of the side of its last spine node. For p = 0 or 1 and every place q with*

> **μ(n) ≤ q ≤ G − 1,  μ(n) = ⌊26n/100⌋ − 3,**

*there is an α-labelling with the first spine node on place p and the last one on place q, unless the parity rule (§2) excludes it. For 17 to 38 nodes the same holds for every q ≥ 4.*

**Verdict: proof complete, my check passes.** Status: **Proved**, with a computer-checked base. **By hand from 85 nodes on**, given two finite facts found by program: the same statement at 17 to 84 nodes (§6), and a lemma about short pieces of 28 to 35 nodes (§3). Each has three separate programs. No novelty claim.

![promised places before and now, and one tree](../../figures/slope26.png)

*Grey: the places promised by the earlier [Theorem A′](aprime_24dec.md) (slope 8/25). Blue: now. Below, one tree on a newly promised place ([script](../../src/figs/slope26.py)). The two cuts of the proof are drawn in [this picture](../../figures/aprime_cuts.png).*

This is reader B's file. First writer: [`SLOPE.md`](../../src/catpos/SLOPE.md). Referee A: [`slope_A.md`](../../tools/meet/referee/slope_A.md), stands, no repair. The method is that of the [proof for slope 8/25](aprime_24dec.md); every line is written out again here with its new sizes, and nothing is quoted from there. My programs are in [`check_aprime26/`](check_aprime26/); I opened no program of the writer or of referee A. What I changed is in §7. **What the theorem does not give:** the places of an *inner* node. [Conjecture H](../../src/catpos/HALF.md) stays a **Conjecture**.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w, step | the spine read from one end, steps 1, …, L: 1 = spine node with one leaf ("leafed"), 0 = bare spine node. n = L + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| 1^k | k leafed steps in a row | 1^3 0 = 1 1 1 0 |
| side, place, depth | the two colour classes are the sides; a *place* is a position on the own side, 0, 1, 2, … from the outer end; depth = (size of the side) − 1 − place | on a side of 5 nodes, place 1 has depth 3 |
| extreme | place 0 or the last place of a side | |
| α-labelling | the places fill both sides, and the sums of the two places along the n − 1 edges are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1 and b on 0: sums 0, 1 |
| inside out | every place replaced by the depth; this turns an α-labelling into an α-labelling | |
| demand (w, p, q) | first step on place p, last step on place q (different places if both are on one side). *Met*: such an α-labelling exists | (0 1 1, 0, 0) |
| two-node | a node with exactly two neighbours: an inner step 0, or an end step 1 | in 1 0 1: all three steps |
| G, H | the side of the last step and its size; the other side and its size | |
| x, y, z, u | w = x\|y is cut; z = last step of x, u = first step of y. P = number of nodes of x on the side of z, Q = number of nodes of y on the side of u, G_x = number of nodes of x on side G | 1 1\|0 1: z leafed, u bare, P = 2, Q = 2 |
| free | a piece is free (for a demand) if it has a two-node whose place is not known (§2) | 1 0 1 1 |
| to pick | a piece allows the values d of one parity only (§2, D3) | 1^k |
| y read backwards | y as a word from its last step to u; a demand (y backwards, c, d) puts the last step on c and u on d | |
| T1, T2, T3, F | the shapes at which a cut has to be moved (§2, §5) | T1: 1 1 1 0 with p = 1 |

**From tree to word.** The spine may be taken as the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1. The theorem holds for every word, so also if a spine end is itself a leaf (letter 0). A stretch of a word without 0 0 0 is again one.

## 1. Four facts

**Joining rule** (Classical: Kotzig 1973, Lemma 5). *Let x and y have α-labellings with (place of u) = (depth of z) = d. Keep the places of x and let each place of y grow by the number of nodes of x on the same side. This is an α-labelling of w = x|y.* The sums of x are 0, …, |x| − 2. Every edge of y has one end on each side, so its sum grows by |x|: these sums become |x|, …, n − 2. The new edge has (P − 1 − d) + (P′ + d) = |x| − 1, where P′ = |x| − P.

So (w, p, q) is met as soon as, for some d,

> **(x, p, P − 1 − d)** and **(y backwards, q − G_x, d)** are met.  (J)

**Sizes.** *Each side of a word with m nodes has at least (m − 1)/3 nodes and at most (2m + 1)/3*: every edge has one end on the side, and a node has at most 3 edges.

**Zigzag** (Classical, Rosa 1967). *A caterpillar has an α-labelling with a given end of a longest path on place 0.* So some α-labelling of a word has its first step on place 0: if the first letter is 0, the first step is such an end; if it is 1, its leaf is, and the sum 0 then puts the first step on 0.

**Arithmetic of μ.** For all m ≥ 27:
* **(M1)** μ(a + b) ≥ μ(a) + μ(b) + 3. (Rounding down is superadditive.)
* **(M2)** If Q ≥ (m − 1)/3, then Q − μ(m) ≥ 3. ((m − 1)/3 − 0.26m + 3 = 0.0733…m + 2.66… ≥ 4.6.)
* **(M3)** If P ≥ (m − 1)/2, then P − 7 ≥ μ(m). (0.24m − 4.5 ≥ 0 from m = 19 on.)
* **(M4)** μ(27) = 4, so μ(m) ≥ 4; and **μ(n) ≥ 19 for n ≥ 85**, while μ(84) = 18.

## 2. The parity rule

**Known places.** In a demand (w, p, q) the first and the last step have a known place. One more case: *if an end step has letter 0 and stands on an extreme place, its neighbour stands on the same extreme place of its own side.* (On place 0: the sum 0 needs an edge between two nodes on place 0, and the end step has only one neighbour. On the last place: turn inside out.) If this neighbour is a bare inner step, we call its place *forced*. All other inner two-nodes are unknown. The demand is **free** if some two-node is unknown.

**The rule.** Let A and B be the sizes of the sides. If the places of all two-nodes are known, put

> D = (number of two-nodes on odd places) + (A − 1)(B − 1), mod 2.

**A demand is excluded if it is not free and D = 1. Otherwise it is allowed.**

*Why excluded means impossible.* Add up all edge sums. Each place is counted as often as its node has neighbours. Nodes have 1, 2 or 3 neighbours, so mod 2 the two-nodes drop out:

> (sum of all edge sums) ≡ A(A − 1)/2 + B(B − 1)/2 + (places of the two-nodes).

In an α-labelling the left side is (n − 1)(n − 2)/2, and with n = A + B we have (n − 1)(n − 2)/2 = A(A − 1)/2 + B(B − 1)/2 + (A − 1)(B − 1). So D = 0. This is a proof for every size; the complete searches in §6 only illustrate it. The same count gives, for *any* filling of the places (sums may repeat), D ≡ (sum of all edge sums) + (n − 1)(n − 2)/2. Hence:

* **(D1)** If (place of u) = (depth of z), then D(w) = D(x) + D(y). *The shift of the joining rule gives w the sums 0, …, n − 2 if x and y have theirs; what x and y miss mod 2 is added.*
* **(D2)** *D of some shapes.* The zigzag has D = 0, so by changing one place:
  * 1^k 0 with the first step on p: D = p mod 2, as the first step is the only two-node. For 0 1^k with the last step on t: D = t mod 2.
  * 0 1^k 0: never excluded, it has no two-node.
  * 0 0 1^k 0 with the first step on 0, and 0 1^k 0 0 with the last step extreme: D = 0. The only two-node is forced, as in the zigzag or its inside out.

**Which demands are not free?** *If z is not on an extreme place, p ≤ 2, and sides have more than 3 nodes, x is not free exactly for:* 1^k, 0 1^k, 1^k 0, 0 1^k 0 (no inner bare step), and 0 0 1^k, 0 0 1^k 0 with p = 0. The mirror image holds for y, if u is not extreme, with "the last step is extreme" in place of p = 0.

**(D3) How a piece looks at d.** Let d run over values that keep z and u off the extreme places.
* A free piece allows every d.
* A piece that is not free and has a *leafed* step at the cut: this step is a two-node of the piece, so d enters D by its parity, and exactly the d of one parity are allowed. The piece *picks*.
* A piece that is not free and has a *bare* step at the cut: D does not depend on d. By (D2) it allows every d, with two exceptions, in which it allows none:
  * **T1:** x = 1^k 0 and p = 1.
  * **T2:** y = 0 1^j and the last step on an odd place of y.

**(D4) If both pieces pick,** do they pick the same parity? z and u are leafed, so they are not two-nodes of w; every other two-node of w is one of x or of y. If all of them are known in w, then D(w) = 0, as the demand is allowed, and (D1) gives D(x) = D(y) for every d: the same parity. The only way out is a node forced in a piece but not in w. For x this cannot be: p is the same in x and in w. For y: the last step has the same depth in y and in w, so it can only be that it is on place 0 of y:
  * **T3:** y = 1^j 0 0 with the last step on place 0 of y, and x picks.

*So: if none of T1, T2, T3 holds, some parity of d is allowed by both pieces.*

## 3. The Tail Lemma (by program)

> **Tail Lemma.** *Let y be a word without 0 0 0 with 28 to 32 nodes, or with 33 to 35 nodes and all steps leafed from step 5 to step L − 2. Let t be any place of its last step and π a parity. If the demand "last step on t, first step on a place of parity π, not extreme" is allowed, it is met with the first step on some place d with 1 ≤ d ≤ 6 and d ≡ π.*

Sides here have at least 9 nodes, so d is never extreme, and whether the demand is allowed depends on d only through π. Checked by three separate programs (§6): 13,305,134 allowed demands, 0 open.

## 4. What is carried along

**I(n)**, for n ≥ 27: *every allowed demand with n nodes of these four kinds is met.*

| kind | word | p | q |
|---|---|---|---|
| **A** | any without 0 0 0 | 0, 1 | ≥ μ(n) |
| **C** | 1^k | 0, 1, 2 | ≥ μ(n) − 1 |
| **Z** | 0 1^k | 0, 1 | ≥ μ(n) − 1 |
| **E** | 1^k 0 1 | 2 | ≥ μ(n) |

C, Z and E are helpers; A alone is one value of d short for family F and for T3 in §5.

**Claim.** *Let n ≥ 85 and let I(m) hold for 27 ≤ m < n, and the Tail Lemma. Then I(n).* With the base of §6 this gives the theorem.

## 5. The cut

Take an allowed demand (w, p, q) of kind A, C, Z or E with n ≥ 85. So q ≥ 19 in A and E, q ≥ 18 in C and Z.

**The main cut.** *Cut after the last step on side G with G_x ≤ q.* The first step on G has G_x ≤ 2. From one step on G to the next, G_x grows by 1 or 2 (the step itself, and the leaf of the step between, if there is one). At the last step of w it is G ≥ q + 1. So the cut exists, it leaves at least two steps in y, and G_x = q − c with **c ∈ {0, 1}**; z is on G, u is on H, P = q − c. And

> (∗) if c = 1, then u is leafed,

as the next step on G brings G_x to at least q + 1.

### 5.1 Case 1: y has at least 29 nodes

By (J) we ask **y backwards for (c, d)** and **x for (p, P − 1 − d)**.

*The pieces are of the four kinds.* For w of kind A both are of kind A. For C: both 1^·. For Z: 0 1^· and 1^·. For E: x = 1^·, with p = 2 of kind C; y contains the end 0 1, and is of kind A.

*Every piece has at least 27 nodes, also after every move below.*
* x in A and E: G_x ≥ 18, so |x| ≥ (3 · 18 − 1)/2 = 26.5, so at least 27. **Tight place 1:** this needs q ≥ 19, so n ≥ 85.
* x in C and Z: G_x ≥ 17, and x = 1^i or 0 1^i with i ≥ 16, so at least 32 nodes.
* The moves that shorten x leave: 1^(q−1) with at least 36 nodes (T1 with c = 0), 1^(q−2) with at least 34 (F), and after T3 1^i, 0 1^i or 0 0 1^i with q − 1 ≥ 18 nodes on G, so i ≥ 17 and at least 34 nodes.
* y: the only move that shortens y is T1 with c = 1. It takes one leafed step, 2 nodes. **Tight place 2:** 29 − 2 = 27.

*The range of d.* Let θ(x), θ(y) be the thresholds of the kinds of the pieces: μ or μ − 1. We may use every d with θ(y) ≤ d ≤ P − 1 − θ(x), that is P − θ(x) − θ(y) values. We always use the two lowest, θ(y) and θ(y) + 1. *They exist if*

> **P − θ(x) − θ(y) ≥ 2.**

Both are at least 3, and by (M2) at most Q − 2; the place of z is at least θ(x) ≥ 3 and its depth is d ≥ 3. So z and u are not extreme, §2 applies, and both places differ from p ≤ 2 and c ≤ 2.

*Count for the main cut.* A and E: P − μ(|x|) − μ(|y|) ≥ q − c − μ(n) + 3 ≥ 3 − c ≥ 2, by (M1). C and Z: P − (μ(|x|) − 1) − (μ(|y|) − 1) ≥ q − c − μ(n) + 5 ≥ 4 − c ≥ 3. **Tight place 3:** for q = μ(n) and c = 1 the bound is exactly 2, and 2 is needed.

*Parity.* Two consecutive values of d contain both parities. So we are done by (D4), unless T1, T2 or T3 holds. **T2 cannot hold at the main cut:** the last step is on place c of y, so c = 1, and u would be bare, against (∗). T1 and T3 occur only for words of kind A.

**T1 with c = 1.** x = 1^k 0, p = 1, G_x = k + 1 = q − 1, u leafed. *Cut one step later:* x′ = 1^k 0 1. Now z is on H, P = k + 1 = q − 1, G_x′ = k + 2 = q, so the last step is asked for place 0 of y′. The count is q − 1 − μ(|x′|) − μ(|y′|) ≥ q − 1 − μ(n) + 3 ≥ 2. x′ is free. y′ is not T2, as the last step is on 0. Done.

**T1 with c = 0.** x = 1^(q−1) 0, p = 1. *Cut one step earlier:* x′ = 1^(q−1), y′ = 0 y, z on H, P = q − 1, G_x′ = q − 1, last step on place 1 of y′. Count ≥ 2 as before. T1 and T3 do not hold (x′ ends in 1, y′ begins with 0). T2 holds only if y′ = 0 1^j. So we are done except for

> **Family F:** w = 1^(q−1) 0 1^j, p = 1.

*For F cut two steps before the bare step:* x″ = 1^(q−2), y″ = 1 0 1^j. z is on G, P = G_x″ = q − 2, and the last step is asked for **place 2** of y″. Read backwards, y″ = 1^j 0 1 with first step on 2: kind E. x″ is of kind C, with threshold μ − 1. Count: q − 2 − (μ(|x″|) − 1) − μ(|y″|) ≥ q − 1 − μ(n) + 3 ≥ 2. y″ is free, so only x″ picks. Done.

**T3.** c = 0, G_x = q, y = 1^j 0 0, and x picks: x = 1^k, 0 1^k, or 0 0 1^k with p = 0. *Cut one step earlier:* x′ is x without its last leafed step, y′ = 1^(j+1) 0 0, G_x′ = q − 1, last step on place 1 of y′. That is not extreme, so y′ is free, and x′ picks. Now z is on H. The number P of nodes of x′ on H is one less than that of x, as the leaf of the removed step is on H:
* x = 1^k or 0 0 1^k: x has the same number q on both sides, so P = q − 1. Count ≥ q − 1 − μ(n) + 3 ≥ 2.
* x = 0 1^k: x has q ± 1 nodes on H, so P ≥ q − 2. Here x′ = 0 1^(k−1) is of kind Z, with threshold μ − 1. Count ≥ q − 2 − (μ(|x′|) − 1) − μ(|y′|) ≥ q − 1 − μ(n) + 3 ≥ 2.

Case 1 is done. ∎

### 5.2 Case 2: y has at most 28 nodes

Call this y now y₀. The last step of w has depth h = G − 1 − q, and G_{y₀} = G − G_x ≥ G − q = h + 1. So *in every end piece y that contains y₀, depth h exists*; let t = q − G_x be the place of depth h in y. We ask **y for (u on d, last step on t) with 1 ≤ d ≤ 6**, by the Tail Lemma, and **x for (p, P − 1 − d)**.

*Room in x.* If P ≥ (|x| − 1)/2 and |x| ≥ 27, then P − 1 − d ≥ P − 7 ≥ μ(|x|) by (M3). So x's demand is of kind A, C or Z for every such d, and z is not extreme (its place is at least 4, its depth d is at least 1). *All pieces y below have 28 to 35 nodes, so |x| ≥ 50.*

*The first cut.* From one cut to the next, |y| changes by 1 or 2. Let cut k be the last one with |y| ≥ 28. So y has 28 or 29 nodes and contains y₀. **If z has at least half of the nodes of x on its side, take cut k; if not, cut k − 1.** Then P ≥ |x|/2 in both cases, and y has 28 to 31 nodes. For cut k − 1: the side opposite to step k has at least (|x| + 1)/2 nodes of x, x here for cut k. Taking away step k and its leaf, if any, costs this side only the leaf; so it keeps at least (|x| + 1)/2 of |x| − 1 nodes, or (|x| − 1)/2 of |x| − 2.

*Parity.* If none of T1, T2, T3 holds, some parity π is allowed by both pieces, and the Tail Lemma gives a d. For E: x = 1^·, and y ends in 1 0 1 and is free; none of the three holds. For C and Z: both pieces are leafed at the cut and no node is forced; none holds. So let w be of kind A.

**T1.** x = 1^k 0, p = 1. *Cut one step earlier:* x′ = 1^k, y′ = 0 y, at most 32 nodes, P = k = |x′|/2. x′ picks. If y′ is not T2 (T3 is impossible, y′ begins with 0), done. If y′ = 0 1^j: *cut one more step earlier,* x″ = 1^(k−1), y″ = 1 0 1^j. y″ is free, x″ picks, P = |x″|/2. Here |y| = 2j ≤ 30, so |y″| ≤ 33.

**T2, not T1.** y = 0 1^j, an odd number of nodes, so at most 31. *Cut two steps earlier:* y′ = ∗ ∗ 0 1^j, at most 35 nodes. It is free: its third step is bare and not next to an end. z is on the same side as before. If the step before z was bare, P falls by 1 and |x| by at least 2; if it was leafed, P falls by 2 and |x| by at least 3. As P was at least |x|/2, now P ≥ (|x′| − 1)/2. If x′ is not T1, done. If x′ = 1^k 0 and p = 1, *cut one step later*: x″ = 1^k 0 ∗ is free, as z is not extreme; P = k + 1 ≥ (|x″| − 1)/2; and y″ = ∗ 0 1^j, at most 33 nodes, is free, as u is not extreme. Done.

**T3.** y = 1^j 0 0 with t = 0, an even number of nodes, so at most 30, and x = 1^k, 0 1^k or 0 0 1^k. *Cut two steps earlier:* y′ = 1^(j+2) 0 0, at most 34 nodes, and the last step is now on place 2. This is not its last place, so y′ is free; x′ picks. The sides of x′ differ by at most 1, so P ≥ (|x′| − 1)/2. Done.

*The Tail Lemma was used for* words of 28 to 32 nodes, and for 1 0 1^j, ∗ ∗ 0 1^j, ∗ 0 1^j and 1^j 0 0 with at most 35: as stated. ∎

## 6. The base: 17 to 84 nodes

"Not found" is never read as "impossible". Every labelling found by search is tested from the definition.

**Two separate programs, and mine, behind each range.**

| what | writer ([`slope/`](../../src/catpos/slope/)) | referee A ([`slope_A/`](../../tools/meet/referee/slope_A/)) | mine ([`check_aprime26/`](check_aprime26/)) |
|---|---|---|---|
| kind A, 17 to 38 nodes, q ≥ 4 | tables, one cut, search | every word listed | every word listed |
| kind A, 39 to 57 | the same | every word listed to 42, then a walk that does not list words | every word listed |
| kind A, 58 to 84 | the same | the walk | the argument of §5 with better pieces, and short lists (§6.2) |
| kinds C, Z, E, 27 to 84 | joins, search | joins, search | search alone: 1,782 allowed demands, 0 open |
| Tail Lemma | 13,305,134 allowed, 0 open | the same number, 0 open | the same number, 0 open |

### 6.1 Every word, 17 to 57 nodes

[`enum.cpp`](check_aprime26/enum.cpp) writes out every word; no words are merged. For each word it tries every cut into two pieces with known pairs of places, and searches for a labelling when no cut works. Pieces to 28 nodes have tables of all pairs, larger ones only p ≤ 5.

| nodes | places asked | words | allowed demands | searched after the cuts | open |
|---|---|---|---|---|---|
| 17 to 28 | q ≥ 4 | 108,209 | 1,970,019 | in the tables | 0 |
| 29 to 36 | q ≥ 4 | 2,217,506 | 58,718,350 | 1,434,140 | 0 |
| 37 | q ≥ 4 | 1,083,304 | 31,666,265 | 1,326,816 | 0 |
| 38 | q ≥ 4 | 1,587,660 | 48,001,421 | 2,296,560 | 0 |
| 39 to 40 | q ≥ 6 | 5,736,961 | 159,640,272 | 571,516 | 0 |
| 41 to 42 | q ≥ μ = 7 | 12,322,413 | 342,903,534 | 205,382 | 0 |
| 43 to 44 | q ≥ 7 | 26,467,299 | not counted | 1,280,094 | 0 |
| 45 to 49 | q ≥ μ | 285,328,734 | not counted | 886,382 | 0 |
| 50 to 52 | q ≥ μ | 719,230,865 | not counted | 0 | 0 |
| 53 | q ≥ μ | 490,751,216 | not counted | 376,827 | 0 |
| 54 to 56 | q ≥ μ | 3,318,150,210 | not counted | 0 | 0 |
| 57 | q ≥ μ | 2,264,066,145 | not counted | 10,345 | 0 |

In all 7,127,050,522 words and 8,388,062 labellings found by search. The numbers of allowed demands at 37, 38, 41 and 42 nodes are the referee's numbers.

It also proves a little more, used in §6.2: **q ≥ 6 is enough at 39 and 40 nodes, and q ≥ 7 at 43 and 44.**

### 6.2 58 to 84 nodes: the argument of §5 again, with better pieces

Here most of the work is by hand. Let τ(m) be the first place known to be enough for m nodes: 4 for 17 to 38 nodes, 6 at 39 and 40, 7 at 43 and 44, and μ(m) at all other sizes. Go by induction on n; only kind A is needed.

* **Case 2 stands from 58 nodes on.** Pieces y have at most 35 nodes, so |x| ≥ 23. If P ≥ (|x| − 1)/2 then P − 7 ≥ 4 for |x| ≥ 23, and P − 7 ≥ μ(|x|) as before.
* **Case 1 by the count.** The main cut works as in §5.1 whenever |x| ≥ 17 and q − c − τ(|x|) − τ(|y|) ≥ 2 (and τ(|y|) + 1 ≤ Q − 2, which is tested). This settles every size of x from 27 nodes on: if both pieces have at most 38 nodes, q − c − 8 ≥ 12 − 1 − 8 = 3; if only one of them has, then μ(n) ≥ μ(larger) + 4 + 3 by (M1); if none, it is §5.1.
* **What is left** are pieces x with at most 26 nodes that have far more nodes on side G than on the other. [`bridge.cpp`](check_aprime26/bridge.cpp) lists them all, with their exact tables, and asks: is there a d that works *for every free rest*? It may also cut one or two steps earlier, or one step later. The rests that can fail to be free are (–, 0, 0 0) 1^j (–, 0, 0 0), at most nine; they are tried one by one.
* **T1, F, T3.** T1 goes as in §5.1 with the count for τ; where that count fails, its x is put on the list above. For F and T3 the whole word is known, and it is labelled by search.
* *Cutting one step later keeps the rest usable.* This cut is used only with c = 1, u leafed, or c = 0, u bare. A free rest can lose its freedom only if its bare step becomes the new first step, so for y = 1 0 1^j (–, 0, 0 0) with c = 1. Then the last step is asked for place 0 of 0 1^j (–, 0, 0 0), and by (D2) this allows every d.

| nodes | x listed (word, p, q, next letter) | without a cut | whole words labelled | open |
|---|---|---|---|---|
| 58 to 61 | 18,320 | 0 | 144 | 0 |
| 62 to 65 | 36,896 | 0 | 146 | 0 |
| 66 to 69 | 9,094 | 0 | 139 | 0 |
| 70 to 73 | 19,996 | 0 | 174 | 0 |
| 74 to 77 | 4,246 | 0 | 101 | 0 |
| 78 to 84 | 466 | 0 | 200 | 0 |
| 85 to 107 (cross-check) | 0 | 0 | 864 | 0 |

So the hand part really begins at 58 nodes, with a finite list to help it up to 84. The same program run on to 107 nodes also finds nothing open: this closes the gap the referee named (no second walk at 85 to 107 nodes).

### 6.3 Checks

* *The text of §5, read literally* ([`follow.cpp`](check_aprime26/follow.cpp)): it makes the cut the text names and tests every size, kind, inequality and both parities. **850,100 demands** at 85 to 600 nodes: all words with at most two bare steps at 85 to 87 nodes, words with one inner pattern of up to 5 letters at every place, words with short irregular ends, and random words. Every branch occurs, "T2, then T1" too. 0 failures.
* *Carried out:* 28,173 of such demands at 85 to 200 nodes are labelled along these cuts (pieces below 85 nodes by search) and tested from the definition. 0 wrong, 0 not built.
* *No cut at all* ([`spot.cpp`](check_aprime26/spot.cpp)): 27,316 random demands at 43 to 84 nodes with q from μ(n) to μ(n) + 3, by search alone. All met.
* *Tables against complete search* ([`agree.cpp`](check_aprime26/agree.cpp)), every pair at 2 to 14 nodes: 15,013 pairs, 0 wrong, 0 missing.
* *Excluded means impossible* is proved in §2. As an illustration, complete search ([`excluded.cpp`](check_aprime26/excluded.cpp)) finds none of the 792 excluded demands at 14 to 24 nodes, and no excluded pair was ever met at 17 to 42 nodes.
* *Sums and masks:* sums are kept in plain lists. Masks hold places of one side only: at most 32 bits for pieces to 48 nodes, 64 bits above.

## 7. What differs from the sources

* **The base from 58 nodes on is new.** The writer and referee A walk through all words to 84 nodes and label 8.4 and 2.1 million leftover demands. §6.2 replaces this by the cut of §5 and a list of short pieces. It uses their idea that q ≥ 4 at small sizes makes everything above cheap, and the referee's idea of carrying a stronger statement at 43 and 44 nodes.
* **|y| ≥ 29 in Case 1** is explained by the move T1 with c = 1, as the referee asked; and after a move P is at least (|x| − 1)/2, not |x|/2.
* **The parity rule** has its proof in the text (§2), so "excluded means impossible" rests on no search. The theorem does not need this direction.
* *T2 then T1* in Case 2: the reason why x″ is free (z is not extreme) is now stated.
* The writer's and referee's texts contain no error that I found.
* *Slips of my own, repaired before the final runs:* the first tables used only the joins with x below y, not those with y below x, and searched for what they missed. The first version of `bridge.cpp` reported some T1 words as failures where it should have listed them.

**Credit.** Statement, Tail Lemma sizes and first base: the writer of SLOPE.md. Cut on side G: the writer of [`SUM.md`](../../src/catpos/SUM.md). T3 and the short Case 2: reader B of slope 8/25. "No 0 0 0", the parity rule: referee A of slope 8/25. Joining rule: Kotzig 1973. Zigzag and α-labellings: Rosa 1967. Parity count: Brinkmann et al. 2012, in another form. The same count is Lemma 2 of Anick 2016 (read twice, 27 Dec 2026; added by the helm). No new literature search was made.

**Statement N** ([§8 there](aprime_24dec.md): the far end takes every place, n ≥ 18) is unchanged. It already holds at all sizes; the smaller slope could only move the size at which its hand part begins.

## 8. Lead: slope 0.24

**The base for slope 0.24 comes down to words of at most 58 nodes.** SLOPE.md left it open: the hand part (from 105 nodes) and its Tail Lemma went through, the base from 39 to 104 nodes was missing.

> *Suppose that for p = 0, 1 every allowed demand is met at these sizes, for every word: q ≥ 4 at 17 to 40 nodes, q ≥ 5 at 41 to 43, q ≥ 6 at 44 to 46, q ≥ 7 at 47 to 49, q ≥ 8 at 50 to 54, and q ≥ ⌊24n/100⌋ − 3 at 55 to 58. Then q ≥ ⌊24n/100⌋ − 3 is enough at 59 to 107 nodes.*

Status: **Observation** (one program, `bridge.cpp` with `SLOPE=24` and tables to 30 nodes: 49 sizes, 0 open). The assumption is tested only in part: q ≥ 4 to 38 nodes (§6.1) and, by [referee A](../../tools/meet/referee/slope_A.md), at 39. The rest is a plain listing like §6.1 with more searching; it was not run. So slope 0.24 stays a **Conjecture**.

*Why it looks general.* The cut needs only that short pieces start at 4. The longer the sizes with "q ≥ 4" reach, the smaller the slope that follows.

## 9. Not checked

* The base above 42 nodes: allowed demands are not counted, only the words and the demands that needed a search.
* The labellings found by search are tested and counted, not stored.
* `bridge.cpp` has one reader. Its result, kind A at 58 to 84 nodes, is also covered by the writer's and the referee's walks, which I did not read.
* The step from this theorem to Conjecture H, and [`THREE.md`](../../src/catpos/THREE.md), are not touched.

## 10. Commands

```sh
cd notes/proofs/check_aprime26 && sh run.sh      # about 50 minutes on 4 cores with the listing to 42 nodes; TOP=57 sh run.sh: about 1 hour 45 minutes, 6 GB
```

The tables of pieces take 2 minutes to rebuild, so nothing is in the scratch store. For §8: `enum 30 30 30 38 T30`, then `SLOPE=24 THR=39:4,40:4,41:5,42:5,43:5,44:6,45:6,46:6,47:7,48:7,49:7,50:8,51:8,52:8,53:8,54:8 bridge 30 T30 59 107`.
