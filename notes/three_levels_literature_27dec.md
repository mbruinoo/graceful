# The three-level candidate in the literature (27 December 2026)

Brief: [`2026-12-27_three_levels_literature.md`](briefs/2026-12-27_three_levels_literature.md). One session.
Candidate: [`walls_dimensions_26dec.md`](walls_dimensions_26dec.md).

## Result first

1. **Two levels is a named, published, open conjecture.** It is the **gracious** labelling of Grannell, Griggs and
   Holroyd, the **near α-labelling** of El-Zanati, Kenig and Vanden Eynden, the **locally bipartite graceful**
   labelling of Van Bussel, and the **ordered graceful** labelling of OEIS
   [A394273](https://oeis.org/A394273). All three groups conjecture that every tree has one. Checked by computer to
   19 nodes (Van Bussel 2000) and to size 20 (Grannell and others, as quoted in Gallian).
2. **So "every tree has a graceful labelling with at most three levels" is weaker than what is already
   conjectured.** It should not be presented as a new conjecture. We did not find it written as a statement of its own.
3. **The leaf clause is what may be new.** "Every leaf can be deleted in some labelling with at most three levels"
   was not found stated, proved for a class, or conjectured in what was read. Without the levels it is the leaf
   extension property on [MathWorld](https://mathworld.wolfram.com/GracefulTreeConjecture.html) (Pegg's move,
   Weisstein's computation through 22 nodes; offered there as a property that would suffice, not proved).
4. **Three is the least possible number with the leaf clause.** The gracious conjecture cannot be strengthened by it:
   in the spider with three legs of 2 nodes, no leaf can be deleted from any two-level labelling to leave a graceful
   tree (re-checked here by brute force; three levels work for each leaf).
5. **Correction to the brief and to loose wording:** α is **not** "two levels". Two levels is gracious / near α;
   α asks in addition for one common threshold between the two sides. The same spider has 24 two-level labellings
   and no α-labelling.

![three levels and a leaf that comes off](../figures/walls_levels.png)

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| level | heights on the nodes so that every edge goes up exactly 1 from its smaller number to its larger one; the levels are the heights used | path with numbers 0 – 2 – 1: heights 0, 1, 0, so two levels |
| two levels | every node is smaller than all its neighbours or larger than all of them | 1 – 4 – 0 – 3 – 2 along a path |
| α | two levels, and every small node is below every large node | star with centre 0 |
| leaf clause | a chosen leaf can be deleted and its number closed up, leaving a graceful labelling | picture above |

"Level" in the literature usually means distance from the root (Van Bussel's "level labelling" is another thing).
In a write-up, "height", or "homomorphism of the directed tree to the path with 3 nodes", would avoid the clash.

## Definitions and status, source by source

"= k levels?" says whether the notion equals "at most k levels".

| Name (source) | Definition | = k levels? | On trees | Computed |
|---|---|---|---|---|
| **gracious** (Grannell, Griggs, Holroyd 2001) | graceful, and each node of one side is below all its neighbours | **= 2** | conjectured for all trees | size ≤ 20 |
| **k-gracious** (same paper) | the same side rule, but numbers and lengths only matched modulo k | no: a weakening by residues, nothing to do with k levels | proved for all trees, k = 2, 3, 4, 5; caterpillars all k ≥ 2 | n/a |
| **near α** (El-Zanati, Kenig, Vanden Eynden 2000) | same as gracious | **= 2** | conjectured for all trees; a near α-labelled graph with n edges decomposes K_{2nx+1} and K_{n,n} cyclically; closed under a weak tensor product | not seen |
| **locally bipartite graceful** (Van Bussel 2000, Def. 2.5) | same | **= 2** | Conjecture 5.1: all trees. Proved for two families with no α-labelling (his Thms 3.7, 3.12: k-comets and a lobster family); joining rule Thm 3.5 | all trees n ≤ 19 |
| **LB(1)** (Van Bussel §3.3) | two levels, the largest low number one above the smallest high one | inside 2 | not all trees; exceptions grow (73 trees with 17 nodes have neither LB(1) nor α). Questions 5.6, 5.7 ask whether a bounded overlap pattern suffices | n ≤ 17 |
| **ordered graceful** ([A394273](https://oeis.org/A394273), [A342225](https://oeis.org/A342225)) | same as gracious | **= 2** | counts of labellings: 1, 1, 2, 4, 10, 26, 90, 322, 1384, 6576, … | counts to n = 20 |
| **α** (Rosa 1967) | two levels with a common threshold | inside 2 | **Fails** for some trees | α-deficit to 26 nodes, more for small degree (Brinkmann and others 2012) |
| **α-size, gracesize, "bipartite labelling"** (Rosa, Širáň 1995) | labelling with a threshold between the sides, not necessarily graceful; α-size = most distinct lengths | no: measures how far from α | 5(m+1)/7 ≤ smallest α-size ≤ (5m+9)/6 for trees with m ≥ 3 edges; hence gracesize ≥ 5(m+1)/7 | |
| **α-deficit** (Brinkmann and others) | m − α-size | no | zero exactly for α-trees | above |
| **strongly graceful** (Maheo 1980; Broersma–Hoede) | α on a tree with a perfect matching, matched pairs summing to a constant (Gallian gives a wider form) | inside 2 | conjectured for trees with a perfect matching | |
| **range-relaxed, vertex-relaxed** (Van Bussel) | graceful with a larger number range, or with repeated numbers | no | range-relaxed with numbers ≤ 2m − diameter for every tree | |
| **0-centred, 0-ubiquitous** (Van Bussel 2004) | a given node gets 0 | no; his thesis also counts the two-level versions | Conjectures 5.2, 5.3 | |
| **gap extension** (Khalladi 2026) | the insert move; exact test for success | no; says nothing about levels beyond the α case | same-root extension repeats for ever | rooted trees ≤ 8 (his) |
| **leaf extension** (MathWorld) | every rooted tree has a labelling and a number where a new leaf fits on the root | the leaf clause **without** levels | unproved | rooted trees ≤ 22 |
| **ρ-tripartite, γ** (Bunge and others 2013) | labellings for graphs with three colour classes, giving decompositions of K_{2nx+1} | no; for non-bipartite graphs | | |

"Graceful with levels" or "k-level labelling" in our sense: **not found** under any name.

The divisor argument for three levels in the walls note: for two levels it is the theorem of El-Zanati, Kenig and
Vanden Eynden (stated as above in Gallian, so no longer "from memory"). For three levels: not found in what we have read.

## What follows for us

* Say: "the gracious (near α) tree conjecture plus a removable leaf is false with two levels; we ask whether it is true
  with three." Credit the two-level conjecture to the three groups above.
* Any class where α or gracious is proved already has a three-level labelling; only the leaf clause is open there.
* Van Bussel's joining rule for two-level labellings (Thm 3.5, matched overlap patterns) and his Questions 5.6–5.7 are
  the nearest earlier attempt at an induction of this kind. Worth one reading before building a new one.

## How each source was read

| Source | Mark |
|---|---|
| MathWorld, Graceful Tree Conjecture | **full** (page text, 27 Dec) |
| OEIS A394273, A342225 | **full** entries |
| Rosa, Širáň 1995 | **full**, verified AI transcription in the author's folder |
| Van Bussel, MSc thesis 2000 | **passages** (abstract, Def. 2.5, ch. 3 §§1–3, ch. 5), verified AI transcription |
| Brinkmann and others 2012 | **passages** (keyword pass), verified AI transcription |
| Gallian DS6, v28 2025 | **passages** (keyword pass over the first ~110 pages, the part the Drive text gives) |
| Khalladi, [Zenodo 21959907](https://zenodo.org/records/21959907) | **passages** today (read in full on 26 Dec by another session) |
| Grannell, Griggs, Holroyd 2001 | **not reached** (site blocked); definition and bound via Gallian and a search abstract |
| El-Zanati, Kenig, Vanden Eynden 2000 | **not reached** (site blocked); via Gallian and OEIS |
| Bell, Cummins 2019 | **not reached** (site blocked); one sentence via Gallian |
| Bonnington–Širáň; Brankovic–Rosa–Širáň; Brankovic and others | **not reached**; via Gallian |
| Bunge and others | **snippet** |
| Sheppard 1976 | **not opened** |

A short search: about eight web searches, two OEIS searches, the author's Drive, Gallian. arXiv's listing API is not
reachable from here. Not a claim of novelty.

## For the author to fetch

1. Grannell, Griggs, Holroyd, *Modular gracious labellings of trees*, Discrete Math. 231 (2001) 199–219,
   [doi](https://doi.org/10.1016/S0012-365X(00)00318-6). Check: their computer bound, any remark on leaves or on
   more than two levels.
2. El-Zanati, Kenig, Vanden Eynden, *Near α-labelings of bipartite graphs*, Australas. J. Combin. 21 (2000) 275–285,
   [free PDF](https://ajc.maths.uq.edu.au/pdf/21/ocr-ajc-v21-p275.pdf). Check: the conjecture's wording and what else
   they prove for trees.
3. Bell and Cummins, *Graceful pairings*, Australas. J. Combin. 75 (2019) 343–356,
   [free PDF](https://ajc.maths.uq.edu.au/pdf/75/ajc_v75_p343.pdf). Check: the new gracious families.
4. Optional: Sheppard, *The factorial representation of balanced labelled graphs*, Discrete Math. 15 (1976) 379–388,
   [doi](https://doi.org/10.1016/0012-365X(76)90051-0).
