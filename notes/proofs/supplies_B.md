# The supplies, reader B's version (1 Jan 2027 UTC)

**Every large tree with at least ηn leaves and ηn non-leaves has enough windows and exchange nodes, in amounts that depend on η alone (Lemma 1), and nodes of every degree can share the exchange that makes the use of all lengths even (Lemma 2).** Why it matters: in the proof for large trees these amounts were fixed only after the nodes of high degree had been cut off, and that order is one source of its enormous size. With these two lemmas the amounts come first.

**Status:** both lemmas are complete arguments by hand, and no step rests on a program. They pass this reader's own check ([§6](#6-verdicts)), after [referee A](../../tools/meet/referee/supplies_A.md). A [fresh reader](../../tools/meet/referee/supplies_fresh.md) then found no gap in §§2, 3. **Lemma 1, Lemma 2 and the theorem of §3.4: Proved (1 Jan 2027).** *The fit* into Folz's proof (§5) is a separate, weaker statement: it leans on sentences of his text.

**Method and credit.** The exchange by two moves, the length densities and the two kinds of window are from F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13.4, 14.2 (read only; nothing copied), who follows Younso in placing neighbours at complementary numbers. The count, the recipes for every degree and the mixture of degrees are from [the first version](supplies.md); repairs R1 to R6 from referee A.

![a window and two exchange nodes in a real tree, and its linear diagram](../../figures/supplies.png)

*A real tree with 20 nodes ([script](../../src/figs/supplies.py)). Blue: a window. Orange: nodes 9 and 7 may swap numbers; four lengths change, no number is lost.*

## 1. Words

| word | plain meaning | example |
|---|---|---|
| site | a node of a given set; in use, one placed early on a low number | a node with 10⁶ leaves |
| removed | a node of a second given set, disjoint from the sites | a part already placed |
| mobile | neither site nor removed | |
| contact | an edge from a mobile node to a site | |
| d(x) | the number of mobile neighbours of x | a leaf: 1 or 0 |
| mobile leaf; site leaf | a mobile node that is a leaf, with a mobile neighbour; with a site as neighbour | |
| spoiled | removed, or next to a removed node | |
| losses λ | s+ζ: s = number of sites, ζ = the degrees of all removed nodes, added | 3 sites, one removed leaf: 4 |
| leaf window | a mobile leaf with its mobile parent | nodes 8 and 3 in the picture |
| path window | 4 mobile nodes in a row, each of degree 2 | |
| exchange nodes | the sets 𝒞 (non-leaves) and 𝓛 (leaves) of Lemma 1 | 9 and 7 |
| mass | a part of a chance, moved from one number to another | |

## 2. Lemma 1: the count

Let T be a tree with n nodes, with disjoint sets of sites and of removed nodes, such that

* every node of degree above D\* is a site, and
* **no mobile node has two sites as neighbours.**

> **Lemma 1.** *Let 0 < η < 1/2 and D\* be fixed, and n large. Let T have at least ηn leaves and at least ηn non-leaves, and let λ ≤ ηn/200. Put d₀ = 320/η. Then there are a set of windows, a set 𝒞 of mobile non-leaves and a set 𝓛 of mobile leaves such that:*
>
> 1. *(windows) there are at least ηn/600 of them, all of one kind, disjoint, and no edge joins two. None of their neighbours is removed. In a leaf window the parent has degree at most d₀, and only the parent may have a contact, at most one. A path window has no contact, and the two nodes just outside it are mobile and have degree 2;*
> 2. *(𝒞) no two nodes of 𝒞 are adjacent, none is in a window or next to one, and Σd(x) over 𝒞 is at least η²n/50000;*
> 3. *(𝓛) for any choice of at most η²n/6400 of these windows, at least ηn/10 leaves of 𝓛 are neither in nor next to a chosen window; no leaf of 𝓛 is next to 𝒞;*
> 4. *(type) one row holds for all of 𝒞 and 𝓛:*
>
> | type | every x in 𝒞 | 𝓛 |
> |---|---|---|
> | I | no contact, d(x) ≥ 3 | mobile leaves |
> | II | no contact, d(x) ≥ 2 | site leaves |
> | III | one contact, d(x) ≥ 1 | mobile leaves |
>
> 5. *at least 0.98ηn mobile nodes have no contact.*
>
> *Only "n large" depends on D\*. Nodes of 𝒞 may be next to a removed node, and their degrees may go up to D\*.*

### 2.1 Spoiled nodes

A removed node of degree d spoils itself and its d neighbours, d+1 ≤ 2d in all. So at most 2ζ nodes are spoiled, and

> (0) at most s+2ζ ≤ 2λ nodes are sites or spoiled.

### 2.2 Two inequalities

Let Φ be the forest of mobile nodes; d(x) is the degree in Φ. Let ML and SL be the numbers of mobile and of site leaves, and

* W₁ = Σd(x), N₁ = the number of x, over mobile non-leaves x with a contact and d(x) ≥ 1;
* W₃ = Σd(x) over mobile non-leaves without contact and with d(x) ≥ 3.

> (a) ML ≤ 3W₁+W₃+2ζ+2.  (b) ML ≥ N₁−2s−ζ.

*Proof of (a).* Let c be the number of components of Φ with at least one edge. In a tree with an edge, the nodes of degree 1 number 2+Σ(d−2) over the nodes with d ≥ 3. So ML ≤ 2c+Σ_{d≥3}d(x) ≤ 2c+W₁+W₃, since a node with d ≥ 3 is no leaf. If there is no site and nothing is removed, c ≤ 1. Otherwise every component is joined by an edge to a site or to a removed node. At most ζ are joined to a removed node. Each of the others, if it has an edge, contains a node with a contact and with d ≥ 1. This node has two neighbours, so it is no leaf and counts in W₁. Hence c ≤ W₁+ζ+1. If anything is given, the 1 can be dropped; if nothing is, then W₁ = ζ = 0 and ML ≤ 2+W₃. ∎

*Proof of (b).* Shrink each component of Φ to a point and keep the sites and the contacts. This is a forest, because T is a tree. So the contacts are fewer than the components that have one, plus s. In other words: add up, over the components with a contact, the number of contacts minus 1; the sum is at most s. A component with at least two contacts has at most twice as many contacts as this number, so at most 2s contacts lie in such components. The nodes counted in N₁ have one contact each, so at least N₁−2s of them lie in components with exactly one contact, each in its own. Such a component has an edge, hence at least two nodes of degree 1 in Φ, and one of these has no contact. It has one mobile neighbour and no site next to it, so it is a mobile leaf, unless it is next to a removed node. That happens in at most ζ components. ∎

### 2.3 Exchange nodes before the choice

**Case 1: ML ≥ ηn/4.** By (a), 3W₁+W₃ ≥ 0.24ηn−2, so W₁ ≥ ηn/30 or W₃ ≥ ηn/30 (else the sum is below 0.134ηn). Take type III or type I. The candidates 𝒳 are the nodes counted in W₁ or W₃, and 𝓛₀ is the set of mobile leaves.

**Case 2: ML < ηn/4.** A leaf is a mobile leaf, a site leaf, a site or spoiled. By (0), SL ≥ 0.75ηn−2λ ≥ 0.74ηn. By (b), N₁ ≤ 0.26ηn. Take a non-leaf that is no site, not spoiled and not counted in N₁.

* If it had a contact, it would have d = 0, so all its neighbours, at least two, would be sites. That is excluded.
* So it has no contact, and all its neighbours are mobile: d(x) ≥ 2.

There are at least (1−0.26−0.01)ηn = 0.73ηn such nodes, with Σd ≥ 1.46ηn. Take type II, these nodes as 𝒳, and the site leaves as 𝓛₀.

**Item 5.** In both cases the mobile leaves and the nodes just described have no contact. They number at least ML+ηn−N₁−2λ ≥ ηn−4λ ≥ 0.98ηn.

### 2.4 Windows before the choice

Let P be the set of parents of leaves.

**If |P| ≥ ηn/40: leaf windows.** Fewer than 2n/d₀ = ηn/160 nodes have degree above d₀. Discard these; the parents that are sites or spoiled; and the parents all of whose leaves are sites. Each site accounts for at most one discarded parent, so the last two kinds are at most s+2ζ ≤ 0.01ηn. At least (0.025−0.00625−0.01)ηn = 0.00875ηn parents are left. Each is mobile, not next to a removed node, and has a leaf that is mobile. Colour T in two colours and keep the larger class: at least 0.004375ηn parents, no two adjacent. With one such leaf each they are the windows.

**If |P| < ηn/40: path windows.** Let T′ be the tree of non-leaves, with at least ηn nodes. An end of T′ is a parent of a leaf, so T′ has fewer than ηn/40 ends. Let X be the set of nodes of T′ that are in P or have degree at least 3 in T′. There are fewer branch nodes than ends, so |X| < ηn/20. Every other node of T′ has degree 2, in T as well.

Taking X out of T′ leaves at most 1+Σ_X(deg−1) pieces. Here Σ_X(deg−1) = |X|+Σ_X(deg−2). In the last sum the branch nodes give (number of ends)−2 and the ends, all in X, give −(number of ends). So there are fewer than |X| < ηn/20 pieces, all bare paths, with at least 0.95ηn nodes together. Cut each path into blocks of 6 in a row; at most 5 nodes per path are left over. That gives at least (0.95−0.25)ηn/6 > 0.116ηn blocks. Discard those that contain a site or a removed node, at most λ. The windows are the middle 4 of each block left, more than 0.11ηn of them. The outer two nodes of the block are the neighbours of the window; they are mobile and have degree 2. Two windows are not joined, since these outer nodes lie between.

### 2.5 Keeping them apart

In the two colours, let 𝒳′ be the colour class of 𝒳 with the larger Σd; it is at least ηn/60. Put each node of 𝒳′ into 𝒞, independently, with chance p = 1/(2d₀) = η/640. Keep the windows with no node of 𝒞 in or next to them. Let 𝓛 be the leaves of 𝓛₀ whose parent is not in 𝒞.

| count | mean at least | because |
|---|---|---|
| Σd over 𝒞 | pηn/60 = η²n/38400 | |
| leaf windows | 0.499·0.004375ηn > 0.0021ηn | at most d₀+1 nodes in or next to it, so none is taken with chance at least 1−(d₀+1)p > 0.499 |
| path windows | (1−6p)·0.11ηn > 0.1ηn | 6 nodes |
| 𝓛 | (1−p)·0.25ηn or 0.74ηn, so > 0.24ηn | type II: the parent is a site, never in 𝒞 |

*All three are near their means at once.* Each coin belongs to a node of degree at most D\*. It changes the first count by at most D\*, the second by at most D\*+1 (windows are disjoint, so the node and each neighbour lie in at most one), the third by at most D\*. So each variance is at most n(D\*+1)² (Efron and Stein; or count the pairs that share a coin). By Chebyshev each count is within o(n) of its mean, except with small chance. Hence for n large some choice of coins gives Σd ≥ η²n/50000, at least ηn/600 windows and |𝓛| ≥ 0.239ηn.

*Item 3.* The leaves in or next to a leaf window are leaves of its parent: at most d₀. A path window and its neighbours contain no leaf. So η²n/6400 windows take at most ηn/20 leaves, and 0.239−0.05 > 0.1.

*The rest.* 𝒞 lies in one colour class, so no two of its nodes are adjacent. The one neighbour of a leaf of 𝓛 is not in 𝒞 by the definition of 𝓛 (in type II it is a site). ∎

*Examples for the small print.* A bare path without sites has ML = 2 and W₁ = W₃ = ζ = 0: the 2 in (a) is needed. A removed leaf and its parent are 2 spoiled nodes for a loss of 1: the factor 2 in (0) is needed.

## 3. Lemma 2: the exchange, for every degree

### 3.1 The setting

A statement about densities on [0, 1]; x is a length, u, v, z are numbers. Take the sites, windows, 𝒞 and 𝓛 of Lemma 1, using only some of the windows, and with 𝓛 the leaves that item 3 leaves over. Before the exchange:

* every node of a window has its own uniform number, all independent;
* take the windows out of the forest Φ. In each remaining piece the numbers alternate between z and 1−z, with one uniform z per piece, independent of all else;
* sites are at 0.

A *regular edge* is an edge between two mobile nodes, or a contact. Its length is the distance of its two numbers. Edges inside a piece have length |1−2z|, which is uniform, and so is the length of a contact. An edge between two mobile nodes with an end in a window has two independent ends, so its length has density 2(1−x) = 1−F, where

> F(x) = 2x−1, G(x) = 4·max(F(x), 0)−1.

Let s₀ be the number of these edges. All lengths together are even except for a lack of s₀F, which the exchange has to supply.

### 3.2 The moves

In a move, a node with number u takes v, and elsewhere a node with number v takes u. So each number is used as often as before. The *first* node is the one that goes from u to v. The neighbours do not move and keep 1−u, or 1−v. So every edge of the first node to a mobile neighbour changes its length from |1−2u| to |v−(1−u)| = |1−u−v|; for the second node, from |1−2v| to the same |1−u−v|. A contact of the first node changes its length from u to v.

Let t have density 2(1−t). Gains in density, per unit of mass:

| move | (u, v) | each edge of the first | each edge of the second | contact of the first | contact of the second |
|---|---|---|---|---|---|
| U | (t, t/2) | G/9 | G/9−F | G−3F | 3F−G |
| Ū | (1−t, 1−t/2) | G/9 | G/9−F | G−F | F−G |
| V | (3t/4, t/4) | F−G/9 | F−G | not used | not used |

*Proof.* The laws needed:

| variable | density | why |
|---|---|---|
| t; 1−t | 1−F; 1+F | |
| t/2 | 1+G−4F | it is 4(1−2x) for x < 1/2 and 0 above; that is 4·max(−F, 0) = 4·max(F, 0)−4F |
| 1−t/2 | 1+G | the same, reflected |
| \|1−2t\| | 1 | t = (1±x)/2, each with weight 1/2: ½(1−x)+½(1+x) |
| \|1−3t/2\| | 1+G/9 | t = 2(1±x)/3, each with weight 2/3. For x < 1/2 both count: (4/9)(1+2x)+(4/9)(1−2x) = 8/9. For x > 1/2 only t = 2(1−x)/3: (4/9)(1+2x). And 1+G/9 is 8/9 below 1/2 and (4+8x)/9 above |

*U:* |1−2u| = |1−2t|, |1−2v| = 1−t, |1−u−v| = |1−3t/2|. *Ū:* the same three lengths, as both numbers are reflected. *V:* |1−2u| = |1−3t/2|, |1−2v| = 1−t/2, |1−u−v| = 1−t. Subtract old from new. For contacts subtract the density of u from that of v, or the other way round. ∎

### 3.3 The recipes

> **Lemma 2.** *Let x be of one of the types of Lemma 1, d = d(x), and ℓ stand for leaves of 𝓛. Give out the masses below. Then each move has equal mass in its first and its second role, G cancels, and the lengths gain κF, as functions of the length.*
>
> | type | x | leaves ℓ | κ |
> |---|---|---|---|
> | I, d ≥ 3 | d+1 of V first, d+9 of U first | d+1 of V second, d+9 of U second | d²+d−8 |
> | III, d ≥ 1 | 10 of Ū first | d+10 of V first, d+10 of V second, 10 of Ū second | 2d |
> | II, 2 ≤ d ≤ 9 | d+9 of U first, 9−d of Ū second | d+9 of U second, 9−d of Ū first | d²−5d+18 |
> | II, d ≥ 10 | d−9 of V first, d−9 of V second, 10d of U first | 10d of U second | 2d²+12d |
>
> *Moreover κ ≥ (d/12)·(mass at x) > 0, and the mass at the leaves is at most 16κ.*

*Proof.* Write (f, g) for fF+gG/9. A node with d edges counts d times at its edges. The contact counts for x in type III and for ℓ in type II; ℓ has one edge in types I, III and none in type II.

* **I.** V gives d(1, −1)+(1, −9) = (d+1, −(d+9)), U gives d(0, 1)+(−1, 1) = (−1, d+1). Times d+1 and d+9: G cancels, κ = (d+1)²−(d+9). Mass at x and at ℓ: 2d+10. 12κ−d(2d+10) = 10d²+2d−96 and 4κ−(2d+10) = 4d²+2d−42 increase with d and are 0 at d = 3.
* **III.** V between leaves gives (1, −1)+(1, −9) = (2, −10). Ū gives d(0, 1)+(−1, 9)+(−1, 1) = (−2, d+10). Times d+10 and 10: κ = 2(d+10)−20 = 2d. Mass at x: 10 = 5κ/d. At ℓ: 2d+30 ≤ 32d.
* **II, d ≤ 9.** U gives d(0, 1)+(3, −9) = (3, d−9). Ū with ℓ first gives (−1, 9)+d(−1, 1) = (−(d+1), d+9). Times d+9 and 9−d: κ = 3(d+9)−(9−d)(d+1) = d²−5d+18 ≥ 12. Mass at x and at ℓ: 18. κ−3d = (d−4)²+2 > 0, so κ ≥ (d/6)·18.
* **II, d ≥ 10.** V in both roles at x gives d(1, −1)+d(1, −9) = (2d, −10d). U gives (3, d−9). Times d−9 and 10d: κ = 2d(d−9)+30d. Mass at x: 12d−18 < 12d+72 = 6κ/d. At ℓ: 10d ≤ κ. ∎

*V in both roles at x.* The two roles are played by masses at many nodes; only the totals count. At x the role "first" takes mass away from numbers u and puts it at v, the role "second" the reverse, each with its neighbours at 1 minus the *old* number. That is all the table uses.

### 3.4 All degrees together

> **Theorem (the exchange).** *Let w = Σd(x) over 𝒞. There is a number µ ≤ 12s₀/w, the same for every x in 𝒞, such that with mass µ at each x, and total mass at most 16s₀ spread evenly over 𝓛, the lengths of all regular edges together, and the numbers of all mobile nodes together, have constant density. This needs 8µ ≤ 1 and 128s₀ ≤ |𝓛|. The density of the number at a single node stays between 1−8m and 1+8m, where m is its mass.*

*Proof.* Scale the recipe of each x so that its mass is µ. By Lemma 2 it gains at least (µd(x)/12)F, all together γµF with γ ≥ w/12. Put µ = s₀/γ. The leaf mass is at most 16 times the gain s₀. Each role at the leaves is spread evenly over 𝓛; every leaf of 𝓛 has the same edges and contact, so this changes no total.

*It can be carried out.* The laws of u and v have density at most 8 (t/4; the others have at most 4). So a node with mass m has to give up at most density 8m at each number. This fits under its uniform density 1, and it gets back at most 8m. Given the old number, toss a coin for the move and the role, and go to the new number, which is a function of the old one in each role. Do this independently at different nodes.

*The gains add up.* No two nodes of 𝒞 are adjacent, and no leaf of 𝓛 is next to 𝒞 or to another leaf. So a regular edge has at most one end that is changed. None of these nodes is in or next to a window. So the other end of a changed edge is a site or lies in the same piece, on 1 minus the old number, as the table assumes; and the edges at windows keep their law 1−F. The sum of all lengths is then (number of regular edges) − s₀F + s₀F. The sum of the numbers is constant because each move has equal mass in both roles. ∎

**Corollary.** *Use m₀ ≤ τn windows, τ ≤ η²/6400. Then s₀ ≤ d₀m₀ for leaf windows and s₀ = 5m₀ for path windows. So each x in 𝒞 has mass at most 12·(320/η)·τn·50000/(η²n) < 2·10⁸·τ/η³, and each leaf at most 16·(320/η)·τn·10/(ηn) = 51200·τ/η². A τ small in terms of η alone is enough for all degrees up to D\* at once.*

Large degree *helps*: a node with d edges gains d times at its edges and is charged once in mass.

## 4. What stays machine-only

Nothing. The programs of §6 repeat the table, the recipes and the count; no step of §§2, 3 cites them.

## 5. The fit into Folz's proof (a separate statement)

**Claim.** *In Folz's §§13.4 to 15, Lemma 1 can replace his three kinds of supply and the choice of one branch degree, and the theorem of §3.4 can replace his Claim 14.1 with the weights after it. No constant chosen early then depends on a later one.* This is a reading of his text by two AI readers, not a lemma. It does not by itself give a proof of the middle case: contacts and parity are open (below).

**Assumption 1 of [the opening, version 2](opening_v2.md) §8, restated** (referee A's wording, with the outer nodes of path windows added):

> *Windows are a fixed share of n, and their degree bound is fixed before g. The exchange nodes together have a fixed share of n as the sum of their mobile degrees, and their leaves are a fixed share of n; the degrees may go up to D\*. This holds with balls and fed components removed; exchange nodes may be next to a ball, windows may not. The nodes next to a path window have degree 2.*

In this form Lemma 1 gives it. The form in §8 there, a share of n *nodes* with a degree bound fixed before g, is **not** given, and the exchange does not need it.

*The losses.* After the opening, removed are the balls (at most c·S nodes, c fixed by g and ℓ, of degree at most g) and the fed components (at most S of them, each a tree of at most K₁ nodes with one edge outside, so degrees adding to less than 2K₁S). Sites number at most ωH. With S ≤ αn, and α chosen after g, ℓ and K₁, all this is below ηn/200. Lemma 1 is applied to the tree *after* the opening, and its amounts were fixed by η before it.

*One sentence there must go* (R1). Version 2, §7, takes the windows *and the exchange nodes* next to a ball out of use. In a tree whose only candidates are hubs of degree D, g < D ≤ D\*, there may be fewer hubs than balls, and every hub may be next to one; then all of 𝒞 would go. Drop only the windows; Lemma 1 has already done so. Keeping x is harmless: the edge from x to the ball is not regular, the ball node is unplaced while x gets its number, and later it sees x as one of its at most g placed neighbours.

**Sentences of Folz this leans on.** His Lemmas 2.1 and 4.2 are taken as stated.

| his place | what is used | with all degrees at once |
|---|---|---|
| §13.4, requirements on windows and exchange nodes | neighbours of a window are mobile or one site; exchange nodes apart from each other and from windows | Lemma 1, items 1 to 3 |
| §14.1, step 1 | supplies and the share without contacts fixed first, then τ, then his mark constants | both depend on η alone. His "spread evenly over each side" becomes "equal mass at each x" |
| §14.2, first paragraph | the setting of §3.1; s₀ counted as there | s₀ ≤ d₀m₀ or 5m₀ |
| §14.3, rounding | each number and length moves by O(1/H) | an interval of lengths is wrong by O(1/H) per edge, and for the changed parts by O(µ/H) per edge of x. Σµd(x) ≤ 12s₀ = O(H): in all O(1), whatever the degrees |
| §14.3, "1+O(τ)" for a single number | bounds for one node | becomes 1+O(τ/η³). τ is chosen after η, so "small" stays small |
| Claim 14.2 | uses only the even total, the O(1) above and O(1/H) for one edge at one length | unchanged; for sites not at 0 see the opening, §6 |
| §14.4 | window numbers independent; each outside edge has an independent or fixed other end; nodes next to windows keep their law | window neighbours are not in 𝒞 or 𝓛 |
| §14.5, "a vertex sees at most …" two placed neighbours | the chance O(δ) of a new choice | **the case missing in the first version:** his path windows never stand beside hubs, ours may. He places window ends first. A node next to k of them would be at risk k times, and k up to D\* would ruin it, as D\* comes after δ. By item 1 such a node has degree 2, so it sees at most 2. Any other node sees its predecessor and at most one site |
| §14.5, Claim 14.3 | increase counted per edge, each edge charged to its last changed end | each of the d edges of x is charged once: no factor d |
| §15, §15.2, equal numbers or lengths inside a piece | chance O(1/H) per pair, constant depending on K₀, ω | neighbours of x have the same number before his random shift and agree after it with chance at most 1/R. Pairs inside a piece of at most K₀ nodes; K₀, ω are fixed before n |
| §15.1, "since a fixed fraction have no contact" | room for disjoint intervals at listed sites | item 5: contacts ≤ n−0.98ηn, so a slack of η/2 fits |
| §15.1, "in paths only leaves have contacts" | number and length of a contact differ by a bounded amount | true for any node at a listed site, leaf or not |
| §15.3, at most three placed neighbours | room in his third list | opening, §7 |

I found no error term with D\* against δ or ω.

**Not settled, and not claimed.**

* *Contacts* (§15.1, §15.2, and the sentence on dispersed suppliers in §13.4): Lemma 1 does not say at *which* site the parents of leaf windows have their contacts.
* *Parity* (§16). Remark only: with path windows the nodes left open have degree 2, so a saved leaf should be enough, as in his case of paths.
* The height of the tower; the opening's own proof.

## 6. Verdicts

| statement | verdict |
|---|---|
| Lemma 1 | **passes**, with R3 to R6 taken in and the changes below |
| the move table | **passes**; derived again by hand |
| Lemma 2, every degree | **passes** as first written |
| the theorem of §3.4 and its corollary | **passes** |
| assumption 1 of the opening as first worded | **not given**; the restated one is |
| the fit | **no gap found**, as a reading; it depends on the sentences listed, and on contacts and parity |

**Own programs** ([`check_supplies_B/`](../../tools/meet/referee/check_supplies_B/), `run.sh`, about 20 seconds):

| program | what it does | result |
|---|---|---|
| `moves.py` | the ten entries in exact fractions, at two points in each quarter of [0, 1], which decides them for every length; the recipes as identities in d; the bounds for d ≤ 3000 | agree. Largest d·mass/κ: 12 (I), 5 (III), 5.99 (II); leaf mass/κ: 4, 16, 1.5. Type I at d = 2 would *lose* (κ = −2) |
| `exchange.py` | six whole trees: each type with leaf and with path windows, degrees up to 300 together; every edge's length from the numbers at its two ends, without the table | 14 or 15 edges at windows; the sums are even up to 0.043 of an edge, and up to 0.004 on a grid ten times finer. Without the exchange they are off by 12 to 14 |
| `count.cpp` | 400 random trees of 200000 to 700000 nodes, sites closed as in §2, removed nodes single or in lumps: (0), (a), (b), then the whole choice, tested from the definitions | no failure. 325 trees had losses at most ηn/200; all six combinations of type and window occur |

*What the last one cannot show:* in 104 of the 325 trees the coins took too little, often nothing, into 𝒞. That is expected: with p = η/640 these sizes are far too small for "n large". The mean is checked there (at least 1.06 times ηn/60 before the coins), the Chebyshev step only by hand. No graceful labelling was made anywhere.

## 7. Arguments changed

1. **Losses** at most ηn/200 in place of ηn/100 (R3), with the simpler count (0): a removed node spoils at most 2d nodes. New margins: 0.004375ηn leaf windows before the coins, 0.0021ηn after.
2. **(a)** has +2 (R6), and W₃ once in place of three times.
3. **(b)** is ML ≥ N₁−2s−ζ in place of N₁−3λ; the step from "contacts beyond the first" to single components is written out.
4. **Case 2:** written out why a node with a contact and d = 0 cannot be a non-leaf. It uses that no mobile node has two sites as neighbours, now a stated assumption.
5. **Nodes without contact:** 0.98ηn in place of 0.9ηn.
6. **Leaf windows:** a parent all of whose leaves are sites is discarded explicitly.
7. **Path windows:** the number of bare paths is proved (it was asserted), and the outer nodes of degree 2 are in the statement (R5).
8. **𝓛:** "for any choice of at most η²n/6400 windows" (R4), and the matching condition τ ≤ η²/6400 in the corollary.
9. **Chebyshev:** the effect of one coin on each count is given.
10. **Lemma 2:** recipes unchanged. The mixture of degrees is now a theorem of its own, with the two conditions under which the masses fit; the law of |1−3t/2| is written out.
11. **Fit:** split off from the lemmas; assumption 1 restated (R2); exchange nodes next to a ball stay (R1); the row on path windows beside hubs added; the remark that K₀ > D\* is dropped, as it is not needed.
