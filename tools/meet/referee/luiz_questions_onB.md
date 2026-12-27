# Referee on reader B: Luiz's questions and the perfect matchings (27 December 2026)

Read: [`luiz_questions_27dec.md`](../../../notes/proofs/luiz_questions_27dec.md), and the thesis page images of pp. 91, 92, 93, 109, with the PDF's
text layer for pp. 91 to 93, 105, 106, 108, 161, 162. AI reader. §43.3 is taken as given; I did not referee it again.

| Item | Verdict |
|---|---|
| (1) ℱ among these lobsters is `(0P)^i 0`, i odd | **Stands.** No repair |
| (2) the bounds 10 (Question 7.2) and 13 (Question 7.3), and no lower | **Stands with one repair**: "no lower" for 7.2 depends on how the question is read (below) |
| (3) every lobster with largest degree 3 and a perfect matching has an α-labelling | **Stands**, given §43.3. Two sentences to add: what the thesis leaves over, and the literature line |

![a lobster with a perfect matching and one without](../../../figures/luiz_perfect_matching.png)

## (1) The argument about ℱ

Attacked line by line; each step holds.
* p. 91: T′ has "4k vertices, all with odd degree", each edge subdivided "exactly once". So every edge of G joins a new node (degree 2) to an old one (odd degree). Largest degree 3 leaves 1 and 3 for the old ones.
* A longest path ends in leaves, so in old nodes, and alternates. An inner old node has degree at least 2, so 3. Its third edge leads to a new node, whose other neighbour is old and two steps from the spine. If that neighbour had degree 3,
  the tree would have a node three steps from a longest path, and no lobster has one. So the letter is `P`.
* The converse uses that the bare spine nodes and the middle nodes of the `P`s are all the nodes of degree 2, and no two of them touch. True.
* i = 1 (`0P0`): one 2-leg makes both forbidden endings. The definition on p. 92 allows it.
* Program ([`fam.py`](luiz_questions_onB/fam.py)): all T′ on 4, 8, …, 24 nodes (1, 1, 2, 6, 18, 66 trees). Each size gives one lobster, and it is `(0P)^i 0` with i odd.

## (2) The bounds

The search to the end on every lobster with largest degree 3 on 4 to 14 nodes finds six trees without an α-labelling: `0P0` (in ℱ) and the five.

| Nodes | Spines give (Y-leg?, forbidden endings) | Counts against |
|---|---|---|
| 8 | (no, 2) and (yes, 0) | 7.2 and 7.3 |
| 9 | (no, 2) and (yes, 0) | 7.2 and 7.3 |
| 10, 10 | (yes, 0) only | 7.3 |
| 12 | (yes, 1) only | 7.3 |

So 13 is right for 7.3 (not true from 12), and 10 is right for 7.2 when "without Y-legs" means *for some spine*, as B writes.
**Repair:** the thesis speaks of "its spine" and does not say which one. If "without Y-legs" means *for every spine*, the trees on 8 and 9 nodes drop out, and 7.2 has the answer yes at **every** size. Add that sentence.
The bound 13 and the two answers from 15 nodes on do not depend on the reading.

## (3) Lobsters with a perfect matching

**The conjecture, from the image of p. 91:** "Conjecture 4.2 (Brankovic et al. [22]). All trees with maximum degree three and a perfect matching have an α-labelling." The Corollary is this statement for lobsters. p. 92 says it is open
"even when restricted to the family of lobsters".

**The three lines hold.**
* The five trees are `0C0`, `0CL`, `LCL`, `00CL`, `0PCL`: each has a `C`, so two leaves on one node. The program finds such a node in each.
* The family has (2i + 3) + 2i = 4i + 3 nodes: odd.
* Nothing else lacks an α-labelling: that is §43.3, and the whole weight rests there.

**Program** ([`pm.cpp`](luiz_questions_onB/pm.cpp), about 9 minutes). It grows these lobsters from one edge by hanging a path of 2 nodes on a node. This reaches all of them: the end of a longest path is a leaf whose neighbour has degree 2,
and taking the two away leaves a smaller lobster with a perfect matching. Every labelling is tested from the definition.

| Nodes | lobsters, largest degree 3, perfect matching | α-labelling found and tested | with a Y-leg | contree balanced (Cor. 4.7) | some spine has at most 1 forbidden ending (Thm 4.4) | covered by neither |
|---|---|---|---|---|---|---|
| 6 | 1 | 1 | 0 | 1 | 1 | 0 |
| 8 | 3 | 3 | 0 | 2 | 3 | 0 |
| 10 | 10 | 10 | 0 | 9 | 9 | 1 |
| 12 | 26 | 26 | 0 | 16 | 25 | 0 |
| 14 | 74 | 74 | 0 | 64 | 71 | 2 |
| 16 | 200 | 200 | 0 | 108 | 193 | 3 |
| 18 | 564 | 564 | 0 | 464 | 545 | 10 |
| 20 | 1566 | 1566 | 0 | 759 | 1518 | 28 |
| 22 | 4424 | 4424 | 0 | 3457 | 4290 | 64 |
| **total** | 6868 | 6868 | 0 | | | 108 |

**Observation**, n ≤ 22, one program. B's counts (114 to 14 nodes, 200 at 16, 564 at 18) agree. A second generator in the same file grows all lobsters leaf by leaf and gives the same numbers to 14 nodes.

**What the thesis leaves over (add to §5).** A Y-leg has two leaves on one node, so no lobster with a perfect matching has one. Theorem 4.4 and Corollary 4.7 then cover every such lobster except those with **two forbidden endings and an
unbalanced contree**. That is the part the Corollary adds. The smallest is `0PP0` (10 nodes, in the picture; its contree is a star with 4 leaves). The thesis (p. 108) names exactly these as "one possible next step" and
labels one by hand, Figure 4.21 (18 nodes); I tested that labelling and it is right.

## The literature on (3)

| Source | Reached | What it says |
|---|---|---|
| Luiz's thesis, pp. 91 to 93, 105 to 109, 161, 162 | **read** | open for lobsters; Theorem 4.4 and Corollary 4.7. p. 162: an article "containing the results of … Chapter 4" was submitted |
| Luiz, Campos, Richter 2019, [Discrete Appl. Math. 268, 137–151](https://doi.org/10.1016/j.dam.2019.05.004) | **snippet** of the abstract, in five searches | three results: no Y-leg and at most one forbidden ending; a perfect matching whose contree is balanced with an α-labelling; the same for caterpillar contrees. These are Theorems 4.4, 4.5, 4.6. Body and closing remarks not seen |
| Its report version, Unicamp IC-17-14 (2017), 15 pages | **not reached** (host blocked); existence from a search summary | free if it is online: the easiest way to settle this |
| Gallian's survey, [26th edition, Dec 2023](https://www.combinatorics.org/files/Surveys/ds6/ds6v26-2023.pdf) | **read**: every line with "Luiz", "Brankovic" or "perfect matching" | still a conjecture: pp. 51 and 60, and the table on p. 77 (α, "Max degree 3 and perfect matching": C [608]). Does not cite the 2019 article, so its silence about lobsters is weak evidence. p. 60: checked "on less than 30 vertices" |
| Brankovic, Reynolds 2022, survey of computer searches | **snippet** | lists it as a conjecture |
| Papers citing the 2019 article | **not reached** (Crossref, OpenAlex, ScienceDirect blocked) | |
| A public GitHub project, "dormant-problems", issue 65, on α-labellings of lobsters with perfect matchings | **snippet**; not opened, outside this session's repositories | seems to restate the balanced case. Should be opened |

**What this allows us to say:** "Conjecture 4.2 of Luiz's thesis (Brankovic, Murch, Pond and Rosa 2005) holds for lobsters. The case of a balanced contree, and the case of at most one forbidden ending, are Luiz's (thesis 2018; Luiz, Campos and Richter
2019). The remaining case was not found in what we have read; the 2019 article is known to us only by its abstract." It does not allow "new" without that last clause. That such lobsters are *graceful* is known (Broersma and Hoede 1999; Morgan 2002).

## Repairs, all to wording

1. §4: the two readings of "without Y-legs" and what each does to the bound for 7.2.
2. §5: no Y-leg can occur; the thesis leaves over two forbidden endings with an unbalanced contree. At present §5 mentions only Corollary 4.7.
3. §5: replace "the same caution applies" by the literature sentence above.

I changed one thing in B's file: the picture is now shown in §5. Status words are for the helm.
