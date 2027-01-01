# Second program for Lemma O, on real trees (1 Jan 2027 UTC)

**On every tree family tried, the three routes build a set of nodes that passes items 1 to 3 of Lemma O, checked on the tree's own edges with no unwanted edge. Item 4 passes only if "offers" means a chosen family: in route B, all placed nodes that fit the §1 meaning of offer, taken together, fail it.** Status: **Observation** (the families below, n ≈ 10⁵ and 10⁶, constants far below the proof's). It is not evidence that the proof's constant inequalities are right.

Written from the text of [`opening_all_degrees.md`](opening_all_degrees.md) as it stood at commit 915563a8. That file gained two lines while this ran; the later version was not used. `src/no_gap/opening_check.py` and referee A's report were not read. Code: [`lemma.py`](../src/opening2/lemma.py) (recipe and checker), [`trees.py`](../src/opening2/trees.py), [`run.py`](../src/opening2/run.py) (`python3 run.py B`, `A` or `C`, then optionally part of a family name).

## Constants used

g₀ = 600; L = 16 (32 in one run); step Λ′ = 8 (the text has 30L); Λ = 2 (8 in one run); route C: 70 branch nodes per path of one parity (280), gap D₂ = 3, ℓ = 4000 (3000, 9000, 16000), s′ = 0.002 (0.02 in one run). S = n/125 in A and B, capped in B at a fortieth of the fragment centres available (S ≈ 1300 to 1750 in B, up to 8600 in A); S ≈ n/10 in most C runs. η = 0.9 × the tree's smaller share of leaves and non-leaves.

## Families

"Passes" means items 1 to 4, item 4 read as above. A and B were run twice, choosing feeders fewest usable neighbours first and most first.

| route | family (n ≈ 10⁶ unless said) | result |
|---|---|---|
| B | leaf-only hubs at ten scales of degree (12 to 9600) | passes; one feeder, so no jumps |
| B | hubs joined directly in a path | L = 16: stops, no vᵢ in the window of i = 12 (size: L/4 = 4 < 7); L = 32: passes |
| B | hubs joined through shared nodes: chain; star; random, 3 new hubs per middle | pass (jumps 8; at most 3 forced sites) |
| B | same, with a cluster of smaller hubs fed first: chain; 3 per middle | pass (forced sites up to 4) |
| B | random tree of degree ≤ 4 plus 300 hubs; uniform attachment plus 300 hubs | pass |
| A | non-leaves next to hubs (pendant paths of 2); also n = 10⁵ | passes (up to 120 jumps, 49 feeders) |
| A | next to hubs with shared middle nodes: 2 or 3 new hubs per middle; cluster chain | pass (up to 35 forced sites) |
| A | hubs with legs of 40 nodes | passes |
| C | long spines with a leaf at every node, every third node, or a path of 2 at every node; also n ≈ 10⁵ | pass |
| C | spines with 1 or 3 leaf hubs put in | pass |
| C | spines, Λ = 8, 280 branch nodes per path | passes |

Items 2 and 3 in figures. No family that reached the checker had an unpaid or doubly paid place, an unwanted edge, or repeated site lengths. The slope δ needed on the crowded side was at most 0.30 in B with L = 16 (text: 5/L = 0.31), 0.14 with L = 32 (0.16), 0.14 in A, 0.001 in C. In C, U(h) stayed below 2h/ℓ (text: 4h/ℓ).

## Item 4 in route B (a matter of wording, not of size)

§1 calls an offer any placed node, number below S/5 on its side, with a spare. Read that way, in every B run about 80% of the offers are on the left (the nodes put at left xᵢ and the jump numbers, which keep further neighbours), and they mostly cannot pay: right 0 to S−2 is full, so place S+j at left a needs j ≥ a−1. The worst share that can pay is 0.02 to 0.04 for left offers, 0.19 to 0.24 for all offers (the lemma asks one half), and 0.81 to 1.00 for right offers. The right offers alone number 0.012 S to 0.013 S with L = 16 and 0.006 S with L = 32, above the Check's S/(10L). So the proof's Check (the centres at right vᵢ) holds on these trees. Item 4 should say "there is a set of at least qS offers such that, for each j, at least half of that set can pay", and later uses should be checked to take offers only from that set.

## Text counts that came out false (all size)

* |W₁| ≥ 0.8ηn (§4): false in every B run, because S here is far above the text's ηg⁻⁵n/1000. With S cut only to (fragment centres)/15, W₁ was empty and there was no path of 5.
* No g among g₀, g₀³, … meets the total-degree condition on uniform attachment plus hubs (and on the first version of the scales family, which put much weight at degrees below g₀). The next candidate exceeds n. The run used g₀.
* ρ = ηg^(2/3)/512 is below 1 here, so route A's first cut drops nothing and its δ bound says nothing.

## Places where the text did not say what to do

1. §4 step 3: the order in which kept nodes are added. Both orders tried.
2. §3: a listed feeder can be forced before its turn. It was treated as keeping that number (never happened in these runs).
3. §4: which 15S nodes of W° become centres, and which two neighbours. Taken greedily in node order; first two neighbours.
4. §4, if fewer than 4S usable neighbours or too few centres: nothing to do at large n; the program shrinks S.
5. §5: when vᵢ is chosen, and what a window does when it crosses the end (v+p(v) ≥ S). Chosen at slot Li from the numbers used then; no fresh slot once the place reaches S.
6. §5 and §6: which centre or rich node supplies a jump, and which of its spares. Lowest i; in A the largest right u.
7. §6 end: "unfed rich nodes" for fillers. Taken from the end of the slot list.
8. §7: the root of each component, which good branch nodes a start the paths, and how t is set. Lowest node; node order; S/ℓ.
9. §7: distance "at least 4" between paths is in F or in the tree. F was used.
10. Item 4 and §1: "free" was read as "the number is unused"; edges the new node would make were not examined.

## Not covered

Hubs whose neighbours largely share components cannot be built in quantity (Count 1 limits them to 2|B|). No tree had busy nodes of total degree near the s′n boundary between C and A or B, or R near ηn/64. Forced sites in route B stayed few. The cap on runs at about a minute kept S, and so the number of feeders, small.

## Second table: the repaired route B start

**With q₁ = left 3, q₂ = right 0, q₃ = left 0, q₄ = right 1, q₅ = left 1 and the first feeder on left 2, every route B family passes items 1 to 4 (item 4 read as above), with no unwanted edge and every site even.** Status: **Observation**, same constants and trees as above. Written from a short description of the repair and the old text; `opening_v2.md` was not read. Run: `python3 run.py B2`.

Taken as: X = 1, Y = S−1, slots and end as before (left 1, 2, 3 count as inner, so C = 6 in item 3); sites are the first free numbers 2 + kΛ′, forced sites taking theirs as they arise; the check p_r ≤ 20rΛ′+2 for the feeders.

| route B family | result | δ needed, left (C = 6) | right offers that can pay, worst | all offers, worst |
|---|---|---|---|---|
| leaf-only hubs at ten scales | passes | 0.24 | 1.00 | 0.22 |
| hubs in a path, L = 16 and 32 | passes (L = 16 no longer stops) | 0.25 and 0.12 | 0.80 to 0.86 | 0.20 |
| shared nodes: chain, star, random 3 per middle | pass | at most 0.28 | 0.86 to 0.95 | 0.20 to 0.21 |
| cluster of smaller hubs: chain, 3 per middle | pass | at most 0.29 | 0.86 to 1.00 | 0.20 to 0.21 |
| random tree plus hubs; uniform attachment plus hubs | pass | 0.24 | 1.00 | 0.21 to 0.22 |

**One place the description does not settle: the node for j = 0.** In the old start q₁ was the unplaced spare of q₂ and paid the first fresh slot. Now all five nodes are placed, so the path of 5 itself has no spare on the right. The program takes a path whose q₂ or q₄ has a third neighbour and uses that. Every family here has such a path, but the text must either ask for it (and prove it exists), or say how the fresh slot for i = 1 is paid.
