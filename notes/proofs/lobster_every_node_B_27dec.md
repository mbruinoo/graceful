# Every node of a lobster on every place its side allows, away from the extremes (reader B)

**What is shown.** Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other (any number of nodes, any order of the things hanging on the spine). Colour its nodes in two colours so that every edge joins two colours; R is the number of nodes with the colour of the chosen node v.

> **Theorem 1 (spine nodes).** *Let v be a spine node with at least **50** nodes of the tree before it and at least 50 after it along the spine (v and what hangs at v not counted), neither part stiff (§2). Then for every t with **59** ≤ t ≤ R − 1 − 59 some [α-labelling](../../GLOSSARY.md#alpha-labelling) puts v on place t.*
>
> **Theorem 2 (every node).** *Let v be any node with at least **920** nodes before and after its spine letter in the same sense, neither part stiff (with 23 letters left out, §2). Then the same holds for **1,455** ≤ t ≤ R − 1 − 1,455.*
>
> **Proposition 3 (the exclusion of stiff sides cannot be dropped).** *There are lobsters of arbitrarily large size, with both parts stiff, in which v is a spine node and every α-labelling has place(v) ≡ one fixed parity. So half of the places in the range are impossible.*

So at most 118 places are missing for a spine node and 2,910 for any other node, **however large the tree is**.

**Smallest joint pieces** (§8). A lobster A as in Theorem 1, joined by an edge at v
* to the same kind of lobster A′ at v′: the tree has an α-labelling once R, R′ ≥ **119** (true for every such A from **356** nodes on);
* to **any** node of **any** graceful tree B with 119 ≤ |B| ≤ R − 59: the tree is graceful (B with 119 nodes needs R ≥ 178, true from **533** nodes on).

**Status: Proved** (helm, 28 Dec 2026, ledger row 354), computer-assisted: referee A on the first version, this file with its own check, and [a referee on the new parts](../../tools/meet/referee/lobster_every_node_onB.md) (stands, wording repairs made). What follows was written before that referee read it.

**Status I can defend.**
* The statements of the first writer ([`lobster_every_node_27dec.md`](lobster_every_node_27dec.md): 73 nodes, t from 71; 1,200 nodes, t from 1,800): **proof complete, my check passes.** Referee A passed the argument ([report](../../tools/meet/referee/lobster_every_node_A.md), stands with repairs); this file is the clean proof with the repairs made. Computer-assisted: Statement D and the list of Lemma W.
* The sharper numbers 50, 59, 920, 1,455, Proposition 3 and the "two cuts" form of the Cut lemma are **mine, read by nobody else.** For them I would claim an argument with my check passing, not more. (If the helm wants to enter only what two readers passed, enter the writer's numbers: they follow from the ones here, and also from the older form of the Cut lemma, §3.)

**Method and prior work.** Cutting a tree into pieces, labelling each alone and stacking the labellings, as for caterpillars in [`inner_25dec.md`](inner_25dec.md); the joining rule is Kotzig 1973, Lemma 5 (**Classical**). Nothing of this kind for lobsters is recorded in [our literature notes](../literature_inner_25dec.md) (§13); no new search by me. Of Luiz, Campos and Richter, the 2019 article is unread; their 2017 report places no chosen node.

![a lobster of 24 nodes cut into three pieces, each labelled alone](../../figures/lobster_every_node.png)

*One step of Theorem 1 on a small lobster (the writer's picture, [`lobster_every_node.py`](../../src/figs/lobster_every_node.py)).*

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | the spine read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2), 2 = with a leg of 2 nodes (3), 3 = with a node that carries two leaves (4) | 3 1 0: 7 nodes |
| class D | words over 0, 1, 2, 3 without 0 0 0 | 3 1 0 0 2 |
| side, place, depth | a colour class; place = position 0, 1, 2, … on the own side; depth = size of the side − 1 − place | side of 5 nodes: place 1 is depth 3 |
| α-labelling | places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1, and b on 0 |
| extreme | place 0 or the top place (depth 0) | |
| turn inside out | replace every place by the depth; an α-labelling stays one | |
| v̂; X̂, Ŷ | the letter that contains v; the parts of the word before and after it | 3 1 **1** 2 1 1: X̂ = 3 1, Ŷ = 2 1 1 |
| R, O | v's side, the other side. Z_R, Z_O = number of nodes of a piece Z on them | |
| r, o, m | nodes of v̂ on R and on O; m = r + o ≤ 4 | spine node of a 3: r = 3, o = 1 |
| piece, joint, outer end | a stretch of the word labelled alone; its spine end at a cut; a spine end that is an end of the whole word | |
| known, excluded | §1: nodes whose place is asked or forced; a pair of end places the count mod 2 forbids | |
| pair of D | (p, q), both from the bottom or both from the top: min ≤ 4, and if the min is 0 the max is ≥ 5; different if on one side | (5, 2), not (0, 4) |
| tied; turns, stiff, free; stiff side | §2 | |
| good, bad cut | §3 | |

## 1. What is used

**Statement D** ([`lobster_deg3_27dec.md`](lobster_deg3_27dec.md), **Proved**, computer-assisted). *In a word of class D with n ≥ 26 nodes, the first spine node can be put on place p and the last on q for every pair of D (p, q) that is not excluded.* (26: the two exceptions of D have 22 and 25 nodes.)

**The count.** In every α-labelling with sides of A and C nodes the places of all nodes with 2 neighbours add up to (A − 1)(C − 1) mod 2 (D, §2). *Known* nodes are the two spine ends and, if an end is a leaf on an extreme place, up to two further spine nodes forced by it. A pair is *excluded* if on each side either all two-nodes or all odd nodes (1 or 3 neighbours) are known and the sum comes out wrong.

**How large a side is.** (∗) *In a stretch of consecutive letters with R nodes on one side and O on the other, R ≤ 2O + 1 and O ≤ 2R + 1.* A letter with its spine node on R adds 1, −1, 0, 1 to R − 2O for the letters 0, 1, 2, 3; one with its spine node on O adds −2, −1, −3, −5; they alternate. ∎ So m nodes in a stretch give at least (m − 1)/3 on each side.

**Stacking Lemma** ([`inner_25dec.md`](inner_25dec.md) §2). *Label the pieces alone and stack them: the lowest piece takes the lowest places of both sides, the next piece the next ones, and so on. Give the k − 1 cut edges different levels 1, …, k − 1. An edge with ends in the a-th and b-th piece from below, a < b, may have level i, a ≤ i < b, if, with s the side of its end in the lower piece,*

> depth of the lower end + (nodes on s in the pieces a+1, …, i) = place of the upper end + (nodes on the other side in the pieces i+1, …, b−1).

*Then the whole is an α-labelling.*

## 2. Which pieces the count can touch

Read a piece from its joint; its other spine end is the *far end*, on a place that is not extreme. Put k₀ = 1 if the joint is not on an extreme place, k₀ = 3 if it is. All nodes of the letters k₀ + 1, …, last but one are unknown (*middle letters*). A piece of at least 26 nodes has at least 7 letters, so at least three middle letters. The piece is

* **tied, kind I**, if all middle letters are 1 or 3;
* **tied, kind II**, if the middle letters are 0 and 2 in turn.

**Rule 1.** *A piece that is not tied is never excluded.* A letter brings to its own side c and to the other side: 0: a two-node; nothing. 1: an odd node; an odd node. 2: odd nodes; a two-node. 3: odd nodes; an odd node. An excluded piece has no side with unknown nodes of both kinds. If a middle letter is 1 or 3, both sides have unknown odd nodes, so no middle letter is 0 or 2. If all are 0 or 2: two neighbours 0 0 give two-nodes on both sides, and one of the other middle letters is then a 2 (no 0 0 0), which gives both kinds on its own side; 2 2 gives both kinds on a side at once. ∎

**Rule 2 (one more place at the far end).**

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

**Rule 3.** *A piece of kind I that is stiff at both ends, with no extreme place, is never excluded.* It is 0 … 0 with 1s and 3s between, all other nodes odd, so the sum over the two-nodes is 0. With M middle letters, the side of the first spine node gets an odd number of nodes from each of them, and so does the other. M odd: both ends are on one side, A ≡ M + 2, C ≡ M, both odd. M even: A ≡ C ≡ M + 1, both odd. So (A − 1)(C − 1) is even. ∎

**Stiff side.** Read X̂ or Ŷ outward from v̂. Leave out the first h letters (h = 3 for Theorem 1, 23 for Theorem 2). The side is **stiff** if the rest, without the last letter, is of kind I and the last letter is 0; or of kind II and the last two letters are 2 1 or 0 0. Example: 1 3 1 1 3 … 1 0. A side with both sorts of letters is not stiff, nor is 1 3 1 1 3 … 1 1. A side that is stiff for h = 3 is stiff for h = 23.

**Free outer ends** (repair a). *Let a piece consist of a whole side that is not stiff (h = 3), with or without v̂: it covers the **whole** rest up to the outer end. Then for every joint place p with room on its side there is an outer place:* 1 or 2 if p ≥ 5, 5 or 6 if p ≤ 4. Both choices give pairs of D. If the piece is tied, its middle letters contain all the letters 4, …, last but one of the side, so it has their kind, and the last letter is not stiff; so one of the two places is not excluded. The same by depth. ∎ *This says nothing about a proper part of a side:* such a piece can be stiff at its outer end although the side is not. For those the choice of the outer place is part of the Cut lemma.

## 3. The Cut lemma: at most two cuts are bad

Read a side that is not stiff (h letters left out) as letters 1, …, e outward from v̂. A **cut** k splits it into M (letters up to k, beginning at some letter s of the side or of a short piece before it) and Y (letters k + 1, …, e, at least 26 nodes).

**Hypothesis on M** (repair b): M's middle letters include the letters h + 1 and h + 2 of the side (that is, s + k₀ ≤ h + 1), and k ≥ h + 4.

**Asked.** M's first spine node (the end towards v) on a given place, extreme or not. M's last spine node at depth δ or δ + 1, Y's first on place δ + u or δ + u + 1, all four not extreme (δ ≥ 1, u ≥ 0). Y's outer end on 1 or 2, or on 5 or 6, as above. (Everything may be turned inside out.) The cut is **good** if for one of the two values, with one of the two outer places, neither M nor Y is excluded.

**Cut lemma.** *Among the cuts of one parity at most **two** are bad, and these two do not depend on where M begins or on the places asked.* So of any three cuts of one parity one is good.

*Proof.* Let K be the first letter after h + 1 that breaks the pattern of the letters h + 1, h + 2 (all 1 or 3; or 0 and 2 in turn); K = h + 2 if they have no such pattern, K = e if none breaks it before e. If M is tied its middle contains the letters h + 1, …, k − 1, so k ≤ K.

**(U)** *At most one cut k′ of a given parity has a Y that is tied of kind II and stiff at both ends.* Such a Y begins 1 2 0 2 … or 0 0 2 0 …. For a later cut of the same parity Y begins with 0 before 2 or 2 before 0, which turns at the joint. For an earlier one the letters 1 2 or 0 0 are among the middle letters, next to 0s and 2s; so it is not tied. ∎ The same two sentences show: *if k < k′ (same parity), then Y at k is not tied at all* (its middle contains the letters k′ + 1, k′ + 2, which are 1 2 or 0 0, and letters 0, 2 after them).

**A bad cut with M not tied.** M is never excluded (Rule 1). So Y is excluded for both values and both outer places. A Y that is not tied is never excluded. A far end that turns or is free leaves one outer place. So Y is stiff at the far end, hence excluded for a joint place whatever the outer place is; being excluded for two neighbouring joint places it is stiff at the joint too. By Rule 3 it is of kind II. So k is the cut of (U).

**A bad cut with M tied** has k ≤ K.
* *k ≤ K − 3 is impossible.* Letter k, M's last, continues the pattern, so M turns there: one of its two depths is allowed. For that depth Y is excluded with both outer places, so Y is tied and stiff at e. Its middle letters begin at k + 2 ≤ K − 1, inside the pattern, so Y has the pattern's kind, the two stretches overlap, and all letters h + 1, …, e − 1 are of this kind. With e stiff the side is stiff: not so.
* So k ∈ {K − 2, K − 1, K}. *For k = K − 2 or K − 1* M's last letter still continues the pattern, so M turns, and by the same step Y is tied.

**Counting.** With one parity, the bad cuts with M tied are among {K − 2, K} or equal K − 1; the others are the k′ of (U). It remains to see that K − 2 and a different k′ are not both bad. Y at K − 2 is tied, so by (U) not k′ > K − 2. If k′ < K − 2, then k′ ≤ K − 4, and Y at k′ (kind II) has among its middle letters K − 1 and K, unless K = e: so the pattern is of kind II and letter K does not break it. (If K = e, then K − 2 leaves a Y of two letters, which is not a cut.) So there is no such k′. Hence at most two bad cuts. Every condition used on a cut is a property of the word (K, k′), not of s or of the places asked. ∎

*The older form* ("at most three bad", which referee A passed) is the same proof without the last paragraph: {K − 2, K − 1, K} has at most two of one parity, plus k′. It gives the writer's numbers.

*Tests* (not part of the proof): all sides of 11 and 12 letters, and about 111,000 long sides: never three; exactly two does occur (sides with two regular stretches).

## 4. Theorem 1

v is neither the first nor the last spine node. Both parts have at least 50 nodes, so by (∗) at least 17 on R and 17 on O. Turn inside out so that t ≤ (R − 1)/2; still t ≥ 59. Read the word backwards if needed so that Ŷ_R ≥ X̂_R. Then (v̂Ŷ)_R = r + Ŷ_R ≥ (R + r)/2 > t. Put δ = (v̂Ŷ)_R − 1 − t ≥ 0.

**Tool A, when δ ≤ X̂_O − 1: two pieces, v̂Ŷ below X̂.** v is the first spine node of v̂Ŷ, on place t, so at depth δ. The last spine node of X̂ (the one next to v) is on O. The Stacking Lemma asks: that node on place δ. Both outer ends are free (§2; if a joint is extreme, k₀ = 3 and the middle letters still cover the rest). Both pieces have at least 26 nodes. D labels both. ∎

**Tool B, when X̂_O ≤ δ: three pieces.** Cut Ŷ = M Y with M's last spine node on O. Stack **M, X̂v̂, Y** from low to high. v is place c in X̂v̂, so **t = M_R + c**. Take c ∈ [m + 3, m + 14].

| edge | level | equation |
|---|---|---|
| v – M | 1 | M's first spine node (on O) at depth c |
| M – Y | 2 | M's last (on O) at depth d ∈ {1, 2}; Y's first on place d + (X̂v̂)_O |

*Three cuts exist.* From one such cut to the next, M_R grows by a letter on O (0 or 1) and one on R (1, 2 or 3): by 1 to 4. The first cut has M_R ≤ 1 < t − m − 14, the last has M_R ≥ Ŷ_R − 3 ≥ t − r − 2 ≥ t − m − 3. So the 12 integers from t − m − 14 to t − m − 3 contain M_R for at least three cuts. M then has M_R ≥ t − 18 ≥ 41, many more than the 3 letters left out. **By the Cut lemma one of the three is good.**

*Sizes.* m + 14 = r + o + 14 with o ≤ 1 (of v̂, only the node hanging next to the spine node is on O).
* X̂v̂: c ≤ m + 14 ≤ (X̂v̂)_R − 2 = X̂_R + r − 2, as X̂_R ≥ 17 ≥ o + 16.
* M: M_R = t − c ≥ c + 2, and M_O ≥ (M_R − 1)/2 ≥ c + 2 because t ≥ 3c + 5: this is where **t ≥ 3(m + 14) + 5 = 3m + 47** is used. (3m + 47 ≤ 59.)
* Y: Y_R = Ŷ_R − M_R = (v̂Ŷ)_R − r − t + c ≥ X̂_O + 1 − r + c. Needed: d + (X̂v̂)_O ≤ Y_R − 2 with (X̂v̂)_O = X̂_O + o and d ≤ 2: true since c ≥ m + 3 = r + o + 3. So Y_R ≥ X̂_O + d + o + 2 ≥ 20, Y_O ≥ 10.
* All pieces have at least 26 nodes.

*Pairs.* M: depths (c, d), d ≤ 2 < c: a pair of D. X̂v̂: place c and a free outer place. Y: a place above 5 and an outer place 1 or 2. ∎

In fact the bound is t ≥ 3m + 47: **50** for a bare spine node, 53 with a leaf, 56 with a leg, 59 with a forked node.

## 5. Lemma W: a short piece round a node that is not on the spine

**Lemma W (computed).** *Let v be a node off the spine, in a letter with enough letters on both sides. For each of the types 0 and 1 there are four consecutive integers κ between −7 and 5, and for each a piece B round v̂ with at most 18 nodes outside v̂ and an α-labelling of B, such that*
* *the first spine node of B is on a place (type 0), or at a depth (type 1), from 0 to 8; the last one is on a place from 0 to 8;*
* *with c the place of v in B, and g, h the numbers of nodes of B on R before and after v̂: κ = c − g − h (type 0), κ = c − h (type 1).*

*Proof.* The writer's list of 1,020 labellings ([`lemmaW.txt`](check_lobster_every/lemmaW.txt)). [`lemmaw.py`](check_lobster_every_B/lemmaw.py) tests each from the definition, then reads letters round v̂ outward in all ways until four consecutive κ are there: 736 readings, 0 open. Also checked: no side of a B has more than 15 nodes, or 12 outside v̂. ∎

This stays machine-only. Each labelling can be checked by hand; I found no short rule that replaces the list.

## 6. Theorem 2

A spine node: Theorem 1 (the hypotheses there are weaker). Let v be off the spine. Both parts have at least 920 nodes, so at least 307 on R and on O. As before t ≤ (R − 1)/2, Ŷ_R ≥ X̂_R, and now t ≥ 1,455.

Write w = X1 X2 B M Y, where X1 X2 and M Y are what B leaves of X̂ and of Ŷ. Let ρ_X be the number of nodes on R between v̂ and the cut X1 | X2, and ρ_M that between v̂ and the cut M | Y. M's last spine node is always on O. Let α, β be the measures of B's first and last spine node as in Lemma W.

| | low to high | t | X2's last | X2's first | X1's last | M's first | Y's first on place |
|---|---|---|---|---|---|---|---|
| **b** | M X2 B Y X1 | ρ_M + ρ_X + κ | depth α | depth P | place P + B_q + Y_q | depth β + X2_s | d + (B + X2)_O |
| **a** | M X2 B X1 Y | ρ_M + ρ_X + κ | depth α | depth P | place P + B_q | depth β + X2_s | d + (B + X2 + X1)_O |
| **G** | X1 M B X2 Y | X̂_R − ρ_X + ρ_M + κ | place α | place P | depth P + (M + B)_q | depth β | d + (B + X2)_O |

Here q = side of X2's first spine node, s = side of B's last; d ∈ {1, 2} is the depth of M's last (in row G, d ∈ {5, 6} if β ≤ 4); P ∈ {5, 6} if α ≤ 4 and P ∈ {1, 2} if α ≥ 5. Type 0 for a and b, type 1 for G. Levels of the cut edges from left to right: b: 4, 2, 1, 3; a: 3, 2, 1, 4; G: 1, 3, 2, 4. The table is the Stacking Lemma for them.

**Which row.** Put N = Ŷ_R − t.

| | when | ρ_X in | X2's outer spine node |
|---|---|---|---|
| **G** | N < 91 | [134, 169] | on O |
| **b** | N ≥ 91, X̂_O ≥ N + 223 | [30, 65] | on R |
| **a** | N ≥ 91, X̂_O < N + 223 | [248, 283] | on R |

**Choosing the cuts.** Left cuts of one parity change ρ_X by 1 to 4. The interval of 36 values contains five groups u, …, u + 3 (u in steps of 8); take one left cut in each. By the Cut lemma, applied to X̂ with M = X2, Y = X1, at most two are bad, so at least **three** are good. Any two of them differ by at least 5 in ρ_X. Take the four consecutive κ of Lemma W. For each good left cut, t − (the other terms) − κ runs through four consecutive values, and ρ_M grows by 1 to 4 from one right cut to the next, so some right cut fits with some κ. The κ differ by at most 3, so different left cuts get different right cuts. At most two right cuts are bad. So one of the three pairs is good at both ends. ∎

*The right cut lies where it should.* The value wanted for ρ_M is at least 39 (below), and at most Ŷ_R − 4: in rows a, b it is t − ρ_X − κ = Ŷ_R − (N + ρ_X + κ) with N ≥ 91; in row G it is at most 268 ≤ Ŷ_R − 4.

*The part left out in the Cut lemma.* A side of B̂ has at most 18 nodes outside v̂; with three more letters at most 30 nodes beyond v̂. Let h be the number of letters lying completely in the first 30 nodes: 24 letters have at least 32 nodes (no 0 0 0), so h ≤ 23, and every M begins early enough. A cut with ρ ≥ 30 has at least 44 nodes before it, so at least four letters beyond these h. A side that is stiff after leaving out h letters is stiff after leaving out 23. Both ρ_X and ρ_M are at least 30.

**Sizes.** Used: B_side ≤ 15; the nodes of a stretch on O are at most 2ρ + 1. X2 has at least 30 − 12 = 18 nodes on R, so 9 on O and 27 in all: the depths up to 8 and P exist.

*b.* X2's outer spine node is on R, so the stretch of ρ_X has at most 2ρ_X nodes on O.
* X1 (its last spine node on O): X1_O ≥ X̂_O − 2ρ_X, and Y_R = Ŷ_R − ρ_M = N + ρ_X + κ. Needed: X1_O ≥ 6 + 15 + Y_R + 2. From X̂_O ≥ N + 223 ≥ N + 3ρ_X + 28.
* Y: needed Y_R ≥ 2 + (2ρ_X + 15) + 2. Y_R ≥ N + ρ_X − 7 ≥ 2ρ_X + 19, as N ≥ 91 ≥ ρ_X + 26.
* M: the depth asked is at most 8 + 131; ρ_M ≥ 1,455 − 70, so M has more than 600 nodes on each side.

*a.*
* X1: X̂ has at least 920 nodes, the stretch of ρ_X at most 3 · 283 + 1 = 850; so X1 has at least 70 nodes, at least 23 on each side. Needed: 6 + 15 + 2 = 23.
* Y: needed Y_R ≥ X̂_O + 15 + 4. Y_R ≥ N + 248 − 7 = N + 241 and X̂_O ≤ N + 222.
* M: the depth asked is at most 8 + 2 · 283 + 1 = 575. ρ_M ≥ 1,455 − 283 − 5 = 1,167, and M_R ≥ ρ_M − 12, so M has at least (1,155 − 1)/2 = 577 nodes on each side.

*G.* From t ≤ (R − 1)/2 and N ≤ 90: 2t ≤ X̂_R + Ŷ_R + 2 ≤ X̂_R + t + 92, so t ≤ X̂_R + 92. Also t = Ŷ_R − N ≥ X̂_R − 90. So ρ_M = t − X̂_R + ρ_X − κ lies between 39 and 268.
* X1 (last on R): needed X1_R ≥ 6 + (2 · 268 + 1 + 15) + 2 = 560. X1_R ≥ X̂_R − 169 ≥ t − 261 ≥ 1,194.
* M: at least 27 nodes on R, 13 on O; the depths β ≤ 8 and d ≤ 6 exist.
* Y: needed Y_R ≥ 6 + (2 · 169 + 1 + 15) + 2 = 362. Y_R ≥ Ŷ_R − 268 ≥ t − 269.

**Pairs.** X2: one end at 0 to 4 and the other at 5 or 6, or one at 5 to 8 and the other at 1 or 2: a pair of D, and allowed for the Cut lemma, which puts no condition on X2's place next to B. M in rows a, b: its first spine node is at depth ≥ 9, its last at 1 or 2. M in row G: β may be at most 4, and then d ∈ {5, 6}. The outer ends of X1 and Y, which are **proper parts** of their sides, are on the places the Cut lemma's *good* picks. B carries its labelling from Lemma W. ∎

(In row a the number u of the Cut lemma, B_q, can be smaller than 4; the lemma here asks only u ≥ 0.)

## 7. Stiff sides: the exclusion is needed

**Proposition 3.** *Let α, β be words over 1 and 3, w = 0 α 0 β 0, and v the middle bare spine node. In every α-labelling, place(v) ≡ (A − 1)(C − 1) mod 2.*

*Proof.* Every node other than v has 1 or 3 neighbours, and v has 2. The count of §1 says that the places of the two-nodes add up to (A − 1)(C − 1). ∎

Both parts of w beside v are stiff, and they can be as long as wanted: **Theorem 1 without "not stiff" is false at every size.** The smallest such word inside the other hypotheses (R ≥ 119, so that the range is not empty) that my program found in this family has **191 nodes**: the word 0 (31)^23 0 1^25 0, with R = 119, where place 59 is impossible. The same holds off the spine: in 0 α 2 β 0 the middle of the only leg of 2 nodes is the only two-node, so Theorem 2 needs the exclusion too. Stiff sides of kind II do it as well, for instance 1 2 0 2 … 0 2 **1** 2 0 2 … 0 2 1 around a v with a leaf (ends 2 1 or 0 0 on either side).

**What is open.** If only one side is stiff, or both but the count on the whole tree forbids nothing (it forbids nothing unless each side of the tree has unknown nodes of one kind only), I know no obstruction. A complete search on small lobsters with such sides (to 24 nodes) found a labelling for 786 of 788 places asked, ran out of budget on 2, and proved none impossible. So there the exclusion looks like a limit of the method (**not proved**).

## 8. Joints

**Joining rule** ([`new_trees_B_26dec.md`](new_trees_B_26dec.md) Lemma 1; Kotzig 1973; Chen, Lu and Yeh 1997; **Classical**). *If A has an α-labelling with x at depth d and B a graceful labelling with y's number d or |B| − 1 − d, then A and B joined by the edge xy form a graceful tree; if B's labelling is an α-labelling with y on place d, the whole has one.*

**Corollary 1.** *A and v as in Theorem 1, B any graceful tree with 119 ≤ |B| ≤ R − 59, y any node of B: A and B joined by vy form a graceful tree.* The larger of y's two distances from the ends of the numbering is at least (|B| − 1)/2 ≥ 59 and at most |B| − 1 ≤ R − 60. ∎ (A smaller B also works whenever some graceful labelling gives y a number from 59 to R − 60.)

**Corollary 2.** *A, v and A′, v′ as in Theorem 1 with R, R′ ≥ 119: A and A′ joined by vv′ have an α-labelling.* Depth 59 in one, place 59 in the other. ∎

With Theorem 2 both hold for every node it covers, with 1,455 for 59 and 2,911 for 119 (R ≥ 2,911 holds for every such lobster from 8,732 nodes on).

**Sizes.** R ≥ (n − 1)/3 by (∗), so R ≥ 119 from 356 nodes on and R ≥ 178 from 533 nodes on. Lobsters with many forked nodes on one colour have R = 119 already from fewer than 200 nodes.

## 9. By hand, by machine; what is new; what I did not do

**By hand, given D:** §2, §3, §4, §6, §7, §8. **Machine only:** Lemma W (1,020 labellings, 736 readings) and what D itself rests on.

**Check**, one command: `sh notes/proofs/check_lobster_every_B/run.sh` (about 12 minutes on 4 cores; `LONG=1` adds the Cut lemma on all sides of 12 letters, about 4 minutes more). It passes. [Files](check_lobster_every_B/): my own code, except that the list of Lemma W is the writer's and is tested here from the definition.

| what | how much | result |
|---|---|---|
| Lemma W from the list | 1,020 labellings, 736 readings | 0 open |
| Cut lemma against the count on whole pieces | all sides of 11 letters (3,736,956), of 12 (14,782,206), about 111,000 long ones | never three bad cuts |
| Theorem 1 literally, 50 nodes a side and t from 3m + 47: pieces, sizes, pairs | 20,000 requests, words of 110 to 2,000 nodes | 0 failed |
| the same with the whole labelling built and tested from the definition | 300 requests, 110 to 420 nodes | 300 right |
| Theorem 2 literally, 920 nodes a side, t from 1,455 | 4,000 requests, 4,500 to 6,500 nodes | 0 failed |
| the same with whole labellings | 40 requests (row b 4, a 35, G 1) | 40 right |
| Proposition 3 and §7 | 20,000 words of each family; the search above | as stated |

**New compared with the writer.**
1. Cut lemma: **two** bad cuts at most (was three); no condition u ≥ 4, which row a of Theorem 2 does not always meet.
2. Theorem 1: **50** nodes a side and t from **59** (was 73 and 71); t from 50 for a bare spine node.
3. Theorem 2: **920** and **1,455** (was 1,200 and 1,800); five groups of left cuts for seven, new row limits.
4. Joint pieces: two lobsters from **356** nodes (was 428); any graceful B from **533** (was 641).
5. Stiff sides: **needed** (Proposition 3, a three-line count), where the writer left it open. For one stiff side nothing is decided.

**Not done.** v within 59 (1,455) of an extreme place; nodes within 50 (920) nodes of the ends of the spine. Lean. A literature search. Statement D was used, not re-checked. The programs of the writer and the referee were not run again.
