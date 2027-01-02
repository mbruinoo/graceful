# 0 on a named node: trees whose stretches are long on average (2 January 2027 UTC)

Brief: [the few-leaves case with a named node](briefs/2027-01-02_zero_few_leaves.md). It changes [Theorem L](proofs/long_stretches_number_B.md), called "L" here.

**2 Jan 2027, 02:55 UTC:** [referee A](../tools/meet/referee/theoremN_A.md) found no broken step and four mends (two of them the referee's own); [reader B's proof](proofs/theoremN_B.md) has them in and replaces the text below (constants here are too small in one place). A [fresh reader](briefs/2027-01-02_theoremN_fresh.md) looks at the new parts before a status word. In the example under *Leaves*, a and b are at least 1.

## 1. Answer first

> **Theorem N** (written argument below; read by nobody else, so without a status word). *There is a number A such that in every tree with N ≥ A·m edges, where m is the number of stretches, **every node that is not a leaf can carry 0**.*

> **Leaves.** *A leaf v′ is the end of a bare path of s edges that starts at a node p with three or more neighbours. By the leaf rule ([README §15](../README.md)) v′ can carry 0 exactly when p can in the tree T′ without the path. So it can if N − s ≥ A·m. If not, the answer can be no:* two stars with a and b leaves and a middle node, a + b + 2 a prime, and a bare path of any length at the middle node (**Fails**, by the Proved divisor rule of README §15).

**What this gives, if it stands together with [Theorem M](zero_middle_case.md).** For large n, 0 can go on every node that is no leaf, except perhaps in trees with few non-leaves. That is the last of the three cases.

![The two starts, a real tree with v on 0, and its linear diagram](../figures/zero_few_leaves.png)

*The real tree* ([script](../src/figs/zero_few_leaves.py), re-checked there): three leaves, v of degree 2, all branch nodes and leaves in the outer part. *Above it:* the two ways to begin, for two rounds of squares.

**What was in the way, and what made it work.** Two things, not one.

1. *The start* (§3). Lemma O begins with a block of anonymous short paths and puts the first branch node or leaf above it. Now v sits on place 0. Either v is the middle of two long arms, or a zigzag leads from v to such a node x (start A), or a long zigzag starts at v and v's second neighbour u pays for the moment when free paths begin (start B).
2. *The inner opening* (§5). This was not on our map. L puts one leaf piece of the tree, the smaller one, near the middle. It may contain v, and then 0 is out of reach. If the *other* leaf piece holds nearly all leaves and branch nodes, it can not go to the middle either. The way out: put **every** leaf and branch node in the outer part. Then the outer opening has an even number of loose ends, and L's passes need an odd number. So one of those ends is joined, in advance, to a node near the middle; the outer part is left with an odd number, and the inner part grows by rounds in which one new path is born each time.

**Method and credit.** Theorem L follows F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) (not opened for this unit). If the tree is a path, the statement is classical (Rosa; Cattell for end numbers).

**My guess, and how much I knew.** The guess "true for every inner node, by a start that pays with a spare neighbour" was written only now, after the argument was worked out. Before reading L, I had only the brief and the ideas of Theorem M. Reading L gave start A and start B. The second obstacle I did not foresee; for a while I took it for the end of the attempt. So the guess is no evidence.

**Weakest points, for a referee:** §5 (the moving inner opening, and the count of §5.2); §4, W just above P₀; the order of the constants in §2. A is not worked out.

## Words

Words of L (place, sum, stretch, principal node, connection, piece, incidence, mark, cover, squares, pass, exception, packet, W(t)) are used as there.

| word | meaning | example |
|---|---|---|
| sum | i + j for an edge between place i of X (left i) and place j of Y (right j); its length is N − (i+j) | v on left 0, u on right 12: sum 12 |
| W(t) | square of the number of paths a cover must have that ends at height t | nothing fixed: W = t |
| low part | the nodes fixed near the ends: v, a zigzag, two arms or a jump | blue and the arms of x in the picture, top |
| hanging stretch | a stretch whose upper end (nearer to v) is in the low part, the rest above P₀ | a leaf next to v |
| f; Λ; P₀ | rounds of squares; spacing of principal nodes; P₀ = 10f² | |
| arm | a way from x, away from v, to a connection | |
| round | a growth step of the inner opening: 2r ends before, 2r+2 after | §5.1 |
| special edge e–i | the edge set in advance from the outer part to the inner part | red: 1–21 |
| regime I, II | u ≤ 10⁻¹⁶h/γ; u > 10⁻¹⁶h/γ | few; many stretches |

## 2. Frame and constants

Call v principal too, whatever its degree. This cuts at most one stretch in two, so N ≥ (A/2)m for the new m. A node of degree 2 has 2 − deg = 0, so nothing in L's counts changes. Root the tree at v. Colour its nodes X, Y; **in the outer opening X is the list with the marks.** If v lands on place 0 of Y its number is N, and N − (every number) puts it on 0.

h and u = h + B₀m are as in L §6.1: h(h+B₀m) ≤ γN, largest h. So N is about hu/γ.

*Order of the constants.* ε, δ, θ, ξ, ν, L = 10⁹, g as in L; γ = 10⁻³⁰; then H (now large against 1/γ); D₀, D (with N ≤ D·k·h and D₀ ≥ 1000H); H′ = 20D; K (with 20D²/K ≤ δ); E; J; B₀ (large against all before, and B₀ ≥ 10¹⁰¹⁰); h₀ (large against powers of B₀); A = 2h₀(h₀+B₀)/γ. Each uses earlier ones only. L's Lemmas I, 2 and C and its squares are proved for such constants: H, D₀, D enter them only through these inequalities.

*Scale.* Let m_O be the number of principal nodes in the outer part. Put

> **Λ = λ(u/m_O)², f² = 10¹²Λ, P₀ = 10f²,** λ = 1 in regime I, λ = 10²¹ in regime II.

As u ≥ B₀m, Λ ≥ B₀². In regime I, f ≤ 10⁶u/2 ≤ h/(10¹⁰γ). In regime II, B₀m ≥ u/2, so Λ ≤ 4·10²¹B₀²: a constant.

*Hard places for v,* one line each:

| v | what happens |
|---|---|
| middle of a long stretch, or a branch node with two arms to connections (also a spider's centre) | start A with x = v |
| next to a leaf, or near the end of a stretch | start A or B; the leaf hangs high, or is u |
| branch node with very many short stretches, or only single edges | the same; all stretches but two hang, and a hanging edge never lowers W (§4) |
| the whole tree a path | classical |

## 3. The low part

**Two cases.** Let two connections be *incomparable* if neither lies on the way from v to the other.

* *There are two incomparable ones.* They part at a node x with two arms, each leading to a connection. If x is at most 6f² edges from v: **start A**. If it is further: start B, along the way to x and on into an arm.
* *There are none.* Then all connections lie on one way down from v. They have at least N − mKh ≥ N/2 edges together. **Start B** along this way: it has room, since 7f² ≤ N/1000 in regime I (f² ≤ 10¹²u²/4 and u ≤ 10⁻¹⁶h/γ), and 7f² ≤ h in regime II.

**Start A.** Let d be the number of edges from v to x. Zigzag: 0|0, 1|0, 1|1, 2|1, … (place of X, place of Y), v on place 0, so that x is an X-place, x = p = ⌊d/2⌋. If d is odd, v is on Y. The sums 0..d−1 are used. The first free place of Y and the place of x come next. Put there f rounds of L's squares (§6.3, a = 1), x being their place 0 of X. There x is an *inner* node of a path, with two edges. They begin the two arms. Each arm gets about 2f edges. So

> all places below p+f²(+f on X) are used, and all sums 0, …, d+2f²−1, once each; there are f−1 free paths, and the two arms end among the last 2f places of X.

Then each arm climbs, in steps of f²/L, to height P₀; at most 10L+1 edges each.

**Start B.** v has a neighbour u off the way. Zigzag with z edges, 6f² ≤ z ≤ 7f², v on X-place 0; sums 0..z−1. **Put u on Y-place z: the edge v–u has the sum z.** The loose end of the zigzag jumps to a place 2f²+2 to 2.1f² above, then climbs in steps of f²/L to P₀. On the next free places (X from ⌊z/2⌋+1, Y from ⌈z/2⌉) put f rounds of squares. Their sums are z+1, …, z+2f². The jump has a larger sum. So all places up to the top of the squares and all sums 0, …, z+2f² are used once, with f free paths.

*Example,* z = 12, f = 2: the picture.

[`low_start.py`](../src/glue/few_zero/low_start.py) builds both for d, z of either parity and f = 2, 3, 7, 20, 41 and tests all this from the edges.

**The rest of the tree.** Let all principal nodes not yet placed get coordinates q as in L §6.3, *the whole low part counting as node number 0*, and the places P₀+q. Stretches are laid as in L §6.4 (one step into each I_j; then the anchor at T = P₀+32Λm_O). A stretch hanging at a low node goes from that node to its first node above P₀, and then on as before. The end of an arm or of the climb is such a low node too: what is left of its stretch hangs at it.

*No clash.* A hanging edge has a sum above P₀ = 10f²; the squares use sums up to 2·3.5f²+2f²+2 < P₀.

*Room.* For a child of a low node allow P₀+q+s, 0 ≤ s ≤ Λ/8. A new sum i+P₀+q+s can meet only sums of edges whose child has coordinate at most q+P₀+Λ. Principal children of this kind are at most 10¹³+q/Λ+3 within reach; each spoils 2g values. This is far below Λ/8 for the principal nodes (for these only the children with coordinate within P₀+Λ of q count), and far below q/(7L³) for the inner nodes, as in L, because Λ ≥ B₀² is large against 10¹⁴gL⁵.

**Connections now** are the stretches, or what the low part left of one, with at least Kh edges. Shorter remainders count as short stretches. Arms use at most 2f+10L+3 edges, far fewer than Kh, so the two connections below x remain.

## 4. The width with v on 0

By L (I2), with v at 0 as root, and each stretch from p (nearer v) to q:

> **W(t) = −t + Σ_stretches [ (t−p)₊ − (t−q)₊ − what its straddling edges cost ].**

An edge from i to j > t costs min(t−i, j−t). *The one remark that makes v harmless:* if only the first edge of a stretch straddles t, its bracket is (t−i)−min(t−i, j−t) ≥ 0. **So hanging stretches never lower W below P₀, however many there are at v**, be they leaves or large branches.

* **Start A, from the top of the squares to P₀.** Zigzag and arms give W(t) ≥ (t−p) − (steps) ≥ f²/2, as −t + p + 2(t−p) = t−p.
* **Start B.** Put t′ = t−z/2. Up to t′ = f²: W = t′ (the jump costs t, the edge v–u gives 2t−z). At the top of the squares W = f² up to O(f). Later the jump is paid back; the climb gives t, and v–u gives 2t−z, then z. So W ≥ t′−(steps) up to t = z and ≥ 6f²−2f²/L up to P₀.
* **Squares and the first boundary.** b₀ is the top of the squares. There hanging edges give 0. In A the two arms are prescribed; their steps cost O(f). So |w(b₀)−q₀| ≤ θ²w(b₀) with q₀ = f−1 or f.
* **Above P₀,** t = P₀+τ, τ ≤ 32Λm_O. In A the low part gives −t+2P₀−p ≥ 6f²−τ, in B −t+u+P₀ ≥ 6f²−τ. A child q ≤ τ of a low node gives at least q as before. The losses are those of L §6.4: at most 10τ²/(LΛ), and τ. Hence

> **(W1′)** W(t) ≥ 4f² for τ ≤ 10¹⁰Λ; W(t) ≥ 4f² + ½·10⁻⁷τ²/Λ for larger τ.

*First line:* τ ≤ f²/100, and 10τ²/(LΛ) ≤ 10¹²Λ = f². *Second line:* L's lemma on spans, which gives 10⁻⁷τ²/Λ. It needs two facts. (a) Node 0, the low part, has at least one child and each other node with children at least two: so 2r−1 children belong to the first r nodes, and L's count loses 1. (b) At least m_O/3 principal nodes are high: each low one, except v, u and x, has a hanging child of its own. Losses are 10⁻⁸τ²/Λ and τ ≤ 10⁻¹⁰τ²/Λ. For m_O ≤ 3·10⁸ the second line is empty.

*From above:* at most (P₀+2τ)/Λ+3 hanging edges have a sum below 2t; each gives at most t. So W(t) ≤ 12f²+(10¹³+2τ/Λ+3)t, and t ≥ 100w everywhere, as Λ ≥ B₀².

**(I4) is unchanged:** S+Σ_exceptions(2i+1) = k(k−1)+C₂(Δ), where S = Σ(2−deg)·place over the principal nodes of the opening. It used only that places and sums are full, and holds for any fixed places. In the rooted form S = Σ spans − (place of the node a at which the cut connection is attached); 0 for v itself.

**Counts (C) of L §6.7.** The zigzag uses X, Y and sums evenly up to 1. Each arm or climb alternates between X and Y. Hanging edges with sum < 2t, and nodes below t, number at most 20L²(10¹³+2+2τ/Λ). By (W1′) this is at most νw: compare with w ≥ f/2 ≥ 10⁵B₀ and with w ≥ 10⁻⁴τ/√Λ. So (H1), (H2) hold from b₀ on. (Near b₀ an arm has about 80 nodes within 10w of t: fewer than ξw.)

**Steps (H4).** Up to P₀: t/w ≤ 20f and at most 30f layers. From P₀ to T: t grows by a factor 1+10⁻⁴/√Λ per layer, so there are at most 10⁵√Λ·ln(T/f²) layers, and t/w ≤ 10⁵√Λ. *Regime I:* f and √Λ·ln m_O ≤ u·ln(m_O)/m_O are at most h/γ: all layers are direct. *Regime II:* √Λ is a constant; layers that start at t ≤ u/h are resting, 6t² ≤ ξD₀h·w² as h ≥ h₀; for the others ln(hT/u) ≤ 2·ln h + ln(10²³B₀), so they are fewer than h.

### What later steps ask of the outer opening

| item (L) | now |
|---|---|
| full lists, sums 0, 1, … once | low part §3, cover by Lemma C |
| (I1), (I3) | unchanged: counts only |
| (I4) | unchanged; tuned in §5 |
| (W1) | (W1′) |
| (H1), (H2), (C) | above |
| (H3), start | f or f−1 free paths, exact |
| (H4) | above |
| each piece in one component, each incidence continued to a mark | as in L; the low part belongs to v's piece |
| every incidence path at most Dh edges | the low part may use more edges of a connection in start B. They are simply taken off its length: at least Kh are left, by the meaning of "connection" |
| colours | free: v on X or on Y |
| n₁+n₂ ≤ N/4, a multiple of 2p left over | regime I as in L; regime II §5 |

## 5. Which part goes to the middle

### Regime I: u ≤ 10⁻¹⁶h/γ

There are at least two leaf pieces. **The inner piece is one that does not contain v;** if start A or B runs towards x, one beyond x; else the one at the end of the way. Its connection is still there after the low part: below x untouched, or, on the single way, N/2−7f² edges of connections remain and the low part has not reached the end piece. (If it has eaten into the last connection, all before are used up and the last still has over N/3 edges.)

*Size of S.* Take the spans off the way from v to a. They contain u's 6f², or a whole arm or climb (≥ 6f²), and all high spans not on that way, which are at least 10⁻⁴Λm_O²−3Λm_O. So S ≥ 6f² = 6·10¹²u²/m_O², which settles m_O ≤ 3·10⁸, and for larger m_O the second term does: **S ≥ 4·10⁻⁵u²**. And S ≤ m_O(P₀+12Λm_O)+3P₀ ≤ 10¹⁴u². So u/200 ≤ k ≤ 10⁷u·2.

*Tuning (I4).* If a leaf lies high, take the least k ≡ 2 (mod 3) that is large enough and move this leaf up by the excess, at most 6k+6 ≤ Λm_O. *There is a high leaf,* unless the outer part is v and one leaf next to it: at most one leaf is low (u), and with only one leaf in the outer part that part is a bare path from it to the cut, with v on it. If v and that leaf are not neighbours, the leaf lies beyond u or at the end of the climb: high. In the exceptional case S = z, Δ = 0, and one takes **z = k(k−1)** with k ≡ 2 (mod 3), 6f² ≤ z ≤ 7f².

*The rest is L,* with a = 1 always in the inner opening: l is about k ≤ h/(10⁸γ), so squares have at most 4l ≤ Hh edges, and there are no exceptions. Heights: T ≤ 3·10¹²u² and F_inner ≤ 2·10¹⁴u²·(1+small) are below N/16, since u² ≤ 10⁻¹⁶hu/γ. From T on, N/u layers at most, direct. Passes: at least N/(16k) ≥ 10⁵h.

### Regime II: u > 10⁻¹⁶h/γ

Now m is huge and a leaf piece with nearly all principal nodes may not fit in the middle. **All principal nodes go to the outer opening;** m_O is their total number.

**5.1 Moving rounds.** *Say an opening is in state r if X has r places more than Y, the marks are the last 2r places of X, and the sums 0, …, U+V−r−1 are used once.* A round of squares leads from state r to r+1: the 2r ends and the next place of X form a block of 2r+1, the following 2r+1 places another; match either with the next 2r+1 places of Y by the shift by r. The sums are U+V−r, …, each once. Each end gains two edges, and one path of two edges is born. L proves this for the squares; *the proof uses only the state.* If the opening has no principal node and has exceptions at i, i+j (paying the sums j−1), counting places and sums gives

> **r² = V + C, C = Σ_exceptions(2i+1).** (At the next state V is larger by 2r+1: consistent.)

**5.2 The special edge.** Take a connection c, and let e be its first X-node in the bands above T coming from its lower end (the end away from v). Join e to **i = Y-place y\*, with y\* beyond all outer places.** In the outer opening e has one edge; the edge e–i pays the sum e+y\*.

*Counting.* Let the outer opening have k+1 components. All s₀+1 pieces are in it. They have 2s₀−1 marks, since one of the 2s₀ incidences ends at e. The other k−s₀ components are auxiliary paths. So there are p = 2k−1 marks. The edges, with e–i, number n₁−(k+1)+1 = n₁−k. So the sums 0, …, n₁−k−1 are used: *the same numbers k, p as in Lemma O.* And since Σ(2−deg) = 2 over the whole tree, U−V = k−1+Δ as in L, and the places fit exactly if

> **(I4′)** S − y\* = k(k−1)+C₂(Δ), S = Σ(2−deg)·place = Σ of all spans.

*Its width.* After T: W(t) = S−2t+e+(small) as long as 2t < e+y\*, and then **W = S−y\*, constant.** (The edge e–i first costs t−e, then y\*−t.) So from height (e+y\*)/2 on the opening stands still, and L's passes apply.

*Values.* S ≥ 10⁻⁴Λm² = 10¹⁷u² ≥ 2N, by λ and u > 10⁻¹⁶h/γ. S ≤ 12Λm²+m·P₀ ≤ 13·10²¹u². Take the largest k ≡ 2 (mod 3) for which (I4′) gives y\* ≥ N/4. Then y\* ≤ N/4+6k+10. So k² ≥ S/2 and 10⁸u ≤ k ≤ 2·10¹¹u.

*Lemma C up to F.* Choose F just above (e+y\*)/2, the last gap Ju+v as in L. Here F is about N/8. The continuations reach it in h steps of N/(8h), at most u/(4γ), each, through bands that far apart. A straddling edge costs at most that; all 7m together 2mu/γ, against k² ≥ 10¹⁶u² nothing. Number of layers from T: at most N/(16·k) ≤ h/γ. Up to the middle W falls from S to S−y\* ≥ S/2, by 2 per unit, so w changes by at most 4 per layer. (H1) to (H4) hold; after T, 6(u/h)·N ≤ ξD₀h·w² as h ≥ h₀.

*Passes.* Let V₀ be the size of Y at F; choose v so that y\*−V₀ is a multiple of p. Do y\*−V₀−p places by passes. That is N/(20k) ≥ 10⁵h passes, all trades and the permutation of L §7 included. Then the outer list Y has V = y\*−p places.

**5.3 The inner opening.** It has to fill the rest: n₂ = N+1−n₁ numbers. Let it end in state k. So it must have V_in = (n₂−k)/2 places on its second list, and C = k²−V_in.

*Whole numbers.* n₁ = 2V+k−1+Δ and Δ ≡ N (mod 2), by L's parity count. So n₂−k is even. Moving one high leaf up by 1 raises S, y\*, V and C by 1 each: so C can be made even.

*Exceptions.* As V_in is about N/4 ≤ k²/4, C ≥ k²/2. As in L §6.5: a ≡ 1 (mod 4) least with a ≥ k/(2h), d₀ = (a−1)/2, and 32 ≤ d₀ ≤ min(k/h, m). Squares b₀ = al², q₀ = al. Exceptions at b₀+t_j, b₀+t_j+j, half on either list. Then C = q₀²−b₀+d₀+2Σt_j. Take the largest l for which t_j = 2k is too small. The t_j get a mean between 2k and 4.1k, by the mean rule; the parity fits, as C, d₀ and b₀(a−1) are even. Each exception path is continued to two marks. Once all exceptions are below t, W = t+C. Lemma C gives state r₀ with r₀² = V₁+C, V₁ ≤ N/16; such r₀ exist in every stretch of 2k+1 heights. Then **rounds r₀ → k.** There are at most N/(8k) ≤ h/γ of them; every path gains at most 4 edges in each. So all inner paths have at most Dh edges.

**5.4 The meeting.** The last 2k places of the inner marked list are the places V, …, V+2k−1 of Y. The last one is V+p = y\*: **the node i is one of the 2k inner marks.** The other p = 2k−1 are joined to the p outer marks exactly as in L §7: sums n₁−k, …, n₁+k−2. Inner lengths are 1, …, n₂−k, which are the sums from n₁+k−1 on. So all numbers and all lengths are used once.

**5.5 Joining in L §7, what changes.**

* *Paths.* Outer: k−s₀ auxiliary. Inner: k, all auxiliary. The one that holds i goes to c, which has one outer incidence path. Each of the s₀−1 other connections gets one. So k−s₀ are left: as many as outside. Packets as in L.
* *Parity.* i counts as an end whose next node, e, is on X: the same rule as for all joins. If the path with i has an exception, give c one more such path (with an outer one); d₀−2 are left, an even number.
* *Trades and the last permutation* use only the outer opening's passes, which are L's. The number of pairs at once is below δp by the choice of K.
* A tree results: all connections get their lengths, and no cycle is left, since every path is placed in a connection.

This proves Theorem N from L's Lemmas I, 2, C. ∎

## 6. What was checked by program

[`src/glue/few_zero/run.sh`](../src/glue/few_zero/run.sh), one thread, about 2½ minutes. What they show is an **Observation**; the argument rests on none of them.

| program | what it does | result |
|---|---|---|
| `low_start.py` | starts A and B from the edges: places, sums, paths, v on 0 | 216 cases pass |
| `width.py` | W(t) from its definition on 72 trees (random, caterpillar, binary, star, deep, two stars; 5 to 20,000 principal nodes), v at random and next to a leaf; L = 40, f² = 10⁴Λ | least W/f² 0.99 (½ is used); least WΛ/τ² 2.5·10⁻⁴ (10⁻⁷ is used) |
| `end_to_end.py` | §5 whole: an outer opening with the special edge (by a solver), passes, moving rounds, meeting; k = 5, and k = 8 with two exceptions | 14 graceful trees, N from 125 to 256, v of degree 2 or 3 on 0 |

With the constants out of order (L = 10, f² = 10Λ) `width.py` gave W < 0: f² must be large against Λ. That is why f² = 10¹²Λ.

*Not tested:* the bands and the room for spacing g; trades with a moving inner opening (L's own test covers trades); a tree given first. In `end_to_end.py` the last pass is redrawn until no cycle is left; the theorem uses L's permutation instead.

## 7. Own lead

* **Theorem L without an inner piece.** §5 puts every leaf and branch node outside for any large m. With all pieces outside, the number of loose ends is 2k−2 or so, even, and W falls by 1 per unit; with one leaf piece in the middle it is odd and W stands still. The special edge changes the first into the second from half its height on. The same device should allow *several* named nodes near the ends, if each has an arm.
* **The last case, few non-leaves.** Nothing done. One remark: there the exceptions are real for leaves, and §5's bound says why the two cases differ. A piece with m principal nodes spaced out needs about m² in S, and a middle part can have it only if the outer part has it as well.
