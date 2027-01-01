# Large trees with many leaves and many non-leaves are graceful, with a recipe for "large" (reader B, 1 Jan 2027 UTC)

## 1. In ten minutes

> **Theorem.** *For each 0 < η < 1/2 there is a number N(η), computed from η by the finite table of §9, such that every tree with n ≥ N(η) nodes, at least ηn leaves and at least ηn non-leaves is graceful. N(η) is at most 16 exponentials, one on top of the other, over a fixed power of 1/η.*

Why it matters: that such a size exists is a theorem of F. Folz. In the order of his proof the constants form a tower whose height is itself huge ([map](../cutoff_map.md)). Here the height is 16 for every η. The size is still far beyond any computer check, and trees with few leaves or few non-leaves are not treated here.

**Status.** **Proved (1 Jan 2027).** A complete written argument; no gap found by this writer or by a [fresh reader](../../tools/meet/referee/middle_case_fresh.md) who had read none of it. [First version](middle_case.md), [referee A](../../tools/meet/referee/middle_case_A.md) (M1 to M9, all taken in), this page. All readers are AI; no mathematician has read it. No step is machine-only; the [program](../../tools/meet/referee/check_middle_case_B/) only tests.

**Credit.** The plan and the methods of §§4 to 8 are those of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13 to 16 (read only; nothing run or copied), who takes alternating complementary numbers and pairs at busy nodes from Younso. Ours: the five pieces in the table below, fixed errors in place of limits, and the numbers.

**The plan.** An edge's length is the distance between its two numbers; the longest lengths are the hard ones.

| | what is done | proof | picture |
|---|---|---|---|
| 1 | *Opening.* The S longest lengths are placed first, around a few busy nodes ("sites") with very low numbers. S is a small fixed share of n. H = n−S numbers are left | **Lemma O2**, [opening_B](opening_B.md) §§2 to 6; two additions in §3 here | [opening](../../figures/opening_all_degrees.png) |
| 2 | *Supplies.* A share of the rest is found to have many "windows" (a leaf with its parent, or 4 nodes of degree 2 in a row), and nodes that can trade numbers so that all lengths are used equally often on average | **Lemma 1, Lemma 2, the exchange**, [supplies_B](supplies_B.md) §§2, 3 | [supplies](../../figures/supplies.png) |
| 3 | *Laws.* Each remaining piece of the tree gets random proposals for its numbers, such that each number and each length is wanted at most as often as it is open | §4 here | |
| 4 | *Selection.* Actual proposals without conflict are chosen; all but a small share δ of the nodes are placed | **Lemma Q**, [contacts_B](contacts_B.md) §§2, 3; busy nodes of every share: Lemma C, §5 here; result: §6 here | [contacts](../../figures/contacts.png) |
| 5 | *Finish.* The missing long lengths, then the missing nodes, are placed one by one from lists kept in reserve | §7 here | |
| 6 | *Exact end.* The windows left open absorb all that is left over, every number and length once | **Lemmas R and P**, [reserve_B](reserve_B.md); parity: §8 here | [reserve](../../figures/reserve.png) |

**Is anything still taken from Folz's text without a proof of ours? No.** The statements used are those in bold above, proved on our pages (twice with a number read off the proof: §3, addition 1, and C = 5), and what is proved below. §10 compares the page with his §§13 to 16, step by step.

## 2. Words, and the constants

| word | plain meaning | example |
|---|---|---|
| N; S, M, H | N = n−1, the numbers are 0..N; the S longest lengths are placed first; the free numbers are then 0, …, M (*local* numbers); H = M+1 = n−S | |
| site; contact; mobile | a node placed early on a low local number; an edge from a mobile node to a site; a node that is neither site nor removed | a busy node on 0 |
| removed: ball, fed component | small parts of the tree touched by the opening | |
| piece; regular edge | a component of mobile nodes, at most K₀ nodes; an edge inside a piece or a contact | |
| window; open window | see §1; open: only its *anchor* is placed, the parent, or the pair of end nodes | parent on 50, leaf still missing |
| A, P, D | numbers marked for anchors; numbers, and lengths ≤ 0.8M, marked to be supplied at the end | 50 in A, 70 in P, 20 in D: one window filled |
| load; chance | total weight of the proposals that use a thing; chance that it is open | |
| share; listed | contacts of a site divided by H; share above λ | |
| w(h) | number of neighbours of h that have degree ≤ 320/η and are parents of a leaf | |
| first, new number | before, after the changes of §4.3 | |
| offer, Q | a placed node with a spare neighbour (Lemma O2, item 4); Q the number of offers | |

A **list** is one run of the following line, from left to right. Inputs: η; β for one hub (otherwise β = 1); θ\*, d with a saved node (otherwise θ\* = 1, no d). It is run for each g, route, kind of window and type of exchange: finitely many times.

> (η, β, θ\*, d) → τ → γ, ξ → θ_R, p₁, ρ, e₀ → c(·) → δ → L, Λ′, Λ → g₀ → g → K_path, D₂, ℓ → s′ → K₁, V → q → α → ω → θ → D\*, K₀ → K, ν, e → s, c, c₁, I → λ₀ > … > λ_I → n

The values are in §9. The lists in order:

1. *even, many hubs:* input η; gives **β₁**, the smallest ηλ_I/2000 over its runs.
2. *even, one hub:* inputs η, β₁.
3. Then **θ\*** = the smallest θ of these two lists, **d** = ⌊12/θ\*⌋.
4. *saved node, many hubs:* inputs η, θ\*, d; gives **β₂**, the smallest ηλ_I/2000.
5. *saved node, one hub:* inputs η, θ\*, d, β₂.

Nothing is read off the tree except which of the finitely many runs applies. No list receives anything from a later one.

*Used all the time:* δ ≤ ρ/10⁶, ρ = 10⁻¹⁵⁰θ_R²⁴; ω ≤ c₀δ²·α/10 ≤ δ/40, c₀ = 1/100; ωH ≤ c₀δ²Q (§3).

## 3. The order of the work, and the opening

Let n ≥ N(η), and let T be a tree as in the theorem.

1. **Parity.** If at most θ\*n/3 nodes have even degree: the *even* lists. Otherwise: the *saved node* lists.
2. **Pass.** With β = β₁ or β₂: if w(h) < βn for every h, *many hubs*; otherwise *one hub*, some h with w(h) ≥ βn.
3. **g and route** from the tree ([opening_B](opening_B.md) §3). Now all constants are fixed.
4. **E**, the nodes that must become sites: all of degree above D\* = 6/θ (fewer than θn/3); cuts, so that the pieces between have at most K₀ nodes (at most n/K₀ ≤ θn/3); in the even case all nodes of even degree (at most θ\*n/3 ≤ θn/3). One node if this is empty. So |E| ≤ θn.
5. **Opening:** Lemma O2 with this E; in the one-hub pass h is the only feeder, on local number 0.
6. **Saved node s.** For leaf windows a node of even degree at most d, for path windows a leaf; outside sites, balls and fed components. *It exists:* more than θ\*n/3 nodes have even degree, fewer than 2n/(12/θ\*) = θ\*n/6 of them degree above d, and at most ωH+(V+K₁)S < θ\*n/6 nodes are to be avoided. Windows are chosen outside the piece of s. The laws are computed with this piece present; then it is left out of the selection.

**Addition 1 to Lemma O2: ω before the tree.** Item 5 bounds the sites by c₀δ²Q, and Q is a count in the tree. Put instead

> ω = 0.9c₀δ²qα in routes A (q = 1/10) and B (q = 1/(10L)), ω = c₀δ²qα/2 in route C; R = ⌈ωH⌉.

*Then ωH ≤ c₀δ²Q, there are at most ωH sites, and their local numbers are at most a\* ≤ δωH ≤ δR.* *Proof.* Q ≥ qS, with S = ⌊αn⌋ ≥ 0.9αn in A, B, and S ≥ αn/2 in C; H ≤ n. By the proof of item 5 and n/H ≤ 20/19:

| route | sites at most | compare ωH | largest number | compare δωH |
|---|---|---|---|---|
| A | 15S/ρ_A | ρ_A ≥ 167n/(c₀δ²H) | 75Λ′S/ρ_A | ρ_A ≥ 834Λ′n/(c₀δ³H); it is ≥ 1000Λ′/(c₀δ³) |
| B | 27S/g | g ≥ 300Ln/(c₀δ²H) | 4050LS/g | g ≥ 45000L²n/(c₀δ³H); it is ≥ 50000L²/(c₀δ³) |
| C | 2θn | θ is chosen after ω | 10θnΛ′ | the same |

(ρ_A is the ρ of the opening's §3.) ∎

**Addition 2: the middle is free.**

> **Fact 1.** *Let F be the set of local numbers in 0..M used by the opening. A number in F belongs to a site or is less than S from an end of 0..N. So none lies in the middle third of 0..M, or in [0.45M, 0.55M].*

*Proof.* A placed node that is no site, outside the filled ends, pays a place h < S with its edge: in A and B the spares on left h−u, h−vᵢ or xᵢ ≤ h, and the nodes of the start on left ≤ 3; in C the spares on right h−u. Each such number is below S from its end. Sites have local numbers at most δωH, and S ≤ αn. ∎

*Counts.* By item 3, of the r numbers next to either end F contains |F(r)| ≤ 2δr+2C in all. Here **C = 5 is enough**: in the proof of item 3 the constants are 1+1+1+2 in route B, 2 in A, 3 in C. So |F| ≤ 2δH. The lengths in 1..M used by the opening are those between two sites: at most ωH, all below S. Balls, fed components and the piece of s have at most (V+K₁)S+K₀ ≤ δ²H nodes and (g+1)(V+K₁)S+2K₀ ≤ δ²H edges, by the choice of α. The S filled numbers outside 0..M sit on sites or removed nodes, and the S paid edges are not regular. Hence, with βₑH the number of regular edges,

> **(1)** H−3δH ≤ number of mobile nodes ≤ H, and 1−2δ ≤ βₑ ≤ 1.

*Losses* (sites, and degrees of removed nodes, added) are below ηn/200, and every node of degree above D\* is a site, and no other node has two sites as neighbours. So [Lemma 1](supplies_B.md) applies.

## 4. The laws

Each piece gets proposals of total weight 1, as a random experiment.

### 4.1 Even totals

Take the real numbers z ∈ [0, 1] of [supplies_B](supplies_B.md) §3.1 after the exchange of §3.4 there. It may be used: τ ≤ 10⁻¹²η⁴ gives 8µ ≤ 1 and 128s₀ ≤ |𝓛|, and each node has density within 1±η/100. All numbers together, and with sites at 0 all lengths of regular edges together, have constant density. Put Z = ⌊Hz⌋. Then each y ∈ 0..M is taken by (number of mobile nodes)/H nodes on average, exactly.

Give each length either sign, with weight 1/2. The integer length of an edge differs from H times its real length by less than 1: for z and 1−z it is 2⌊Hz⌋−M = (2Hz−H)+1−2·(a fraction), and the other cases are differences of two fractions.

> **(2)** *For any l whole numbers in a row in −M..M, the expected number of regular edges with signed length among them lies between βₑl/2−3/2 and βₑl/2+1/2.*

*Proof.* The real signed lengths times H have total density exactly βₑ/2 on [−H, H]. Integers in a..b come from reals in (a−1, b+1), of measure l+1; and all reals in (a+1, b−1), of measure at least l−3, give such integers. ∎ Only the total is used, so the degrees of the exchange nodes play no part.

*Shifts.* Take independent whole numbers e₀ and e_v (v mobile), uniform in 0..R. The number of v becomes Z_v+e_v−e₀. An edge between mobile nodes sees e_v−e_u, a contact e_v−e₀: the same symmetric law, independent of the Z's. Given the subtracted number, the chance of a signed length j is (chance of R+1 numbers in a row)/(R+1). Use (2) and fold j and −j: a length j ≥ 1 is taken by at most βₑ+1/(R+1) edges on average, and if j ≤ M−R by at least βₑ−3/(R+1).

*Contacts* keep their sign: the node's number must be above the site's. This lowers only lengths j ≤ R. *Sites at their real numbers:* a site on a moves the interval of R+1 numbers by a; each number has weight at most 2/H, so a length changes by at most 2a/((R+1)H) for each contact, by at most 2δ for all. And 1/(R+1) ≤ ω ≤ δ/40. So:

> **(3)** *Before changes each length 1 ≤ j ≤ M has load at most βₑ+3δ, and at least βₑ−3δ if R < j ≤ M−R. Each number has load at most 1. One node takes a given number with chance ≤ 2/H, one edge a given length with chance ≤ 3/H.*

*The last bound.* Edge between mobile nodes: a signed value has chance at most 1/H before the exchange; the exchanged part has weight at most 1/8 and density at most 2, and an integer comes from a real interval of length 2, so it adds at most 1/(2H); folding doubles. A contact is not folded; its new number can have density up to 4: at most (1+4/8)/H.

### 4.2 Open windows

Use m₀ = ⌊τH⌋ windows, chosen in §5. Window nodes have no exchange: their Z's are independent and uniform. Act only when R/4 ≤ e₀ ≤ 3R/4, an event of chance ϕ > 1/3. Fix such an e₀.

*Each window node has each number t ∈ 0..M with chance at least 1/(4H).* If t+e₀ ≤ M, the values 0..e₀ of e_v serve, otherwise e₀..R. Each time these are more than (R+1)/4 values.

Let w be the signed weight of [Lemma R](reserve_B.md), item 3, and π(z) ≥ (4H)^(−k) the chance of the k numbers z ∈ {0..M}^k of one window. Multiply the weight of z by 1−w(z)/(ϕm₀π(z)). As |w| ≤ γ/M^(k−1), γ = τ/10⁴ and k ≤ 4, the factor differs from 1 by at most 3·4^k·(γ/τ)·1.02 < 1/10. Add the open window with anchor a (for paths the pair (a, a+g_R), g_R the fixed gap of Lemma R) with weight (chance of a ∈ A)/(ϕm₀).

* *Each placed node of the window keeps its law, for each fixed e₀,* since the sums of w over the number at an anchor position are the chances of the marks. So the total is 1 again, and edges from the window to outside keep their laws: the other end is independent given e₀, or a site; no edge joins two windows.
* *Loads.* Sum over m₀ windows and the event of chance ϕ. The load of "a as an anchor" is exactly its chance. The ordinary load of a number falls by the chance that it is in A or in P, of a length by the chance that it is in D.
* *One hub on local 0.* All windows have their parents at h, so an open parent on a has a contact of length a. This length is counted with the anchor. So the ordinary load of the length a falls also by the chance of a ∈ A. As A and D exclude each other for leaves, the chance that a is open falls by the same.
* *Single bounds stay:* single numbers keep their laws. Inside a complete window a length had chance at most 2/H and gets a factor at most 3/2, so 3/H still holds. An open window has each anchor with chance at most ξ/(ϕm₀) ≤ 6ξ/(τH).

### 4.3 Avoiding what is used

Go through the nodes: first the ends of open path windows, then each piece from a root, a parent before its leaf; the inside of open windows is left out. **Change** v if its number is outside 0..M or in F, if its contact is not positive, or if a length to a neighbour already treated, or to its site, is 0 or used by the opening. The new number is uniform on the numbers of the middle third that break none of these rules. If v is the parent of an open window, that window is made complete: its leaf gets a new number by the same rule.

*At most two treated neighbours count, sites included.* A node sees the node before it and at most one site. Only a node next to an end of a path window could see more, and it has degree 2 (Lemma 1, item 1). *Ends of open path windows never change:* they lie in [0.45M, 0.55M] (Fact 1) and have no contact.

*A new number has chance at most 4/H for each value, whatever all first numbers and the earlier new ones are:* the middle third has at least H/3−1 numbers, none in F; two neighbours forbid at most 4(ωH+1); at least H/4 are left.

> **(4)** *Each node is changed with chance at most 5δ. The load of a number grows by at most 40δ, of a length by at most 80δ; loads of anchors only fall.*

*Proof.* Causes at one node: outside 0..M, at most 2R·2/H ≤ 5ω; contact not positive, at most (a\*+1)·2/H ≤ ω; in F, at most 2δH·2/H = 4δ; forbidden length to one neighbour, at most (ωH+1)·3/H ≤ 4ω with first numbers, and at most 2(ωH+1)·4/H ≤ 10ω if the neighbour has a new one. For two neighbours: 4δ+36ω ≤ 5δ in all. Whether v changes is settled before its new number is drawn. So v is changed to a given y with chance at most 5δ·4/H; a leaf can in addition be made new with its parent, 5δ·4/H more. Given length, given edge: charge it to the end that got its new number last. The other end is known, so 2 values serve: at most 2·5δ·2·4/H. Sum over at most H nodes and H edges. ∎

**The factor.** Multiply all weights by 1−200δ. The ordinary load of a number or length was at most 1+83δ−p, where p ≤ 2ξ < 1/2 is the chance that a mark closes it, and (1−200δ)(1+83δ−p) ≤ 1−p. So

> **(5)** *every load is at most the chance that the thing is open.* A number is open for ordinary use outside A and P; a length outside D (one hub: also outside A); an anchor when it is in A; a piece always.

**Long lengths.** Let 1 ≤ r ≤ M−⌊0.8M⌋.

> **(6)** *The total load of the r longest lengths M−j, 0 ≤ j < r, is at least r−215δr−77ωH. For leaves, the open windows with parent below r lose by changes at most δr+20ωH of their total weight.*

*Proof, first claim.*

| step | loss at most |
|---|---|
| (3) for R ≤ j < r, (1): each has load ≥ 1−5δ; the R longest are given up | 5δr+R |
| opening windows: no mark in D is above 0.8M; the contact of an open parent at h is counted with its anchor | 0 |
| hits of F. An edge of length M−j, j < r, *with both first numbers in 0..M*, has its mobile ends among the r numbers next to the two ends; at a site on a its number is M−j+a ≤ M. So the hit is in F(r): chance 2·(2δr+2C)·2/H for each of at most H edges | 8δr+8C |
| all other causes, 36ω for each end, H edges | 72ωH |
| the factor: 200δ times a load of at most (1+83δ)r | 201δr |

Together 214δr+73ωH+8C+1, and 8C+1 = 41 ≤ 4ωH.

*Second claim.* All open windows together have anchor a with weight at most ξ, and one of them with chance at most 6ξ/(τH). Hits of F below r: ξ(δr+C). Forbidden contact length: at most ωH+1 values a for each of m₀ ≤ τH windows, 6ξ(ωH+1). Forbidden length to the node before: given a and e₀, that node's first number is independent and has no exchange (it is next to a window), so at most 4ω, and 10ω for a new one: 14ω, times the total weight ≤ ξH. Contact not positive: at most a\*+1 values a, ξ(δR+1). As ξ ≤ 1/200, the sum is below δr+20ωH. ∎

**L1 to L4 of [Lemma P](reserve_B.md) hold.** L1: the shifts; the exchange changes only the Z's. L2: §4.2, with 6ξ/(τH) ≤ 1/(τH). L3: 4/H ≤ 5/H, by δ ≤ 1/100. L4: the two nodes outside an open path window are different and no edge joins two windows, so no two edges join the same two nodes of reference. Each node of reference has at most one contact: a mobile node has at most one site as neighbour (O2, item 5), and a path window has none (Lemma 1, item 1), so neither has the pair of its ends.

## 5. Busy nodes of every share (Lemma C)

Let λᵢ be the share of site i. By Lemma 1, item 5, Σλᵢ ≤ 1−0.9η.

> **Lemma C.** *In either pass, pieces with at most ωH/20 nodes and ωH/10 edges can be given up so that for one λ among λ₀, …, λ_(I−1) every site that keeps a contact has share above λ (listed) or at most κ(λ) = c₁λ^(K+6) (not listed). There are ⌊τH⌋ windows outside these pieces and outside the piece of s; none has its parent at a listed site, except at h in the one-hub pass. With pairs (number, length) asked for together at listed sites, the proposals satisfy the hypotheses of [Lemma Q](contacts_B.md) with the error e, after proposals of weight at most ωH/(30K₀) more are dropped.*

*Proof* (from [contacts_B](contacts_B.md) §5; every outside input is now one of ours).

*Ladder.* λ_(j+1) = κ(λ_j), I = ⌈40K₀/ω⌉. The I ranges (λ_(j+1), λ_j] are disjoint and there are at most 2H contacts. So for some j the sites with share in this range have at most 2H/I contacts. Give up the pieces with such a contact: at most 2K₀H/I ≤ ωH/20 nodes and 2·2K₀H/I ≤ ωH/10 edges. Put λ = λ_j. Shares are those before giving up.

*Windows, many hubs.* There are fewer than 1/λ_I listed sites, each with fewer than βn ≤ ηλ_I n/2000 window parents. So of the ηn/600 windows of Lemma 1 at least ηn/1000 > τH remain. Path windows have no contacts. *One hub:* of the at least βn window parents at h at least βn/4 > τH can be used ([contacts_B](contacts_B.md) §5.5, where the count is written in full from the losses and (0) of the supplies: losses, then the coins of the supplies, then pieces given up). h is listed, since its share is above β/2 > λ₀. *The choice looks at contacts and supplies only, so it comes before §4.2.*

*The count at one hub, in full* (from [contacts_B](contacts_B.md) §5.5, checked by both readers of this page):

| step | window parents at h |
|---|---|
| all | at least βn |
| less those that are sites, removed, next to a removed node, or with only leaves that are sites: at most 2·(losses), and losses ≤ βn/8 by the choice of α | at least 0.75βn |
| no two are adjacent (both are next to h); each has h as its only site neighbour; windows are disjoint and no edge joins two | |
| the coins of the supplies, chance 1/(2d₀) for each candidate for 𝒞, tossed without looking at windows; keep the windows with no node of 𝒞 in or next to them, each hangs on at most d₀+1 coins | on average more than 0.37βn |
| one coin touches at most D\*+1 windows; Chebyshev, row 3 of §9 | at least βn/3 |
| less those in pieces given up, at most ωH/20 | at least βn/4 |


*Listed sites have low numbers.* Such a site has more than λH > D\* neighbours, so it is in E, and at most 4/λ nodes have that many. By O2, item 6, cᵢ ≤ 80Λ′/λ, cᵢ its local number.

*Pairs.* Cut the line into blocks of W = ⌈320Λ′/(λν)⌉ numbers. Drop the proposals in which a contact at a listed site has number y and length y−cᵢ in different blocks: weight at most νH = ωH/(40K₀). Let bᵢ(y) be the load left of contacts of site i with number y, and aᵢ(y) the chance that y and y−cᵢ are both open in the sense of (5). Give the listed sites disjoint intervals in [0, 1) of lengths (1+η/4)λᵢ; they fit, as (1+η/4)(1−0.9η) < 1. Draw one uniform number for each block. The pair (i, y) is *available* if y and y−cᵢ are open and the block's number lies in the first bᵢ(y)/aᵢ(y) of the interval of i. This part fits, since by §4

> bᵢ(y)/aᵢ(y) ≤ (1+η/100+40δ)λᵢ/(1−4ξ) ≤ (1+η/4)λᵢ.

A number or length is available alone if it is open and lies in no available pair. Two available pairs never share a number or a length, as all pairs at one number, or at one length, look at the same block number. So the chance of a pair is exactly bᵢ(y), its load; and for a single entry both load and chance fall by the same sum. By (5) **every load is at most the chance.** An open window parent at h is one object, "a in A", which includes its contact.

*How much a test looks at.* At most b = 1000b₀Λ′/(λ²ν) choices, and conversely.

*Pair loads.* By Lemma P two objects x ≠ y have load at most 1152K₀²(5/(ωτ))⁴/H from rows that use them by two entries *other than* the number and the contact length of one node. The same two objects can also be used that way. At a listed site these two are one object, or the node is an open parent at h, and the same holds. At a site of share x ≤ κ(λ) that is not listed, a number and a length determine the site, and they come from one node with load at most x(2+1/τ+1): first number of a complete proposal 2/H, open parent 1/(τH), new number less than 1/H. So every pair load is at most

> (3+1/τ)κ(λ)+1152K₀²(5/(ωτ))⁴/H ≤ (3/τ)κ(λ) = C₂κ(λ) = cλ^(K+2)/b²,

for n ≥ N(η) (§9, row 5). That is the hypothesis of Lemma Q. ∎

## 6. The selection

Apply Lemma Q to the proposals of the pieces together with the rows of Lemma R, which use objects of their own. *No number or length is used twice through two different objects:* a number is open for ordinary use only outside A and P; as a pair or alone, §5 excludes both at once; and all numbers in A, both ends of pairs included, are different (Lemma R, item 1). Lengths likewise. Objects: at most 7H from the tree, 12H from the reserve, and the pairs. *Left out before:* proposals that use a number or length twice, weight at most 576K₀²(5/(ωτ))⁴ (Lemma P); what Lemma C drops.

* *Scores* (divided by 3K₀; error at most 3K₀eH ≤ ωH/10 after multiplying back): nodes placed; edges placed; open windows; for each r the lengths among the r longest, and for leaves the open parents below r; for the reserve 1 for each row.
* *Further counts:* those of Lemma R; the sizes of A, P, D, A∩[0, r); the lists below. Each is within H^(q−1/3) of its mean, as [stated after Lemma Q](contacts_B.md).

**The lists.** Local numbers.

1. For 0 ≤ j < Q/100: the offers that can pay place S+j, with the number for the spare in P. *At least p₁Q/4* (the mean is at least p₁Q/2; Q ≤ S, so item 4 applies).
2. For Q/100 ≤ j < M−⌊0.8M⌋: the x ∈ [0.4j, 0.6j], with y = x+M−j. *Leaves:* x ∈ A, y ∈ P; at least p₁²j/11. *Paths:* for each pair (a, b) on offer, x, y ∈ P and |a−x|, |b−y| ∈ D, different; at least p₁⁴j/11. These two lengths lie in [0.33M, 0.55M] and agree for at most one x.
3. For each parity and each set of k ≤ max(g, d) given whole numbers in 0..M or less than 0.1H outside: the x of this parity in the middle fifth, x ∈ P, whose k distances to them are different, positive and in D. *At least c(k)H*, c(k) = p₁^(k+1)/40. If one of the given numbers is 0, this distance is x itself. For leaves x must then be marked as a number *and* as a length; Lemma R, item 2, allows that.

> **Result.** *There are marks A, P, D and pieces placed whole, but for open windows, without a clash, such that*
> 1. *at most 201δH mobile nodes and 402δH regular edges are not placed (the inside of open windows, and the piece of s, apart). All but at most 203δH members of A are anchors of open windows;*
> 2. *for 1 ≤ r ≤ M−⌊0.8M⌋ at most 215δr+80ωH of the r longest free lengths are missing. For leaves at most 201δr+22ωH members of A below r have no open window;*
> 3. *Lemma R, item 4, holds, and the lists have the sizes above. No number in P and no length in D is used by the selection.*

*Proof.* The means come from (1), (4), (6) with the factor 1−200δ. All further losses, those of Lemma C, repetitions and the errors of the scores, stay below ωH. A missed piece has at most twice as many edges as nodes. Open windows lose at most δH by changes and 200δ of their mean number µ by the factor; |A| is within H^(2/3) of µ. ∎

Also µ ≥ p₁M for leaves, µ ≥ 0.07p₁M for paths.

## 7. The finish

T(j) = 215δj+80ωH+1 bounds the missing lengths among the j longest. For j ≥ Q/100 we have ωH ≤ c₀δ²Q ≤ δ²j, so **T(j) ≤ 300δj**.

Let U be the set of unplaced nodes outside balls and fed components, without s and the inside of open windows. A neighbour of a node of U is in U, a site, in a ball, or s. Let **D₀** be the smallest subset of U that contains each node of U with two or more neighbours in D₀ or in balls.

> **(a)** D₀ is empty or has fewer nodes than there are balls, so at most S. **(b)** In a suitable order each node of D₀ sees, when placed, at most one node of D₀, one site, and no other placed node. **(c)** Each node of U∖D₀ has at most one neighbour in D₀ and the balls together.

*Proof.* (a) Shrink each of the t balls to a point; the tree stays a tree. Add the nodes of D₀ one by one, each with at least two edges to what is there. A forest on |D₀|+t points has at most |D₀|+t−1 edges, so 2|D₀| ≤ |D₀|+t−1. (b) D₀ spans a forest: go through each of its trees from a root. A neighbour in a ball is still unplaced, since all neighbours of a placed node of a ball lie in the ball (O2, item 8). (c) is the definition. ∎

| step | what is placed | placed neighbours | why there is room |
|---|---|---|---|
| 1 | each missing length M−j, j < Q/100, by an offer from list 1 | one (O2, item 4; balls and fed components are not in the selection) | at most T(Q/100) ≤ 3δQ lengths; each repair blocks at most 2 offers; 6δQ < p₁Q/4 |
| 2 | D₀ | at most 2 | list 3, k ≤ 2. Nothing of the middle fifth is used yet (Fact 1); of short marked lengths fewer than ωH |
| 3 | the unplaced nodes of the balls | at most g | list 3, k ≤ g. Steps 2, 3 use at most (V+1)S numbers and E₁ ≤ (gV+2)S lengths; a number spoils 1 entry, a length at most 2g; below c(g)H/2 by the choice of α |
| 4 | each other missing length M−j above 0.8M, *in order of decreasing length*, inside an open window: x from list 2, y = x+M−j | | below |
| 5 | U∖D₀, each piece from a root; the rest of each fed component, from the node next to its feeder | at most 3: the node before, a site, and one in D₀ or a ball (fed component: one placed spare or filler) | list 3, k ≤ 3; below |
| 6 | s, on a number of the parity wanted in §8 | at most d | list 3, k ≤ d; below |
| 7 | the inside of all open windows | | Lemma R, §8 |

*Why 2, 3 come before 4:* with path windows step 4 uses up to 90δH short marked lengths, and list 3 with k = g cannot pay for that, as g comes after δ.

**Step 4, leaves.** Put the leaf of the open parent on x at y. Of at least p₁²j/11 entries are lost:

| cause | at most |
|---|---|
| numbers in F (x and y are among the j numbers next to either end) | 2δj+2C |
| numbers used in step 1 and earlier in step 4; those lengths are longer, so there are at most T(j) of them, two numbers each | 600δj |
| members of A below j without an open window | 201δj+22ωH |

In all below 820δj < p₁²j/11. Steps 2, 3 use middle numbers only.

**Step 4, paths.** *Windows left:* in the whole step at most T(0.2M+1) ≤ 45δH are used. So at least µ/2 open pairs remain at every moment. *Fix an open pair (a, b)*; its list has at least p₁⁴j/11 entries.

| cause | entries lost, at most | why |
|---|---|---|
| numbers in F, and numbers used before | 2δj+2C+2T(j) ≤ 603δj | a number is near one end only, so it is x or y of one entry |
| short lengths used earlier in step 4 | 2·2T(j) ≤ 1200δj | two lengths for each window; given a, b a length fixes x by \|a−x\|, or by \|b−y\| |
| lengths between sites | 0 | they are below S < 0.33M |
| lengths of steps 2, 3 | on average over the open pairs, below | |

The first two are together below p₁⁴j/40. *Steps 2, 3:* one of the E₁ lengths ℓ and one of the at most 0.2j+2 values x exclude only pairs with a = x±ℓ or b = y±ℓ. A number is an end of one open pair only, so these are at most 4 pairs. Over all pairs at most 4E₁(0.2j+2) entries are lost, so some open pair loses at most 8E₁(0.2j+2)/µ ≤ p₁⁴j/100, by the choice of α. As 1/11 > 1/40+1/100, an entry is left. The edges a–x, x–y, y–b get lengths in D, M−j, in D, all different and unused.

**Steps 5, 6.** At most 201δH nodes of U and δH others are placed. So fewer than 203δH middle numbers and at most 3·203δH+2·45δH+2δH ≤ 740δH short marked lengths are used. For k ≤ 3 this spoils at most 203δH+6·740δH < 5000δH < c(3)H/2 entries, by δ ≤ ρ/10⁶. For s at most 203δH+2d·740δH < 1700dδH < c(d)H/2, by δ ≤ c(d)/(4000d).

**What has changed.** Let A′ be the anchors of the windows still open, P′ and D′ the unused numbers and lengths, all local. Counting nodes and edges inside the windows, |P′| = (k/2)|A′| and |D′| = (k−1)|A′|, k = 2 for leaves, 4 for paths.

* A′ ⊆ A, and A∖A′ has at most 203δH+45δH+δH < 250δH members.
* P loses at most 203δH+2·45δH+5δH < 300δH members (steps 2 to 6, step 1, F); by the sizes P′∖P has at most 300δH+2·250δH+2H^(2/3).
* D loses at most 740δH; D′∖D has at most 740δH+3·250δH+2H^(2/3).

So each set has changed in at most **2500δH ≤ ρM** entries. Numbers are in 0..M, for leaves in 1..M, as a site is on local 0. All lengths above ⌊0.8M⌋ are placed, so D′ lies in J = 1..⌊0.8M⌋.

## 8. Parity, and the end

Lemma R still asks that the sum of D′ has the parity of the sum of all ends (leaves: of all numbers in A′ and P′). Count modulo 2, with original numbers 0..N. A length is the sum of its two numbers; the lengths 1..N have the sum of the numbers 0..N.

**Leaf windows.** Every unplaced node is a leaf. The placed lengths have the sum Σ(degree)·(number) over placed nodes, minus the sum of A′. Hence

> sum of D′ − (sum of A′ and P′) ≡ Σ over placed v of (1+deg v)·(number of v) ≡ the sum of the numbers at nodes of even degree.

*Even case:* these nodes are all in E, so they are sites on even numbers (O2, item 7). The windows are leaf windows, since path windows would mean at least 4·0.11ηn nodes of degree 2, more than θ\*n/3. *Saved node:* s has even degree and comes last; its parity makes the sum even.

**Path windows** (saved node only). Every unplaced node has degree 2, and

> sum of D′ − (sum of the ends of A′) ≡ N(N+1)/2 − (the sum of the numbers at nodes of odd degree).

The saved leaf s has degree 1 and comes last; its parity makes this even.

*Local numbers* differ from original ones by X; each open window has two numbers counted, so the parity stays.

By Lemma R, item 4, A′, P′, D′ are exactly the entries of disjoint window rows. Put the numbers of each row into the open window with its anchor. Every number 0..N and every length 1..N is used once. **T is graceful.** ∎

## 9. The recipe for N(η)

Run the five lines of §2. In each run, for each g, route, kind of window and type of exchange, compute:

| constant | value |
|---|---|
| τ; ξ; γ | min(10⁻¹²η⁴, β/10); η/100; τ/10⁴ |
| θ_R; p₁; ρ = e₀ | min(ξ/2, 10⁻²⁵γ); 10⁻¹⁹θ_R; 10⁻¹⁵⁰θ_R²⁴ |
| c(k); c₀ | p₁^(k+1)/40; 1/100 |
| δ | the smallest of 1/100, ρ/10⁶ and, with a saved node, c(d)/(4000d) |
| L; Λ′; Λ | 4⌈16+5/(4δ)⌉; 30L; ⌈2/δ⌉ |
| g₀; g | ⌈(10⁶L²/(c₀δ³ηβ))³⌉; each of g₀, g₀³, g₀⁹, …, at most 128/η+1 of them |
| K_path; D₂; ℓ | 128Λ+1; ⌈16g^(K_path+1)/η⌉; 40(K_path·D₂+2) |
| s′; K₁; V | ηg^(−2ℓ); 100/s′; 3ℓg² |
| q | 1/10, 1/(10L), 14Λ/(1.1ℓ) in routes A, B, C |
| α | δ³·s′·c(g)·min(β, θ\*)/(10⁹g²VK₁) |
| ω | 0.9c₀δ²qα (A, B), c₀δ²qα/2 (C) |
| θ; D\*; K₀ | ηδω/(10⁶Λ′g^(ℓ+7)); 6/θ; ⌈3/θ⌉ |
| K; ν; e | 3K₀+8; ω/(40K₀); min(e₀, ω/(30K₀)) |
| C_Q; b₀; C₂ | 19; 600; 3/τ |
| s; c | e/(20K(C_Q+2)); (e·s^(2K+2)/(100K(C_Q+2)))² |
| c₁; κ(λ) | cν²/(10⁶b₀²Λ′²C₂); c₁λ^(K+6) |
| I; λ₀; λ_(j+1) | ⌈40K₀/ω⌉; min(1/2, β/5); κ(λ_j) |
| λ\*, κ\*, b, A_c, Y | λ_I; κ(λ\*); 1000b₀Λ′/(λ\*²ν); g+d+100; b(sλ\*)^(−K)+10⁵(g+d+1) |

and then, with H ≥ n/2, the least n that satisfies all of

| | where "large" is used | enough |
|---|---|---|
| 1 | rounding, R | H ≥ 10⁴/ω² |
| 2 | Lemma O2; C and K₀ against shares of H | n ≥ 10¹⁰g^(2ℓ+20)/(ηθωδ) |
| 3 | Chebyshev in Lemma 1 and for the windows at one hub | n ≥ 10¹²(D\*+1)²/(η⁴β²) |
| 4 | listed sites have degree above D\*; borders of blocks | n ≥ 10⁴D\*Λ′/(λ\*²ν) |
| 5 | Lemma P against κ; proposals with a repetition | H ≥ 10⁴K₀²(5/(ωτ))⁴/(κ\*e) |
| **6** | **Lemma R, "M large"** | **M ≥ (10¹²/θ_R²⁴)³** |
| 7 | Lemma Q, deviations | H ≥ (10A_cY)¹² |
| 8 | sizes of lists; H^(2/3) against shares of Q, j, ωH | H ≥ (10⁴/(qα·c(g)c(d)p₁⁴))⁶ |

> **N(η) := the largest of these numbers over the four lists and all their runs.**

*Row 6.* The rotation in Lemma R needs 1300(T₃+3) ≤ θ_R²⁴K/12, K = ⌊M/(3·10⁷)⌋. Its part T₃ is a small multiple of θ_R²⁴M; the "3" asks M ≥ 10¹²·θ_R⁻²⁴ or so. Each count of choices must be at least half its mean, with an error H^(−1/3) of the range. The means are at least 6·10⁻⁹θ_R²⁴ of the range (rotation) and about 10⁻¹¹⁴θ_R⁵ (basic steps); as θ_R ≤ 10⁻²⁵ the first is the smaller. So (10¹²/θ_R²⁴)³ is enough. Row 8 is larger still, because g ≥ 10¹⁸ and c(g) ≤ p₁^(g+1). So the row moves neither N(η) nor the height.

*Row 7.* A tracked sum moves by at most Y for each choice, and H^(1/6) ≥ 10A_cY·H^(1/12), while ln H < 4.5H^(1/12). So the chance of any deviation above H^(2/3) is below 1/2.

*The opening's wishes on α, θ and row 2.* I compared those of routes A, B (§§3 to 5 there) by hand. Route C, the full set of wishes and row 2 were done by hand by the [fresh reader](../../tools/meet/referee/middle_case_fresh.md) (point 4 there); [`wishes.py`](../../tools/meet/referee/work_middle_case_A/) of referee A compares the same formulas by machine.

**How many exponentials.** x has *height* k if x, or 1/x, is at most exp applied k times to a fixed power of 1/η. Products and fixed powers keep the height; x^y has the larger of (height of y)+1 and the height of x.

| list | δ | g | D₂, ℓ | s′, α, ω, θ, K₀ | c | λ_I | its part of N |
|---|---|---|---|---|---|---|---|
| even, many hubs | 0 | 2 | 2 | 3 | 4 | 5 | 5 |
| even, one hub | 5 | 5 | 6 | 7 | 8 | 9 | 9 |
| *θ\*, d* | | | | *7* | | | |
| saved node, many hubs | 8 | 8 | 9 | 10 | 11 | 12 | 12 |
| saved node, one hub | 12 | 12 | 13 | 14 | 15 | 16 | **16** |

In each list: g^(K_path) in D₂ costs one (in the first list K_path is a power of 1/η, and instead g costs two); g^(−2ℓ) in s′ one; s^(2K+2) in c one; (K+6)^I in the exponent of λ_I one. Going from d to c(d) costs one. The other rows of the second table have exponents (K, g, ℓ) whose height is at least one below that of λ_I, so they add nothing.

## 10. Compared with Folz's §§13 to 16

I read these sections again for this page, with his order beside ours.

| his place | his step | here | difference |
|---|---|---|---|
| 13.1 | hubs at a slowly growing cutoff; three cases; supplies | Lemma 1 | no cutoff, no cases in the tree's shape; amounts from η |
| 13.2 | closure of the sites; cuts; even-degree nodes as sites | O2 (§3 there), E | the same closure; the cuts are in E |
| 13.3 | opening in three cases | routes A, B, C | ranges overlap; balls and fed components |
| 13.4 | what is left out; windows and exchange nodes apart; saved node | §3; Lemma 1 | the same conditions. His wish to avoid windows at busy suppliers is Lemma C |
| 14.1 | order of accuracy | §2 | fixed values, ω before the tree |
| 14.2, 14.3 | trades, rounding, common shift | supplies §3; §4.1 | all degrees at once; rounding by the total (2) |
| 14.4 | open windows for middle values of e₀; parent at the site on 0 counted with its contact | §4.2 | the same |
| 14.5 | new choices in the middle third; positive contacts; a leaf made new with its parent | §4.3 | the same. His path windows are never next to a busy node, ours may be: degree 2 outside |
| 15, 15.1 | the factor; pairs; blocks; what is not listed | (5), §5 | ladder for limits |
| 15.2 | pair loads; repetitions; shared choices | Lemma P; Lemma Q §3.1 | numbers |
| 15.3 | three kinds of list; scores | §6 | the same conditions, k ≤ max(g, d) |
| 16, run | missing lengths by offers | step 1 | the same |
| 16, windows | long lengths inside open windows, by decreasing length | step 4 | after balls and D₀; so short lengths spent there are paid by the average over the open pairs |
| 16, middle | layers first, then pieces from a root, parity node last | steps 2, 3, 5, 6 | D₀ is new: a missed node can be next to many balls |
| 16, conclusion | congruence; sizes; range of the unused lengths | §7 end, §8 | the same |

**Left out here but present there:** nothing that I found. Two things in his text are not needed: sites on multiples of a cube of the spacing with numbers below ω²H (here a\* ≤ δR), and leaving out the non-leaves next to sites when the windows are paths (§13.4 there; Lemma 1 already gives windows without contact).

**Still taken from that paper without a proof of ours: the list is empty.** What is his is the method, credited in §1. No graph-theory result of others is quoted either; the tools are Markov's and Chebyshev's inequalities.

## 11. My check

**Verdict: the theorem holds**, given the statements in bold in §1, which are marked Proved on their own pages. I found no gap. I derived again by hand (1) to (6), the tables of §7, the two congruences, rows 1, 4, 5, 6, 8 of §9 and the heights. I did not check the cited proofs of Lemmas O2, 1, 2 and Q a second time; for O2 I went through the places used in §3.

**Program** ([folder](../../tools/meet/referee/check_middle_case_B/), `run.sh`, about 70 seconds). What it shows is an **Observation**.

| part | what it does | result |
|---|---|---|
| 1 | row 6 in exact fractions, for five θ_R | the new row is enough in all; the old one falls short in all |
| 2 | the terms of (6), the tallies of §7, the site table of §3, for 30 choices of η, β, d | 534 inequalities hold |
| 3 | step 4 with path windows carried out: M = 60000, about 2090 open pairs, 60 lengths spent before, 40 missing lengths | always an entry; each pair's loss as in the table; the loss by earlier lengths, over all pairs, at most 0.10 of 4E₁(0.2j+2) |
| 4 | (a), (b), (c) for D₀ on 3000 random trees with balls | hold |
| 5 | both mobile ends of a long edge are among the r outer numbers | holds for M = 30, 57 |

*Not tested:* the selection and the finish together on one tree. No graceful labelling was made.

## 12. Changed arguments

**No method and no constant of the first version is changed.** What is different, so that a further reader can look at it; the three in bold are new numbers or reasons, each a few lines:

| | where | change |
|---|---|---|
| **M1** | §9, row 6 | (10¹²/θ_R²⁴)³ in place of 10⁴⁰/θ_R; row 8 was larger already |
| **B1** | §3 | C = 5, read off the proof of item 3 of Lemma O2; so row 2 has no unnamed constant |
| **B2** | §5, pair loads | the sum (3+1/τ)κ+(Lemma P) is compared with C₂κ. The first version compared it with 3x/τ for the site's own share x, which fails for small x; only the comparison with κ is needed |
| M2 to M4 | §§4.3, 5 | the reserve is cited in its new form; the exception is about two entries of one node; L4 with at most one contact |
| M5 | list 3 | k ≤ max(g, d) |
| M6 | (6), second claim | 14ω for 10ω; the total stands |
| M7, M8 | (3), §4.2 | why 3/H holds for contacts and after the window weights |
| M9 | §3, step 6 | windows outside the piece of s |
| B3 | §7, step 4, paths | lengths between sites are named: they are below S, so they spoil nothing |
| B4 | §§3, 5, 7 | the fixed ω, Lemma C with its inputs, and (a), (b), (c) for D₀ are proved on this page. They stood in parts of the opening's and contacts' pages that were only "given Folz's sections" |
