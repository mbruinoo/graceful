<!-- Helper hand-back, saved verbatim by the coordinator. -->

The main property is known, and the repository already credits it correctly.** A graceful labeling in which each edge, taken longest first, adds one new vertex to a connected part, together with the conjecture that every tree has one, is **M. Horton's "edge search conjecture"** (honours thesis, University of Tasmania, Nov 2003, §4.5). Horton reports it checked for all trees on **1 to 29 vertices**. Brankovic and Reynolds restate it as Conjecture 3 in their refereed survey (EJGTA 10(1) 2022, 319–336). README §3 and §5 already cite both, so nothing here changes Conjecture B's attribution.

**One finding is new to the repository.** The same property, in exactly the form of Theorem 7 (lengths decrease along every path away from a root), was defined and computed on by **F. Van Bussel in his 2000 MSc thesis**. That is three years before Horton. Van Bussel stopped short of conjecturing it for all trees. Neither "path-decreasing" nor this thesis appears anywhere in the repository; I grepped it. A second find, about slides rather than growth, is item 7.

Not finding something in these sources does not show it is new. Google Scholar and MathSciNet were not consulted. Several primary sources could not be opened (listed below), and theses like Horton's and Van Bussel's do not turn up in keyword search; I found both by following citations.

## Per item

**1. The property, as a property of labelings — found.**
- Horton 2003, read in full. §4.1: "The edge search algorithm applies the edge labels in sequence, starting with edge label n-1, then putting edge n-2 adjacent to that, then n-3 adjacent to one of the existing edges … At every stage, the labelled edges will form a subtree." §4.5 gives an example (Fig. 4-38) of a graceful labeling that does not have the property. He also says: "This form of graceful labelling is already known; Cahit's algorithm for labelling caterpillars will always generate a labelling of this type (Cahit & Cahit 1975)." So caterpillars (the repo's staircases) have this property in print since 1975, by Horton's account; I did not open Cahit & Cahit 1975. The README does not mention Cahit at all; only the old literature report quotes this sentence.
- Van Bussel, *Towards the Graceful Tree Conjecture*, MSc thesis, Toronto 2000, read in the relevant parts. TSpace hdl 1807/13623; the full PDF is TSpace bitstream e11c2e3d-505e-456e-8ea4-9ff766756f1a. Before Theorem 2.3 he defines an edge labelling as *path-decreasing* "if for some distinguished vertex v in T the edge labels decrease monotonically along every path out of v". This is the heap form of Theorem 7. In a graceful labeling, v is then forced to be an end of the longest edge, so it carries label 0 or m (my own short deduction). Theorem 2.3 uses the alternating sum (+ − + − …) of edge labels along root paths, which is a special case of the README's signed-sum Corollary.
- Arnold and Vitor, "A Flexible Edge Search Algorithm for Graceful Tree Labeling", IJCSMT 12(3) 2026, 295–333, doi 10.56201/ijcsmt.vol.12.no3.2026.pg295.333, read in the relevant parts. They call this "the original target list" (n, n−1, …, 1). Their Theorem 4.1 says that in every graceful labeling the 3 longest edges are connected, so only the longest three are forced in general.
- No other name for the property was found. "Strongly graceful", "interlaced", "ordered graceful", "0-rotatable" and "0-centred" all mean something else (see item 6).

**2. Same with a prescribed vertex labelled 0 — found as a search order and as computed failures; not found as a conjecture.**
- Fang, arXiv:1003.3045v2, read in full. The search fixes the root (the centre) at label 0 and adds lengths k = n−1 down to 1, each joining an unlabelled vertex to a labelled one. Every output is a centre-anchored growth placement. Fang: "this back-tracking search misses a lot of potential solutions, due to the choice to label the root 0."
- Horton tries each start vertex at label 1.
- Arnold and Vitor (§3) say of Horton's search: "some roots have no findable solution via the Edge Search Algorithm". Their Example 4.1 is the path on 7 vertices rooted at its centre: the default order (6,…,1) is exhausted after 21 iterations. This agrees with the README's remark that the middle of the 7-vertex path is not an anchor. Their "impossible roots" result (all in "scorpions", for all trees on 15 vertices) is about graceful roots in general, not about this property.
- Gallian's survey (29th ed., 6 Nov 2026) has no statement for a fixed vertex.

**3. "Every tree has such a labeling" as a conjecture — found.**
- Horton §4.5: "This leads us to conjecture that all trees admit a graceful labelling where every edge label other than n-1 is adjacent to one edge of greater label." §4.8: "a stronger form of graceful labelling".
- Brankovic and Reynolds 2022, Conjecture 3, read. Their Table 2 lists Horton's limitation: "only finds labelling where each edge is adjacent to an edge with a larger label".
- Van Bussel 2000 §3.2.3 considered the stronger class (locally bipartite and path-decreasing) and declined to conjecture it: "it would have been too much to hope that all trees have some labelling of this sort, out of the roughly 80,000 trees of order n ≤ 17, only the 4 shown in figure 3.5 do not." §5.1 problem 3: "Path-decreasing edge labellings in general should be given a thorough treatment." "Locally bipartite" (his Definition 2.5) means every vertex is either below all its neighbours or above all of them. So this class is the growth placements whose labels zigzag. That is **close but different** (a strict subclass), and it is a negative data point for the zigzag case: 4 trees on n ≤ 17 have no such labeling. The 4 trees are in a figure that the text extraction lost; the thesis says at least two have diameter 6. This may bear on the repo's "zigzag deal" work.
- Gallian 29th ed. (pp. 8–9) mentions Horton's algorithm and Arnold–Vitor but does not state the conjecture.

**4. Computer verification — found.**
- Horton §5.2–5.4, read: "All trees on 1 to 29 nodes satisfy the edge search conjecture". Trees up to 24 vertices were done during run-time analysis, 25–28 in separate runs, and 29 in parallel (5,469,566,585 trees).
- Fang's capped search gives centre-anchored growth placements for more than 99.998% of trees on 20–35 vertices. The README already says this.
- I found no verification beyond 29 vertices.

**5. Do the computational papers build labelings edge by edge in length order?**
- Horton: yes (item 1).
- Fang: yes, with the root fixed at 0, in the deterministic phase only; the tabu phase does not.
- Arnold–Vitor: yes by default, then they deliberately permute the order.
- Aldred–McKay 1998: no. By the zbMATH review and the Brankovic–Reynolds description it is hill climbing / tabu search over label swaps. I did not open the paper.
- Eshghi–Azimi: no (mathematical programming, per Brankovic–Reynolds).

**6. Close but different.**
- Strongly graceful (Maheo 1980; Broersma–Hoede) is a special α-labeling, not an order condition (Gallian, read).
- "Ordered graceful labellings of the 2-star", Nowakowski–Whitehead, Discrete Math. 233 (2001). I saw only the zbMATH review: an exponential lower bound that refutes a conjecture of Cahit. The paper was not opened (ScienceDirect returned 403), so I cannot say what "ordered" means there. It is worth one look.
- Dumitru–Nacu, arXiv:2607.12597 (abstract only): pins the longest edges n−1, n−2, … along one root-to-leaf path. That is a prefix of the growth order lying on a path.
- Van Bussel's locally bipartite, path-decreasing class: item 3.
- Dagal–Hugo, arXiv:2105.01514 (opened): adds a new length-1 diagonal and shifts the old ones. That is shortest-first, the reverse of growth.
- Khalladi (Zenodo 2026, abstract only) and the MathWorld gap insertion: leaf insertion with relabeling. The README already covers this.
- Gnang–Wass, arXiv:1808.05551 (opened, §4): enumerates labeled graphs at edge-edit distance one. This is about slides, not growth.

**7. Found in passing, relevant to slides (README Conjecture A / Observation D) — not cited in the repository.** Kotzig, "Recent results and open problems in graceful graphs", Congr. Numer. 44 (1984) 197–219. I did not open it. According to Van Bussel's thesis §1.2.3 (read), Kotzig defines a graph T_m whose vertices are the gracefully labelled trees with m edges. Two are adjacent when one comes from the other "by changing the endpoints of one of t2's edges" with the edge's value unchanged, which is a bracket jumping along its rail. Kotzig showed an edge of value 1 can always be exchanged, and "whether T_m is connected remained a conjecture". If that reading is right, Observation D ("all tree placements form one connected component", checked n ≤ 14) is evidence for Kotzig's 1984 conjecture and should be credited to it. The zbMATH review (read) mentions "σ-transformations in the set V_n of gracefully labelled trees" giving τ(n) ≥ 2^(n−1). I also did not open Kotzig's paper [27] as Van Bussel cites it, or Sheppard 1976; Van Bussel notes Sheppard's count "in fact gives an edge-first construction for building an arbitrary graceful graph".

## Sources

**Opened and read (full text, relevant sections):**
- Horton 2003 thesis: https://ndownloader.figshare.com/files/40911215
- Brankovic–Reynolds 2022 (EJGTA PDF)
- Fang arXiv:1003.3045v2
- Arnold–Vitor 2026 (iiardjournals PDF)
- Gallian DS6, 29th ed. (Nov 6 2026): computational and tree passages, grepped for the variant names
- Van Bussel 2000 thesis (TSpace PDF)
- Van Bussel 2002 EJC R4 (grepped only; no path-decreasing content)
- Gnang–Wass arXiv:1808.05551
- Dagal–Hugo arXiv:2105.01514
- Superdock arXiv:1403.1564 (grepped; no mention of Horton)

**Abstract or review only:** Nowakowski–Whitehead 2001, Kotzig 1984, Aldred–McKay 1998 (zbMATH reviews); Dumitru–Nacu; Khalladi; Rhys and Piao (Zenodo); Arumugam–Bagga; Gnang 2018; Mehendale; the OpenAlex abstracts of the citing works below.

**Could not open:**
- Guyer 2016, "Common Techniques in Graceful Tree Labeling with a New Computational Approach" (Duquesne ETD). It cites Horton; Cloudflare blocked the download. Worth checking by hand.
- Arumugam–Bagga 2012 PDF (connection reset).
- Nowakowski–Whitehead (ScienceDirect 403).
- Kotzig 1984; Cahit & Cahit 1975.

**Queries run:**
- zbMATH API: ti:"ordered graceful"; ab:"edge search"; graceful & tree & "edge search" / "longest edge" / "largest edge label" / inductive / recursive / algorithm; ab:graceful & ab:tree & ab:decreasing / largest / computer; "edge label" & adjacent; ti:graceful & tree & algorithm; ab:graceful & "edge-ordering"; ab:graceful & ab:successively; ti:"Recent results and open problems in graceful graphs"; ti:"Graceful and harmonious labellings of trees".
- OpenAlex search: edge search conjecture graceful; graceful labeling tree edges decreasing order subtree; graceful tree labelling edge labels adjacent greater label; graceful labeling largest edge labels connected; Horton edge search graceful; graceful tree verification computer search; graceful tree conjecture backtracking edge labels; rooted graceful labeling root label zero tree; graceful labelling caterpillar Cahit string trees; edge-growing graceful trees; Suraweera/Nikoloski generation of graceful trees; Kotzig transformation connected graph of graceful labellings.
- OpenAlex cited-by: Horton (25 works), Fang (32), Brankovic–Reynolds (4), Arnold–Vitor (0), Van Bussel 2000 (2). None of the citing titles or abstracts states the property beyond the works above.
- arXiv API: abs:graceful combined with "edge search", "largest edge", decreasing, backtracking, verified, greedy, inductive, subtree, leaf+root; "graceful tree conjecture".
- Crossref: two bibliographic queries.
- Semantic Scholar: six searches, five refused with HTTP 429. The one that ran ("graceful tree labelling largest edge labels connected") found nothing new. Citations were not fetched from Semantic Scholar.

No repository files were edited. Downloads are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/lit/dl/ (horton.txt, vb3.txt, av.txt, br.txt, fang.txt, gallian.txt).
