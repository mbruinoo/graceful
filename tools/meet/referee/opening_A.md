# Referee A on Lemma O (an opening for all degrees), 1 Jan 2027 UTC

**Verdict. Lemma O as a statement about openings: no gap found (§§2 to 7). Fit with Folz §§13.4, 14 to 16: gap. As stated the opening cannot always be completed: in route B it puts the first feeder on the number 1, and there are trees where no graceful labelling has that node on an odd number. I found a start that repairs this, and four smaller changes that the fit needs. All are argued below in outline only, so the joined statement is not established; the constants still run in one direction.**

Text: [`opening_all_degrees.md`](../../../notes/opening_all_degrees.md). Source read: F. Folz, [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§2, 4, 13 to 16 (none of his code run, nothing copied). Programs: [`work_opening_A/`](work_opening_A/). One AI reader. Because every failure in step 1 had a repair, I went on to steps 2 and 3.

## 1. Does it fit?

Letters: Q = number of offers, M = N−S, ω = Folz's small budget for sites, D₂* = the degree above which a node must be a site (§1.3).

| # | used by Folz | where | does Lemma O give it? |
|---|---|---|---|
| 1 | both ends filled, places below S paid, no longer length left | 13.2, 14.5, 16 | yes, (1) and (2); nothing at or above S is paid, which is better than his |
| 2 | other used lengths: few | 14.5, 15.3 | yes: fewer than the number of sites, all below S |
| 3 | few inner numbers | 14.5, 15.3 | yes. Only strips next to the two ends are used: a length M−j, j < r, has both ends there, and the range [0.4j, 0.6j] lies in such a strip. **Page §9 item 1 is settled** |
| 4 | ≥ cQ offers for each of the next Q/100 lengths, different numbers | 15.3 list 1, 16 | yes, (4) |
| 5 | offers on the left | 13.3 | not needed. The supplied marks cover every number from 1 to M (Lemma 4.2(i)), so route C's offers on the right serve as well |
| 6 | a spare sees only its own neighbour when it is placed | 16 | yes, if two layers round the placed nodes stay unplaced (next line) |
| 7 | those layers are small, and a node in them sees boundedly many placed nodes, bound fixed **before** S/n | 13.4, 14.1, 16 | true (bound g), but needs "S/n as small as we like after g". **Statement must change**, §1.2 |
| 8 | outside the layers, a node sees at most three placed nodes | 16 | **not in route B**, §1.4 |
| 9 | every node of large degree is a site, closed under forcing; a node of linear degree has a *bounded* site number | 13.2, 15.1 | **no**: feeders are numbered first, other hubs are not mentioned. §1.3 |
| 10 | no site is ever added inside a fed component | 13.2, 13.4 | **no**: his are of bounded size, the lemma's are not. §1.3 |
| 11 | site numbers below ω²n | 13.2, 14.2, 14.3 | no, but a weaker bound is enough. §1.5 (page §9 item 2) |
| 12 | local number 0 (left X) is used, by the site that holds a fixed share of the windows if there is one | 14.1, 14.4, 16 | yes in A and B if that node is taken as the single feeder (it has 3S neighbours of the right kind once S/n is small). In C the first later site goes there |
| 13 | **all sites have even numbers** when nodes of even degree are rare | 13.2, 16 (end) | **no in route B.** §1.1 |

### 1.1 Parity: the opening of route B cannot always be completed

In a graceful labelling the sum of all lengths equals the sum of all numbers, and modulo 2 it is the sum of the numbers at nodes of odd degree. So **the numbers at the nodes of even degree have an even sum.** Folz ends with this; when such nodes are rare he makes them all sites, and his sites are all even (X is 0, 2 or an even multiple).

*The failing trees.* One hub of even degree, about half of all nodes being its leaves; one more edge from it to a large tree in which every node has degree 1 or 3. The hub is the only node of even degree. It is the only busy node, and R = 2, so route B applies and puts it on left 1. Then the sum is 1, and **no graceful labelling extends the opening**, whatever is done later. Small cases agree: in 6 such trees of 7 to 13 nodes, every search for the hub on an odd number fails ([`parity_hub.py`](work_opening_A/parity_hub.py)).

*Repair (own lead).* When nodes of even degree are rare, take q₁…q₅ without them. Then q₂ and q₄ have degree at least 3, and all five nodes can be placed:

> **q₁ = left 3, q₂ = right 0, q₃ = left 0, q₄ = right 1, q₅ = left 1; first feeder left 2; sites at 2 + multiples of Λ′.**

Places 3, 0, 1, 2 are paid, X = 2, Y = S−2, and the feeder pays place 4 at right 2. The node at right 1 still has a third neighbour, so it is v₀ as before. All sites are even. §5 then goes through with p(y) larger by 1. Checked from the definition on numbers by my own program, [`routes.py`](work_opening_A/routes.py), 4 runs at S = 10⁶ with small constants.

The third neighbour is needed: with pieces that are paths of at most 5 nodes, a search in which every branch dies finds no start for a feeder at 2, 3, 4, 5, 6 or 8 ([`even_start.py`](work_opening_A/even_start.py); with the odd degrees, [`even_start_odd.py`](work_opening_A/even_start_odd.py)). When nodes of even degree are not rare, or the windows are paths, Folz fixes the parity with a saved node and the page's start may stay. Routes A and C: sites even (take t even in C).

### 1.2 S/n must be free

Folz fixes S/n after the bound for the layers. The lemma says only "there is α". The proofs give more: **for every sufficiently small α there is such an opening with S between αn/2 and αn** (A and B: S is any small share; C: t is free). g, L, q do not depend on α. Say so in the lemma. Gap in the statement, not in the proof.

### 1.3 The other sites

After the lemma Folz still needs as sites: every node of degree above some D₂*, the forced ones, and the cuts that make the rest bounded.

* *Order.* If these come after the feeders, a hub with n/10 leaves gets a number of size up to a fixed share of S, and §15.1 (number and length of a contact differ by a bounded amount) fails. **Repair:** insert alternately, one feeder, one hub in decreasing degree. The r-th feeder then has at most 4(r−1) earlier sites, so p_r ≤ 20(r−1)Λ′ (plus the offset). Every count in §§5, 6 has room for this factor 2. A node of degree λn has a number at most about 40Λ′/λ.
* *Busy is not the same as site.* If all busy nodes were sites, forced nodes near every fragment could spoil them all (example: hubs joined in a row by nodes f, each f with g/2 further neighbours, each of these with many neighbours that carry one leaf). Take D₂* after S/n: then hubs above D₂* force at most 2n/D₂* nodes, whose surroundings (2g⁵ each) are far fewer than S. Busy nodes up to D₂* that are not feeders stay mobile. That is harmless for fed components: these have no edge to them.
* *Cuts.* A cut inside the component of a fed node could force or touch it. **Repair:** feed only nodes whose component has at most K₁ nodes, K₁ fixed after s′ and before α. At most n/K₁ good nodes are lost, and g^(1/3)n/K₁ of R; the margins in §§4, 6 allow it. Cut only pieces larger than K₁. Fragments and start are chosen after the cuts, clear of them.

### 1.4 Regrowing missed pieces in route B

A mobile busy node b′ (degree between 1/α and D₂*) can lie at distance 3 from very many fragment centres. Example: hubs b′, each neighbour t of b′ has one further neighbour z, and z has about 128/η neighbours that carry one leaf each. Then R is small, route B applies, and *every* node of W° is of this kind. The layers round the fragments contain the nodes t. If the piece of b′ is missed by the selection, b′ sees many layer nodes already placed, and list 3 of §15.3 allows three.

**Repair:** before the layers, place those missed nodes that touch two or more layer balls, and close this set under "two neighbours in the set or the layers". They number O(S), since contracting the balls leaves a forest, and each sees at most three placed nodes. Then the layers (each sees at most g), then the rest (a predecessor, a site, one node of the set or layers). The centres should be at distance at least 10, not 4; this changes g^(−5) in the choice of S to about g^(−11). Routes A and C are not affected: in A the whole fed component is clear, in C the paths keep distance from U.

### 1.5 Site numbers above ω²n

In Claim 14.2 a site number a shifts the averaged lengths of its contacts. Let a* be the largest site number. I get, in outline: (i) the total at any one length rises by at most O(a*/H) of its level, far below δ; (ii) among the r longest lengths at most O(min(r, a*)) more are missing, as a contact at a cannot have a length above M−a; (iii) at most O(a*) contacts come out non-positive. Folz compares such absolute errors with δ·(Q/100) only. So **a* ≤ cδQ is enough, c fixed before δ**, in place of ω²n. The same holds for the number of sites and of edges between them.

The page's constants miss this: in B, a*/S is about L/g times a constant and Q/S is 1/(10L). Take g₀ ≥ C·L²/(cδ), and ρ ≥ CΛ′/(cδ) in A. Both come after L and δ, so no circle. The choice of g^(1/3) is not needed for this.

## 2. Is it true?

| step | finding |
|---|---|
| §2, the fact on leaves-only hubs | no gap |
| §3, Count 1 | no gap; also for edges (at most 2\|B\|), which §4 item 2 needs |
| §3, forced: two earlier neighbours, one old, one new; fewer than feeders | no gap |
| §3, 5iΛ′ and its "slack" | no gap; exact count: i used, 4(i−1) repeated lengths, 1 midpoint, so at most 5i−3 |
| §3, p_r | no gap; 10(r−1)Λ′, doubled by §1.3 |
| §3, forced node not in a good component | no gap |
| §4, Count 2 | no gap; I get \|W°\| ≥ 0.94ηn |
| §4, fragments, usable neighbours, feeders | no gap; unusable edges at most 4\|B\|+15S, kept ones have at least 0.45ςn |
| §4, path of 5 | no gap. The ratio 2 is attained in examples; the proof has 0.8 against 0.28 |
| §4, no unwanted edges | no gap |
| §5, start, slots, use of j | no gap as an opening; **gap in the fit** (parity), repaired in §1.1 |
| §5, choice of vᵢ | no gap: at most 7 of 16 or more values forbidden |
| §5, jumps | no gap: excluded at most about 0.021 y/L against 0.25 y/L |
| §5, end and check | no gap. The number of xᵢ among the first r is at most 4r/L+5, not +1; only C changes |
| §6, route A | no gap; what remains of R is 5/512 ηn, more than the 4/512 used |
| §7, paths | no gap; the distance from a to the first branch node above it must be counted among the stretches |
| §7, placement and U(h) ≤ 4h/ℓ | no gap; the count gives 3.8 |
| §7, choice and check | no gap |

Programs: [`tree_counts.py`](work_opening_A/tree_counts.py), 5640 random trees of 20 to 159 nodes (random families, small g): Count 1, the forced nodes, 5i−3, both p_r bounds, the ratio 2; no failure. [`routes.py`](work_opening_A/routes.py): routes B and C rebuilt from the text, constants far below the proof's; no failure. Neither tests the proof's own constants.

## 3. Constants, as a list

η → Folz's supplies and test bounds c → δ → L, Λ′, Λ → g₀ (now also ≥ CL²/(cδ)) → g (one of at most 128/η+1 values) → K → D₂ → ℓ → s′ → K₁ → α → ω → D₂* → ε and Folz's piece size.

**No arrow goes back inside the lemma or in the repairs.** The first arrow assumes that the supplies can be fixed without g. That is use 1 in [no_gap_in_degrees.md](../../../notes/no_gap_in_degrees.md), which Lemma O does not touch; its uses 3 and 4 are also still open.

## 4. What to change on the page

1. Lemma: "for every small enough α"; sites include any further nodes inserted alternately; fed components have at most K₁ nodes; a* ≤ cδQ; sites even when nodes of even degree are rare.
2. Route B: the second start above; centres at distance 10.
3. Write out §§1.4 and 1.5. These two are the least certain parts of this report.

"Every large tree … has an opening" may stand, unrefereed by a second reader. "This replaces the opening's part of the tower" should wait for item 3.
