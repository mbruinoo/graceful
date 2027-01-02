# Trees whose stretches are long on average: 0 on every node that is no leaf (reader B, 2 January 2027 UTC)

## 1. In ten minutes

> **Theorem N.** *Let A = 10^8831. In a tree with N edges and m stretches, N ≥ A·m, **every node that is not a leaf can carry 0** in some graceful labelling.*

A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours. *Example:* take any tree with m edges, replace one edge by a path of A·m edges, and name any node that is no leaf.

> **Leaves.** *A leaf v′ is the end of a bare path of s edges that starts at a node p with three or more neighbours (in a path both ends can carry 0). v′ can carry 0 exactly when p can in the tree T′ without that path ([leaf peel, README §15](../../README.md)). So it can if N−s ≥ A·m. If N−s is smaller, the answer can be no:* two stars with a ≥ 1 and b ≥ 1 leaves, a middle node joined to both centres, a+b+2 a prime, and a bare path of any length at the middle node. By the divisor rule of README §15 (a or b would have to be a+b) the far end never carries 0. Smallest: a = 2, b = 1.

**To quote it beside [Theorem M](../zero_middle_case.md).** A tree with ℓ leaves has at most 2ℓ stretches. Put η₀ = 10^−8832. Then N says: *in every tree on n ≥ 2 nodes with at most η₀n leaves, every node that is no leaf can carry 0.* M says: *for every η > 0 there is n₀(η) such that the same holds in every tree with n ≥ n₀(η) nodes, at least ηn leaves and at least ηn other nodes.* Together, if M stands: **for every η > 0 there is n₀ such that in every tree with n ≥ n₀ nodes, at least ηn of them no leaves, every node that is no leaf can carry 0** (use M with min(η, η₀)).

**Status: Proved (2 Jan 2027).** A complete written argument. Writer: [the note](../zero_few_leaves.md); attacked by [referee A](../../tools/meet/referee/theoremN_A.md); written out and checked line by line here. **My own check passes,** and so does that of a [fresh reader](theoremN_fresh.md), whose three corrections (S1 to S3, harmless) are in the text. No step rests on a program. All readers are AI; no mathematician has read it. It uses Lemmas I, 2 and C of [Theorem L](long_stretches_number_B.md) ("L"), which is Proved here.

**Method and credit.** The method is that of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§3 to 8, in the form of L. He shows that such trees are graceful; here the node on 0 is named in advance. For a path the statement is classical (Rosa 1977; Cattell 2007). The question which nodes can carry 0, and the two-star exceptions, are Van Bussel's (2004). **Prior work.** For this class of trees a named node was not found in what the notebook has read; nothing was fetched for this page.

**What had to be added to L.** L builds a tree from both ends of the line and from the middle.

![The two starts, a real tree with v on 0, and its linear diagram](../../figures/zero_few_leaves.png)

1. *The ends* (§3, §4). L starts with a block of anonymous short paths, and puts the tree's own nodes above it. Here v sits on place 0, and a way leads from v through that block. Either it splits into two long arms (start A), or v's second neighbour u pays for the moment when the anonymous paths begin (start B).
2. *The middle* (§6). L puts one leaf piece of the tree in the middle. If v is in it, or if the other one is too big, that fails. Then *all* principal nodes go to the ends. This leaves an even number of loose ends, and passes need an odd one. So one end is joined in advance to a node i near the middle, and the middle part grows by rounds, each with one path more.

## 2. Words, frame, constants

Place, sum, principal node, list X and Y, mark, free, cover, exception, auxiliary path, incidence, pass, W(t), w(t) = √W(t), spacing g: as in L §2 and §5. **In the outer opening X is the list with the marks.**

| word | meaning | example |
|---|---|---|
| low part | the nodes fixed below P₀: a zigzag from v, then two arms, or a jump and a climb, and u | blue in the picture |
| hanging stretch | a stretch whose upper end (towards v) is in the low part and whose other nodes are above P₀ | a leaf next to v |
| long stretch; connection | at least 2Kh edges; what the low part leaves of a long stretch, if at least Kh edges | |
| short stretch | all others; also a shorter remainder of a long one. At most 2Kh edges | |
| m_O | number of principal nodes in the outer opening | |
| special edge e–i | joins the outer opening to the middle, fixed in advance | red: 1–21 |
| state r | §6.1 | 2r loose ends |

Call v principal too. This cuts at most one stretch in two; write m for the new number, so **N ≥ (A/2)m, m ≥ 2**. There are m+1 principal nodes. If v has two neighbours, 2−deg v = 0. Root the tree at v. Colour its nodes X, Y; v may fall on place 0 of either list. If it is Y, then v carries N, and N−(every number) puts 0 there.

**Scales.** h is the largest whole number with h(h+B₀m) ≤ γN, and u = h+B₀m. As h₀(h₀+B₀m) ≤ h₀(h₀+B₀)m ≤ γAm/2 ≤ γN, we have **h ≥ h₀** and 0.99γN ≤ hu ≤ γN. So N ≤ 1.02hu/γ.

| constant | value | | constant | value |
|---|---|---|---|---|
| ε, δ, θ, ξ, ν, L, g | as in L | | K | 10¹⁶³ |
| γ | 10⁻³⁰ | | E | 10⁹³³ |
| H; D₀ | 10²²; 10²⁵ | | J | 10²⁰⁶ |
| D; H′ = 20D | 10³³; 2·10³⁴ | | B₀ | 10¹⁸¹⁰ |
| | | | h₀ | 10⁴⁴⁰⁰ |

"Small" and "far below" mean: by [`constants.py`](check_theoremN_B/constants.py), which compares them in exact fractions; each is one line to do by hand.

**What L's lemmas ask of them.** *Lemma I and Lemma 2* (§§3, 4 of L) contain none of H, D₀, D, K, E, J, B₀, h₀; they ask k ≥ 10¹⁸⁰¹. *Lemma C* (§5 of L) uses H, D₀, D at three places, which I went through: (a) §5.3, merging in a direct step: at most 6t/(D₀h) ≤ (6H/D₀)w = 0.006w ends lie on paths with more than D₀h edges; this is D₀ ≥ 1000H; (b) §5.5, lengths: at most 2D₀h+8Hh+20; (c) §5.1, resting: only through (H4). It also asks that **all widths be at least 10¹⁸⁰¹**. In L they are at least 0.8h. Here the first widths are about f, which is only about 10⁶B₀; so B₀ = 10¹⁰¹⁰ would not do, and B₀ = 10¹⁸¹⁰ does.

**Two regimes.** *I:* u ≤ 10¹⁴h (this is 10⁻¹⁶h/γ). *II:* u > 10¹⁴h; then u ≤ 1.01B₀m, and m is huge (above 10²⁶⁰⁰). Put

> r₀ = ⌈u/m_O⌉ in regime I, r₀ = ⌈4·10¹⁰u/m_O⌉ in regime II; **Λ = r₀², f = 10⁶r₀, P₀ = 10f² = 10¹³Λ.**

These are whole numbers. In I one principal node or more is in the middle, so m_O ≤ m; in II m_O = m+1. So u/m_O ≥ 0.99B₀ and Λ ≥ 0.98B₀². In II, Λ ≤ 1.7·10²¹B₀² is a constant, far below h.

**The order of the choices.** First the long stretches, then the case and x (§3), then in regime I the inner piece (§5), then m_O, f, Λ, then start A or B. Nothing is circular.

---

## 3. Places

### 3.1 Two cases

All long stretches together have at least N−2mKh ≥ N/2 edges. Two of them are *incomparable* if neither lies on the way from v to the other.

* *There are two incomparable ones.* The ways to them part at a node x (perhaps v). Two *arms* leave x, away from v, each leading into a long stretch. Let d be the number of edges from v to x. If d ≤ 6f²: **start A**. Otherwise **start B** along the way to x and on into an arm; in regime I, the arm that leads to the inner piece.
* *There are none.* Then all long stretches lie on one way down from v. **Start B** along this way.

*The way is long enough for start B.* It uses at most 7f²+10L+2 edges. In the first case d > 6f², and we take z = 6f² below; the climb then needs at most 10L+2 more edges, and after x it is in the arm, which has at least 2Kh. In the second case 7f² ≤ N/2000 (I: f² ≤ 10¹²(0.51u)² and u² ≤ 10¹⁴hu ≤ 10⁻¹⁶N; II: 7f² ≤ h/2).

*Connections stay.* Arms and climbs take at most 2f+10L+3 ≤ Kh edges of a long stretch beyond x. So every long stretch stays a connection, except those on the way from v to x, or on the single way down: the zigzag may use these up, or shorten one of them.

### 3.2 Squares

L §6.3 with a = 1: f rounds use the places 0..f²+f−1 of X, 0..f²−1 of Y and the sums 0..2f²−1 once each. They give f paths with at most 4f edges; the ends are the last 2f places of X.

### 3.3 Start A

**Zigzag.** The i-th node of the way from v to x, i = 0..d, goes to place ⌊i/2⌋, on lists in turn, so that x is on X. So x is on place p = ⌊d/2⌋, and the sums are 0..d−1. Used are X: 0..p, and Y up to p−1 (d even) or p (d odd).

**Squares** with x as their place 0 of X, and with Y beginning at its first free place p or p+1. The offset of the sums is p+p or p+p+1, which is d. So *all sums 0..d+2f²−1 are used once, all places up to p+f²+f−1 of X, all places of Y below the same bound less f or f−1.* Place 0 of X gets its first edge in round 0 and its second in round 1. From then on it is an inner node of one of the f paths, and that path is the two arms, at most 2f edges each, ending among the last 2f places of X. So there are **f−1 free paths**.

**Climb.** Each arm goes on, on lists in turn, in steps of f²/L up to P₀: at most 10L+1 edges. The first new sum is above d+2f²−1, as the step is large against f. Within each step there is a choice of f²/(8L) places; so new places and new sums can be kept g apart.

### 3.4 Start B

v has a neighbour u off the way, because it is no leaf. The zigzag has z edges, z = 6f² (one exception in §5.3: 6f² ≤ z ≤ 7f²), v on place 0 of X, sums 0..z−1. **u goes to place z of Y: the edge v–u has the sum z.** The loose end of the zigzag jumps from ⌊z/2⌋ to a place 2f²+2 to 2.1f² higher, and climbs in steps of f²/L to P₀. On the next free places, X from ⌊z/2⌋+1 and Y from ⌈z/2⌉, stand f rounds of squares. The offset is z+1, so their sums are z+1..z+2f²; the jump has a larger one. They end at z/2+f²+f < z. So *all places up to the top of the squares and all sums 0..z+2f² are used once,* and there are **f free paths**.

*Example,* z = 12, f = 2: the picture.

### 3.5 The principal nodes above P₀

Number the principal nodes that are not in the low part as in L §6.3, **the whole low part counting as node number 0**. In regime I the cut connection is not a child. Nodes with children get i = 1, 2, … breadth first, childless ones j = 1, 2, … by increasing number i_j of the parent. Nominal coordinates: 2Λi and Λ(2i_j+2j+1). They are different multiples of Λ, at least 2Λ and at most Λ(2m_O+1); children come after parents; the nominal sums parent+child (the low part counting 0) are different multiples of Λ.

> **Offsets.** *The node with nominal coordinate q gets a place P₀+q+s, 0 ≤ s ≤ Λ/8.* From here on "coordinate" means q+s.

*There is room* (referee A's M3, decided here: right, and needed for every principal node). Place by increasing q. Places are then g apart without more, as Λ−Λ/8 ≥ g. A sum appears at this stage only if the stretch is one edge. Let i be the place of the parent; the new sum runs through a window of length Λ/8. Which sums already there can lie within g of it?

| earlier sum | how many | why |
|---|---|---|
| in the low part | ≤ 22L+2 above P₀ | two climbs, the jump, v–u |
| a hanging edge i′+P₀+q′ | ≤ 2·10¹³+4 | i′ ≤ P₀ is arbitrary, so q′ lies in an interval of length at most 2P₀+Λ = (2·10¹³+1)Λ |
| between two nodes above P₀, 2P₀+p′+q′ | ≤ 3 | the nominal value of p′+q′ is a multiple of Λ, each once, in an interval shorter than 2Λ |

Each spoils 2g+1 values of s. Together far below Λ/100, since Λ ≥ 0.98B₀². So **more than nine tenths of the offsets are allowed, of either parity.**

*In regime I one leaf is placed last* (§5.3): the last childless node gets a coordinate between 10Λm_O and 11Λm_O.

### 3.6 The stretches up to T

Let **T = P₀+32Λm_O, Q₀ = 3L²** and I_j as in L §6.4, with q the coordinate of the child, in coordinates relative to P₀:

> I_j = ((1+j/L)q, (1+(j+½)/L)q), 0 ≤ j ≤ L², as long as it ends before 32Λm_O.

* *A stretch, or what the low part left of it, with at most Q₀ edges that is no connection:* inner nodes in I₀, increasing from the upper end; then back to q.
* *Longer ones, and connections:* from either end one step into each I_j in turn, then one to the *anchor band* [T, T+Em). In a connection these start its two incidence paths.
* *Hanging:* the upper end is the low node itself (also the end of an arm or climb, and u if its stretch goes on). **All other nodes are above P₀.**
* *The cut connection* (regime I): one step from its upper end to an anchor.

*Room for inner nodes.* Treat children by increasing q. When q is treated there are at most 3L²q/Λ inner nodes, and (L+2)q/Λ+2 principal places in reach. Sums in reach: (3L²+1)q/Λ of stretches already laid; single edges, at most (2L+4)q/Λ+2 between nodes above P₀, and at most 10¹³+(2L+4)q/Λ+2 hanging ones (**new**: the sum i′+P₀+q″ of such an edge is within reach only if q″ ≤ P₀+2(L+2)q); low sums 22L+2. At most two neighbours are placed already, g apart, so the two new sums are. In all at most 20gL²q/Λ+4g(10¹³+22L+4) values are forbidden. A part of I₀ offers at least q/(7L³) (I₀ has q/(2L), cut into at most Q₀ parts), and q ≥ 2Λ. That is enough, as Λ is large against gL⁵ and 10¹³gL³. *Anchors:* forbidden are at most 10gL²m+10¹⁴g, offered Em.

Everything fixed above P₀ is now g apart, in places and in sums.

---

## 4. The width from the first boundary to T

L (I2) holds for any fixed places. With v at place 0 as root, each stretch leads from p (upper end) to q (lower end). Since 2−deg = 1−(children) for all nodes but v, which has 2−(children), the terms can be collected by stretches:

> **(W)** W(t) = −t+Σ_stretches [(t−p)₊−(t−q)₊−(cost of its edges that straddle t)].

An edge i < t < j costs min(t−i, j−t). A cut connection counts with q = ∞. On a path of several stretches the brackets telescope, whether or not the places increase. Three remarks:

1. *If only the first edge of a stretch straddles t,* and t ≤ q, the bracket is (t−p)−min(t−p, j−t) ≥ 0. **So hanging stretches never lower W below P₀, however many there are.**
2. For t = P₀+τ and a coordinate q > τ only the first edge can straddle: bracket ≥ 0, and 0 if j−t ≥ t−p.
3. A cut connection: bracket ≥ 0.

**Start A, t ≤ P₀, from the squares' top.** The way to x gives p (its place), the two arms 2(t−p) minus what their edges cost: −t+p+2(t−p) = t−p. At t ≥ p+f²−O(f) an arm is crossed by at most two edges of the last round and one climbing edge; these cost at most 3f each near the squares and at most f²/(2L) each higher up. So **W(t) ≥ t−p−O(f)−f²/L ≥ f²/2.** At the first boundary b₀, t is p+f²+O(1) up to the arms' few places, so W = f²+O(f) there, and |w−(f−1)| ≤ 20.

**Start B.** Put t′ = t−⌊z/2⌋. The way gives t less the cost of the jump or of a climbing edge. The stretch over u gives t−min(t, z−t) = 2t−z up to t = z, and after that at least t−(t−z) = z.

* t′ ≤ 1.05f²: the jump costs t′. So W = −t+(t−t′)+(2t−z) = t′ (up to 1).
* Up to the end of the jump it costs at most 2.1f²+1−t′: W ≥ 3t′−2.1f²−2 ≥ t′−2.
* Then up to t = z: W ≥ 2t′−f²/(2L)−1. From z to P₀: W ≥ z−f²/(2L).

So W ≥ f²−2 throughout, and at the first boundary (t′ = f²+1) |w−f| ≤ 1.

**Above P₀,** t = P₀+τ, 0 ≤ τ ≤ 32Λm_O. In A the low part gives −t+p+2(P₀−p) = P₀−p−τ ≥ 6f²−τ, in B −t+P₀+z ≥ 6f²−τ. The stretches that start at low nodes start at P₀ or below; so a child with q ≤ τ gives at least q, one with q > τ at least 0. For the costs at q ≤ τ, L §6.4: at most two edges straddle, each at most 2q/L if τ ≤ Lq, else at most τ. At most τ/Λ+1 children have q ≤ τ, at most τ/(LΛ) have q < τ/L. Hence

> W(t) ≥ 6f²−τ+Σ_{q≤τ}(q−p)−10τ²/(LΛ), where p is the parent's coordinate, 0 for a low parent.

**Spans.** *For 10¹⁰Λ ≤ τ ≤ 32Λm_O: Σ_{q≤τ}(q−p) ≥ 10⁻⁷τ²/Λ.* Here m_O > 3·10⁸. L's lemma, with the two facts that change. (a) Node number 0 has at least one child, every other node with children at least two (v is the only principal node with two neighbours, and it is low; in regime I the node above the cut connection has one child less, which also costs at most 1). (b) At least m_O/3 principal nodes are above P₀: each low one, except v, u, x and the one above the cut connection, has three neighbours, at most two of them in the low part, and the stretch to a third leads to a child of its own above P₀.
Let r = ⌊τ/(256Λ)⌋, so 3.9·10⁷ ≤ r ≤ m_O/8.
*At least r nodes have children.* The first r of them have at least 1+2(r−1)−1 = 2r−2 children. Take 2r−2 of these in the order of their parents, and drop the leaf placed last. Parents have numbers below r, so nominal coordinates are at most (6r+1)Λ, real ones at most τ. Leave out those of the first kind numbered below 5r/4 and of the second below r/4: at least r/2−4 ≥ r/4 are left. Each has nominal span at least Λr/2, as in L.
*Fewer.* There are at least m_O/3 ≥ 8r/3 children, all above P₀, so more than 1.6r childless ones. The first 1.6r of them have nominal coordinates at most Λ(2r+3.2r+1) ≤ τ−Λ. Without those with j < r/4 and the one placed last, at least r/4 are left, with span at least Λr/2.
Offsets change a span by at most Λ/8. So the sum is at least 0.99·Λr²/8 ≥ 10⁻⁷τ²/Λ. ∎

> **(W1′)** *W(t) ≥ 4f² for 0 ≤ τ ≤ 10¹⁰Λ, and W(t) ≥ 4f²+½·10⁻⁷τ²/Λ for 10¹⁰Λ ≤ τ ≤ 32Λm_O.*

*First line:* τ ≤ f²/100 and 10τ²/(LΛ) ≤ 10¹²Λ = f². *Second:* the losses are 10⁻⁸τ²/Λ and τ ≤ 10⁻¹⁰τ²/Λ.

**From above.** A stretch with q > τ gives something only if its first edge has a sum below 2t, so q ≤ P₀+2τ. So at most 10¹³+2τ/Λ+5 stretches count, each with at most t: W(t) ≤ 12f²+(10¹³+2τ/Λ+5)t. Since Λ is huge and t ≥ f², **t ≥ 100w.**

**The counts (C)** of L §6.7: |R_X−R_Y|+|Z−R_X−R_Y| ≤ νw(t), where R_X, R_Y, Z are the fixed places below t and the fixed sums below 2t. The zigzag uses X, Y and sums evenly up to 1; the edge v–u changes this by 1. Arms and climbs alternate between the lists; each crosses t at most 3 times. A stretch with coordinate q has, apart from its first edge, only places ≥ P₀+q and sums ≥ 2P₀+2q; so it takes part with more than one edge only if q ≤ τ. Together at most 30+(10¹³+2τ/Λ+5)+6L²(τ/Λ+1). This is below νw: compare the constant part with w ≥ f/2, and the rest with w ≥ 2·10⁻⁴τ/√Λ.

**(H1)** From b₀ to T: t ≥ 100w is shown; |y_b−t| ≤ ξw and the number of free sums below 2t come from (C) as in L. Gaps within 10w of t: fixed nodes are g apart, except near b₀, where an arm has two nodes in each of the last 6 rounds: fewer than 80, which is below ξw/2.

**(H2)** as in L §6.7: one unit changes W by at most 10+2νw.

**(H4)** up to T.

| t | t/w at most | number of layers |
|---|---|---|
| up to P₀ | 15f | 10f (each ≥ 1.4f) |
| P₀ to T | 10f²·1.001/(2f)+τ/w ≤ 10⁷√Λ | each at least 2w, so at most 2500√Λ up to τ = 10¹⁰Λ; then τ grows by a factor 1+4·10⁻⁴/√Λ each time: at most 3000√Λ·ln m_O |

(M1 of referee A: the note's 10⁵√Λ for t/w is too small. With 10⁷√Λ it is right.)
*Regime I:* f ≤ 5.2·10⁵u+10⁶ and √Λ·ln m_O ≤ 2u (as ln m_O ≤ m_O). With u ≤ 10¹⁴h all is below Hh/2: all steps are *direct*.
*Regime II:* steps that start at t ≤ u/h are *resting*, the others direct. For t ≤ T: 6P(t)t ≤ 6t² ≤ 6(2·10⁷)²Λw² ≤ ξD₀h·w², as h ≥ h₀. Direct steps number at most 10f+10⁴√Λ·(ln(hT/u)+1) ≤ h/10, since T ≤ 34Λm_O and hT/u ≤ 34Λh; and t/w ≤ 2·10⁷√Λ ≤ h.

**Start of the cover.** At b₀ the squares give a cover with f−1 (A) or f (B) free paths on the free places and sums below; its marks are the last free places of X. That is the first half of (H3).

---

## 5. Regime I: u ≤ 10¹⁴h

### 5.1 The inner piece

The long stretches cut the tree into pieces, which form a tree. Root it at v's piece. In the first case of §3.1 take a leaf piece beyond x; in the second the piece at the end of the way. **It does not contain v or any low node.** Its connection is there after the low part: beyond x a long stretch loses at most Kh edges; on a single way, if the low part has reached the last long stretch, all others are used up, so it still has at least N/2−N/1000 edges. The inner piece goes to the middle; all else is the outer part, with m_O principal nodes. v is no leaf and only one connection is cut; so **m_O ≥ 2**.

Pieces between used-up stretches merge; the outer connections are what is left. Each of them has both incidences outside. Steps use at most 2Kh edges for a short stretch, where L had Kh: see 5.4.

### 5.2 The size of S

In the outer opening Σ(2−deg) = 1, and by (W) S = Σ(2−deg)·place = Σ_stretches(q−p)−a, where now p, q are places and a is the place of the principal node above the cut connection. The stretches on the way from v to a add to a. So S is the sum of q−p over all outer stretches *not* on that way.

*From below.* (i) **S ≥ 6f².** In B the stretch over u is off the way, and ends at z or above P₀. In A at least one arm is off the way; its stretches, up to the first node above P₀, add to at least P₀−p ≥ 7f². No other part is negative: the places of a low path increase from stretch to stretch along the zigzag, an arm's nodes are at p or above, and children above P₀ are above their parents. (ii) For m_O > 3·10⁸, take τ = 32Λm_O in the spans: they add to at least 1.02·10⁻⁴Λm_O². Those on the way to a add to at most 3Λm_O. So S ≥ 10⁻⁴·0.99Λm_O² ≥ 0.99·10⁻⁴u².
For m_O ≤ 3·10⁸, (i) gives S ≥ 6·10¹²u²/m_O² ≥ 6·10⁻⁵u².

*From above.* Only leaves count with a plus sign: S ≤ Σ_{leaves}place ≤ m_O(P₀+Λ(2m_O+2))+11Λm_O ≤ 6·10¹²u² (use m_O ≥ 2 and Λ ≤ 1.01(u/m_O)²+…).

As |∆| ≤ m+1, C₂(∆) ≤ 2m² is far below u²/10⁶. So k(k−1)+C₂(∆) ≈ S gives **u/200 ≤ k ≤ 2.5·10⁶u.**

### 5.3 Tuning (I4)

Wanted is S = k(k−1)+C₂(∆), k ≡ 2 (mod 3) (L (I4), no exceptions).

*If a leaf lies above P₀,* then the last childless node is one; place it last. Let S₁ be S with this leaf at coordinate 10Λm_O. Take one of the first 10¹³ values k ≡ 2 (mod 3) with k(k−1)+C₂(∆) ≥ S₁, and move the leaf up by the excess. The excess is at most 10¹³·(6k+…) ≤ 2·10²⁰u, which is below Λm_O ≥ u·(u/m_O) ≥ 0.99B₀u. *Which k?* **(New; neither the note nor L's remark covers this.)** L could say that the sum of this leaf's edge is above all others. Here the leaf may hang at a low node, and another sum may be as large as 2P₀+Λ(4m_O+3). If m_O ≥ 2·10¹², then 6Λm_O−3Λ ≥ P₀+… and L's sentence is true. If m_O < 2·10¹², there are at most m_O+22L+2 < 10¹³ other sums. Two candidates move the leaf by more than 6k > 2g+1, so each other sum spoils at most one candidate. One is left.

*If no leaf lies above P₀:* ends of ways to connections are no leaves, so the only low leaf is u, and we are in start B. The outer part then has one leaf; it is a bare path from u to the cut with v on it; so m_O = 2, v and u are neighbours, ∆ = 0 (v has 2−deg = 0, and u is on Y), and S = z. Take **z = k(k−1)** with k ≡ 2 (mod 3) and 6f² ≤ z ≤ 7f²; f is large, so there is one.

### 5.4 The rest of the outer opening

As L §6.6 and §6.7, with these lines:

* *Bands.* A short stretch has at most 2Kh edges, so its inner nodes lie in bands up to number Kh. Continuations step into the bands K, 2K, …, hK (and (h+1)K for the colour). Room as in L: at most 10(K+4)m+(3L²+4)m+10¹⁴ edges can have a sum near a new one; 50g(K+L²)m < Em/2.
* *The end:* F = T+((h+2)K+1)Em+Ju+v, 0 ≤ v < p. Final marks at U−λ, 1.3k ≤ λ ≤ 1.6k; forbidden are at most 10³gm values of λ, and 0.3k ≥ 0.0015B₀m are there. Their sums avoid all others by this count, and are below U+V−k.
* *Width from T on:* all principal nodes are below T, so W = S less the costs. At most 6m+1 edges straddle t, each costs at most 2Ju; marks cost at most k each. So |W−k(k−1)| ≤ 20Jum+C₂(∆), and |w/k−1| ≤ θ²/5. **(H3)** at F, **(H1)**, **(H2)**, **(C)** as in L. For t ≥ 100w from T on: W ≤ S ≤ Λm_O(1.1·10¹³+4m_O) and T ≥ Λ(10¹³+32m_O), so T² ≥ Λ·S. J₀(2+36θ)w ≤ Ju, as J ≥ 10¹³/θ.
* *Steps from T:* (F−T)/w ≤ h layers; t/w ≤ 1.1·10⁷√Λ+h ≤ Hh. All direct. So Lemma C applies.

### 5.5 The inner opening, and the sizes

L §6.5 with a = 1 and d₀ = 0, for every k: coordinates with Λ = E; the spans add to L₁ ≤ 4Em²; l is the largest with l²+l < k(k−1)+C₂(∆)−L₁, and the root of the piece goes to l²+l+r, 1 ≤ r ≤ 2l+2, r the difference. Then l/k is 1 up to θ²/10. *Every inner principal node with children has at least two, since v is not in this piece.* That the piece is the smaller one is used in L only for its share of the spans outside; not here. Squares have at most 4l ≤ 10⁷·10¹⁴h·1.1 ≤ Hh edges, and t/w ≤ 2k ≤ Hh: all direct. No exceptions, so the clause "k ≤ 128h" of L, whose only purpose is to bound 4l, is not needed.

*Sizes.* T ≤ 3·10¹²u², l² ≤ 7·10¹²u², and u² ≤ 10¹⁴hu ≤ 10⁻¹⁶N; the bands add 2KEhm ≤ N/10⁶. So n₁+n₂ ≤ N/4. Parity of N+1−n₁−n₂ and the choice of v: L §6.7, unchanged. **So Lemma O of L holds, with v on place 0,** with u/200 ≤ k ≤ 2.5·10⁶u and N ≤ D·k·h in place of k ≤ 4u.

*Joining:* L §7, unchanged. It asks: at least 10⁵h passes for each opening (there are N/(16k)−1 ≥ h/(5·10⁷γ) at least); N ≤ Dkh; K ≥ 20D²/δ, H′ = 20D, K/H′−2 ≥ H′; every connection at least Kh edges; k−1 ≥ m auxiliary paths in the middle. All hold. **Regime I is done.**

---

## 6. Regime II: u > 10¹⁴h

**All principal nodes go to the outer opening,** m_O = m+1, Σ(2−deg) = 2. Then S = Σ(2−deg)·place = Σ_stretches(q−p).

### 6.1 States and rounds

*An opening without principal nodes is in state r* if X has r places more than Y, the marks are the last 2r places of X, every other node has two edges, and the sums 0..U+V−r−1 are used once. Exceptions, if any, lie in equal numbers in both lists; one at i, i+j pays the sum j−1.

> **Round.** *From state r to r+1:* the 2r ends and the next place of X form a block of 2r+1, the following 2r+1 places of X a second one. Match each with the next 2r+1 places of Y by the shift by r.

With U = V+r the blocks begin at V−r and V+r+1, and the block of Y at V. The shift by r gives the local sums r..3r once each (L §4 with k−1 = r). So the new sums are 2V..2V+2r and 2V+2r+1..2V+4r+1: the next ones. Each old end gains two edges, the one new place in the first block starts a new path of two edges, and the 2r+2 new places of X are the ends. Y grows by 2r+1. ∎ *Example,* from nothing (r = 0): places 0|0, 1|0; then 0|2, 1|3, 2|1 and 3|2, 4|3, 5|1.

> **(S)** r² = V+C, C = Σ_exceptions(2i+1).

*Proof.* Add all places, once for each edge: 2C₂(V+r)+2C₂(V)−Σ(marks) = C₂(V+r)+C₂(V−r)+2C₂(V) = 2V²−2V+r². The sums used add to C₂(2V) = 2V²−V; an exception pays j−1 in place of 2i+j, so the first total is larger by C. ∎

### 6.2 The special edge

Take a connection c. Its lower end (away from v) is above P₀. Let e be its anchor from that end, or, if this is on Y, the next node, in the next band; so e is on X and T ≤ e ≤ T+3Em. Here the lower incidence path ends. Join **e to i = place y\* of Y**, where y\* will lie just beyond all outer places. The edge pays the sum e+y\*.

**Counting.** Let c be one of s₀ connections. The s₀+1 pieces are all outer. They have 2s₀−1 marks, as the lower incidence of c ends at e. With k−s₀ auxiliary paths there are k+1 components and **p = 2k−1** marks. Edges, with e–i: n₁−(k+1)+1 = n₁−k; so the sums 0..n₁−k−1 are to be used: the same p and the same sums as in Lemma O.

*U−V.* Each edge has one end on X. So the degrees on X add to n₁−k and those on the places of Y to n₁−k−1. The excess of 2·(number)−(degrees) is ∆+p on X and 2−∆ on Y. So 2(U−V)−1 = 2∆+p−2, and **U−V = k−1+∆**, as in L.

*The total.* Add all places once for each edge; the far end of e–i adds y\*:
2C₂(U)+2C₂(V)−Σ(marks)−S+y\* = C₂(U+V−k). With L's (I3), which is an identity for U−V = k−1+∆, this is

> **(I4′)** S−y\* = k(k−1)+C₂(∆).

*The free places.* Count as in L §6.2, with each fixed mark once more; let there be e₁ fixed edges, e–i among them. On X the degrees add to e₁+2s₀−1, on Y to e₁−1. So there are ∆+s₀−1 more fixed places on X than on Y: the same as in L. With U = F+k′, V = F−∆−s₀+1, k′ = k−s₀, the numbers of free places of X below F and of Y are equal, b\*, and there are 2b\* free sums. So **(I1) holds at b\* exactly when (I4′) does.**

*The width.* For t ≥ T all principal nodes are below t. So W(t) = t−2t+S−(cost of e–i)−(other costs), that is

> W(t) = S−2t+e−(other costs) up to t = (e+y\*)/2, and **W(t) = S−y\*−(other costs) from there on.**

### 6.3 The values

*S.* From below as in 5.2 (ii), with nothing to take off: S ≥ 1.02·10⁻⁴Λm_O² ≥ 1.6·10¹⁷u² (the low parts of the sum are not negative). As h < 10⁻¹⁴u, N ≤ 1.02hu/γ ≤ 1.02·10¹⁶u². So **S ≥ 15N.** From above S ≤ m_O(P₀+Λ(2m_O+2)) ≤ 3.2Λm_O² ≤ 5.4·10²¹u².

*k.* The largest k ≡ 2 (mod 3) for which (I4′) gives y\* ≥ N/4. Then N/4 ≤ y\* ≤ N/4+6k+10 ≤ 0.26N, k² ≥ 14N, and **3·10⁸u ≤ k ≤ 10¹¹u.**

*Parity.* At the end C in (S) has to be even (6.5). The childless node with the largest coordinate has allowed offsets of either parity (§3.5). Changing it by an odd number within Λ/8 and keeping k raises S and y\* by the same odd number. Everything above stays true. *So y\* may be taken of either parity.*

### 6.4 The outer opening from T to F

**Short stretches first.** They go into bands of width Em as in L: inner node at distance j from the nearer anchor in band j, j ≤ Kh. *Room:* in this stage there are no continuations. Let y be new, joined to y′. If y′ is in a band, an edge with a sum near y+y′ has both ends within three bands, or one end below band 0; in all at most (3L²+40)m+10¹⁴ edges. So at most 50gL²m < Em/2 places are forbidden.

**Then the long steps** (referee A's M2, decided here). L's continuations step over K bands. Here the way is too long for that: a step has to be about N/(8h), that is B₀/(8γE) bands or more, and L's count, which allows one band per node, fails. Put

> **σ = ⌈y\*/(2h)⌉; the i-th node of every continuation goes into the window Q_i = [T+iσ, T+iσ+σ/10), i = 1..h,** and one more into Q_{h+1} if the colour asks for it.

*Room, for a node y in Q_i joined to y′ in Q_{i−1} (Q₀ = the anchors and the nodes of bands 0 and 1).* We have σ ≥ N/(8h) ≥ u/(8.1γ), so σ is at least 10²⁹B₀m, and E is far above g.

* *Places.* Q_i meets at most σ/(10Em)+2 bands, each with at most 2m nodes of short stretches; and it holds at most 2m nodes of continuations. Together σ/(5E)+6m.
* *Sums.* y+y′ runs through a window of length σ/10 above 2T+(2i−1)σ. (1) *Edges of short stretches.* If both ends are in bands, they are at most 2Em apart, so the lower one lies in an interval of length σ/20+2Em: at most σ/(20Em)+4 bands with 2m nodes each, and two edges each: σ/(5E)+16m. If one end is below band 0, the sum is below 2T+2Em < 2T+σ: none. (2) *Edges of continuations.* One between Q_{i′−1} and Q_{i′} has its sum in 2T+(2i′−1)σ+[0, σ/5]. For different i′ these do not meet; so only the at most 2m edges of the same step count. (3) The sum e+y\*: 1.
* *In all* at most (2g+1)(2σ/(5E)+25m) values, which is below σ/50; offered are σ/10.

*Nothing is placed after the continuations but the final marks,* so no later node has to avoid them.

**The end.** F = T+(h+1)σ+⌈σ/10⌉+Ju+v, 0 ≤ v < p. As T+hσ ≥ T+y\*/2 ≥ (e+y\*)/2, **the opening stands still from before F on**: W = S−y\*−costs. And e+y\* ≤ 2F−Ju is among the sums 0..U+V−k−1. F ≤ N/7. Final marks at U−λ, 1.3k ≤ λ ≤ 1.6k, with sums that avoid the at most 20m sums within reach; at most 10³gm values of λ are forbidden, 0.3k are there.

**The hypotheses of Lemma C from T to F.**

* *Costs.* At most 7m edges straddle t, each costs at most σ+2Ju, a mark at most 2k. Since σ ≤ 0.2u/γ and J is far above 1/γ, this adds to at most 15Jmu ≤ 15(J/B₀)u², and k² ≥ 9·10¹⁶u²: below θ²k²/100. (S2)
* *(H3):* w(F)² = k(k−1)+C₂(∆)−costs, C₂(∆) ≤ 2m², k−k′ = s₀ ≤ m: so |k′−w(F)| ≤ θ²w(F).
* *(H1), (C):* as in L; the edge e–i adds 1. t ≥ 100w as in 5.4.
* *(H2):* before the middle W falls by 2 per unit, so w by at most 1/w per unit, and by less than 4 per layer. Otherwise as in L. The last gap has Ju ≥ J₀(2+36θ)w places.
* *(H4):* N/k ≤ 3.4·10²¹h ≤ Hh, so t/w ≤ N/(7·0.9k) ≤ Hh, all steps direct, at most N/k ≤ Hh of them. (S1) P(F) ≤ u/h ≤ ξk′, and 6(u/h)·t ≤ 6uN/h ≤ 7u²/γ ≤ ξD₀h·w². Fixed sums are g apart, which gives the clause on sums near F.

**So the outer opening exists,** full up to F, with the marks prescribed.

**Passes.** Let V₀ be the size of Y now. It is at most N/7; choose v so that y\*−V₀ is a multiple of p. Then do passes until **Y has V = y\*−p places.** They only see that the marks are the last p places of X and that the sums are consecutive; e+y\* has been paid before, and no place of Y reaches y\*. There are at least (N/4−N/7)/(2k)−2 ≥ N/(21k) ≥ 10⁵h of them, and at most N/(7k) ≤ Dh/7. From now on n₁ = U+V = 2V+k−1+∆.

### 6.5 The inner opening

It has to fill the other n₂ = N+1−n₁ numbers and to end in state k. So its second list has V_in = (n₂−k)/2 places, and by (S) C = k²−V_in.

*Whole numbers.* ∆ = Σ_{nodes of X}(2−deg) ≡ Σ_{nodes of X}deg = N (mod 2). So n₂−k = N+2−2V−2k−∆ is even. If y\* goes up by 1, so does V, V_in goes down by 1 and C up by 1; **so C is made even by 6.3.**

*C is nearly k².* V_in ≤ n₂/2 ≤ 0.28N ≤ k²/50. So 0.98k² ≤ C ≤ k².

**The start** is L §6.5, general a: a ≡ 1 (mod 4) is the least with a ≥ k/(2h), d₀ = (a−1)/2. So d₀ is even, 32 ≤ d₀ ≤ k/(4h)+2 ≤ min(k/h, m). Squares with b₀ = al², q₀ = al: they use the sums d₀..d₀+2b₀−1. The sums 0..d₀−1 are paid by exceptions at b₀+t_j, b₀+t_j+j, j = 1..d₀, half of them on either list. Since 2d₀b₀ = (a−1)b₀ = q₀²−b₀,

> C = Σ(2b₀+2t_j+1) = q₀²−b₀+d₀+2Σt_j.

Let l be the largest for which the right side with all t_j = 2k is smaller than C, and M₀ the difference; 0 < M₀ ≤ a(a−1)(2l+1) = 2d₀(2q₀+a). M₀ is even, because C, d₀ and a(a−1)l² are. As q₀ ≤ 1.02k, the t_j need a mean between 2k and 4.1k: mean rule (L §2) with radius k/20; each earlier pair forbids 8g values, in all at most 8gm, far less than k/60. So all t_j are in [1.9k, 4.2k]. Squares have at most 4l ≤ 9h edges.

**Up to state r₁.** Let r₁ be the largest whole number with V₁ := r₁²−C ≤ N/16. Then V₁ ≥ N/16−3k, and 0.98k ≤ r₁ < k. Fixed are only the d₀ exception paths. *Both ends of each* are continued by h steps into windows [T₁+iσ₁, T₁+iσ₁+σ₁/10), T₁ = b₀+6k, σ₁ = ⌊(V₁−T₁−2Ju)/(h+2)⌋ (b₀ ≤ 3hk is far below N), one more for the colour, and then to a final mark on X at U−λ, 1.3k ≤ λ ≤ 1.6k. These 2d₀ marks are among the last 2r₁ places, since 1.6k < 2r₁. Room as in 6.4, without short stretches.

*The hypotheses of Lemma C.* W(b₀) = ab₀−d₀(d₀−1)/2 = q₀²−d₀(d₀−1)/2, which gives (H3) at b₀. Once t is above all exceptions, W(t) = t+C−costs; below that it is less by at most 11k for each exception (L §6.7), and 11kd₀ ≤ 4k²/h. As t ≤ N/16 ≤ k²/200, W stays between 0.97k² and 1.01k². It changes by at most 2a+10 per unit, so w by at most 3a per layer, and 3a ≤ 2k/h+12 ≤ θ²w/2. Costs: 2d₀ edges with at most σ₁+2Ju each: small as in 6.4. (C): at most 40m, as in L. (H3): with U = F+k′, k′ = r₁−d₀ and F = V₁+d₀, (I1) is (S) for r₁, exact. (H4): all direct, t/w ≤ N/k ≤ Hh, at most N/k ≤ Hh layers (S1). *So Lemma C gives state r₁ on V₁ places,* paths with at most 2D₀h+8Hh+20 edges.

**Rounds r₁ → k.** At state k, (S) gives V = k²−C = V_in. There are at most V_in/(2r₁) ≤ N/(7k) of them; a path gains at most 4 edges in each. All inner paths have at most Dh edges. As r₁ < k, *there is at least one round.*

> **The path that holds i has no exception (new).** *i will be the lowest of the 2k ends* (§6.6). In the last round, r = k−1, the new places of X begin with the one that completes the first block, U = V+r. It is the lowest new end, and it is the place from which the new path starts. **So the path that holds i is the path of two edges born in the last round.** The note's "if the path with i has an exception" never happens.

### 6.6 The meeting

Left i is the number i, right j the number N−j. Outer X stands on the left at 0..U−1, outer Y on the right at 0..V−1. The inner opening fills the middle, its marked list on the right, in reverse: its place x is right V+(V_in+k−1−x). So its 2k ends are on the places V..V+2k−1 of the right side. The last is V+p = y\*. **So i is one of the 2k inner ends,** and it is joined to e already. The other p are joined to the p outer marks by L's shift: outer mark U−p+i′ to V+j′, j′ = (i′+k−1) mod p. These sums are n₁−p+i′+j′, that is n₁−k..n₁+k−2, each once. Inner lengths 1..n₂−k are the sums n₁+k−1..N−1. **All numbers 0..N and all lengths 1..N are used once, whatever permutation the outer marks have undergone.**

### 6.7 Joining

L §7 with these lines.

* *Paths.* Inner paths: k, all auxiliary. The one that holds i goes to c. In c the order is: the path of its upper incidence, packets, the path that holds i, the edge i–e, the path from e to the lower end. So outer and inner alternate. Every other connection has two outer incidence paths and gets one inner path without exception; there are k−1−d₀ ≥ m. Then k−s₀ inner and k−s₀ outer auxiliary paths are left, d₀ of the inner ones with an exception. Packets as in L: pairs outer–inner, and the d₀ pairs with an exception two by two.
* *Values.* An outer end gets 2 for each pass. An inner end gets 1 for its join; for i this is the edge i–e. The end e gets nothing. So every edge outside the pieces is counted once. *Parity:* all inner ends are on the right side, outer ends on X, and e is on X: the path that holds i has two edges, and is even like every other inner path without exception. The colours of the tree then make the rest of every connection even.
* *Bounds.* Paths at most Dh, passes at most Dh/7 (two ends, two edges): value of a packet below 7Dh ≤ H′h.
* *Distribution, trades, pairs at once.* L's text, used for the outer opening only. Each connection, c too, has at least H′ packets, each with an outer path. Pairs at once: at most H′·Dk/K ≤ 2·10⁻⁹⁵k, allowed is ⌊δp⌋ ≥ 1.99·10⁻⁹⁴k.
* *The last permutation.* There are p outer ends and p inner ends besides i. Each outer end has exactly one inner end that should follow or precede it. At most 5/δ passes bring every outer end to its place. All trades and this permutation need at most 2h+4+5/δ+(a few) ≤ 10⁵h passes.
* *No cycle:* every path of either opening is placed in a connection or belongs to a piece, and the joins make exactly the prescribed strings. So the result is the given tree, with v on place 0.

**Theorem N is proved by this argument, from L's Lemmas I, 2 and C.** ∎

---

## 7. What is quoted from L

| from L | where used | its hypotheses, and where they are checked here |
|---|---|---|
| Lemma I, Lemma 2 | passes, §5.5, §6.4 | k ≡ 2 (mod 3), k ≥ 10¹⁸⁰¹: k ≥ u/200. Lemma C uses Lemma I with n ≥ w |
| Lemma C | three openings | (H1)–(H4), widths ≥ 10¹⁸⁰¹, D₀ ≥ 1000H, D ≥ 2D₀+8H+20: §2, §4, §5.4, §5.5, §6.4, §6.5 |
| the mean rule | §6.5 | radius k/20 against 8gm |
| squares | §3.2, §5.5, §6.5 | none |
| (I1), (I2), (I3) | everywhere | identities; (I3) needs only U−V = k−1+∆ |
| (I4) | §5.3 | replaced by (I4′) in §6.2 |
| coordinates, I_j, loss 10τ²/(LΛ), spans | §3.5, §3.6, §4 | new lines written out |
| bands, last gap, final marks (§6.6) | §5.4, §6.4 | K, E, J new; the count is repeated |
| inner opening (§6.5) | §5.5 (a = 1), §6.5 (general a) | each inner branch node has two children; d₀ ≤ m; d₀ ≤ k/h |
| sizes and parity | §5.5 | L's text, with the new bounds for F |
| joining (§7) | §5.5, §6.7 | N ≤ Dkh; K/H′−2 ≥ H′; 20D²/K ≤ δ; 10⁵h passes |

## 8. My check

**By hand.** Each line above was worked out again from L and the note. **It passes: I found no gap in the plan, and every mend is made in the text.** *Machine first, then by hand:* nothing is left to a machine. The comparisons of constants are single lines.

**By program** ([folder](check_theoremN_B/), `run.sh`, 2 minutes, one thread). What they show is an **Observation**. (Correction by reader B, 2 Jan: `join_trades.py` extends L's `join_exceptions.py`, and the writer's and referee A's joining programs had been opened before; so it is not an independent check. The other programs too were largely written before this page, by the same hand. The [fresh reader's program](check_theoremN_fresh/) is a separate one.)

| program | what it does | result |
|---|---|---|
| `constants.py` | 63 comparisons, exact fractions | all hold |
| `outer_rules.py` | **rooms of §3 and §6.4, for the first time:** the whole fixed part of the outer opening on 36 random trees (m_O from 2 to 151), both regimes, both starts, with small constants: low part, offsets, steps, anchors, bands, windows, special edge, final marks | every place and sum once, g apart; **(I1) at b\* holds exactly** with the true totals, so (I4) and (I4′), U−V and the free places are right; at most 4% of an offered range is forbidden, 15% for final marks; W from T on is S, or S−2t+e and then S−y\*, less the costs |
| `width.py` | §4 from the definition of W, 48 trees to 1500 principal nodes | below P₀ at least 0.99f²; loss 0.35 where 10 is written; spans 8·10⁻⁵ where 10⁻⁷ is used |
| `rounds.py` | rounds for r < 80; the path that holds i; the start with exceptions in whole numbers, 20,000 cases | all as stated |
| `join_trades.py` | **§6 end to end for a tree given first,** k = 5: special edge, four passes with 1 to 3 trades, the last permutation, rounds, meeting | 18 spiders with exactly the three legs asked for, N from 229 to 244, v on 0: 6 without exceptions, 6 with two, **6 with one of the two on the path that holds i** (made by a solver, as rounds never give it) |

*Not tested:* the cover itself (Lemma C), which no small case reaches; bands and cover together. In `join_trades.py` the trade comes in the first four passes and the permutation in the last of them; the theorem has more passes and keeps the two apart. `width.py` checks the two inequalities behind (W1′), not W > 0 for large τ: with L = 40 in place of 10⁹ the losses are larger than the spans there.

## 9. Decisions on the mends, and what is new here

A fresh reader should look at the lines marked **new**.

| | where | decision |
|---|---|---|
| M1 | §4 | right: t/w ≤ 10⁷√Λ |
| M2 | §6.4 | right in substance; counted again. The short stretches now come first and the continuations last, so nothing placed later has to be looked at; windows disjoint in sums by step |
| M3 | §3.5 | right, and needed; the count is by kind of sum, and gives offsets of either parity |
| M4 | §1 | done: a, b ≥ 1 |
| A's remark C ≥ 3k²/4 | §6.5 | true with room: C ≥ 0.98k², as S ≥ 15N |
| **new 1** | §2 | Lemma I needs widths of 10¹⁸⁰⁰. The first widths are now f ≈ 10⁶B₀, not h; so L's B₀ = 10¹⁰¹⁰ (the note's "B₀ ≥ 10¹⁰¹⁰") does not do. B₀ = 10¹⁸¹⁰ |
| **new 2** | §5.3 | the leaf that tunes (I4) can meet another sum when it hangs at a low node and m_O < 2·10¹²: choose k among 10¹³ candidates |
| **new 3** | §6.5 | the path that holds i never has an exception |
| **new 4** | §2, §3.1, §5.4 | "long" is 2Kh at the start and "connection" Kh after the low part, so the pieces, m_O and f do not depend on each other; short stretches may have up to 2Kh edges |
| **new 5** | §4 | spans: one child less at the node above the cut connection; the bound needs at least m_O/3 nodes above P₀ |
| **new 6** | §5.2 | S from above by the leaves alone |
| **new 7** | §2 | f and Λ are whole numbers; λ is 1.6·10²¹ |
| **new 8** | §2, §8 | every constant has a value: A = 10^8831 |

*Small corrections to the note:* in start B the jump costs t′ = t−z/2, not t; the rounds are at most N/(7k); the loss in S from the way to the cut is at most 3Λm_O as used.

## 10. Own lead: the number

**A = 10^8831 falls out**, because every constant of §2 can be given a value. It is 2h₀(h₀+B₀)/γ. What fixes it: Lemma I asks for widths of 10¹⁸⁰⁰, so B₀ ≈ 10¹⁸¹⁰; resting steps ask h₀ ≥ 2.4·10¹⁵Λ/(ξD₀) ≈ B₀²·10⁷⁷⁶; and A is about h₀². For comparison, L has 10^5610 for "graceful" without a named node. I did not try to make it small. So the few-leaves case of "0 on every node that is no leaf" has an explicit size; for a written size covering all trees, Theorem M has none yet, and the case of few non-leaves is open.

**More than one named node (an idea, not worked out).** Nothing in §4 uses that the low part comes from one node only: each further way from a node near an end to P₀ adds t−p to W. So several nodes of the tree might be given places near the ends at once.
