# Edges at hubs of middling share (1 Jan 2027 UTC)

**The edges at busy hubs can be handled with constants in one direction, with no gap in the hubs' shares (Lemma C). Two devices do it: shares on a ladder of fixed powers, one cheap step of which is given up; and two passes through the constants, "many hubs" and "one hub".** The brief's first test, many hubs of middling share with legs of 2 nodes that carry all the leaf parents, was tried first and passes (§2), so the early stop did not fire.

Why it matters: this is use 3 of [the gap in the degrees](../no_gap_in_degrees.md) and assumption 2 of [the opening, version 2](opening_v2.md) §8. With the opening and [the supplies](supplies.md), the constants of Folz's middle case now form one list without a circle (§6), *apart from parity*, which is being written separately. So nothing is claimed yet about the tower.

**Status: a written argument by one AI, unrefereed.** It rests on Lemma O2 ([referee: no gap found](../../tools/meet/referee/opening_v2_A.md)) and on the supplies *as repaired by* [their referee](../../tools/meet/referee/supplies_A.md) (R1 to R6). [Brief](../briefs/2027-01-01_contacts.md). **Method and credit:** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§2, 13.1, 14.4, 15.1, 15.2 (read only), who takes the pairs from Younso: number and length in one request, one random number per block, the single hub on 0. Ours: the ladder, the bound it needs (Lemma Q), and the two passes.

![three hubs with legs of 2 nodes, and the linear diagram](../../figures/contacts.png)

*A real tree with 17 nodes ([script](../../src/figs/contacts.py), which finds and checks the labelling). At the hub on 0 the number of a neighbour **is** the length of its edge. At the hub on 2 the length is the number minus 2, at the hub on 4 minus 4. So number and length cannot be chosen independently.*

## 1. Words

| word | plain meaning | example |
|---|---|---|
| site, mobile, window, exchange node, losses | as in [supplies](supplies.md) §1 | |
| contact | an edge from a mobile node to a site; each mobile node has at most one | 12 to 2 |
| cᵢ | local number of site i; a contact of length d at site i has its mobile end on d+cᵢ | c = 2 |
| share of a site | its number of contacts, divided by H | 3 contacts of H = 17: 3/17 |
| listed site | share above λ; number and length are asked for as one **pair** | |
| pair load | the largest total weight of proposals that use the same two entries | one hub, asked separately: 1/2 |
| entry | a number or a length | |
| shared tests, b | one random choice decides about at most b entries, and one entry hangs on at most b choices | |
| w(h) | how many neighbours of h are parents of a leaf and have degree at most d₀ = 320/η | |
| pass | one run through the list of constants | |

Folz's other letters: K₀ largest piece, ω budget for losses (ωH), τ share of windows used, ξ bound for the chance of a mark, φ share of mobile nodes without contact.

## 2. First test

J hubs, each with the same number of legs of 2 nodes; H/2 leg parents. Each parent at hub i wants a number y and the length y−cᵢ. [The program](../../src/no_gap/contacts_check.py) runs a toy version: entries are free with chance 0.95, then parents are placed by Folz's rounds.

| hubs J | number and length asked separately: placed / wanted | asked as pairs |
|---|---|---|
| 1 | **1.771** | 1.001 |
| 2 | 1.216 | 0.998 |
| 4 | 1.049 | 0.993 |
| 16 | 0.956 | 0.996 |
| 64 | 0.929 | 0.984 |

Separately, the count is wrong by a fixed share when J is small, since the two tests are treated as independent and are not. The error fades as the pair load 1/(2J) falls. (0.93 is the cost of the coarse rounds; 0.984 that of the block borders.) **No J is bad for both ways.** The same holds for windows: if 1/J is below a certain β, the pairs (parent, contact) have small load; otherwise one hub carries a share β of n, and that hub alone serves, on local 0. What had to be shown is that β can be fixed before the tree is looked at.

## 3. The statement

> **Lemma C.** *Let 0 < η < 1/2. There are β > 0 and finitely many lists of constants, all determined by η, such that for every large tree with at least ηn leaves and ηn non-leaves one of two passes applies:*
> * ***many hubs:*** *w(h) < βn for every node h. Any windows from the supplies may be used;*
> * ***one hub:*** *w(h) ≥ βn for some h. Then h is the only feeder and has local number 0, and all windows are leaf windows with parents at h, at least βn/3 to choose from.*
>
> *In either pass there is λ > 0, bounded below by a constant of that pass, such that, after giving up pieces with at most ωH/10 nodes and edges, every site has share above λ (listed) or at most κ(λ), where κ(λ) is as small as the selection needs when the listed sites are treated in pairs. Each pass is a list in which every constant depends only on earlier ones. The one-hub pass uses β; the many-hubs pass, which defines β, uses nothing of the other.*

(The even case and the saved node for parity are a separate choice, made before this one; see §6.)

## 4. Lemma Q: how small is "small"?

Folz's Lemma 2.1 chooses disjoint rows when the pair load tends to 0. With a ladder we need to know what "small" depends on.

> **Lemma Q.** *In the setting of his Lemma 2.1 let each row use at most K objects, one of them from a set of at most 2H ("its piece"), and let scores be at most 1. Let there be at most 4H single objects and, for each listed site i, at most 2H pair objects, with λᵢ ≥ λ and Σλᵢ ≤ 1. Let tests be shared at most b times, both ways. For every e > 0 there is c = c(K, e) > 0 such that pair load at most*
>
> *κ = c·λ^(3K+2)/b²*
>
> *is enough for error eH in all scores, if H is large.*

*Proof.* Follow his proof and keep the constants. Let s = s(K, e) be his step, called δ there.

*Start.* Drop rows using a single object of chance below s, or a pair object of site i of chance below **sλᵢ**. Cost at most 4sH+Σ 2sλᵢH ≤ 6sH. Now every test has chance at least sλ, so a row's weight grows by at most P = (sλ)^(−K). Within a row the tests are independent, so the mean weight of each row is unchanged. The new load at x is the test of x times a sum Z over the rows at x. Two rows at x contribute to the variance of Z only if they share another object or a test. For a fixed row these others have total weight at most K·(b²+1)·κ. So Var Z ≤ 2P³Kb²κ.

*Rounds.* There are m rounds, m depending on s only. Over all of them weights grow by at most a further factor s^(−3K), so the pair load stays below P′κ, P′ = P·s^(−3K). In a round, tests at up to 2K objects are independent up to an error C_K·P′κ. So Var Z ≤ C_K·P′κ again, and the mean weights are right up to that factor.

*Sum.* There are at most 6H/λ objects, so all excess loads together are on average at most

(6H/λ)·(m+1)·C·(λ^(−3K)·b²κ)^(1/2), C = C(K, s),

at most eH/4 for κ as stated. Collisions: in each round at most s²ΣD² with loads D ≤ 1. ΣD is at most K times the total weight, so at most 2KH *however many pair objects there are*. Over m rounds this is O(K·s·log(1/s))·H. The rows left at the end weigh O(s)H. Choose s. The choice of one good outcome changes each tracked sum by a bounded amount per test; the bound may depend on everything so far, as H comes last. ∎

*The same for rows whose own tests are shared* (he drops them): at most (6H/λ)·2b² pairs of objects, each of load κ, again below eH. ∎

## 5. Proof of Lemma C

**5.1 Pairs at listed sites.** Let λ be given; site i is listed if its share is λᵢ > λ. At most 4/λ nodes have degree at least λn/2, so by item 6 of Lemma O2

> cᵢ ≤ 40·(4/λ)·Λ′ = 160Λ′/λ.

Cut the line into blocks of W = ⌈320Λ′/(λν)⌉ and give up proposals whose y and y−cᵢ lie in different blocks. At each border these are at most cᵢ numbers, each with load at most 2λᵢ, so in all at most 2·max cᵢ·H/W ≤ νH proposals. Now Folz's rule: one random number in [0, 1) per block; site i owns an interval of length (1+χ)λᵢ; the pair (i, y) is authorised if y and y−cᵢ both pass their tests and the random number lies in the first bᵢ(y)/aᵢ(y) of this interval. Here bᵢ is the wanted weight and aᵢ the chance of both tests. The intervals fit, since Σλᵢ ≤ 1−φ with φ ≥ 0.8η (supplies, third item), and bᵢ/aᵢ ≤ (1+O(τ/η³+δ))λᵢ/(1−O(ξ)) ≤ (1+χ)λᵢ with χ = η/4, if τ, ξ, δ are small after η. At most one site is authorised in a block, so no entry is given twice.

*Exchange nodes count too.* Not only window parents have contacts. An exchange node of type III has one itself, and the leaves of type II hang at sites. Both are ordinary contacts: they are counted in λᵢ and in Σλᵢ ≤ 1−φ, asked for as pairs at listed sites and singly at unlisted ones, also at h in the one-hub pass. Their laws are changed by the exchange, but *node by node* each number keeps weight (1+O(τ/η³))/H (supplies, Corollary). So however many of them one site has, its bᵢ(y) is at most (1+O(τ/η³+δ))λᵢ as used above, and the load C₂x of 5.2 holds for them as well. Only the contacts of *open windows* are treated apart (5.4, 5.5).

*Shared tests.* A block's random number decides about at most 2W entries and W/λ pairs. A mark decides about an entry and its partners at up to 2/λ sites, and conversely. So

> b ≤ C·b₀·Λ′/(λ²ν), b₀ from the reserve: **a power of 1/λ**.

**5.2 What the unlisted sites need.** The only pairs of entries whose load does not vanish as H grows (§15.2) are a number and the length of its contact at a site where they are not asked for as a pair. They determine the site. If it has share x, the load is at most C₂x, since each contact takes a given number with weight at most C₂/H; C₂ depends on τ. With 5.1 and Lemma Q, K = 3K₀+3, it is enough that

> x ≤ **κ(λ) = c₁·λ^C**, C = 3K+6, c₁ from K₀, e, ν, b₀, Λ′, C₂.

**5.3 The ladder.** Put ν = ω/(40K₀), e = a small part of ω/K₀ and of the reserve's ρ, I = ⌈40K₀/ω⌉, λ₀ small (below β/4 in the one-hub pass), and λ_{j+1} = κ(λ_j). All contacts together are at most n ≤ 2H. So among the steps (λ₁, λ₀], …, (λ_I, λ_{I−1}] one, say (λ_{j+1}, λ_j], holds sites with at most 2H/I contacts together. Give up every piece that has a contact at one of them: at most (2H/I)·2K₀ ≤ ωH/10 nodes and edges. Put λ = λ_j. Every other site has share above λ_j or at most λ_{j+1} = κ(λ_j). ∎

*No gap in degrees is used:* K₀ is fixed before the ladder, and the ladder has a length known in advance. A listed site may lose contacts to the pieces given up. That is harmless: λᵢ is its share *before*, and Lemma Q compares chances with sλᵢ.

**5.4 The windows: many hubs.** An open window has its parent a placed and its leaf not. Parent and contact ask for the entries a and a−cᵢ. At a site with w used windows this pair has load at most C₂w/H: each window asks for a given parent number with weight O(1/(τH)). Let

> **β := the smallest λ_I/2 over the finitely many lists of the many-hubs pass.**

If w(h) < βn for all h, then w/H ≤ 2β ≤ λ_I ≤ κ(λ_j) for every j < I. So the pair may be asked for separately, **even at a listed site**: there, ordinary contacts are pairs, while the contact of an open window is a single length. Both kinds draw on the same supply, since the length's own test subtracts what the pairs were given. Path windows have no contact. ∎

*Why finitely many lists:* the one constant that looks at the tree is g in Lemma O2, one of at most 128/η+1 values; besides, the route and the kind of window.

**5.5 The windows: one hub.** Let w(h) ≥ βn. Now run the list again with β known from the start: τ ≤ β/10, and g₀ also at least (320/η)³ and 100/β.

* *The opening with h alone.* Route C does not occur: busy nodes have total degree at least βn > s′n. At most 4n/g neighbours of h are not good, and at most (1/K₁+θ)n lie in pieces that may not be fed. So h has at least βn/2 neighbours that may be fed; in route A they are also rich, as they are no leaves and have degree at most d₀ ≤ g^(1/3). For α small against β this is more than 3S. With one feeder there are no jumps and no fillers, and h gets local 0. So Lemma O2 holds with h as the only feeder.
* *The supplies.* Losses are below βn/8 for α small. Each spoils at most 2 parents at h for each unit (the referee's R3). The parents at h are not joined to each other. The coins that choose the exchange nodes leave each window alone with chance above 0.49, and there are linearly many. So at least βn/3 remain. The exchange nodes and leaves are those of the supplies and depend on η only; the windows used take few leaves (R4).
* *The pair.* The contact of an open parent a has length a−0 = a. Folz's device: the parent's place a includes the length a, and no other use of the length a is allowed when a is marked. No pair of entries is left. h is listed, as its share is above β/2 > λ₀. ∎

This proves Lemma C. ∎

**The sites named with the supplies.** The opening's referee gives an example: hubs joined in a row by nodes f, each f with about 1/θ′ neighbours that carry one leaf each, so that every leaf parent is next to a site. *It is covered.* The count of the supplies bounds the number of sites, not how many nodes they touch, and allows a leaf parent to have a contact. Each f has degree at most D\*, so w(f) < βn for n large, and the many-hubs pass applies: windows may stand at any site with few of them.

## 6. One list of constants

One pass. Input: η, and β in the one-hub pass.

| step | constants | depends on | from |
|---|---|---|---|
| 1 | d₀ = 320/η; shares of windows, exchange nodes, nodes without contact; χ | η (β: share of windows) | supplies |
| 2 | τ; then γ, ξ; then ρ, b₀, c₁(reserve), chances of the marks; C₂ | 1 | supplies; Folz §4 |
| 3 | c₀, δ | 2 | Folz §14.1 |
| 4 | L, Λ′, Λ → g₀ → g → K → D₂ → ℓ → s′ → K₁ | 3, β | opening |
| 5 | c(g, ℓ) → q → α → S, Q → ω | 4, β | opening |
| 6 | θ, D\* → ε, K₀ | 5 | opening |
| 7 | ν, e, I → λ₀ > λ₁ > … > λ_I | 6 | here |
| 8 | β, if this is the many-hubs pass | 7 | here |
| 9 | n | all | |

> **many hubs: η → steps 1 to 8 → β. One hub: η, β → steps 1 to 7.** Then n.

The supplies enter as repaired by their referee:

| repair | how it is used here |
|---|---|
| R1: only *windows* next to a ball are dropped, exchange nodes stay | in both passes; step 5 |
| R2: exchange nodes have a fixed share of the *edges*, no degree bound | step 1; nothing here needs their number or degree |
| R3: losses at most ηn/200 | step 5, by α; in the one-hub pass also below βn/8 |
| R4: the leaves of 𝓛 are counted for at most η²n/6400 chosen windows | step 2: τ ≤ η²/6400 in both passes |
| R5: the two nodes just outside a path window have degree 2 | so path windows have no contact, and no hub is next to one (5.4) |
| R6: inequality (a) needs +2 if there is no site and nothing is removed | does not arise: E is not empty in the opening |


**What is left.**
* *Parity.* Written separately, in two rounds. It fits if the choice "even or not" is made first, with a bound θ that serves both passes of the even case; then the passes here are run for the chosen case. So there are at most four lists. I have not checked that part.
* Referees for this page, and clean versions of all four parts.

**Height, if all stands (an estimate, not a result).** One pass costs about three exponentials for the opening and two for the ladder: 1/λ_I is about exp(C^I) with I about K₀/ω. So about ten for the two passes, and about twenty if parity doubles them. The guess "five to ten" in [supplies](supplies.md) §5 was too low. The height is fixed, not a function of η. The 1/η from Folz's other two cases comes on top.

## 7. Own lead: one pass instead of two?

Halving the height needs windows at several listed hubs at once. The obstacle is exact: at a hub on c > 0 a marked parent a also needs the length a−c, which is itself marked with chance about ξ. Then the mark a is lost for this hub, and the losses, about ξ of all windows, are far above the allowed δ. At a hub on 0 it cannot happen. With many equal hubs a mark refused by one could go to another; with two or three it cannot. I see no simple repair, and the two passes make one unnecessary.

## 8. Checks

[`contacts_check.py`](../../src/no_gap/contacts_check.py): the table of §2 (one run each; the pairs averaged over 100 draws of the block numbers; no entry authorised twice); the pair rule for 200 random sets of 1 to 12 hubs with unequal shares: the intervals fit, and at most 0.0073 is lost at block borders where 0.05 is allowed. The toy has no pieces, no windows and no exchange. **Not tested:** Lemma Q's power, the ladder, the one-hub pass, any real tree.

**Where a referee should press:** Lemma Q (the variance with shared tests, and the dropping rule sλᵢ); 5.4, open windows at a *listed* site asked for singly beside the pairs; 5.5, whether anything in Lemma O2 wants more than one feeder.
