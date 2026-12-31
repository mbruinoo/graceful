# Every node of a lobster on every place its side allows, away from the extremes

**What is shown.** Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other (any number of nodes, any order of the pieces hanging on the spine).

> **Theorem 1 (spine nodes).** *Let v be a spine node with at least 73 nodes of the tree before it and at least 73 after it along the spine (v and what hangs at v not counted), neither part stiff (§2). Let R be the number of nodes with v's colour. Then for every t with 71 ≤ t ≤ R − 1 − 71 some [α-labelling](../../GLOSSARY.md#alpha-labelling) puts v on place t.*
>
> **Theorem 2 (every node).** *Let v be any node, on the spine or not, with at least 1,200 nodes before and after its letter in the same sense, neither part stiff. Then the same holds for 1,800 ≤ t ≤ R − 1 − 1,800.*

So the places that are missing number at most 142 (spine nodes) or 3,600 (other nodes), **however large the tree is**.

**Status: Conjecture, with the argument** (one writer, not refereed). By hand, from [Statement D](lobster_deg3_27dec.md) (**Proved**, computer-assisted): all of Theorem 1, and Theorem 2 except Lemma W, a finite table of 1,020 small labellings.

**Why it matters.** Statement D controls the two *ends* of the spine. With Theorem 1 an *inner* spine node becomes a joint (§6): *a lobster A as above, joined by an edge at v to any node of any graceful tree B with 143 ≤ |B| ≤ R − 71, gives a graceful tree.* So a smallest tree that is not graceful has no edge that cuts off such an A with such a B left.

**Answer to the brief's question.** The end places 5 to 22 that no statement covers are **not** an obstacle. The cuts can always be made so that each long piece has one end on a place from 1 to 6 (or 0) and the other wherever it is needed. The wishes carried do not grow with n.

**Not reached:** v within 71 (1,800) of an extreme place; nodes near the ends of the spine; stiff sides. So the Conjecture of the brief ("from 20 nodes on, every node, every place") stays open.

**Method and prior work.** Cutting a tree into pieces, labelling each alone and stacking the labellings, as for caterpillars in [`inner_25dec.md`](inner_25dec.md); the joining rule is Kotzig 1973, Lemma 5. Nothing of this kind for lobsters is recorded in [our literature notes](../literature_inner_25dec.md) (§13); I made no new search. Luiz, Campos and Richter 2019 is unread.

![a lobster of 24 nodes cut into three pieces, each labelled alone](../../figures/lobster_every_node.png)

*One step (tool B, §3) on a small lobster. The orange piece has the outermost numbers and pushes v up by 3; v is number 3 inside the green piece; so v gets 6. Drawn by [`lobster_every_node.py`](../../src/figs/lobster_every_node.py), which tests the labelling.*

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | the spine read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2), 2 = with a leg of 2 nodes (3), 3 = with a node that carries two leaves (4) | 3 1 0: 7 nodes |
| class D | words over 0, 1, 2, 3 without 0 0 0 | 3 1 0 0 2 |
| side, place, depth | the two colour classes; place = position 0, 1, 2, … on the own side; depth = size of the side − 1 − place | side of 5 nodes: place 1 is depth 3 |
| α-labelling | places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1, and b on 0 |
| turn inside out | replace every place by the depth; an α-labelling stays one | |
| R, O | v's side, the other side. Z_R, Z_O = number of nodes of a piece Z on them | |
| v̂; X̂, Ŷ | the letter that contains v; the parts of the word before and after it | 3 1 **1** 2 1 1: X̂ = 3 1, Ŷ = 2 1 1 |
| r, o | nodes of v̂ on R and on O; r + o ≤ 4 | spine node of a 3: r = 3, o = 1 |
| piece; joint; outer end | a stretch of the word labelled alone; an end of it at a cut; an end that is an end of the whole word | |
| known node; excluded | the count mod 2 of D, §2: node whose place is asked for or forced; pair of end places that the count forbids | |
| tied; turns, stiff, free | §2 | |
| good, bad cut | §2, Cut lemma | |

**What D gives.** *A piece with at least 26 nodes can have its two spine ends on places p and q (different, if on one side) whenever the smaller is at most 4 and, if it is 0, the larger is at least 5, unless the count excludes the pair. The same for depths.* (26 nodes: then the two exceptions of D, with 22 and 25 nodes, are out.) Such a piece has at least 7 letters, and at least 8 nodes on a side that has a spine end on it (D, §1). So places and depths 1 to 6 are never extreme there.

**How large the other side is.** (∗) *In a stretch of consecutive letters with R nodes on one side and O on the other, R ≤ 2O + 1 and O ≤ 2R + 1.* *Proof.* A letter with its spine node on R adds 1, −1, 0, 1 to R − 2O for the letters 0, 1, 2, 3; one with its spine node on O adds −2, −1, −3, −5. They alternate. ∎ So m nodes in a stretch give at least (m − 1)/3 on each side.

**Stacking Lemma** ([`inner_25dec.md`](inner_25dec.md) §2). *Label the pieces alone and stack them: the lowest piece takes the lowest places of both sides, the next piece the next ones, and so on. Give the cut edges different levels. An edge with ends in the a-th and b-th piece from below, a < b, may have level i, a ≤ i < b, if, with s the side of its end in the lower piece,*

> depth of the lower end + (nodes on s in the pieces a+1, …, i) = place of the upper end + (nodes on the other side in the pieces i+1, …, b−1).

*Then the whole is an α-labelling.*

## 1. The idea

A chosen node inside a long tree looked like a new problem. But cut the spine just beside a spine node v, and v is the **end** of a long piece. D puts it there on any place, as long as the other end asks for little. The other end is an end of the whole tree, and there nothing is asked. What is left is to choose the cuts so that the edges between the pieces fit and the count mod 2 agrees.

## 2. The count mod 2

D, §2: in an α-labelling with sides of A and C nodes the places of all nodes with exactly 2 neighbours (*two-nodes*) add up to (A − 1)(C − 1) mod 2. A pair of end places is *excluded* if on each side either all two-nodes or all odd nodes (1 or 3 neighbours) are known, and the sum comes out wrong. Known are the two spine ends and, if an end is a leaf on an extreme place, up to two more spine nodes next to it.

Read a piece from its joint; let its other end be the *far end*, on a place that is not extreme. Put k₀ = 1 if the joint is not on an extreme place, k₀ = 3 if it is. All nodes of the letters k₀ + 1, …, last but one are unknown; I call these the middle letters. The piece is

* **tied, kind I**, if all middle letters are 1 or 3;
* **tied, kind II**, if the middle letters are 0 and 2 in turn.

**Rule 1.** *A piece that is not tied is never excluded.* *Proof.* A letter brings to its own side c and to the other side: 0: a two-node; nothing. 1: an odd node; an odd node. 2: odd nodes; a two-node. 3: odd nodes; an odd node. An excluded piece has no side with unknown nodes of both kinds. If a middle letter is 1 or 3, both sides have unknown odd nodes, so no middle letter is 0 or 2. If all are 0 or 2, two neighbours 0 0 would give two-nodes on both sides, and with the next middle letter (a 2, as 0 0 0 is not allowed; there are at least three middle letters) both kinds on one side; 2 2 gives both kinds on one side at once. ∎

**Rule 2 (the last letter of a tied piece).** Moving the far end by one place does the following.

| kind | last letter | | why |
|---|---|---|---|
| I | 1 or 3 | **turns**: of two neighbouring places at most one is excluded | the end is a two-node; its place is in the sum |
| I | 0 | **stiff**: both or none | the end is a leaf; no other two-node is added |
| I | 2 | **free**: never excluded | the middle of the leg is an unknown two-node |
| II, after a 2 | 0 | turns | the end is an odd node on the side counted by its odd nodes |
| II, after a 2 | 1 | stiff | the end is a two-node on that side; the leaf is on the other |
| II, after a 2 | 2, 3 | free | an unknown odd node on that side |
| II, after a 0 | 2 | turns | the end is a two-node on the side counted by its two-nodes |
| II, after a 0 | 0 | stiff | the end is a leaf on that side |
| II, after a 0 | 1, 3 | free | an unknown odd node on the other side |

*Proof of the "why".* Kind I: both sides have unknown odd nodes, so all two-nodes must be known, and their places are summed. Kind II: let c be the side of the middle 0s. On c the middle gives two-nodes only (the 0s, and the middles of the legs), so the odd nodes of c must be known, and the sum is A(A − 1)/2 minus their places. On the other side the middle gives odd nodes only, so the two-nodes there must be known. After a 2 the last spine node is on c, after a 0 on the other side. An end 0 is a leaf; in 1, 2, 3 it is a two-node; the rest of the last letter is unknown. ∎

If the joint is not extreme, the same table holds for the joint, read the other way.

**Rule 3.** *A piece of kind I that is stiff at both ends, with no extreme place, is never excluded.* It is 0 … 0 with 1s and 3s between; all nodes are odd, the sum over the two-nodes is 0. The first spine side A and the other C get an odd number from each middle letter. With m middle letters: m odd: both ends on one side, A ≡ m + 2, C ≡ m, both odd. m even: A ≡ C ≡ m + 1, both odd. So (A − 1)(C − 1) is even. ∎ (Kind II can be excluded while stiff at both ends: 0 0 2 0 2 … 2 0 0.)

**Stiff side.** Read one of the two parts X̂, Ŷ of the word outward from v̂. Leave out the first 3 letters (Theorem 1) or 23 letters (Theorem 2). *The side is **stiff** if the rest, without the last letter, is of kind I and the last letter is 0; or of kind II and the last two letters are 2 1 or 0 0.* Example: 1 3 1 1 3 … 1 0. All other sides are allowed: any side with both sorts of letters in it, and also 1 3 1 1 3 … 1 1. (At a stiff side the parity of t itself is tied in the tools below. Those trees need another idea.)

**Free outer ends.** *Let a piece hold an outer end of a side that is not stiff, and be tied from its joint outward with its middle letters reaching into the rest above; or be untied. Then every joint place p that is allowed by its size can be asked:* take the outer end on 1 or 2 if p ≥ 5, on 5 or 6 if p ≤ 4. D covers both, and one of the two is not excluded, since the last letter is not stiff. The same by depth.

**Cut lemma.** *Let a side that is not stiff be written, outward from v̂, as (letters left out) M Y, where M may begin at any of several given letters inside the part that is left out, and its first spine node is on a place that is asked. Consider the cuts M | Y at every second letter (so M's last spine node is always on the same side), all of them beyond the part left out. Let M's last spine node be asked at depth δ or δ + 1, and Y's first at place δ + u or δ + u + 1 with u ≥ 4, not extreme. Call a cut good if one of the two values, with a suitable outer end, is excluded neither for M nor for Y. Then at most three cuts are bad, and these three do not depend on where M begins or on the values asked.*

*Proof.* Number the letters of the side; let e be the last one. Let h be the number of letters left out. Cut after letter k.

*Y alone.* If Y is untied, or tied with a last letter that is not stiff, then for each of the two values a suitable outer end exists (above). So a cut can only be bad if (1) M is tied, or (2) M is untied, and then neither value of δ matters to M.

*(2) M untied.* Bad only if Y is excluded for both values. So Y is tied, stiff at e, and stiff at the joint too. By Rule 3 it is of kind II: Y begins 1 2 0 2 … or 0 0 2 0 …. For another cut k′ > k of the same parity Y′ begins with 0 before a 2 or 2 before a 0, which turns. For k′ < k its middle letters contain the 1 next to 0s and 2s, or 0 0. So it is untied. Hence there is **at most one** such cut.

*(1) M tied, cut bad.* Let K be the first letter after h that breaks the pattern of the letters h + 1, h + 2, … (all 1 or 3; or 0, 2 in turn), or K = e if none does before e. M tied means k − 1 < K, so k ≤ K. I show k ≥ K − 2. Suppose k ≤ K − 3. Then letter k, M's last, continues the pattern, so it turns (kind I: 1 or 3; kind II: 0 after 2, or 2 after 0), and one of the two values of δ suits M. For the cut to be bad, Y must be excluded for it whatever the outer end is, so Y is tied and stiff at e. Its middle letters begin at k + 2 ≤ K − 1, inside the pattern. A letter is in {1, 3} or in {0, 2}, not both, so Y has the kind of the pattern; the letters h + 1, …, e − 1 are all of this kind, and e is stiff. Then the side is stiff, against the hypothesis. So k is one of K − 2, K − 1, K, and by parity at most **two** cuts are possible; K does not depend on the beginning of M. ∎

*(The pattern needs a letter to define it: the letters h + 1 and h + 2 lie before every cut considered.)* In Theorem 1, M begins at letter 1, h = 3; there "tied" gives the pattern already from letter 2.

## 3. Theorem 1

If v is the first or last spine node, D says it at once. Otherwise both parts have at least 73 nodes, so by (∗) at least 24 on R and 24 on O. Turn inside out so that t ≤ (R − 1)/2; still t ≥ 71. Read the word backwards if needed so that Ŷ_R ≥ X̂_R. Then (v̂Ŷ)_R ≥ (R + r)/2 > t.

**Tool A: two pieces, v̂Ŷ below X̂.** v is the first spine node of v̂Ŷ, on place t, so at depth δ = (v̂Ŷ)_R − 1 − t ≥ 0. The last spine node of X̂ is on O. The Stacking Lemma asks: X̂'s last on place δ. This is possible if

> δ ≤ X̂_O − 1.

Both outer ends are free, both pieces have at least 73 nodes, t ≥ 5; so D labels both. ∎ for this case.

**Tool B: three pieces, when A fails.** So X̂_O ≤ (v̂Ŷ)_R − 1 − t. Cut Ŷ = M Y with M's last spine node on O. Stack **M, X̂v̂, Y** from low to high.

| edge | level | equation |
|---|---|---|
| v – M | 1 | M's first (on O) at depth c, where c = place of v in X̂v̂ |
| M – Y | 2 | M's last (on O) at depth δ; Y's first on place δ + (X̂v̂)_O |

v is on place **t = M_R + c**. Take δ ∈ {1, 2} and c between 7 and 22.

*A cut exists.* From one cut with M's last on O to the next, M_R grows by a letter on R (1 to 3 nodes) and one on O (0 or 1): by 1 to 4. So M_R = t − c has solutions for at least four consecutive such cuts with 7 ≤ c ≤ 22. By the Cut lemma one of them is good.

*Sizes.*
* X̂v̂: c ≤ 22 ≤ (X̂v̂)_R − 2, since X̂_R ≥ 24.
* M: M_R ≥ 71 − 22 = 49, and M_O ≥ (t − c − 1)/2 ≥ c + 2 because t ≥ 71 ≥ 3c + 5. So depth c exists and is not extreme.
* Y: Y_R = Ŷ_R − M_R = (v̂Ŷ)_R − r − t + c ≥ X̂_O + 1 − r + c. We need δ + (X̂v̂)_O ≤ Y_R − 2, that is c ≥ r + o + δ + 1. As r + o ≤ 4 and δ ≤ 2, c ≥ 7 is enough. In particular Y_R ≥ 27: the cut lies inside Ŷ.
* All pieces have at least 26 nodes.

*Pairs.* M is asked for the depths c ≥ 7 and δ ∈ {1, 2}; X̂v̂ for the place c and a free outer end; Y for a place ≥ 25 and a free outer end. All are pairs of D. The Cut lemma chose δ so that nothing is excluded. ∎

## 4. Lemma W: a short piece round a node that is not on the spine

A leaf or a node of a leg is never the end of a piece of the spine. So put a short piece B round it, labelled by itself.

**Lemma W (computed).** *Let v be a node off the spine, in a letter with enough letters on both sides. For each of the types 0 and 1 there are four consecutive integers κ between −7 and 5, and for each a piece B round v̂ with at most 18 nodes outside v̂ and an α-labelling of B, such that*
* *the first spine node of B is on a place (type 0), or at a depth (type 1), from 0 to 8; the last one is on a place from 0 to 8;*
* *with c the place of v in B, and g, h the numbers of nodes of B on R before and after v̂: κ = c − g − h (type 0), κ = c − h (type 1).*

*Proof.* A list of 1,020 labellings ([`lemmaW.txt`](check_lobster_every/lemmaW.txt)), each tested from the definition; then the letters round v̂ are read outward in all ways until four consecutive κ are there: 736 readings, 0 open. Two programs: `shift.cpp` finds them, `checkW.py` tests them without any search. ∎

B with v̂ has at most 22 nodes, so by (∗) at most 15 on a side, and at most 12 on a side outside v̂.

## 5. Theorem 2

For a spine node with 1,800 ≤ t ≤ R − 1 − 1,800 use Theorem 1. (Its sides are not stiff either: leaving out fewer letters makes fewer sides stiff.) Let v be off the spine. Both parts have at least 1,200 nodes, so at least 400 on R and on O. As before t ≤ (R − 1)/2, Ŷ_R ≥ X̂_R, and now t ≥ 1,800.

Write w = X1 X2 B M Y. Let ρ_X be the number of nodes on R between v̂ and the cut X1 | X2, and ρ_M that between v̂ and the cut M | Y. **M's last spine node is always on O**, so Y's first is on R. Let α, β be the measures of B's first and last spine node as in Lemma W.

| | low to high | t | X2's last | X2's first | X1's last | M's first | Y's first on place |
|---|---|---|---|---|---|---|---|
| **b** | M X2 B Y X1 | ρ_M + ρ_X + κ | depth α | depth P | place P + B_q + Y_q | depth β + X2_s | δ + (B + X2)_O |
| **a** | M X2 B X1 Y | ρ_M + ρ_X + κ | depth α | depth P | place P + B_q | depth β + X2_s | δ + (B + X2 + X1)_O |
| **G** | X1 M B X2 Y | X̂_R − ρ_X + ρ_M + κ | place α | place P | depth P + (M + B)_q | depth β | δ + (B + X2)_O |

Here q = side of X2's first spine node, s = side of B's last; δ ∈ {1, 2} is the depth of M's last (in row G, δ ∈ {5, 6} if β ≤ 4); P ∈ {5, 6} if α ≤ 4 and P ∈ {1, 2} if α ≥ 5. Type 0 for a and b, type 1 for G. Levels of the cut edges from left to right: b: 4, 2, 1, 3; a: 3, 2, 1, 4; G: 1, 3, 2, 4. The table is the Stacking Lemma for them.

**Which row.** Put N₁ = Ŷ_R − t.

| | when | ρ_X between | X2's outermost spine node |
|---|---|---|---|
| **G** | N₁ < 157 | 200 and 251 | on O |
| **b** | N₁ ≥ 157, X̂_O ≥ N₁ + 271 | 30 and 81 | on R |
| **a** | N₁ ≥ 157, X̂_O < N₁ + 271 | 296 and 347 | on R (or always on O) |

**Choosing the cuts.** Left cuts of one parity change ρ_X by 1 to 4. Divide the 52 values of ρ_X into seven groups of four, u, …, u + 3 with u in steps of 8. Each group contains a left cut. By the Cut lemma, applied to X̂ with M = X2, Y = X1, at most three are bad, so at least four are good. Any two of them differ by at least 5. For each of these, t − (known) − κ runs through four consecutive values as κ does, and ρ_M grows by 1 to 4 from one right cut to the next. So some right cut fits with some κ. The κ differ by at most 3 and the ρ_X by at least 5, so different left cuts get different right cuts. At most three right cuts are bad. So one of the four pairs is good at both ends. ∎ for the choice.

*The part left out in the Cut lemma.* B and three more letters use at most 18 + 12 = 30 nodes beyond v̂. A letter that is not completely inside these 30 nodes is preceded by at most 23 letters, since three letters have at least 4 nodes (30 = 2 + 7 · 4). A cut with ρ ≥ 30 has at least 44 nodes before it, so at least 14 beyond the 30, so at least three letters. So with h = the number of letters that lie completely in the first 30 nodes, h ≤ 23, all windows B and both values of k₀ are covered, and the letters h + 1, h + 2 lie before every cut. A side that is stiff after leaving out h letters is stiff after leaving out 23. On the right ρ_M ≥ 39 in all rows (below).

**Sizes.** Used: B_side ≤ 15; the nodes of a stretch on O are at most 2ρ + 1. The part of B left of v̂ lies in the stretch of ρ_X, the part right of v̂ in that of ρ_M.

*All rows.* X2 has at least 30 − 12 = 18 nodes on R, so at least 9 on O: the depths up to 8 and P exist, and X2 has at least 27 nodes.

*b.* In this row O has at most 2ρ_X nodes in the stretch, as X2's outermost spine node is on R.
* X1's last is on O. X1_O ≥ X̂_O − 2ρ_X, and Y_R = Ŷ_R − ρ_M = N₁ + ρ_X + κ ≤ N₁ + ρ_X + 5. We need X1_O ≥ 6 + 15 + Y_R + 2. This follows from X̂_O ≥ N₁ + 3 · 81 + 28 = N₁ + 271.
* Y: need Y_R ≥ 2 + (2ρ_X + 15) + 2. As Y_R ≥ N₁ + ρ_X − 7, it is enough that N₁ ≥ ρ_X + 26; and 157 ≥ 107.
* M: the depth asked is at most 8 + 162 = 170. ρ_M = t − ρ_X − κ ≥ 1,800 − 86, so M has at least (1,714 − 1)/2 − 12 > 800 nodes on each side.

*a.*
* X1: X̂ has at least 1,200 nodes, the stretch of ρ_X at most 3 · 347 + 1 = 1,042; so X1 has at least 158 nodes, at least 52 on each side. Needed: 6 + 15 + 2 = 23.
* Y: need Y_R ≥ 2 + (X̂_O + 15) + 2. Y_R ≥ N₁ + 296 − 7 = N₁ + 289 and X̂_O ≤ N₁ + 270. Exactly enough.
* M: the depth asked is at most 8 + 2 · 347 + 1 = 703. M has on each side at least (ρ_M − 1)/2 − 12 nodes. ρ_M ≥ 1,800 − 352 = 1,448 gives 711.5, so 712. Needed: 705.

*G.* From t ≤ (R − 1)/2 and N₁ ≤ 156: 2t ≤ X̂_R + Ŷ_R + 2 = X̂_R + t + N₁ + 2, so t ≤ X̂_R + 158. Also t = Ŷ_R − N₁ ≥ X̂_R − 156. So ρ_M = t − X̂_R + ρ_X − κ lies between 39 and 416.
* X1's last is on R; needed X1_R ≥ 6 + (2 · 416 + 1 + 15) + 2 = 856. X1_R ≥ X̂_R − 251 ≥ t − 409 ≥ 1,391.
* M: at least 39 − 12 = 27 nodes on R, 13 on O; the depth β ≤ 8 exists.
* Y: needed Y_R ≥ 2 + (2 · 251 + 1 + 15) + 2 = 522. Y_R ≥ Ŷ_R − 416, and Ŷ_R ≥ (R − r)/2 ≥ t − 1.

**Pairs.** X2: one of the two ends is at 0 to 4 and the other at 5 or 6, or one at 5 to 8 and the other at 1 or 2: a pair of D. M in rows a, b: X2 has at least 9 nodes on each side, so M's first is at depth ≥ 9 and the last at 1 or 2. M in row G: β may be at most 4, and then the last must be at 5 or 6: **in row G, δ ∈ {5, 6} if β ≤ 4.** This adds 4 to what Y needs there, and there is room. X1 and Y have free outer ends, and at the joints places (or depths) of at least 5 or as in X2. ∎

## 6. What it gives: inner nodes as joints

**Joining rule** ([`new_trees_B_26dec.md`](new_trees_B_26dec.md) Lemma 1; Kotzig 1973; Chen, Lu and Yeh 1997). *If A has an α-labelling with x at depth d and B a graceful labelling with y at distance d from an end (y's number is d or |B| − 1 − d), then A and B joined by the edge xy form a graceful tree; if B's labelling is an α-labelling with y on place d, so does the whole have one.*

**Corollary 1.** *Let A and v be as in Theorem 1, B any graceful tree with 143 ≤ |B| ≤ R − 71, and y any node of B. Then A and B joined by the edge vy form a graceful tree.* *Proof.* The larger of y's two distances to the ends is at least (|B| − 1)/2 ≥ 71 and at most |B| − 1 ≤ R − 72. Theorem 1 puts v at this depth. ∎

**Corollary 2.** *Let A, v and A′, v′ be as in Theorem 1, with R, R′ ≥ 143. Then A and A′ joined by the edge vv′ have an α-labelling.* *Proof.* Depth 71 in one, place 71 in the other. ∎ The new tree need not be a lobster: with v and v′ in the middle it has the shape of an H.

With Theorem 2 both hold for **every** node v that it covers, with 1,800 for 71 and 3,601 for 143.

**The smallest joint piece.** Theorem 1 needs 73 nodes before and after v's letter and R ≥ 143, which holds by itself from 428 nodes on (n ≤ 3R + 1). That is enough for Corollary 2. Corollary 1 says something from R = 214 on, so for every A with at least 641 nodes. Theorem 2 needs R ≥ 3,601.

## 7. By hand, by machine, and tests

**By hand, given D:** §2, §3, §5, §6. **Machine only:** Lemma W (1,020 labellings, 736 readings, two programs), and what D itself rests on.

**Tests** (they are not part of the argument), one command: `sh check_lobster_every/run.sh`, about 70 s.

| what | how much | result |
|---|---|---|
| Rules 1 and 2 against the count itself, on whole pieces | 3 runs; about 341,000 tied pieces each, about 62,000 excluded pairs each | 0 wrong |
| Cut lemma | 51,951 sides, 543,612 runs of four neighbouring cuts | at most 2 of four bad |
| Theorem 1, done literally on random words of 170 to 3,000 nodes: every condition, pair and edge sum | 20,003 requests | 0 failed |
| the same with the whole labelling built and tested from the definition, 170 to 400 nodes | 150 requests | 149 right; the builder gave up on 1 |
| Theorem 2, the same, 5,600 to 6,500 nodes | 251 requests (G 25, a 151, b 75) | 0 failed |
| with whole labellings, 5,600 to 6,300 nodes | 12 requests | 12 right |
| below the numbers: 40 nodes on each side of v, 50 ≤ t ≤ R − 51, words of 120 to 600 nodes | 3,001 requests | 0 failed |

The test program always offers M the depths 1, 2 or 5, 6 as in the text. It takes the first cut that works, so it does not test that *seven* groups are needed.

## 8. Dead ends, and what is open

* **Large tables round v.** My first plan was a longer piece round v, with exact tables for all places and parities. It is feasible but heavy (readings stayed open or timed out). It is not needed once a spine node is taken as the end of a long piece.
* **Short middle pieces** with both ends at small depths, cut in a fixed range: some words have none that works. Dropped.
* **Stiff sides.** Example: Ŷ = 1 3 1 1 … 3 0. In tools A and B the parity of t is then tied to the cut. A cut inside a *leg*, or a piece that holds the far end 0 together with its neighbours, may break the tie. Not tried.
* **Places near an extreme.** Tool A works for every t with 0 ≤ (v̂Ŷ)_R − 1 − t ≤ X̂_O − 1, and for the mirror images of this. So for small t only nodes with a rather exact balance between the two sides are left. A finite table might do it. Not tried.
* **Smaller numbers.** The test in the last row suggests that 73 and 71 can be lowered to about 40 and 50 by the same tools with more care.
* Not in Lean. No literature search of my own.
