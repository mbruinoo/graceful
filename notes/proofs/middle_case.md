# The middle case, joined: how large is "large enough" (1 Jan 2027 UTC)

*Replaced by [reader B's version](middle_case_B.md), Proved 1 Jan 2027.*

**The four pieces fit together. So for each η there is a written recipe for a number N(η) from which on every tree with at least ηn leaves and ηn non-leaves is graceful; N(η) is at most 16 exponentials, one on top of the other, over a power of 1/η.**

Why it matters: F. Folz proved that such a size exists. In the order of that proof the constants make a tower whose height is itself huge ([map](../cutoff_map.md)). Here the height is 16 for every η. The size is still far beyond any computer check.

**Status:** a written argument by one AI, unrefereed; no status word yet. It uses results that are **Proved** ([Lemmas 1, 2 and the exchange](supplies_B.md), [Lemma O2](opening_B.md), [Lemma Q](contacts_B.md)), one that passed its readers given the rest ([Lemma C](contacts_B.md)), and two passed by one referee with small repairs ([Lemmas R and P](reserve.md); [report](../../tools/meet/referee/reserve_A.md), its repairs taken as made). No step is machine-only; the [programs](../../tools/meet/referee/check_middle_case/) only test.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) (read only; nothing run or copied): the whole plan, and in particular §§14 to 16, which §§4 to 7 below redo with fixed errors: common random shift, open windows, new choices in the middle third, the three kinds of list, the order of the finish. Folz takes alternating complementary numbers and pairs at busy nodes from Younso. Ours: the pieces named above, and the numbers.

**Words.** As on the pages cited. The ones used most:

| word | plain meaning | example |
|---|---|---|
| S, M, H | the S longest lengths are placed first; the free numbers are then 0, …, M (*local* numbers); H = M+1 = n−S | |
| site; contact; mobile | a node placed early on a low local number; an edge from a mobile node to a site; a node that is neither site nor removed | a busy node on 0; the edge from its leaf on 12 |
| piece | a part of the tree placed as a whole, at most K₀ nodes | |
| window | a leaf with its parent, or 4 nodes of degree 2 in a row | |
| open window | only its anchor is placed (the parent, or the two end nodes) | parent on 50, leaf still missing |
| A, P, D | numbers marked for anchors, numbers and lengths marked to be supplied at the end | 50 in A, 70 in P, 20 in D: one window filled |
| load, chance | total weight of the proposals that use a thing; chance that it is open | |
| λᵢ, listed | share of site i: contacts divided by H; listed: above λ | |
| w(h) | number of neighbours of h that have degree ≤ 320/η and are parents of a leaf | |

## 1. The theorem and its joins

> **Theorem.** *For each 0 < η < 1/2 there is a number N(η), got from η by the finite list of steps in §§2 and 8, such that every tree with n ≥ N(η) nodes, at least ηn leaves and at least ηn non-leaves is graceful.*

**Who hands what to whom.** Left the statement as its page gives it, right the statement as it is used. "Fits" means that I compared the two.

| | given | needed | |
|---|---|---|---|
| **J1** tree → opening | fewer than θn/3 nodes have degree above D\* = 6/θ; at most n/K₀ ≤ θn/3 cuts; in the even case at most θ\*n/3 ≤ θn/3 nodes of even degree | [Lemma O2](opening_B.md): a non-empty set E of at most θn nodes | fits |
| **J2** opening → supplies | O2, items 5, 8: at most ωH sites; no other node has two sites as neighbours; placed nodes lie in fed components (degrees adding to < 2K₁S) or balls (≤ VS nodes of degree ≤ g) | [Lemma 1](supplies_B.md): losses ≤ ηn/200; every node of degree above D\* is a site; no mobile node has two sites | fits: α is chosen after g, V, K₁; E holds the large degrees |
| **J3** opening → contacts | O2, item 6: the j-th node of E has local number ≤ 20jΛ′; clause *one feeder on local 0* | [Lemma C](contacts_B.md): local number ≤ 80Λ′/λ at a site of share above λ; the one hub on 0 | fits: such a site has degree above D\* for n large, and at most 4/λ nodes have as many neighbours |
| **J4** opening → laws | item 5 *as stated*: at most c₀δ²Q sites, numbers ≤ c₀δ³Q, Q a count in the tree | at most ωH sites, numbers ≤ δωH, **ω fixed before the tree** | **fits by the proof of item 5, not by its statement** ([F1](../../tools/meet/referee/opening_fresh.md); table in [contacts](contacts_B.md) §4) |
| **J5** opening → laws, finish | item 3 *as stated*: at most δr+C used numbers among the r next to either end. It does not say that the middle is free | no number used by the opening in the middle third, or at the ends of a path window | **fits by a line added here:** Fact 1 in §3 |
| **J6** supplies → laws | [§3.4](supplies_B.md): numbers and lengths have exactly constant total density with sites at 0; each node has density within 1±8m, m ≤ 2·10⁸τ/η³ | the same, after rounding and with sites at their real numbers, up to O(δ) | fits: §4.1 |
| **J7** supplies → contacts | Lemma 1, items 1, 5: windows; 0.98ηn mobile nodes without contact | enough windows away from listed sites; shares adding to ≤ 1−0.9η | fits (contacts §§5.1, 5.4, 5.5) |
| **J8** reserve → laws | [Lemma R](reserve.md), item 3: a signed weight w of size ≤ γ/M^(k−1) with the sums of the marks | taking w off the complete windows leaves each factor between 1/2 and 3/2 | fits: needs γ ≤ τ/3200, given τ/10⁴ |
| **J9** laws → contacts, Lemma P | §4 below: number of a node ≤ 2/H; new number ≤ 4/H; loads ≤ chances after the factor 1−200δ | Lemma C: weight (1+O(τ/η³)+O(δ))/H; Lemma P: properties L1 to L4 | fits, given δ ≤ 1/100 for L3 |
| **J10** Lemma P → Lemma Q | pair load ≤ 1152K₀²(5/(ωτ))⁴/H, but for a number with the length of the same node's contact | every pair load ≤ cλ^(K+2)/b² | fits: the exception is a pair object (listed site) or has load ≤ C₂κ(λ) (Lemma C) |
| **J11** Lemma Q → reserve | scores within eH | Lemma R: a selection with error e ≤ e₀ | fits |
| **J12** Lemma Q → lists | *the statement* gives further counts within eH^q only; *its proof* (contacts §§3.4, 3.5) gives H^(q−1/3) | an error H^(q−1/3), as the reserve's page asks | **fits by the proof, not by the statement.** I cite the proof. (With the constants of §2 eH^q would do for the tree's lists too, §5) |
| **J13** reserve → lists | Lemma R, item 2: compatible marks hold together with chance ≥ p₁^k. For leaf windows a number may be marked as supplied *and* as a length | the same, also at a neighbour on local 0, where number and length are **always** equal | **fits by item 2; but the remark in [reserve](reserve.md) §7 ("for leaves, not equal to x") must go:** it would empty the list at every neighbour of the site on 0 |
| **J14** opening → finish | item 4: for j ≤ S/10 half of Q offers can pay place S+j | the same for j < Q/100, with the number also marked | fits: Q ≤ 6qS ≤ S |
| **J15** finish → reserve | §6: each of A, P, D changed in at most 2500δH entries | at most ρM entries; numbers in 1..M for leaves, 0..M for paths; lengths ≤ 0.8M | fits: δ ≤ ρ/10⁶; local 0 is used by a site; lengths above 0.8M are placed |
| **J16** parity → reserve | item 7 (sites on even numbers), or the saved node | the sum of D has the parity of the sum of the ends | fits: §7 |

**No join fails.** Four need a word beyond the statements as printed: J4, J5, J12, J13.

## 2. The constants

One *list* is this line, run from left to right. Inputs: η; β (one hub; otherwise β = 1); θ\*, d (saved node; otherwise θ\* = 1 and no d). It is run for each g, route, kind of window and type of exchange: finitely many times.

> **(η, β, θ\*, d) → τ → γ, ξ → θ_R, p₁, ρ, e₀ → c(1), c(2), c(3), c(d) → δ → L, Λ′, Λ → g₀ → g → K_path, D₂, ℓ → s′ → K₁, V → c(g), q → α → ω → θ → D\*, K₀ → K, ν, e → s, c, c₁, I → λ₀ > … > λ_I → n**

| constant | value | from |
|---|---|---|
| τ (windows: m₀ = ⌊τH⌋) | min(10⁻¹²η⁴, β/10) | §§4.1, 5 |
| ξ, γ | η/100, τ/10⁴ | [reserve](reserve.md) §7 |
| θ_R, p₁ | min(ξ/2, 10⁻²⁵γ), 10⁻¹⁹θ_R | Lemma R (its θ) |
| ρ = e₀ | 10⁻¹⁵⁰θ_R²⁴ | Lemma R |
| c(k) | p₁^(k+1)/40 | §5 |
| c₀ | 1/100 | §6 |
| **δ** | first δ ≤ 1/100 (an absolute bound, for L3, §4.3); then ρ/10⁶; with a saved node also c(d)/(4000d). The smallest | §§4.3, 6 |
| L, Λ′, Λ | 4⌈16+5/(4δ)⌉, 30L, ⌈2/δ⌉ | opening §3 |
| g₀ | ⌈(10⁶L²/(c₀δ³ηβ))³⌉ | opening §3, σ = β |
| g | one of g₀, g₀³, g₀⁹, …, at most 128/η+1 of them | opening §3, by the tree |
| K_path, D₂, ℓ | 128Λ+1, ⌈16g^(K_path+1)/η⌉, 40(K_path·D₂+2) | opening §3 |
| s′, K₁, V | ηg^(−2ℓ), 100/s′, 3ℓg² | opening §3 |
| q | 1/10, 1/(10L), 14Λ/(1.1ℓ) in routes A, B, C | opening §§4 to 6 |
| α | δ³·s′·c(g)·min(β, θ\*)/(10⁹g²VK₁) | opening, §6 |
| ω | 0.9·c₀δ²qα (A, B), c₀δ²qα/2 (C) | contacts §4 |
| θ | ηδω/(10⁶Λ′g^(ℓ+7)) | opening |
| D\*, K₀ | 6/θ, ⌈3/θ⌉ | opening §7 |
| K, ν, e | 3K₀+8, ω/(40K₀), min(e₀, ω/(30K₀)) | contacts §5 |
| C_Q, b₀, C₂ | 19, 600, 3/τ | reserve §7; §5 |
| s, c | e/(20K(C_Q+2)), (e·s^(2K+2)/(100K(C_Q+2)))² | Lemma Q |
| κ(λ) | c₁λ^(K+6), c₁ = cν²/(10⁶b₀²Λ′²C₂) | contacts §5.2 |
| I, λ₀, λ_(j+1) | ⌈40K₀/ω⌉, min(1/2, β/5), κ(λ_j) | contacts §5.3 |

*Names.* Some letters are used twice on the pages cited. Here θ_R is the reserve's θ, K_path the opening's K, C_Q the C₀ of Lemma Q. Folz's factor 1−C₀δ is **1−200δ** here (§4.3). C stays the constant of Lemma O2, item 3.

**The lists in order.**

1. *even, many hubs:* input η. Output **β₁** = the smallest ηλ_I/2000.
2. *even, one hub:* inputs η, β₁.
3. Then **θ\*** = the smallest θ of these two lists, **d** = ⌊12/θ\*⌋.
4. *saved node, many hubs:* inputs η, θ\*, d. Output **β₂** = the smallest ηλ_I/2000.
5. *saved node, one hub:* inputs η, θ\*, d, β₂.

Every step uses earlier numbers only. Nothing is read off the tree except which of the finitely many runs applies.

## 3. The order of the work, and the opening

Let n ≥ N(η) (§8) and let T be a tree as in the theorem.

1. **Parity.** If at most θ\*n/3 nodes have even degree, take the *even* lists (1, 2), otherwise the *saved node* lists (4, 5).
2. **Pass.** With β = β₁ or β₂: if w(h) < βn for every node h, *many hubs*; otherwise *one hub*, for some h with w(h) ≥ βn.
3. **g and route** from the tree ([opening](opening_B.md) §3). Now all constants are fixed.
4. **E**: the nodes of degree above D\*; cuts, so that the pieces between have at most K₀ nodes; in the even case all nodes of even degree; one node if this is empty. At most θn nodes (J1).
5. **Opening**: Lemma O2; in the one-hub pass with h as only feeder, on local 0.
6. **Removed** are the balls and the fed components. With a saved node choose s: for leaf windows of even degree at most d, for path windows a leaf, in both cases outside sites, balls and fed components. It exists: more than θ\*n/3 nodes have even degree, fewer than θ\*n/6 of them degree above d, and the set to avoid is smaller than θ\*n/6 by the choice of α. The piece of s is left out of the selection.
7. **Shares, ladder, windows, exchange, selection**: §§4, 5. **Finish**: §§6, 7.

Put R = ⌈ωH⌉. By J4 there are at most ωH sites, so also at most ωH edges between sites, and local numbers of sites are at most a\* ≤ δR.

*The counts.* Let F be the set of local numbers in 0..M used by the opening, F(r) the part among the r next to either end. By item 3, |F(r)| ≤ 2δr+2C and |F| ≤ δH+2C ≤ 2δH. The lengths in 1..M used so far are those between sites (item 2): at most ωH, all below S. Nodes outside the regular pieces and not yet placed number at most (V+K₁)S+K₀, with at most (g+1)(V+K₁)S+2K₀ edges; by the choice of α both are at most δ²H. So

> (1) H−3δH ≤ number of mobile nodes ≤ H. Let βₑH be the number of regular edges (inside pieces, and contacts). Then 1−2δ ≤ βₑ ≤ 1.

> **Fact 1.** *Every number in F is less than S from an end of 0..N (N = n−1), or belongs to a site. So none lies in the middle third of 0..M, or in [0.45M, 0.55M].* *Proof.* In each route of the opening a node that is no site gets a number outside the filled ends only as an end of an edge that pays some place h < S: q₅ or q₁ at the start, a spare, or a node of a path. Its length N−h is above N−S, so one end is below S and the other above N−S. Sites have local numbers at most δωH. And S ≤ αn. ∎

## 4. The laws

Each piece gets proposals with total weight 1, given as a random experiment. §4.1 makes all lengths equally wanted, §4.2 opens windows, §4.3 avoids what is used.

### 4.1 Even totals, with one bound for all rounding

Take the real numbers z of [supplies](supplies_B.md) §3.1, after the exchange of §3.4 there. It may be used: 8µ ≤ 1 and 128s₀ ≤ |𝓛| follow from τ ≤ 10⁻¹²η⁴ and the corollary there, and every node has density within 1±η/100. Put Z = ⌊Hz⌋ ∈ 0..M. The sum over mobile nodes of the chance of Z = y is (number of mobile nodes)/H for every y, exactly.

**Rounding.** Give each length either sign with weight 1/2. With sites at 0, the integer length of each regular edge differs from H times its real length by at most 1: for two complementary numbers 2⌊Hz⌋−M = (2Hz−H)+1−2·(a fraction); the other cases are alike.

> **(2)** *For any l whole numbers in a row in −M..M, the expected number of regular edges with signed length among them lies between βₑl/2−3/2 and βₑl/2+1/2.*

*Proof.* The real signed lengths, times H, have total density exactly βₑ/2 on [−H, H]. Integer lengths in a..b come from real ones in (a−1, b+1), of measure l+1, and all real ones in (a+1, b−1), of measure l−3, qualify. ∎

Only the total is used. So the degrees of the exchange nodes play no part, and no bound for a single edge is needed.

**Shifts.** Take independent whole numbers e₀ and e_v, v mobile, uniform in 0..R. The number of v becomes Z_v+e_v−e₀. An edge between mobile nodes sees e_v−e_u, a contact e_v−e₀: the same law, symmetric and independent of the Z's. Given the subtracted number, the chance of a signed length j is (chance of R+1 numbers in a row)/(R+1). Sum over edges, use (2), and fold j and −j together: a length j ≥ 1 is taken by at most βₑ+1/(R+1) edges on average, and by at least βₑ−3/(R+1) if j ≤ M−R.

*Contacts* keep their sign: the number must be above the site's. This only lowers the first bound, and changes nothing for j > R.

*Sites at their real numbers.* A site on a moves the interval of R+1 numbers by a. Each number has weight at most 2/H, so each contact changes each length by at most 2a/((R+1)H). There are at most H contacts and a ≤ δR: together at most 2δ. With 1/(R+1) ≤ ω ≤ δ/40:

> **(3)** *Before changes each length 1 ≤ j ≤ M has total load at most βₑ+3δ, and at least βₑ−3δ if R < j ≤ M−R. Each number has load at most 1. One node takes a given number with chance ≤ 2/H, one edge a given length with chance ≤ 3/H.*

*The last bound:* before the exchange a signed length has chance at most 1/H for each value; the exchanged part has weight at most 1/8 and density at most 2, so it adds at most 1/(2H); folding doubles.

### 4.2 Open windows

Use m₀ = ⌊τH⌋ windows, chosen by Lemma C (§5). Window nodes have no exchange, so their Z's are independent and uniform. Change them only when R/4 ≤ e₀ ≤ 3R/4; this has chance ϕ > 1/3. Fix such an e₀.

*Each window node then has each number t in 0..M with chance at least 1/(4H).* If t+e₀ ≤ M, the values 0..e₀ of e_v serve; otherwise the values e₀..R serve. Each time these are more than (R+1)/4 values.

Let w be the signed weight of Lemma R, item 3, and π(z) the chance of the k numbers z of one window: π(z) ≥ (4H)^(−k) on {0..M}^k. Multiply the weight of z by 1−w(z)/(ϕm₀π(z)). By |w| ≤ γ/M^(k−1) the change of the factor is at most 3·4^k·(γ/τ)·1.02 ≤ 1/2, with k ≤ 4 and γ = τ/10⁴. Add the open window with anchor a (for paths the pair (a, a+g_R), g_R the fixed gap of Lemma R), with weight (chance of a ∈ A)/(ϕm₀).

* *The total is 1 again, and each placed node of a window keeps its law.* The sums of w over the number at an anchor position are the chances of the marks in A.
* *So edges from a window to outside keep their laws:* the other end is independent given e₀, or a site; no edge joins two windows.
* *Loads.* Sum over m₀ windows and the event of chance ϕ. The load of "number y as an anchor in A" is exactly its chance. The ordinary load of a number falls by the chance that it is in A or in P, that of a length by the chance that it is in D.
* *One hub on local 0.* All windows have their parents at h, so an open parent on a has a contact of length exactly a. Count this length with the anchor. Then the ordinary load of the length a falls also by the chance of a ∈ A. As A and D exclude each other for leaves, the chance that a is free for ordinary use falls by the same.

An open window has each anchor with chance at most ξ/(ϕm₀) ≤ 6ξ/(τH).

### 4.3 Avoiding what is used

Call the numbers so far *first* numbers. Go through the nodes: first the ends of open path windows, then each piece from a root, a parent before its leaf; the inside of open windows is left out. Look at v, its site, and its neighbours already treated. **Change** v if its number is outside 0..M or in F, if a contact is not positive, or if a length to one of these neighbours is 0 or used by the opening. The new number is uniform among the numbers of the middle third that break none of these rules. If v is the parent of an open window, the window is made complete: its leaf gets a new number by the same rule.

*At most two such neighbours.* A node sees the node before it and at most one site. Only a node next to the end of a path window could see more, and by [supplies](supplies_B.md), Lemma 1, item 1, it has degree 2. Ends of open path windows are never changed (Fact 1; they have no contacts).

*A new number has chance at most 4/H for each value, whatever the first numbers and the earlier new ones are.* The middle third has at least H/3−1 numbers, none in F. Each of two neighbours forbids at most 2(ωH+1). At least H/4 are left. **Here δ must be below an absolute constant; δ ≤ 1/100 is enough** (then ω ≤ δ/40 ≤ 1/4000).

> **(4)** *Each node is changed with chance at most 5δ. The load of a number grows by at most 40δ, of a length by at most 80δ; loads of anchors only fall.*

*Proof.* Outside 0..M: at most 2R·2/H ≤ 5ω. Contact not positive: at most (a\*+1)·2/H ≤ ω. In F: at most 2δH·2/H = 4δ. Forbidden length to a neighbour: with first numbers at most (ωH+1)·3/H ≤ 4ω; if the neighbour has a new number, at most 2(ωH+1)·4/H ≤ 10ω. Together at most 4δ+36ω ≤ 5δ. Whether v is changed is settled before its new number is drawn. So v is changed to a given y with chance at most 5δ·4/H, and the same for a leaf made new with its parent. A given length at a given edge: charge it to the end that got its new number last; the other end is known, so at most 2 values serve. At most 2·(5δ·2·4/H) in all. Sum over at most H nodes, H edges. ∎

**The factor.** Multiply all weights by 1−200δ. The ordinary load of a number or length was at most 1+83δ−p, p ≤ 2ξ being the chance that it is marked, and (1−200δ)(1+83δ−p) ≤ 1−p. So

> **(5)** *every load is at most the chance that the thing is open.* Ordinary numbers are open outside A and P, ordinary lengths outside D (one hub: also outside A), an anchor when it is in A, a piece always.

**Long lengths.** Let 1 ≤ r ≤ M−⌊0.8M⌋.

> **(6)** *The total load of the r longest lengths M−j, 0 ≤ j < r, is at least r−215δr−77ωH. For leaves, the open windows with parent below r lose by changes at most δr+20ωH of their total weight.*

*Proof.* By (3) and (1) the load is at least r(1−5δ)−R before changes. Opening windows keeps it: no mark in D is above 0.8M, and in the one-hub pass the contact of an open parent is counted with its anchor. If an edge had length M−j, j < r, with both first numbers in 0..M, then its mobile ends lie among the r numbers next to the two ends; at a site on a the number is M−j+a ≤ M, again among them. So a hit of F there is a hit of F(r): chance at most 2·(2δr+2C)·2/H for each edge. All other causes cost at most 72ω an edge, by the proof of (4) for both ends. Over at most H edges: 8δr+8C+72ωH. The factor costs at most 200δ(1+83δ)r ≤ 201δr. The constant 8C and the 1 in R ≤ ωH+1 are below ωH.

*Second claim.* All open windows together have anchor a with weight at most ξ. Hits of F: at most ξ(δr+C). Forbidden contact length: at most ωH+1 anchors a for each of the m₀ windows, each with chance at most 6ξ/(τH), so at most 6ξ(ωH+1). Forbidden length to the node before: given a, at most 10ω by the proof of (4), over all windows at most 10ω·(total weight of open windows), and this is at most ξH. Contact not positive: at most a\*+1 values of a, weight at most ξ each. ∎

**Properties L1 to L4** of [reserve](reserve.md) §5 hold: L1 by the shifts, since the exchange changes only the Z's; L2 by §4.2; L3 by 4/H ≤ 5/H; L4 because the nodes next to the two ends of an open path window are different and no edge joins two windows. So **Lemma P applies.**

## 5. The selection

**Lemma C** ([contacts](contacts_B.md) §§4, 5) now has all it takes: O2; supplies; the reserve (Lemma R); the laws (§4); the pair loads (Lemma P). It gives a step λ of the ladder, the windows (used in §4.2; they depend only on contacts and supplies, not on the laws), and the pair rule at listed sites. Two of its inputs in numbers:

* *The first parts fit* (§5.1 there): a contact takes a number with weight at most (1+η/100+40δ)/H, both tests pass with chance at least 1−4ξ = 1−0.04η, and the quotient is at most 1+η/4.
* *C₂ = 3/τ:* at a site of share x, a number y and the length of the same contact have load at most x(2+1/τ+1), counting open parents. The rest up to 3x/τ is room for Lemma P's bound, for H large.

Apply **Lemma Q** to the pieces' proposals together with the reserve's rows, which use objects of their own. At most 7H single objects come from the tree (pieces, numbers, lengths, anchors), 12H from the reserve. *Left out before:* proposals that use a number or length twice, weight at most 576K₀²(5/(ωτ))⁴ by Lemma P; pieces given up for the ladder, at most ωH/20 nodes and ωH/10 edges; proposals across a border of blocks, at most ωH/10.

* *Scores* (divided by 3K₀, error at most 3K₀eH ≤ ωH/10 after multiplying back): nodes placed; open windows; for each r, lengths among the r longest, and for leaves open parents below r. For the reserve: 1 for each of its rows.
* *Further counts:* those of Lemma R; the sizes of A, P, D, and of A∩[0, r); the three kinds of list below. **Each is within H^(q−1/3) of its mean. Lemma Q as stated gives only eH^q; the stronger form is what its proof shows (contacts §§3.4, 3.5), and that is what is cited.** *(With the constants of §2, e ≤ ω/(30K₀) is so small that eH^q would also do for the three kinds of list.)*

**The lists.** Local numbers; Q from O2, item 4.

1. For 0 ≤ j < Q/100: the offers of 𝒪 that can pay place S+j, with the number for the spare in P. *At least p₁Q/4.* (Mean at least p₁Q/2.)
2. For Q/100 ≤ j < M−⌊0.8M⌋: the x in [0.4j, 0.6j], with y = x+M−j. *Leaves:* x ∈ A, y ∈ P; at least p₁²j/11. *Paths:* for each pair (a, b) on offer, x, y ∈ P and |a−x|, |b−y| ∈ D, different; at least **p₁⁴j/11**. These two lengths lie between 0.33M and 0.55M, and agree for at most one x.
3. For each parity and each set of k given whole numbers in 0..M or less than 0.1H outside: the x of this parity in the middle fifth, x ∈ P, whose k distances to them are different, positive and in D. *At least* **2c(k)H** − O(k²), and so at least c(k)H, c(k) = p₁^(k+1)/40, for k ≤ 3, k = d and k ≤ g. The O(k²) are values x at which two distances agree. *If one of the given numbers is 0, its distance is x itself:* for leaf windows x must then be marked as a number and as a length. Lemma R, item 2, allows this pair of marks (J13).

One choice of the reserve enters at most a fixed number of terms of a list, and there are at most H^(g+d+100) counts. So Lemma Q covers them.

> **Result of the selection.** *There are marks A, P, D and pieces placed whole, but for open windows, without a clash, such that*
> 1. *at most 201δH mobile nodes and 402δH regular edges are not placed (the inside of open windows apart). All but at most 203δH members of A are anchors of open windows;*
> 2. *for 1 ≤ r ≤ M−⌊0.8M⌋ at most 215δr+80ωH of the r longest free lengths are missing. For leaves at most 201δr+22ωH members of A below r have no open window;*
> 3. *Lemma R, item 4, holds, and the lists have the sizes above. No number in P and no length in D is used by the selection.*

*Proof.* Items 1, 2: the means by (1), (4), (6), with the factor 1−200δ; all later losses and the errors of the scores together stay below ωH; a missed piece has at most twice as many edges as nodes. Anchors: open windows lose at most δH by changes, 200δµ by the factor, and |A| is within H^(2/3) of its mean µ. Item 3: Lemmas Q, R. ∎

Also µ ≥ 0.07p₁M (paths: pairs on offer) or p₁M (leaves).

## 6. The finish

Write T(j) = 215δj+80ωH+1, a bound for the missing lengths among the j longest. For j ≥ Q/100 we have ωH ≤ c₀δ²Q ≤ δ²j, so **T(j) ≤ 300δj.** The set D₀ is the set D of [opening](opening_B.md) §9 (renamed, as D is now the set of marked lengths); U is the set of unplaced nodes outside balls and fed components, without s and the inside of open windows.

| step | what is placed | why there is room |
|---|---|---|
| 1 | each missing length M−j, j < Q/100: by an offer from list 1 | at most T(Q/100) ≤ 3δQ lengths; each repair blocks at most 2 offers (the node, the number). 6δQ < p₁Q/4. The spare has no other placed neighbour (item 4; balls and fed components are not in the selection) |
| 2 | D₀ | at most S nodes, each with at most 2 placed neighbours; list 3 with k ≤ 2. Used so far of middle numbers: none (Fact 1); of marked short lengths: fewer than ωH, those between sites |
| 3 | the unplaced nodes of the balls | at most g placed neighbours; list 3, k ≤ g. Steps 2, 3 use at most (V+1)S numbers and ωH+(gV+2)S lengths, and a length spoils at most 2g numbers: below c(g)H by the choice of α |
| 4 | each other missing length M−j above 0.8M, *in order of decreasing length*: put y = x+M−j and x from list 2 into an open window | below |
| 5 | U∖D₀, each piece from a root; the rest of the fed components | at most 3 placed neighbours; list 3, k ≤ 3; below |
| 6 | s, on a number of the parity wanted (§7) | at most d placed neighbours; list 3, k ≤ d |
| 7 | the inside of all open windows, by Lemma R | §7 |

That each node sees only the neighbours named is (a), (b), (c) of [opening](opening_B.md) §9; that page's reading of the order is used as it stands.

**Step 4, leaves.** Put the leaf of the open parent on x at y. Of the at least p₁²j/11 entries are lost: numbers used by the opening, at most 2δj+2C; numbers used in step 1 and earlier in step 4, at most 2T(j) ≤ 600δj (the lengths repaired before are longer, so they are counted by T(j)); members of A below j without an open window, at most 210δj. Steps 2, 3 use middle numbers only. In all below 820δj < p₁²j/11.

**Step 4, paths.** At most T(0.2M+1) ≤ 45δH windows are used in this step, so at least µ/2 open pairs (a, b) remain. For one such pair the list loses at most 603δj entries to numbers, and at most 4T(j) ≤ 1200δj to short lengths used in this step; together below p₁⁴j/40. Steps 2, 3 have used E₁ ≤ (gV+2)S short lengths. One of them and one of the at most 0.2j+2 values x exclude at most 4 pairs, as a number is an end of one open pair only. So some pair loses at most 8E₁(0.2j+2)/µ ≤ p₁⁴j/100 to them, by the choice of α. An entry is left. The edges a–x, x–y, y–b then have lengths in D, M−j, and in D.

**Steps 5, 6.** At most 201δH nodes of U and, by the choice of α, δH others are placed greedily. So fewer than 203δH middle numbers are used, and at most 3·203δH+2·45δH+2δH ≤ 740δH short marked lengths. A number spoils one entry, a length at most 2k. For k ≤ 3 this is below 5000δH < c(3)H, for s below 1700dδH < c(d)H, by δ ≤ ρ/10⁶ and δ ≤ c(d)/(4000d).

**What has changed.** Let A′ be the anchors of the windows still open, P′ the unused numbers, D′ the unused lengths, all local. Counting nodes and edges inside the windows, |P′| = (k/2)|A′|, |D′| = (k−1)|A′|, k = 2 for leaves and 4 for paths.

* A′ ⊆ A, and A∖A′ has at most 203δH+45δH+δH < 250δH members.
* P loses at most 203δH+2·45δH+5δH < 300δH members (greedy steps, step 4, step 1, F). By the sizes, P′∖P has at most 300δH+2·250δH+2H^(2/3) members.
* D loses at most 740δH; D′∖D has at most 740δH+3·250δH+2H^(2/3) members.

So each set has changed in at most **2500δH ≤ ρM** entries. The numbers in A′ and P′ are different and lie in 0..M, for leaves in 1..M, as some site is on local 0. All lengths above ⌊0.8M⌋ are placed, so D′ lies in 1..⌊0.8M⌋.

## 7. Parity, and the end

Lemma R still asks that the sum of D′ has the parity of the sum of all ends (leaves: of all numbers in A′ and P′). Count modulo 2, with original numbers 0..N. An edge's length is the sum of its two numbers. The lengths 1..N have the same sum as the numbers 0..N.

**Leaf windows.** Every unplaced node is a leaf. So the sum of placed lengths is Σ deg(v)·(number of v) over placed v, minus the sum of A′. Hence

> sum of D′ − (sum of A′ and P′) ≡ Σ over placed v of (1+deg v)·(number of v) ≡ sum of the numbers at nodes of even degree.

*Even case:* all nodes of even degree are in E, so they are sites, and all sites have even numbers (O2, item 7). The windows are leaf windows: path windows would mean at least 4·0.11ηn nodes of degree 2, more than θ\*n/3. The sum is even. *Saved node:* s has even degree and is placed last, so its parity makes the sum even.

**Path windows** (only with a saved node). Every unplaced node has degree 2, so all nodes of odd degree are placed, and

> sum of D′ − (sum of the ends of A′) ≡ N(N+1)/2 − (sum of the numbers at nodes of odd degree).

The saved leaf s has degree 1 and is placed last: its parity makes this even.

*Local numbers.* Going from original to local subtracts X from each. Each open window has two ends counted, so the parity stays.

Now Lemma R, item 4, says that A′, P′, D′ are exactly the entries of disjoint window rows. Put the numbers of each row into the open window with its anchor. Every number 0..N and every length 1..N is then used once. **T is graceful**, given the results named at the top. ∎

## 8. N(η)

"n large" is used at finitely many places. Write λ\* for the last λ_I of a list, κ\* = κ(λ\*), A_c = g+d+100, and H ≥ n/2.

| where | enough |
|---|---|
| rounding, R | H ≥ 10⁴/ω² |
| Lemma O2, and C against ωH | n ≥ 10⁹(C+1)·g^(2ℓ+20)/(ηθωδ): each "large" there compares a fixed number with a share of n (my reading of §§4 to 6 there) |
| Chebyshev in Lemma 1, and in contacts §5.5 | n ≥ 10¹²(D\*+1)²/(η⁴β²) |
| listed sites have degree above D\*; borders of blocks | n ≥ 10⁴·D\*Λ′/(λ\*²ν) |
| Lemma P against κ; proposals with a repetition | H ≥ 10⁴K₀²(5/(ωτ))⁴/(κ\*·e) |
| Lemma R, "M large" | M ≥ 10⁴⁰/θ_R (rounding; my reading) |
| Lemma Q, deviations | H ≥ (10·A_c·Y)¹², Y = b(sλ\*)^(−K)+10⁵(g+d+1), b = 1000b₀Λ′/(λ\*²ν) |
| sizes of lists, H^(2/3) against shares of Q, j, H | H ≥ (10⁴/(qα·c(g)c(d)·p₁⁴))⁶ |

*For Lemma Q:* a tracked sum moves by at most Y for each choice, and H^(1/6) ≥ 10A_cY·H^(1/12) ≥ Y(A_c·ln H+…), as ln H < 4.5·H^(1/12). So the chance of any deviation above H^(2/3) is below 1/2.

> **N(η) := the largest of these numbers, over the four lists and all their runs (g, route, window, exchange).**

Each is a formula in the constants of §2. I do not evaluate it: even the first list cannot be written out.

**How many exponentials.** Say that x has *height* k if x, or 1/x for a small constant, is at most exp applied k times to a fixed power of 1/η. Products and fixed powers keep the height; x^y has the larger of (height of y)+1 and the height of x.

| list | δ | g | D₂, ℓ | s′, α, ω, θ, K₀ | c | λ_I | its part of N |
|---|---|---|---|---|---|---|---|
| even, many hubs | 0 | 2 | 2 | 3 | 4 | 5 | 5 |
| even, one hub | 5 | 5 | 6 | 7 | 8 | 9 | 9 |
| *θ\*, d* | | | | *7* | | | |
| saved node, many hubs | 8 | 8 | 9 | 10 | 11 | 12 | 12 |
| saved node, one hub | 12 | 12 | 13 | 14 | 15 | 16 | **16** |

**So N(η) has height at most 16.** Where they come from, in each list:

1. g^(K_path) in D₂: paths with many branch nodes (route C).
2. g^(−2ℓ) in s′: neighbourhoods of such a path.
3. s^(2K+2) in c: whole pieces of K₀ nodes are chosen at once.
4. (K+6)^I in the exponent of λ_I: the ladder.

In the first list g alone costs two (3^(128/η) in its exponent), which takes the place of step 1. Going from d to c(d) costs one. Fewer lists would save most: the two passes (many hubs, one hub) and the two parity cases each run everything again.

## 9. Check

[Folder](../../tools/meet/referee/check_middle_case/), `run.sh`, about a second. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `budget.py` | the inequalities of §§4 to 6 that compare constants, in fractions, for three η, three β, three d; the wishes of the opening on α, in logarithms | 792 hold |
| `laws.py` | §4.1 from the moves themselves, for three mixtures (type III): total of all lengths after exchange, rounding, shifts, site numbers. §4.2 exactly, for H = 12 | (2) and the bounds before (3) hold; a length is off by at most 0.0006, allowed 0.1 to 0.4; anchors keep their law exactly |
| `parity.py` | the two congruences of §7 on random trees with random numbers | 38704 cases, all right |
| `height.py` | the table of heights | 5, 9, 12, 16 |

*Not tested:* §4.3 and the selection on a tree, the finish on a tree, the wishes on θ (by hand). No graceful labelling was made.

**Where a referee should press.** (i) Fact 1, route by route. (ii) (2): that one bound for the total serves all rounding. (iii) (6), in particular the second claim. (iv) The order of steps 1 to 6: which marks each step spends. (v) The formulas for α and θ against every wish of the opening. (vi) The second and sixth rows of the first table in §8, which I read off the cited pages and which those pages do not state.

**For other pages (not changed here):** [reserve](reserve.md) §7, c(k): the words "for leaves, not equal to x" (J13). [Opening](opening_B.md): Fact 1 and the fixed ω as part of Lemma O2, or as a remark after it. [Supplies](supplies_B.md) §5, row "§14.3, rounding": (2) is shorter and needs no bound for a single node.
