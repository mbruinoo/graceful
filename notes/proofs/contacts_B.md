# The contacts, reader B's version (1 Jan 2027 UTC)

**Two statements, judged apart.**

| | says | verdict |
|---|---|---|
| **1. Lemma Q** (§§2, 3) | proposals that compete for numbers and lengths can be turned into an actual choice without conflicts, and *how small* two entries' common weight must be is an explicit power: κ = c·λ^(K+2)/b² | **holds**; a complete written argument, by hand, which leans on nothing outside this page |
| **2. Lemma C and its fit** (§§4 to 7) | edges at busy hubs, whatever their shares, can be handled by one of two passes, each a list of constants in one direction | **holds, given what §4 names**: the opening, the supplies, and Folz's §§4, 14, 15 |

Why it matters: in the proof for large trees the busy hubs were sorted by letting the tree grow and passing to limits, which says nothing about how large "large" is. Lemma Q puts a number in place of each limit. Lemma C then needs no gap in the hubs' shares. With [the opening](opening_B.md) and [the supplies](supplies_B.md) the constants of the middle case form at most four lists (§8), each written once for every g, route, kind of window and type of exchange.

**Status: Lemma Q is Proved (1 Jan 2027):** [first version](contacts.md), [referee A](../../tools/meet/referee/contacts_A.md), this page, [fresh reader](../../tools/meet/referee/contacts_fresh.md), no gap. **Lemma C** passed the same readers *given what §4 names*; it gets a status with the joined page, once [the reserve](../briefs/2027-01-01_reserve.md) is written out. All readers are AI; no mathematician has read it. No step is machine-only; the [programs](../../tools/meet/referee/check_contacts_B/) only test.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) (read only; nothing copied): Lemma Q is his Lemma 2.1 with constants, by his method (rounds, a failed attempt also uses up its entries, trimming, one good outcome for all counts). The pair rule (§5.1) is from his §15.1, who takes pairs from Younso; the single hub on 0 from his §14.4. From the first version: the ladder, the explicit bound, the two passes. From referee A: repairs C1 to C5. From the [opening's fresh reader](../../tools/meet/referee/opening_fresh.md): F1.

![three hubs with legs of 2 nodes, and the linear diagram](../../figures/contacts.png)

*A real tree with 17 nodes ([script](../../src/figs/contacts.py)). At the hub on 0 the number of a neighbour is the length of its edge; at the hub on 2 the length is the number minus 2. So number and length cannot be chosen independently.*

## 1. Words

| word | plain meaning | example |
|---|---|---|
| object | something that can be used once: a number, a length, a piece of the tree, or a pair | the number 12 |
| row | one proposal: the set of objects it would use | a leg of 2 nodes: itself, 2 numbers, 2 lengths |
| weight | how much of a proposal is wanted, between 0 and 1 | each of H numbers: 1/H |
| load of x; pair load | total weight of the rows that use x; that use both x and y | |
| choice; test of x | an independent random choice; a yes/no question about some of the choices, which says whether x is available | is 12 kept in reserve? |
| b | each test looks at ≤ b choices, and ≤ b tests look at each choice | |
| site, mobile, window, exchange node, losses | as in [supplies](supplies_B.md) §1 | |
| piece | a part of the tree placed as a whole, ≤ K₀ nodes | |
| contact | an edge from a mobile node to a site; each mobile node has at most one | 12 to 2 |
| cᵢ | local number of site i | c = 2 |
| share of a site | its number of contacts divided by H | 3 contacts, H = 17: 3/17 |
| listed site | share above λ; there number and length are asked for as one **pair** | |
| window parents of h, w(h) | neighbours of h of degree at most d₀ = 320/η that are parents of a leaf; their number | |

---

# Statement 1: choosing rows without conflict

## 2. Lemma Q

*Setting.* H is a whole number. There are

* at most C₁H independent random **choices** (any laws);
* **objects**: at most C₀H *single* ones and, for each i in a finite list, at most 2H *pair objects of i*. Each i has a number λᵢ with λ ≤ λᵢ and Σλᵢ ≤ 1, where 0 < λ ≤ 1;
* for each object x a **test** I_x ∈ {0, 1}, with chance p_x of a yes. Each test looks at ≤ b choices, each choice is looked at by ≤ b tests, b ≥ 1;
* **rows**: non-empty sets e of at most K objects (repetitions allowed), with weights w_e ≥ 0 of total at most C₀H, C₀ ≥ 1. The load of each x is at most p_x. The **pair load** of any two different objects is at most κ;
* at most H^A **scores**: each gives every row a number in [0, 1];
* at most H^A **further counts** Y. Each has a whole exponent q with 1 ≤ q ≤ A and is a sum of at most C₁H^q terms in [0, 1]; each choice enters at most C₁H^(q−1) of them.

> **Lemma Q.** *Let 0 < e ≤ 1 and put*
>
> *s = e/(20K(C₀+2)), c = (e·s^(2K+2)/(100K(C₀+2)))².*
>
> *If κ ≤ c·λ^(K+2)/b², and H is large (given K, e, C₀, C₁, λ, b, A), then there are an outcome of the choices and a set M of rows, no two with a common object and all using only objects whose test says yes, such that for every score a*
>
> *|Σ_M a_e − Σ a_e·w_e| ≤ eH,*
>
> *and every further count is within eH^q of its mean.*

*The proof gives more for the further counts:* each is within H^(q−1/3) of its mean (§3.4, last line of §3.5), so their error tends to 0 against H^q. Later pages use this form.

With no pair objects and κ → 0 this is Folz's Lemma 2.1. *b has to be there:* let every test have chance 1/2, and let x have k partners that all look at one coin, not the coin of x. With weights 1/(2k) the pair load is small, yet the weight left at x, when x is available, is 0 or 2 by that one coin.

## 3. Proof

N ≤ C₀H+2H/λ ≤ (C₀+2)H/λ is the number of objects (at most 1/λ values of i, at most 2H each).

**3.1 Rows left out at the start.** All later steps only lower loads.

* *Rows in which two tests look at the same choice.* For each x there are at most b² such y, each with pair load ≤ κ. Weight at most N·b²κ ≤ 0.01eH.
* *Rows with a single object of chance below s*, weight at most C₀sH; *rows with a pair object of i of chance below sλᵢ*, weight at most Σᵢ 2H·sλᵢ ≤ 2sH.

Now every object in use has p_x ≥ sλ, and the tests within a row are independent.

**3.2 The first update.** Draw the choices. Give each row the weight v_e = w_e·Π_{x∈e}(I_x/p_x). By independence within the row, **the mean of v_e is exactly w_e**, and v_e = 0 if an object of e is not available. The new load at x is I_x·Z_x with

> Z_x = Σ_{e∋x} (w_e/p_x)·f_e, f_e = Π_{y∈e, y≠x} I_y/p_y; the mean of Z_x is (load of x)/p_x ≤ 1.

*Variance, with shared tests.* Fix e ∋ x. If g ∋ x is another row (or e itself), f_e and f_g are independent unless some z ≠ x in g looks at a choice that some y ≠ x in e looks at. There are at most K·b·b = Kb² such z (y itself is among them if its test looks at anything; if not, it is constant). Each is an object *other than x* in a row with x, so these g have total weight at most Kb²κ. For them the mean of f_e·f_g is at most max f_g·(mean of f_e) ≤ (sλ)^(−(K−1)). Therefore

> Var Z_x ≤ Σ_e (w_e/p_x)·(Kb²κ/p_x)·(sλ)^(−(K−1)) ≤ Kb²κ·(sλ)^(−K),

by Σ_e w_e/p_x ≤ 1 and 1/p_x ≤ 1/(sλ). It does no harm that I_x itself may be tied to the f_e: only I_xZ_x ≤ Z_x is used below.

*Trimming.* Call max(0, I_xZ_x−1) the excess at x. Its mean is at most the mean of max(0, Z_x−1), so at most the square root of Var Z_x. Go through the objects; at each one whose load is above 1 scale its rows down to load 1. Scaling lowers loads elsewhere, so the total weight lost is at most the sum E of the excesses. Mean of E ≤ N·(Kb²κ)^(1/2)(sλ)^(−K/2).

The choices are now fixed (§3.4 says how). **From here on no test plays any part**; b does not occur again.

**3.3 The rounds.** There are m = ⌈ln(1/s)/s⌉ rounds. Let u_e be the weights at the start of a round, D_x ≤ 1 the loads, W the total weight, κ′ a bound for the pair load. *Attempt* each row independently with chance s·u_e. An object is *free* (J_x = 1) if no attempted row uses it. Its chance is P_x = Π_{e∋x}(1−s·u_e) ≥ 1−sD_x ≥ 1−s. New weights: v_e = (1−s)·u_e·Π_{x∈e}(J_x/P_x), then trimming as before. Attempted rows that meet no other attempted row go into M for good. All others are discarded, and their objects are not used again. So all rows of M are disjoint, and they are available, because v_e = 0 after the first update if they are not.

*Nearly independent.* For a set A of at most 2K objects,

> mean(Π_{x∈A} J_x) / Π_{x∈A} P_x = Π_{g: |g∩A|≥2} (1−s·u_g)^(−(|g∩A|−1)).

Each factor is at least 1. Since |g∩A|−1 is at most the number of pairs in g∩A, the sum of (|g∩A|−1)u_g is at most the sum of the pair loads in A, at most 2K²κ′. With 1/(1−t) ≤ e^(2t) for t ≤ 1/2, the ratio lies between 1 and e^(4sK²κ′) ≤ 1+ε, **ε := 2Kκ′** (as s ≤ 1/(4K) and 4Kκ′ ≤ 1).

* *Mean of scores.* (attempted score)+(score under v) has a mean between 1 and 1+ε times the old score: error at most εW.
* *Mean load.* Z_x = ((1−s)/P_x)·Σ_{e∋x} u_e·f_e, with f_e the product over the other objects of e. Its mean is at most (1+ε)(1−s)D_x/(1−sD_x) ≤ 1+ε.
* *Variance.* If e, g ∋ x share nothing but x, the covariance of f_e, f_g is at most ε: the joint mean is at most 1+ε, the single means at least 1. If they share more, the mean of f_e·f_g is at most (1−s)^(−K)(1+ε) ≤ 2, and for fixed e these g weigh at most Kκ′. So Var Z_x ≤ ε+2Kκ′ = 4Kκ′, and the mean excess at x is at most ε+2(Kκ′)^(1/2) ≤ 3(Kκ′)^(1/2).
* *Collisions.* The mean number B of meeting pairs of attempts is at most Σ_x (sD_x)²/2 ≤ s²·ΣD_x/2 ≤ s²KW/2. At most 2B rows are discarded. *Here loads are added over objects, which gives K times the weight, however many pair objects there are. So no 1/λ enters.*
* *Growth.* In one round a weight grows by at most (1−s)^(1−K). Over m rounds this is at most s^(−2K), because m·(−ln(1−s)) ≤ 2·ln(1/s). With the first update, in every round

> κ′ ≤ κ·(sλ)^(−K)·s^(−2K) ≤ c·λ²·s^(−3K).

**3.4 One outcome for everything.** In the first update, and again in each round, track: each score (attempted plus provisional), the total provisional weight and, in the first update, each Y/H^(q−1). One choice moves a tracked sum by at most Δ, which does not depend on H:

* first update: b tests, each touching provisional weight at most (sλ)^(−K); for Y: 2C₁;
* rounds: a row attempted or not touches at most K objects, each with provisional load at most (1−s)^(−K) ≤ 2, and one attempted score: Δ = 2K+1.

Reveal the choices one by one. The i-th step changes the conditional mean by some dᵢ with mean 0, |dᵢ| ≤ Δ and mean square at most rᵢΔ²; here rᵢ = 1 in the first update, and rᵢ = s·u_g for an attempt (two values that differ by at most Δ, one with chance s·u_g). By e^t ≤ 1+t+t² for |t| ≤ 1, with t = dᵢ/(ΔH^(1/2)), the tracked sum z minus its mean satisfies

> mean of exp(±(z−mean)/(ΔH^(1/2))) ≤ exp(Σrᵢ/H) ≤ exp(C₀+C₁).

*(Σrᵢ is bounded by the number of choices at the start, and by sW in a round, however many rows there are.)* So a deviation above H^(2/3) has chance at most 2exp(C₀+C₁−H^(1/6)/Δ). There are at most 2H^A+1 tracked sums, so for H large all stay within H^(2/3) with chance above 1/2. By Markov's inequality E+2B is at most twice its mean with chance at least 1/2. So one outcome does both. Take it, and go on.

**3.5 The sum.** The weight obeys W_new ≤ (1−s)(1+ε)W+H^(2/3), and ε ≤ s/4. So the W's add up, over all rounds, to at most 2C₀H/s+o(H), and the last is at most 1.1·sC₀H+o(H). Drop the rows left at the end.

| loss, in units of H | at most |
|---|---|
| rare objects | (C₀+2)s |
| collisions, twice the mean | 2·s²K·2C₀/s = 4KC₀s |
| left at the end | 1.1·C₀s |
| *these three together* | 7K(C₀+2)s = 0.35e |
| excess, twice the mean: 2N[(Kb²κ)^(1/2)(sλ)^(−K/2)+3m(Kκ′)^(1/2)]/H | 6(C₀+2)(m+1)(Kc)^(1/2)s^(−3K/2) ≤ 0.06e |
| tests with a common choice | 0.01e |
| means off by ε | m·ε·2C₀ ≤ 0.01e |
| deviations | (m+1)H^(−1/3) → 0 |

In the excess line the factor λ^(K+2) in κ leaves, under the root, λ² after λ^(−K); its root λ cancels the 1/λ in N. And m+1 ≤ s^(−2). The sum is below e. The further counts are fixed in the first update, within H^(q−1)·H^(2/3). ∎

*Which constants "small" depends on:* K, e, C₀, λ and b, and nothing else of the tree.

---

# Statement 2: hubs of every share

## 4. Lemma C, and what it takes from elsewhere

> **Lemma C.** *Let 0 < η < 1/2. There are β > 0 and finitely many lists of constants, all determined by η (and by θ\*, d in the lists with a saved node, §7), such that for every large tree with at least ηn leaves and ηn non-leaves one of two passes applies:*
>
> * ***many hubs:*** *w(h) < βn for every node h;*
> * ***one hub:*** *w(h) ≥ βn for some h. Then h is the only feeder, has local number 0, and all windows are leaf windows with parent next to h.*
>
> *In either pass: pieces with at most ωH/20 nodes and ωH/10 edges can be given up so that, for some λ > 0 bounded below by a constant of that pass, every site that keeps a contact has share above λ (listed) or at most κ(λ) (not listed). There are ⌊τH⌋ windows, and none has its parent at a listed site, except at h in the one-hub pass. All other edges at listed sites are asked for in pairs, and the rows then satisfy the hypotheses of Lemma Q with an error e fixed before λ. In each pass every constant depends only on earlier ones. The one-hub pass takes β as an input; the many-hubs pass, which defines β, takes nothing from the other.*

| taken from | what |
|---|---|
| [opening](opening_B.md), Lemma O2 | items 3 to 6 and 8; the clause *one feeder on local 0* with σ = β; its E contains all nodes of degree above D\* |
| [supplies](supplies_B.md), Lemma 1 and the corollary | windows, 𝒞, 𝓛, 0.98ηn mobile nodes without contact; each single node has each number with weight (1+O(τ/η³))/H |
| Folz §4 (Lemma 4.2) | the reserve: marks A (window parents), P (numbers), D (lengths), each entry with chance at most ξ; A and D exclude each other for leaf windows; each mark looks at ≤ b₀ choices and conversely; size ρ of the changes it can absorb. His errors o(H) are used here as eH with e small against ρ: his repair then starts from O(ρH)+O(eH) missing entries in place of O(ρH)+o(H) |
| Folz §14 | the laws of numbers and lengths, each node with its own random shift; total use of each entry at most its supply after the factor 1−C₀δ |
| Folz §15.2 | two different entries of one piece have pair load O(1/H) (constant from K₀, ω, τ), *except* a number together with the length of that node's contact, when they are asked for separately |

The random shifts matter: if one number fixed all other entries of its piece, pair loads would be of order 1, and the selection would fail (§9, toy).

**ω is a number fixed in advance.** (Referee A's C2, with the opening's fresh reader's F1.) With q that of the route and of g, put

> ω := 0.9·c₀δ²qα in route A (q = 1/10) and route B (q = 1/(10L)); ω := c₀δ²qα/2 in route C.

*It is small enough:* in A, B we have S = ⌊αn⌋, so Q ≥ qS ≥ 0.9qαn for n large; in C, S ≥ αn/2. So ωH ≤ c₀δ²Q. *The sites still fit:* at most ωH sites, numbers at most δωH. Item 5 as stated speaks of Q, which may be larger than qS, so look at its proof. With H ≥ (1−α)n and α ≤ 1/20:

| route | sites | largest number against δωH |
|---|---|---|
| A | 15S/ρ ≤ ωH | 75Λ′S/ρ: needs ρ ≥ 834Λ′/(c₀δ³)·n/H; the page has 1000 |
| B | 27S/g ≤ ωH | 4050LS/g: needs g ≥ 45000L²/(c₀δ³)·n/H; the page has 50000 |
| C | 2θn ≤ ωH | 10θnΛ′; θ is chosen after ω |

*A second way, from item 5 as stated and the size of 𝒪:* use Lemma O2 with c₀/20 in place of c₀. In each route 𝒪 may be taken with Q ≤ 6qS (A: Q ≤ S/5+1; B: one centre in L slots below S/5; C: 64Λ nodes on each of t paths, against 14Λt). Then there are at most 0.3·c₀δ²qS sites, while ωH ≥ 0.47·c₀δ²qS; for the numbers the same with one more δ. Both ways agree.

*The q must be the route's own.* The least q of all routes, that of C, is smaller than 1/g. With it B would fail: its number of sites would be compared with something below S/g.

*Which quantities of the tree are real numbers, and may therefore not enter a list?* Q/H, S/n, n/H, the share of windows after rounding, the number of regular edges over H, µ/H, s₀/w, the λᵢ. After the choice of ω each is used only through a bound from η or from an earlier constant. In particular c in Lemma Q is explicit, so no limit over trees hides in it.

## 5. Proof of Lemma C

**Order of the work.** Opening → pieces → shares and ladder (§5.3) → list → windows (§5.4 or 5.5) → exchange and laws → pairs (§5.1) → Lemma Q. The shares count contacts of all pieces, windows or not, so they are known before the windows.

Constants: K = 3K₀+8 (a row is a piece with at most K₀ numbers, K₀−1 inner lengths and K₀ contact lengths, or a row of the reserve); ν = ω/(40K₀); e = the smaller of ω/(30K₀) and a small part of ρ. (So eH is also small against Q and against every list c(·)H of §8, since ωH ≤ c₀δ²Q and c₀, δ, α come after the c(·).) Scores count nodes and edges, at most 3K₀ a row; divided by 3K₀ they lie in [0, 1], and the error is at most 3K₀eH ≤ ωH/10.

### 5.1 Pairs at listed sites

Let λ be given and site i listed: λᵢ > λ. It has more than λH ≥ λn/2 neighbours. At most 4/λ nodes have that many. For n large λn/2 > D\*, so these nodes are all in E, and item 6 gives

> cᵢ ≤ 20·(4/λ)·Λ′ = 80Λ′/λ.

*Blocks.* Cut the line into blocks of W = ⌈320Λ′/(λν)⌉ numbers. Drop the rows in which a contact at a listed site has its number y and its length y−cᵢ in different blocks. At each border these are at most cᵢ numbers, each with weight at most 2λᵢ. In all at most (H/W+2)·2·max cᵢ ≤ νH for H large, hence 3K₀νH ≤ ωH/10 nodes and edges.

*The rule.* A number y passes its *ordinary test* if it is in none of A, P; a length, if it is not in D, nor in A in the one-hub pass. Let bᵢ(y) be the weight of all rows left in which a contact of site i has number y, and aᵢ(y) the chance that y and y−cᵢ both pass. Give the sites disjoint intervals in [0, 1), of lengths (1+χ)λᵢ with χ = η/4. Draw one uniform number for each block. The pair (i, y) is *available* if y and y−cᵢ pass and the block's number lies in the first bᵢ(y)/aᵢ(y) of site i's interval. A single number (or length) is available if it passes and lies in no available pair.

* *The intervals fit.* At most n−0.98ηn contacts, so Σλᵢ ≤ 1−0.9η for α small, and (1+η/4)(1−0.9η) < 1.
* *The first parts fit.* A contact takes a given number with weight (1+O(τ/η³)+O(δ))/H. This holds node by node, so also for exchange nodes and the leaves of 𝓛, however many one site has. So bᵢ(y) ≤ (1+O(τ/η³+δ))λᵢ, and aᵢ(y) ≥ 1−4ξ. The quotient is at most (1+χ)λᵢ for τ, δ, ξ small after η.
* *Load = chance for pairs:* the chance of (i, y) is aᵢ(y)·bᵢ(y)/aᵢ(y) = bᵢ(y).
* *Nothing twice.* All pairs with the number y use the same block number, as do all pairs with the length d, since number and length lie in one block. This number lies in at most one site's interval. So these events exclude each other.
* *Singles.* So the chance of a single entry is its ordinary chance minus the sum of the bᵢ of its pairs, and its load is the ordinary load minus the same sum. Load ≤ chance survives.

*How many tests share a choice.* There are fewer than 1/λ listed sites. A mark decides about its entry, the pairs of this entry and their other ends; a block number about 2W single entries and at most W/λ pairs. Conversely a test looks at no more marks than that, and at one block number. So

> b ≤ 1000·b₀Λ′/(λ²ν).

### 5.2 What the other sites need

At a site of share x that is not listed, number and contact length are asked for singly. A number and a length determine the site, since sites have different numbers. Each contact takes a given number with weight at most C₂/H, also as a window parent; so this pair of entries has load at most C₂x. All other pairs of objects have load O(1/H); for a pair object this follows as for a single number, as it fixes one node's number. So for H large the hypothesis of Lemma Q is C₂x ≤ cλ^(K+2)/b² (C₂ taken a little larger than needed, to cover the O(1/H)), that is

> x ≤ **κ(λ) := c₁·λ^C, C = K+6, c₁ = c·ν²/(10⁶·b₀²Λ′²C₂)**, c from Lemma Q for K, e, C₀.

*Number and length in one block.* If such a site has cᵢ < W, its contacts mostly have number and length in the same block. Then the two tests share the block number, and §3.1 leaves the row out. That is paid for there, in N·b²κ. It is indeed little: site numbers are multiples of Λ′, so at most W/Λ′+1 sites have cᵢ < W, each with share at most κ(λ).

### 5.3 The ladder

I = ⌈40K₀/ω⌉; λ₀ a small constant (below β/4 in the one-hub pass); λ_{j+1} = κ(λ_j). All contacts together are at most 2H. The steps (λ_{j+1}, λ_j], j < I, are disjoint, so for one j the sites with share in it have at most 2H/I contacts together. Give up each piece with such a contact: at most 2H/I pieces, so at most 2K₀H/I ≤ ωH/20 nodes and at most (2K₀−1)·2H/I ≤ ωH/10 edges (inner edges and contacts). Put λ = λ_j. Every site with a contact left has share above λ_j or at most κ(λ_j).

*Shares are those before giving up.* Giving up lowers loads and not λᵢ. In §3.1 the dropped weight is measured by sλᵢ, so a listed site with few contacts left does no harm. The exchange and the laws are computed with these pieces present; their rows are then dropped.

### 5.4 Many hubs

Let λ_I be the last step for the list in use. Put **β := the smallest ηλ_I/2000 over the finitely many lists of this pass** (g: at most 128/η+1 values; three routes; two kinds of window; three types of exchange; §7).

*Leaf windows.* There are fewer than 1/λ_I listed sites, and each has at most w(i) < βn window parents. So fewer than ηn/2000 of the supplies' windows have their parent at a listed site. At most ωH/20 more lie in pieces given up. Of the ηn/600 windows at least ηn/1000 are left, more than τH. Take ⌊τH⌋ of these. Each has its parent at a site that is not listed, or has no contact. There its contact is covered by §5.2. *Path windows* have no contact; drop those in pieces given up.

*Why not use windows at a listed site?* Let a be the number of a window parent at site i, with cᵢ > 0. The single length a−cᵢ is available more often when a is marked, because the pair (i, a) is then not. The two tests look at the same choice in *every* such row, so §3.1 would leave all of them out (up to 3.8 times as often in the program).

### 5.5 One hub

Let w(h) ≥ βn, β given. Run the list again with τ ≤ β/10, λ₀ < β/4, and α small after β.

*Opening.* The w(h) window parents are no leaves and have degree at most 320/η. So the clause *one feeder on local 0* applies with σ = β.

*Windows at h.* They are not those of the supplies' Lemma 1, so count them.

| step | window parents at h |
|---|---|
| all | at least βn |
| less those that are sites or removed, or next to a removed node, or with only leaves that are sites. By (0) of the supplies these are at most 2·(losses), and losses are at most βn/8 for α small | at least 0.75βn |
| no two are adjacent, as both are next to h; each has h as its only site neighbour; windows are disjoint and no edge joins two | |
| now toss the supplies' coins (chance 1/(2d₀) for each candidate for 𝒞, chosen without looking at windows) and keep the windows with no node of 𝒞 in or next to them: each hangs on at most d₀+1 coins | on average at least 0.499·0.75βn > 0.37βn |
| one coin belongs to a node of degree at most D\*, so it touches at most D\*+1 windows; Chebyshev, n large | at least βn/3 |
| less those in pieces given up, at most ωH/20 | at least βn/4 > τH |

The other counts of Lemma 1 (𝒞, 𝓛) do not involve the windows and hold at the same time. The ⌊τH⌋ windows used take at most d₀τH ≤ ηn/20 leaves from 𝓛, as τ ≤ η²/6400; so Lemma 1's item 3 holds. Windows not used are ordinary nodes.

*The pair.* A window parent on a at h has a contact of length a−0 = a. Let the object "place a in A" stand for both, and let a length in A be available to nothing else. Since A and D exclude each other, the ordinary supply of the length a falls by the chance that a is in A. *All* windows are at h, so the demand for the length a by ordinary rows falls by the same amount. No pair of entries is left over. Other contacts of h are ordinary pairs (c = 0). h is listed: its share is at least (βn−losses)/H > β/2 > λ₀, so it is never on the ladder. ∎

This proves Lemma C from what §4 names. ∎

## 6. The constants of one pass

> η (β) → d₀, χ → τ → γ, ξ → ρ, b₀, C₀, C₂ → c₀ → δ → L, Λ′, Λ → g₀ → g → ℓ, s′, K₁, V → c(g) → q → α → **ω** → θ, D\* → K₀ → K, ν, e → s, c → c₁, C, I → λ₀ > … > λ_I → β (many hubs)

* λ enters b, W, κ only. Nothing to the left of λ₀ looks at λ or β, except β as an *input* of the one-hub pass (in τ, g₀, α, λ₀).
* C₂ needs τ only, c₁ needs Λ′, b₀, ν, c. All are earlier.

**Finitely many.** Every entry is a number once η (and β, θ\*, d), g, the route, the kind of window and the type of exchange are given. This is where a fixed ω is needed; before, the minimum in §5.4 ran over a continuum and could have been 0.

## 7. What a fixed ω changes in the opening

To be changed in [`opening_B.md`](opening_B.md) (not touched here):

| where | now | put |
|---|---|---|
| §7, Budget | ωH = c₀δ²Q | ω as in §4 above; then ωH ≤ c₀δ²qS ≤ c₀δ²Q, and R = ⌈ωH⌉ |
| §7, "Item 5 says" | | at most ωH sites, numbers at most δωH ≤ δR, *by the proof of item 5* (table in §4), or from its statement with c₀/20 and Q ≤ 6qS |
| §10, lists | S, Q → ω | q, α → ω, one for each g and route |
| §10, "finitely many" | asserted | now true |
| §8, §9 | use ωH ≤ c₀δ²Q, or a\* ≤ δR | unchanged: ωH enters only as an upper bound for losses, Q only as a lower bound |

**How far it reaches** (F1). Without it, β is doubtful; the one-hub pass takes β, so its θ is doubtful too; hence θ\* and d, and both lists with a saved node. With it the order is: even lists (many hubs → β → one hub) → θ\*, d → saved-node lists (many hubs → β′ → one hub) → n. I followed Lemma C through all four. In the even case the windows are leaf windows, and β is the minimum over the even lists only. In the saved-node lists θ\*, d are extra inputs and s is left out of the selection, one piece. A tree with w(h) exactly βn belongs to the one-hub pass. No list receives anything from a later one.

## 8. All four pieces in one line

> **η (and β in a one-hub pass; θ\*, d with a saved node) → d₀, supplies, χ → τ → γ, ξ → ρ, b₀, C₀, C₂, c(1), c(2), c(3), c(d), c₁′ → c₀ → δ → L, Λ′, Λ → g₀ → g (finitely many) → K_path, D₂ → ℓ → s′ → K₁, V → c(g) → q → α → ω (one for each g and route) → θ, D\* → K₀ → K, ν, e → s, c → c₁, C, I → λ₀ > … > λ_I → β (many hubs) → next list → n**

(K_path is the opening's K, c₁′ its c₁.) The pieces are supplies, opening, contacts, parity. Each constant uses only what is to its left; the program checks this table of dependences for the four lists. *Size:* not computed.

## 9. My check

**Verdicts.** *Lemma Q:* **holds**; I found no gap. *Lemma C and the fit:* **holds given §4**; I found no gap and no circle. It rests on my reading of Folz's §§4, 14, 15, above all on two sentences: that his reserve accepts errors eH for o(H), and the pair loads of §15.2.

**What I attacked hardest.** (1) *The variance with shared tests* (§3.2): also when the test of x is tied to its partners'; when all partners hang on one coin; whether the count Kb² can miss a row (no: z is never x); whether shared tests come back in the rounds (no: they are settled before). (2) *A fixed ω:* both ways in §4, and every real number of the tree listed there.

**Programs** ([folder](../../tools/meet/referee/check_contacts_B/), `run.sh`, about 2 minutes). What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `constants.py` | all inequalities of §3 with the constants of the lemma, 864 choices of K, e, C₀, λ, b; ω in 54 choices; §5; the order of §6 in the four lists | hold; total error at most 0.30e; sites use at most 0.901 of their room; with the least q of all routes B fails in all 54 |
| `selection.py` | 320 small systems with shared tests, all outcomes, in fractions; half built to share as much as possible; a hill climb on the weights | every mean exact; variance at most 0.031 of the bound, 0.046 after the climb; rounds as in §3.3 |
| `pairs.py` | the pair rule at 120 entries, all outcomes in fractions | pairs available with exactly their weight, singles exactly the rest, nothing twice; windows at a listed site: 1.17 to 3.77 times as often as independence |
| `passes.py` | the whole selection on a toy, legs of 2 nodes at hubs; the ladder on 3000 sets of shares; the count of §5.5 on 60 random trees | below |

*The toy.* No number, length or piece was ever used twice. The share placed is well below 1 at these sizes. With three listed hubs and step s = 0.05 it is 0.66, 0.82, 0.81 at H = 1600, 8000, 40000; with s = 0.02 it is 0.75, 0.83, 0.92; one further run with s = 0.01 and less thinning gave 0.93 at H = 20000. So it grows with H and with finer steps, as it should, but the toy does not show it near 1: the steps are far coarser than the lemma's, and a hub of share 0.05 gets few blocks. *My first toy stayed at 0.47 for every H.* The cause was in the toy: a parent's number fixed its leaf's number, so pair loads were of order 1. It is kept as "NO shift", as an example that the hypothesis on pair loads is needed.

*Not tested:* the power K+2 itself, the ladder with its real constants, the reserve, whole trees.

## 10. Arguments changed

Those in bold should be pressed by a fresh reader.

| | change from the first version |
|---|---|
| **1** | **Lemma Q is proved in full here**, with explicit s and c. The first version said "follow his proof" |
| **2** | **Power K+2 in place of 3K+2**: the variance is bounded by one large factor, not three. So C = K+6 |
| 3 | the joint chances in a round are computed by an exact product formula; collisions and the rest are summed as a geometric series, so s is a fixed multiple of e |
| 4 | C₀H single objects, C₀ from the reserve (C3); rows with a shared choice are left out inside the lemma |
| **5** | **a fixed ω for each route and g** (C2, F1), with a second derivation from the statement of item 5; the list of real numbers of the tree |
| **6** | **no windows at listed sites** (C1). So β has one use only, to count them: β = ηλ_I/2000 in place of λ_I/2. At other sites the window parents' contacts are covered by the site's share |
| 7 | shares and ladder come before the choice of windows; windows in pieces given up are subtracted |
| 8 | §5.5: the windows at h are counted from the start, with the supplies' coins (C4) |
| 9 | nodes and edges counted apart when pieces are given up (C5); 80Λ′/λ for 160Λ′/λ, from the opening's item 6 |
| 10 | K = 3K₀+8, which also covers the reserve's rows |
