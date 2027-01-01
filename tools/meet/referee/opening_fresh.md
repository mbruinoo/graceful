# Fresh reader on the opening (1 Jan 2027 UTC)

**Verdict 1, Lemma O2 (§§2 to 6, with the clause "one feeder on local 0"): passes. I found no gap.** Every line was followed once by hand, the changed arguments 1, 3, 4, 5, 6 of §11 first.

**Verdict 2, the fit with parity (§§7 to 10): the logic of §10 is right and has no circle, but only after one repair in §7: ω must be a number fixed in advance (F1).** As written, "ωH = c₀δ²Q" reads ω off the tree. Then β, and through it θ\* and d, are minima over infinitely many lists and need not be positive. With the repair below there are finitely many lists and §10 stands word for word. It still rests on (S) and (K), and on Folz's §§2, 4, 14 to 16, which I take as given.

One AI reader, one pass; [brief](../../../notes/briefs/2027-01-01_opening_fresh_reader.md), on [`opening_B.md`](../../../notes/proofs/opening_B.md). Of F. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) I read §§2, 4.4 and 13 to 16; none of his code was run and nothing was copied. I knew the contacts referee's [item C2](contacts_A.md) beforehand, as I was asked to judge it.

## To repair

| | where | what is wrong | repair |
|---|---|---|---|
| **F1** | §7, "Put ω with ωH = c₀δ²Q"; §10, "S, Q → ω" and "finitely many" | Q/H is a real number that depends on the tree. ω enters ν, I and the ladder of (K), so β = min λ_I/2 is over a continuum. The one-hub pass takes β as input, so its θ, hence **θ\*, d and every saved-node list** are affected too. This goes further than C2 says | the text below |
| F2 | §8, the table | two uses of site numbers have no row. Both are harmless | two rows, below |

**Text for F1** (§7, *Budget*). C2's values are right; I redid them.

> Fix ω for each route, with that route's q: ω = 0.9·c₀δ²qα in route A (q = 1/10) and route B (q = 1/(10L)), ω = c₀δ²qα/2 in route C. Then ωH ≤ c₀δ²qS ≤ c₀δ²Q for n large. There are at most ωH sites, with local numbers at most a\* ≤ δωH ≤ δR.

Item 5 as *stated* does not give the last sentence, since ωH is now the smaller number. Its *proof* does:

| route | sites | numbers |
|---|---|---|
| B | 27S/g against ωH: far below | 4050LS/g ≤ δωH needs g ≥ 45000L²/(c₀δ³)·(n/H); the page has 50000, so α ≤ 1/10 is enough |
| A | 15S/ρ: far below | 75Λ′S/ρ ≤ δωH needs ρ ≥ 834Λ′/(c₀δ³)·(n/H); the page has 1000 |
| C | 2θn | 10θnΛ′; θ is chosen after α and q |

In §10's list, "S, Q → ω" becomes "ω (one for each g and route)". Everything else uses ωH only as an upper bound for losses, or Q only as a lower bound, so nothing else moves. I did not make this change in the page, because it changes what is proved in item 5.

## Verdict 1, section by section

| § | result |
|---|---|
| 3, constants | right. The ranges (g^(1/3), g] are disjoint. s′ < σ, which the clause needs, follows from g₀ ≥ 100/σ |
| 3, Count 1, sites | right: exactly two earlier neighbours for a forced node, 5i−3, 20(r−1)Λ′, 20jΛ′ |
| 3, balls | right, **distance being inside F**, as §1 says. In the whole tree "each centre excludes at most 2g⁹ nodes" would be false (two centres at one hub) |
| 4.1 | Count 2 right (I get \|W°\| ≥ 0.94ηn). Unusable edges, 27S/g sites, one centre lost per site: right. The start: 0.8 against 2·0.14, right. With q₆ and its neighbours in it the ball satisfies item 8 |
| 4.2 | both starts pay 0 to 2, or 0 to 3, and the first slot goes on without a break. At most 7 of 16 or more values are excluded for vᵢ. Jumps: y/(4L) against y/(250L)+h/(60L)+1, right for y ≥ m. Fillers at most p−X |
| 4.3 | items 1 to 8 right |
| 5 | right: what is left of R₀, k, the count for jumps, fillers' components as fed components |
| 5, one feeder | right in A and in B, both starts. σn/2 > 3S+1 after all losses |
| 6 | right: branch nodes, the three exclusions, U(h) ≤ (1.01+2.72)h/ℓ, 16 against 8 in the choice. The offers keep more than half |

**Trees I tried against it.**

* *E beside everything:* \|E\| ≤ θn is at most about S/(4g), so it can spoil only that many centres and components. Two nodes of E with a common neighbour force it; that is counted.
* *Many nodes of E in one component:* the component is not fed, one loss for many nodes of E.
* *A hub forced by two of its own neighbours:* it becomes a site, harmless.
* *One feeder:* no jumps, no fillers, p = X throughout.
* *Borders:* the routes are a partition, and g and the route are fixed without looking at E. This matters in §10, since E depends on θ and θ on the list.

[`routeB_hostile.py`](work_opening_fresh/routeB_hostile.py), written from the text alone: 16 real trees of 70 000 to 450 000 nodes, both starts, one and three feeders, E hostile as above. Items 1, 2, 4, 6, 7, 8 hold, read off the edges, and so do (a) to (c) of §9 after a random half of the pieces is missed (D had up to 15 nodes). The constants are scaled down. So the bounds of items 3 and 5 are not tested, nor that lengths between sites lie below S. Routes A and C were checked by hand only. Status: **Observation**.

## Verdict 2, parity (§10)

**The lists.** E1: even, many hubs → β. E2: even, one hub, uses β. Then θ\* and d. S1: saved node, many hubs, uses θ\*, d → β′. S2: saved node, one hub, uses θ\*, d, β′. Each is run for every g, route and kind of window.

| tree | list | fixed by then? |
|---|---|---|
| at most θ\*n/3 even nodes, w(h) < βn for all h | E1 | yes: θ\* ≤ θ of E1, so E may hold all even nodes, those above D\* and the cuts |
| the same, some w(h) ≥ βn | E2 | yes; h on local 0 with start 2 in route B, so X = 2 and h is even |
| the same, path windows | cannot occur | they need at least 0.44ηn nodes of degree 2 |
| more, w(h) < β′n, leaf windows | S1, s even of degree ≤ d | yes: at least θ\*n/6 such nodes, fewer than that in sites, balls and fed components |
| more, path windows | S1, s a leaf, by (O) | yes: degree 1 ≤ d |
| more, some w(h) ≥ β′n | S2, leaf windows | yes, s as in S1 |
| exactly θ\*n/3, or w(h) exactly βn | E1/E2; one hub | each border belongs to one side |

* **No circle.** δ of S1, S2 looks at c(d)/d; d comes from E1, E2, which know nothing of d. A tree that leaves the even case never returns to it. The kind of window is read from the tree alone, before E.
* **(E) and (O)** right, also with the open windows missing. s is the last node, so its number alone corrects the sum.
* **C2.** See F1. Without it the order of §10 is still free of circles, but "the smallest of them" is not justified. [`lists.py`](work_opening_fresh/lists.py) traces which constants depend on the tree through a real number: from ω on in the first pass, *all* of them in the second; none after the repair. It also checks the bounds of F1 in exact fractions and the count of even nodes on 20 000 random degree sequences (**Observation**).

## §8: is the table complete?

Compared line by line with Folz's §§14, 15, 16. Two uses have no row:

| place in Folz | now | why it is enough |
|---|---|---|
| 15.3 second list and 16, long edges: used numbers in the two strips cost O(δj+ωH) | the same | sites are among these numbers; item 3 counts them, as in the row for 14.5 |
| 15.3 third list and 16, middle numbers: what the sites have spent | no middle number; fewer than ωH short lengths | a\* is far below 0.4M; §9, step 2, already uses this |

The width of the blocks in 15.1 depends on the site numbers as well; that is in (K) and covered by item 6. In 15.2 (equal numbers or lengths inside one piece) and in the final parity count (the shift by X) the size of a site number plays no part. The other rows are right. The shift lemma is right; each length changes by at most 4Ca\*/(R+1), C its constant, as there are at most 2H contacts.

## §9

| | result |
|---|---|
| neighbours of U | right: in U, a site, in a ball, or s |
| (a), (b), (c) | right. (b) needs that a placed node of a ball has all its neighbours in the ball, *also after step 1*: true, since offers sit at centres and path nodes |
| steps 1 to 3 | right. Before step 2 only lengths between sites are spent among the marked short ones |
| step 4 after 2 and 3 | right: 4E₁(0.2j+2) over all pairs, each number being the end of one open pair only |
| steps 5, 6 | right: at most 3 placed neighbours; s sees at most d |

## Wording repair made in the page

§7, (K): "unrefereed" → "passed by one referee with repairs", with the link. Nothing else was touched.

## Not checked

(S) and (K) themselves, Folz's own lemmas, and whether the constants of the final list could be written as numbers. After F1 and F2 I see nothing in this page against the sentence at the end of §10.
