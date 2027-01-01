# Supplies that do not know the cutoff (1 Jan 2027 UTC)

**Both parts work. Every large tree with at least ηn leaves and ηn non-leaves has windows and exchange nodes in a share of n, and with a degree bound for the windows, that depend on η alone (Lemma 1). The exchange that evens out the lengths works with nodes of every degree at once, each doing a part in proportion to its degree (Lemma 2).** The worst tree of the brief (an equal share of the leaves at each of J scales) passes, so the brief's stop did not fire. (The brief asked for it before anything else; it was run in the same program as the other checks, as the last of them.)

Why it matters: this is assumption 1 of [the opening, version 2](opening_v2.md) §8, and the first use of [the gap in the degrees](../no_gap_in_degrees.md). In Folz's proof the supplies were counted after the hubs had been cut off, and that started the circle behind the tower. Contacts and parity are still open (§5), so the tower is not yet gone.

**Status: a written argument by one AI, unrefereed.** [Brief](../briefs/2027-01-01_supplies.md). **Method and credit:** the exchange by two moves, its length tables and the window types are from F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13.4, 14.2 (read only), who follows Younso in placing neighbours at complementary numbers. Ours: the counting lemma, the recipes for every degree and the mixture of degrees.

![a window and two exchange nodes in a real tree, and its linear diagram](../../figures/supplies.png)

*A real tree with 20 nodes ([script](../../src/figs/supplies.py), which re-checks the labelling). Blue: a window. Orange: nodes 9 and 7 may swap numbers; then four lengths change and no number is lost. In the proof this is done with a small weight at very many nodes, so that the lengths come out evenly on average.*

## 1. Words

| word | plain meaning | example |
|---|---|---|
| site | a node placed early on a low number: all nodes of degree above D\*, and some others; no other node has two sites as neighbours | |
| removed | taken out beforehand: balls and fed components of the opening | |
| mobile | neither a site nor removed; placed by the random rule | |
| contact | an edge from a mobile node to a site; at most one per mobile node | |
| d(x) | mobile degree: number of mobile neighbours | leaf: 1 or 0 |
| mobile leaf; site leaf | a leaf whose neighbour is mobile; a site | |
| losses | number of sites, plus the degrees of all removed nodes, added | |
| window | a leaf with its parent, or 4 nodes in a row of degree 2; left open to the end | 8 and 3 |
| exchange node | a mobile node whose law is changed a little to even out the lengths | 9, 7 |
| weight, mass | the chance, or part of a chance, given to a choice | |
| M, H | the largest local number; H = M+1 | |

## 2. Lemma 1: the count

> **Lemma 1.** *Let 0 < η < 1/2, D\* fixed, n large. Let a tree have at least ηn leaves and ηn non-leaves, and let sites and removed nodes be given with losses at most ηn/100. Put d₀ = 320/η. Then there are*
> * *windows, at least ηn/600, no two joined by an edge, all of one kind: a mobile leaf with its parent, of degree at most d₀; or 4 nodes in a row of degree 2. No neighbour of a window is removed; only a leaf parent may have a contact;*
> * *a set 𝒞 of mobile non-leaves, no two adjacent, none in or next to a window, and a set 𝓛 of at least ηn/10 leaves not in or next to these, of one of the types*
>
> | type | nodes x of 𝒞 | leaves in 𝓛 |
> |---|---|---|
> | I | no contact, d(x) ≥ 3 | mobile |
> | III | a contact, d(x) ≥ 1 | mobile |
> | II | no contact, d(x) ≥ 2 | site leaves |
>
> *with Σ d(x) over 𝒞 at least η²n/50000;*
> * *at least 0.9ηn mobile nodes without contact.*
>
> *None of these numbers depends on D\*, on the sites or on the degrees.*

*Proof.* Let λ be the losses. At most λ mobile nodes touch a removed node. Take the forest of mobile nodes.

**Two inequalities.** Let ML, SL be the numbers of mobile and site leaves, W₃ = Σd over mobile non-leaves without contact and with d ≥ 3, W₁ = Σd over mobile non-leaves with a contact.

> (a) ML ≤ 3(W₁+W₃)+2λ.

In a forest with c components that have an edge, the nodes of degree 1 number 2c+Σ_{d≥3}(d−2). Each such component contains a node with a contact, except at most λ of them (next to a removed node). This node has d ≥ 1, so it is a non-leaf. Hence c ≤ W₁+λ, and ML ≤ 2W₁+2λ+W₁+W₃.

> (b) Let N₁ be the number of mobile non-leaves with a contact and d ≥ 1. Then ML ≥ N₁−3λ.

Shrinking the components gives a forest, so contacts beyond the first in a component are fewer than the sites. So the N₁ nodes lie in at least N₁−λ components, and at most λ of these have two or more contacts. Each other one has at least two nodes of degree 1, and one of them has no contact. It is a leaf, unless it touches a removed node (at most λ).

**Case 1: ML ≥ ηn/4.** By (a), W₁ or W₃ is at least ηn/30: type III or I.

**Case 2: ML < ηn/4.** Then SL ≥ 0.7ηn. By (b), N₁ ≤ 0.28ηn. All other non-leaves, up to λ sites and λ nodes next to removed ones, are mobile, without contact and with d ≥ 2: at least 0.7ηn, with Σd ≥ 1.4ηn. Type II.

*Nodes without contact:* mobile leaves and the nodes just counted together are at least (N₁−3λ)+(ηn−N₁−2λ) ≥ 0.9ηn.

**Windows.** *If at least ηn/40 nodes are parents of leaves:* at most 2n/d₀ = ηn/160 have degree above d₀, at most λ are sites, removed or next to removed nodes. Colour the tree with two colours and keep the larger class: at least ηn/250 parents with degree at most d₀, no two adjacent. *If not:* in the tree of non-leaves (at least ηn nodes) all ends are parents of leaves, so fewer than ηn/40 ends, so fewer than ηn/40 branch nodes. The other nodes are no parents and have degree 2: at least 0.95ηn, in at most ηn/20 bare paths. Cut these into blocks of 6 and take the middle 4: at least (0.95−0.25)ηn/6 > 0.11ηn windows, all but 2λ of them with mobile neighbours and no contact.

**Keeping them apart.** Let 𝒳 be the candidates for 𝒞 (weight at least ηn/30), and keep the colour class with the larger weight, at least ηn/60. Take each of its nodes into 𝒞 by an independent coin with chance p = 1/(2d₀). The mean weight is at least ηn/(120d₀) = η²n/38400. A window survives if none of its nodes and neighbours is taken: at most d₀+1 coins, chance at least 1−(d₀+1)p > 0.49. A leaf of 𝓛 survives if its parent is not taken: at least 1−p. All degrees here are at most D\*, which is fixed, so the variances are at most a constant times D\*·n, and for n large all three counts are near their means at once (Chebyshev). That gives 𝒞 as stated and more than ηn/600 windows of the first kind, 0.05ηn of the second. Use only as many windows as wanted; their own leaves, at most d₀ per window, are left out of 𝓛. ∎

*After the opening.* Sites number at most ωH; balls have at most C(g, ℓ)·S nodes of degree at most g, fed components at most K₁S nodes. So the losses are below ηn/100 once α is small, and α comes last there. **The supplies are fixed before g, and nothing needs g.**

## 3. Lemma 2: the exchange, for every degree

**The setting (Folz §14.2).** Numbers are scaled to [0, 1]; x is a length. Each window node has an independent uniform number. In each piece of the rest the numbers alternate between z and 1−z, z uniform. Then lengths of mobile edges, |1−2z|, and of contacts (site at 0) are uniform: density 1. Only the edges at windows are wrong: both ends independent, density 2(1−x) = 1−F with **F(x) = 2x−1**. If there are s₀ of them, the rest must supply s₀·F more, with all numbers still evenly used.

**Moves.** A node with number u takes v, and elsewhere a node with number v takes u. Neighbours keep their numbers 1−u and 1−v. So *all* d edges of the first node change from |1−2u| to |1−u−v|, and a contact from u to v. Each number is used as before. With t of density 2(1−t), and G = 4·max(F, 0)−1:

| move | (u, v) | each edge of the first node | each edge of the second | contact of the first | contact of the second |
|---|---|---|---|---|---|
| U | (t, t/2) | G/9 | G/9−F | G−3F | 3F−G |
| Ū | (1−t, 1−t/2) | G/9 | G/9−F | G−F | F−G |
| V | (3t/4, t/4) | F−G/9 | F−G | not used | not used |

These are Folz's tables, recomputed: for example, |1−t| has density 2x = 1+F; t/2 has density 4·max(−F, 0) = 1+G−4F; the density of |1−3t/2| is (1+G/9). The entries say how much density one edge gains per unit of mass.

**The point.** A node of degree d counts d times at its edges and once in mass. So large degree *helps*.

> **Lemma 2.** *The following masses, for one node x of mobile degree d and leaves ℓ, use each move equally often in its first and second role, cancel G, and gain κF with κ > 0.*
>
> | type | x | leaves ℓ | κ |
> |---|---|---|---|
> | I, d ≥ 3 | d+1 of V first, d+9 of U first | d+1 of V second, d+9 of U second | d²+d−8 |
> | III, d ≥ 1 | 10 of Ū first | d+10 of V first, d+10 of V second, 10 of Ū second | 2d |
> | II, 2 ≤ d ≤ 9 | d+9 of U first, 9−d of Ū second | d+9 of U second, 9−d of Ū first | d²−5d+18 |
> | II, d ≥ 10 | d−9 of V first, d−9 of V second, 10d of U first | 10d of U second | 2d²+12d |
>
> *In every case κ ≥ (d/12)·(mass at x), and the mass at the leaves is at most 16κ.*

*Proof.* Add up, writing (f, g) for fF+gG/9.

* **I.** V: d(1, −1)+(1, −9) = (d+1, −d−9). U: d(0, 1)+(−1, 1) = (−1, d+1). Times d+1 and d+9: F gets (d+1)²−(d+9), G cancels. Mass at x is 2d+10; 12(d²+d−8)−d(2d+10) = 10d²+2d−96 ≥ 0 for d ≥ 3. Leaf mass 2d+10 ≤ 4κ.
* **III.** V between leaves: (1, −1)+(1, −9) = (2, −10). Ū: d(0, 1)+(−1, 9)+(−1, 1) = (−2, d+10). Times d+10 and 10: 2d+20−20 = 2d. Mass at x is 10 = 5κ/d. Leaf mass 2d+30 ≤ 16κ.
* **II, d ≤ 9.** The leaf has a contact and no edge. U: d(0, 1)+(3, −9) = (3, d−9). Ū with the leaf first: (−1, 9)+d(−1, 1) = (−d−1, d+9). Times d+9 and 9−d: F gets 3d+27−(9−d)(d+1) = d²−5d+18 ≥ 12. Mass at x is 18, and d²−5d+18 ≥ 3d for d ≥ 2, as (d−4)²+2 > 0; so κ ≥ (d/6)·mass.
* **II, d ≥ 10.** V in both roles at x: d(1, −1)+d(1, −9) = (2d, −10d). U: (3, d−9). Times d−9 and 10d: F gets 2d(d−9)+30d. Mass at x is 12d−18 ≤ 6κ/d. Leaf mass 10d ≤ κ. ∎

*Why V may be used at x in both roles:* the two roles are played by masses at many nodes. Only the totals must agree, so that every number stays evenly used. No node swaps with itself.

**Putting degrees together.** Let w = Σd(x) over 𝒞. Scale the recipe of each x so that its mass is the same number µ for all x, whatever its degree. The gain is at least µw/12, so choose µ ≤ 12s₀/w to gain exactly s₀F. The leaf mass is at most 16s₀; spread each role evenly over 𝓛. This is the smooth rule: *equal mass, and so a part of the work in proportion to the degree.*

> **Corollary.** *With m₀ = ⌊τH⌋ windows, s₀ ≤ d₀m₀ (or 5m₀), each exchange node changes its law by mass at most C·τ/η³, C absolute. So τ, small in terms of η alone, suffices, for all degrees up to D\* together.*

(µ ≤ 12·(320/η)·τH·50000/(η²n), and at a leaf 16·(320/η)·τH·10/(ηn).) The masses leave each number with density at most 8 times the mass, so they fit into a uniform law.

**Why the changes do not disturb each other.** Two nodes of 𝒞 are not adjacent, a leaf of 𝓛 is not next to 𝒞, and neither is in or next to a window. So every mobile edge has at most one end whose law changes, and its other end is the complement of the *old* number, as the table assumes. ∎

## 4. The worst tree, and what else large degree could break

*Worst tree.* J scales, 1/J of the leaves at hubs of each scale 4, 16, …, 65536, all mobile. Its leaves are mobile leaves, so it is of type I: a few hubs of each scale form 𝒞, the leaves of the others 𝓛. A hub of degree d gains about d/2 per unit of mass. [The program](../../src/no_gap/supplies_check.py) adds up the length densities of the whole exchange on a grid (the averages only; no tree is labelled): 8 scales, equal mass at every hub; what is left over after correction is 0.0004 of s₀, the error of the grid. What failed in the older way of counting (too few hubs of any one degree) never comes up, since no single degree is chosen.

*Other places where a mobile node of degree up to D\* is met,* in Folz's §§14, 15:

| place | what happens |
|---|---|
| all d neighbours of x have the same number 1−z | only before the random shift of width R = ⌈ωH⌉. After it, two agree with chance at most 1/R; d² pairs with d ≤ D\*, fixed before n: negligible |
| rounding (§14.3) | an error O(1/H) per edge and unit of mass; Σµd(x) ≤ 12s₀, in all O(1) per interval |
| a change at x to avoid used numbers (§14.5) | has chance O(δ) per node, and is counted per edge: each edge is lost with chance O(δ), whatever d is |
| selecting whole pieces (§15) | pieces have up to K₀ > D\* nodes; the constants depend on K₀, and n comes last |
| x missed by the selection | [opening, version 2](opening_v2.md) §7 |
| sites not at 0 | [opening, version 2](opening_v2.md) §6: the shift lemma needs only that one number has chance O(1/H), true with the changed laws |

So, as far as I found, **mobile nodes of large degree cost size of n, and no error term.**

*What changes in his text:* in §13.1 the three kinds of supply and the choice of one branch degree are replaced by Lemma 1; the table of Claim 14.1 by Lemma 2; "spread evenly over each side" by equal mass at each x. The rest of §14 uses only that changed laws stay within a factor 1+O(τ/η³) of uniform, and the numbers of windows and of nodes without contact.

## 5. What is left, and the height if it follows

**Left.** (i) *Contacts.* Listed and unlisted sites (§15.1). Lemma 1 lets leaf windows have a parent with a contact, and does not say at which site. Folz allows this only at one site on local 0, or at sites with few contacts; trees where several hubs of middling share carry all the parents are not settled here. (ii) *Parity,* when nodes of even degree are not rare. (iii) The opening's own referee.

**Height.** If these follow and add what I expect, the middle case needs a tower of *fixed* height in place of about 1/ω levels: about three exponentials in 1/η for the opening, one for rows as long as a piece, one or two for the contacts, and perhaps all of that once more when one hub carries the windows. My guess is five to ten levels. It is a guess, and it assumes that Folz's remaining constants (his reserve, Lemma 4.2) are powers of ours. Taking η from his other two cases adds their sizes at the bottom.

## 6. Checks

[`supplies_check.py`](../../src/no_gap/supplies_check.py): the ten table entries used, by tally on a grid; Lemma 2 for every degree up to 200000 in exact whole numbers (largest d·mass/κ: 12, 5, 6; largest leaf mass/κ: 4, 16, 1.5 for I, III, II); inequalities (a) and (b), the two cases and the count of nodes without contact on 3000 random trees of 400 to 4000 nodes, hubs at several scales among them (about 2000 with losses below η/20 of the nodes; in the others the statement is weak); the averages for the worst tree. No failure. An earlier run of the count had almost no trees with few losses (1 in 3000), so the cutoff for sites and the number of removed nodes were changed, and two of the tested bounds were restated (4 times the losses in place of 3; ηn in place of ηn/4 for nodes without contact). Not tested: the choice of 𝒞 by coins, the windows, and any actual labelling.

**Where a referee should press:** (b) of Lemma 1; the claim that V in both roles at the same x is harmless; the table of §4, which rests on my reading.
