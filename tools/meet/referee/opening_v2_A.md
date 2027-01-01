# Referee on the opening, version 2 (1 Jan 2027 UTC)

**Verdict. Lemma O2: no gap found. §6 (numbers of the sites): holds, and a\* ≤ c₀δ³Q is enough. §7 (regrowing): holds once two definitions are widened (§2.2, §2.3 below). The list of what is assumed (§8) is not right as it stands: item 3 clashes with the order of the finish, for which I propose a repair, and item 1 leaves out the sites. No constant goes back. After these changes I see nothing against a clean version by reader B. Not Proved.**

Text: [`opening_v2.md`](../../../notes/proofs/opening_v2.md) as of commit a26f6d95. Source read in full for this: F. Folz, [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§2, 4, 13 to 16 (none of his code run, nothing copied). [Referee A](opening_A.md) read afterwards. One AI reader, who takes Folz's §§2, 4 and 14 to 16 as given. Programs: [`work_opening_v2_A/`](work_opening_v2_A/).

## 1. §6: the numbers of the sites

**Is the table complete?** All places where I found the number of a site used:

| Folz | use | in the page? |
|---|---|---|
| 14.1 | bound on numbers; number of sites and of edges between them | yes |
| 14.2, Claim 14.2 | contact at 0 replaced by contact at a | yes |
| 14.4, and the start of 15 | a window parent at the *only* supplier, **local number 0**: length of the contact = its number | not in the table; given by §3, "If one site must be local 0" |
| 14.5 | contacts not positive; both ends in the strips; sites counted among the used numbers there; middle third | yes (the count is item 3) |
| 15.1 | number and length differ by a bounded amount at listed sites | yes. Item 6 suffices: listed sites have degree at least λH, so for n large they lie above D\* |
| 15.2 | the site is found by subtraction | yes |
| 15.3 list 3, 16 | neighbours' numbers within 0.1H of the range; sites spend no middle number | not in the table; clear, as a\* is far below αn |
| 16, counting at the end | **local number 0 is occupied**, so every unused number is in range | **missing.** True in A and B (first feeder). In C it needs at least one site |
| 16, parity | even numbers | yes |

*The missing line in route C.* Lemma O2 allows E to be empty, and then local 0 stays free. In the use made of it E is not empty: a tree without sites is one piece of n > K₀ nodes and must be cut. Add "E is not empty" to the lemma.

**O(a\*/H) or a\*/R?** Both are true upper bounds, and the page's reason for rejecting the first is wrong.

* *a\*/R.* The shift lemma is right, for every law. With at most O(H) contacts and a\* ≤ δR it gives O(δ) at each length. That is all §15 needs, as the page says. This argument needs no fact about the laws, so it is the one to keep.
* *a\*/H.* The page says the trades of §14.2 "give some laws jumps". They do not, inside the range. The numbers t, t/2, 3t/4, t/4 have densities that fall linearly **to 0** at the upper end of their support, and likewise for the mirror images. So each contact law is continuous inside 0…M, and jumps only at 0 and M. There the jump does no harm: near length 0 only an upper bound is wanted, and the top O(R+a) lengths are given up anyway. Hence the change is O((a+R)/H) at each length. [`laws.py`](work_opening_v2_A/laws.py) computes it for all seven laws: at R = a = 200 and H = 200000 the change is 0.003 of the level, where a/R = 1; it grows with a/H, not with a/R.

So referee A's (i) was right, and his weaker condition a\* ≤ cδQ probably suffices. Nothing in the proof depends on this. **Change one paragraph, "Difference from referee A": say that a\*/R is the bound that needs no knowledge of the laws.**

**Is δ³ enough?** Yes. δ² is for the number of sites (ωH must be far below δ·Q/100, and ωH = c₀δ²Q is). The further δ is for a\* ≤ δR. Arithmetic: B needs g ≥ 40500L²/(c₀δ³), the page has 50000; A needs ρ ≥ 750Λ′/(c₀δ³), the page has 1000; C by θ.

The line "equality up to M−5R": right, since a contact at a loses only lengths above M−R−a.

## 2. §7: regrowing

**2.1 Does c(g) depend on α or the opening?** No. It is the joint chance of at most 2g+1 compatible marks. By Folz's Lemma 4.2(i) that depends on the kind of window, on his γ and ξ, and on the number of marks, uniformly in M. Those are fixed with the supplies. So α after c(g) is no circle, *given* supplies fixed before g. (In route C read c(g, ℓ); ℓ also comes before α.)

**2.2 The set D is defined over too few nodes.** "Missed" means a mobile node that the selection fails to place. Other nodes are also unplaced at the finish: the rest of the piece of the saved parity node, and the nodes Folz omits in §13.4. One of them can touch many balls too. *Repair:* let D be the smallest set containing every unplaced node, outside balls, fed components and the saved node, with two neighbours in D or in balls. (a), (b), (c) go through word for word for whole unplaced pieces. Omitted nodes of degree 2 see at most 2 in any case.

**2.3 "So are windows and exchange nodes next to a ball."** If such nodes are left out of the selection one by one, while their neighbours are placed at random, they belong to no step of the table and may see many placed nodes (up to 94 in my random trees). *Repair:* they only lose their special part and stay ordinary mobile nodes.

**2.4 The rest, line by line.**

| | finding |
|---|---|
| balls: no busy node, no site, disjoint, no edge between two, outside neighbours only at unplaced nodes | no gap |
| (a), (b), (c) | no gap. As centres are 10 apart, D can only start from a busy mobile node. A node of D sees at most two placed nodes |
| step 1 | no gap. New numbers are near the ends, new lengths above 0.8M: no middle number, no marked short length is spent |
| step 2 | no gap. Spent before it: only the sites' lengths, fewer than c₀δ²αn, so below c(g)H because α comes after c(g). The page should say this; it says only how many they are |
| step 3 before step 4 | right, and needed with path windows. At most g placed neighbours |
| step 4, remark | no gap. Redone: at most 4E₁(0.2j+2) lost entries over all pairs; earlier repairs of this step cost O(δj+ωH) for *each* pair, so the chosen pair keeps Ω(j). Folz makes one list for every pair, as the remark needs |
| step 5 | no gap. Predecessor, site, one of D or ball. A rich node whose child is a filler in route A sees only filler and feeder |
| step 6 | **gap with assumption 3**, §3 below |

[`finish.py`](work_opening_v2_A/finish.py): 8000 random trees, more than half with D not empty. D saw at most 2 placed neighbours, later missed nodes at most 3. No failure.

## 3. What is assumed (§8): two corrections

**Item 3 (parity).** The page assumes that the saved node's "degree bound comes after δ". But step 6 places this node last, when O(δH) marked numbers and lengths are spent, and its list has c(d)H entries for degree d. **So d must be fixed before δ**, as Folz does. As written this is not a condition on supplies: it contradicts step 6.

*Repair proposed (own lead): two rounds.*
1. Compute all constants as in the even case. They give a θ₁ that depends on η only. If at most θ₁n nodes have even degree, this is the even case.
2. If not, more than θ₁n/2 nodes of even degree have degree at most d = 4/θ₁, since all degrees add to less than 2n. Now choose all constants again, from δ on, with δ small also against c(d). The even case is not needed this time. Sites, balls, fed components and their neighbours of this kind are few once α and θ are small against θ₁, so a saved node clear of them exists.

There is no circle, because the second round never returns to the first. The price is that the chain of constants is run through twice. With this, item 3 is no longer an assumption. It should be written out by reader B and attacked once more.

**Item 1 (supplies).** It asks for a fixed share after removing what lies next to balls and fed components. **It must also name the sites.** Folz uses that the sites below the hubs have small total degree. Here a forced node may have degree up to D\* = 2/θ′, and there may be about θ′n of them, so together they may touch a fixed share of all nodes. Example: hubs joined in a row by nodes f, each f with about 1/θ′ neighbours that carry one leaf each. Every such leaf parent is next to a site. (Folz allows a window parent next to a site of small degree in one of his cases, so this can perhaps be met, but it has to be assumed.)

*A share he also needs, which comes free:* mobile nodes without an edge to a site (§§13.4, 15.1). Each mobile non-leaf lies in a piece of at least 2 nodes, and pieces have together at most (pieces + sites) edges to sites. So at least about ηn/2 mobile nodes have none, less O(θn) and what the opening takes.

Item 2: as stated; not examined further.

## 4. §4.1 steps 2 to 4, §3, start 2

| step | finding |
|---|---|
| order of choices: centres, usable, feeders, hubs, cuts, discard, start | no circle. Usable needs only the nodes of E known at once, not the cuts. Cuts never enter a fed component: it is a whole piece of at most K₁ < K₀ nodes |
| unusable at most ςn/20 | no gap; uses \|B\| ≤ ςn/g, worth adding, since 2n/g would be too weak against s′ |
| at most 27S/g sites | no gap (26S/g+2) |
| discard: each site spoils at most one centre | no gap (4+4 < 10) |
| start q₁…q₅ | no gap: 0.8 against 2·0.14 |
| alternate insertion, 5i−3, p_r ≤ 20(r−1)Λ′, item 6 | no gap; hubs even at most 20jΛ′ |
| forced before its turn; sorting the feeders by number | no gap; sorting only lowers the r-th number |
| no site forced in a fed component | no gap |
| start 2: places 3, 0, 1, 2; then 4 at right 2; q₆ | no gap; every site even |

## 5. The rest

| step | finding |
|---|---|
| Count 1, Count 2 | no gap (I get \|W°\| ≥ 0.94ηn) |
| fresh slots: at most 7 of 16 values forbidden; each v_j used at most twice | no gap |
| jumps; fillers at most p(y)−X | no gap |
| item 4 after the mending, all three routes | no gap. Offers lie at distinct numbers below S/5, so each used number blocks one. In C the sites are on the other side |
| §10, Q ≥ S/(10L) "not confirmed" | no gap: 2S/(15L) less at most S/(1000L)+2 |
| route A: what is left of R₀, k, numbers, fillers | no gap |
| route C: the 64Λ nodes, U(h) ≤ 4h/ℓ (sum 3.73), always a choice (8 against 16), S between αn/2 and αn | no gap |
| parity example | no gap |

[`routes.py`](work_opening_v2_A/routes.py): all routes rebuilt from the text, with L = 64 and the true steps 30L, L/4, ⌊3i/4⌋ (Λ = 4 or 8 in C), 10 runs, S from 2·10⁶ to 6·10⁷. No number used twice, item 4 and U(h) hold. Feeder sizes are far below the proof's; no real tree was used.

**Constants (§8), arrow by arrow:** each uses only earlier ones: g₀ uses L, Λ′, c₀, δ, η; K uses Λ; D₂ uses g, K; ℓ uses K, D₂; s′ uses g, ℓ; K₁ uses s′; α uses all of these, c(g) and c₁; θ uses α, g, Λ′, δ, c₀. g takes one of finitely many values, so "depends on η, δ, c₀ only" is right. ε has two meanings (§4.2 and §8); rename one.

## 6. What to change

1. §6: the paragraph on referee A; two rows (local 0 occupied; the supplier at 0). Lemma: E not empty.
2. §7: D over all unplaced nodes (2.2); windows next to a ball stay ordinary (2.3); one clause in step 2.
3. §8: item 3 replaced by the two rounds; item 1 names the sites.

**What may be claimed if it stands:** *for every η > 0 and every large tree with at least ηn leaves and at least ηn non-leaves there is an opening with the properties 1 to 8 of Lemma O2, whose constants are chosen in one direction and depend on η and the allowed error only; it can take the place of §13.3 in Folz's proof if windows and exchange nodes can be supplied, and contacts split, without a gap in degrees.* It may not be claimed that the tower is removed, nor any explicit size from which all trees are graceful.
