<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no source that states the two-leaf property: every tree has a graceful labelling that reduces to K2 or P3 by repeatedly deleting two leaves and compacting the labels by rank, staying graceful at each step. The one-leaf *chain* version, where a single labelling shrinks all the way down by one-leaf steps, is not stated anywhere either. Neither is in Gallian's survey (29th edition, 6 Nov 2026, trees section read in full), Edwards–Howard, Superdock, Van Bussel, Fang, or the 2015–2026 arXiv papers I found. Our statement is stronger than the Graceful Tree Conjecture (GTC), because one labelling has to carry a whole chain of steps. As far as this search goes, no one has addressed it.

I could not save `/home/user/graceful/src/attack2/explore/lit8/REPORT.md`: the tool refused, saying subagents must return findings as text. I created the empty `lit8/` directory and committed nothing.

**Closest item: MathWorld, "Graceful Tree Conjecture"** (E. Weisstein, updated 6 Dec 2026), https://mathworld.wolfram.com/GracefulTreeConjecture.html
- **What it states:** a one-step, one-leaf extension that is exactly the inverse of "delete a leaf and compact". The method is credited to E. Pegg Jr. (personal communication, 12 Aug 2026): insert a gap at L by "increasing every label greater than or equal to L by 1", then attach a new leaf labelled L at the root.
- **Check:** every rooted tree through order 22 admits such a gap and labelling (credited to Weisstein, personal communication, 20 Aug 2026). This amounts to: for every tree T and every leaf ℓ, some graceful labelling of T stays graceful when ℓ is deleted and the labels compacted. The page says this is "not yet an inductive proof".
- **Failure:** the page says the stronger requirement that one extension's labelling "support a prescribed second extension without relabeling already fails for rooted trees on 6 vertices". So a chain with a fixed leaf order is false. Our version, which picks the next leaf freely, is not addressed.
- **How close:** the same operation, but one step only. It is not peer-reviewed and has no paper or code. A related source, Younso 2026, "Polynomial thresholds for graceful leaf extensions", is cited on the page but I could not find it online.

**A trivial fact worth recording.** Deleting the leaf labelled m (whose neighbour is labelled 0) is always a valid compacting step. So is deleting the leaf labelled 0 (whose neighbour is labelled m) and shifting every label down by 1. The 0-rotatable induction in Edwards–Howard §4 is the special case where every step uses one of these extreme labels. Not all trees are 0-rotatable; the smallest example is the spider S(1,1,3). So extreme-label steps alone cannot carry the chain.

**Other sources:**
1. **Sethuraman & Ragukumar**, "Every tree is a subtree of graceful tree, graceful graph and alpha-labeled graph", Ars Combin. 132 (2017) 27–47. https://combinatorialpress.com/article/ars/Volume%20132/volume-132-paper-3.pdf (scanned; I read §3, p. 42).
   - States: their algorithm builds a graceful supertree by adding pendant edges. They ask "If G is a graceful tree and v is any one degree vertex of G, is it true that G − v is graceful?" A yes would prove the GTC. Gallian repeats the question.
   - Closeness: related. It asks only that G − v have *some* graceful labelling, with no compaction and no chain, so it is equivalent to the GTC, not stronger.
2. **Edwards & Howard**, "A survey of graceful trees", Atlantic Electron. J. Math. 1 (2006) 5–30. http://euclid.trentu.ca/aejm/V1N1/Edwards.v1n1.pdf
   - States: "No general method is currently known to allow one to take a tree known to be graceful and to extend a path from it in an arbitrary position". "If a leaf of any tree could be labelled 0 ... one could inductively generate graceful labellings". §4 grows a tree by attaching a leaf labelled n at the vertex labelled 0, using the complement labelling n − f. It also covers 0-rotatability and Van Bussel's conjectured classes D and D′ of exceptions.
   - Closeness: related; this is the extreme-label special case.
3. **Gallian**, "A Dynamic Survey of Graph Labeling", Electron. J. Combin. DS6, 29th edition, 6 Nov 2026. https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6
   - The trees section covers:
     - the Sethuraman–Ragukumar question;
     - combination methods of Stanton–Zarnke, Koh–Rogers–Tan and Wang–Yang–Hsu–Cheng;
     - recursive constructions of Rogers and Koh–Tan–Rogers;
     - Burzio–Ferrarese on subdividing every edge;
     - k-rotatable trees (Anick);
     - Broersma–Hoede: the GTC is equivalent to "trees with a perfect matching are strongly graceful";
     - Wang et al.: infinitely many equivalent forms of the GTC, checked for diameter ≤ 7.
   - Closeness: nothing on leaf deletion with compaction, and no stronger inductive conjecture.
4. **Superdock**, Princeton senior thesis 2013, arXiv:1403.1564.
   - States: attaching enough leaves (any k ≥ N) at a vertex v of any tree gives a graceful tree (Lemma 5.4 and the theorem after it). The tool is a "consistent range-relaxed graceful labelling" with v labelled 0. The thesis also surveys 0-rotatability and transfers.
   - Closeness: related (many leaves at once, relaxed labels); neither implies the other.
5. **Van Bussel**, "Relaxed graceful labellings of trees", Electron. J. Combin. 9 (2002) #R4. https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4
   - States: every tree has a range-relaxed labelling within 0..2m − diam. He remarks that every subgraph of a graceful graph has a range-relaxed labelling in 0..m. He asks whether vertex-relaxed graceful implies graceful for connected graphs, which would give the GTC.
   - Closeness: related. The subgraph remark is deletion *without* compaction, the relaxed shadow of our step.
6. **0-rotatability:** Rofa, arXiv:2312.16235; Luiz, Campos & Richter, Graphs Combin. 2020; Chung & Hwang 1981.
   - States: many families are 0-rotatable. Rofa conjectures all spiders are; the caterpillar literature conjectures caterpillars of diameter ≥ 5 are.
   - Closeness: related. 0-rotatability for all trees would give our one-leaf chain at once, but it is false in general.
7. **Dagal & Hugo**, "Propagating graceful graphs and trees", arXiv:2105.01514 (math.GM, 2021).
   - States: their Algorithm 3.1 adds a vertex next to vertex i, gives it a label, and shifts every larger label up by 1. That is our one-leaf insertion. They only show it generates all *trees*, not graceful ones, and leave gracefulness open.
   - Closeness: same operation written down, with no result and no conjecture.
8. **Hrnčiar & Haviar**, Discrete Math. 233 (2001) 133–150 (all diameter-5 trees are graceful), and the blog "Graceful Graph Moves" (prideout.net, 2026).
   - States: transfers move leaves or branches while the vertex set stays fixed. The blog's "extreme sprout" adds a leaf labelled q+1 at the vertex labelled 0, or shifts every label up by 1 and adds a leaf labelled 0 at the vertex labelled q.
   - Closeness: related. A sprout is the extreme-label case of our step.
9. **Smaller or unrelated items:**
   - arXiv:2605.02303 (spiders): if the centre c is labelled 0, any number of leaves can be added at c with the next unused labels. The trivial case.
   - Okechukwu, arXiv:2611.01340: graceful supertrees with at most 2m − diam edges. Related, not inductive.
   - Suparta & Ariawan, "Expanding graceful trees", EJGTA 8(2) (2020) 217–232: glues interlaced trees onto a graceful core. Unrelated.
   - Dumitru & Nacu, arXiv:2607.12597: "pinned spine" labellings of full binary trees, checked to order 23. Unrelated.
   - Letzter, Pokrovskiy & Williams, arXiv:2511.11331: every large tree is almost graceful; the proof strips leaves with no compaction condition. Unrelated.
   - Fang, arXiv:1003.3045: all trees with ≤ 35 vertices are graceful, by backtracking. No inductive structure.
   - "Strongly graceful" (Maheo; Broersma–Hoede; Rofa, arXiv:2107.14007) is a kind of α-labelling, not an inductive leaf property.

**Stronger-than-GTC statements of an inductive kind that exist:**
- 0-rotatability for all trees: false.
- The Pegg–Weisstein one-step extension: checked to order 22; the version with a prescribed second step fails at 6 vertices.
- Broersma–Hoede and Wang et al. are *equivalent* to the GTC, not stronger.

Nothing conjectures a reduction chain with a free choice of leaf, one leaf or two at a time.

**What I could not access:**
- Horton's thesis (403/401 from the Tasmania servers).
- Robeva's thesis (no copy found).
- Brankovic–Wanless PDF (the UNE repository returned an HTML page).
- Van Bussel's MSc thesis (download failed).
- Aldred–McKay 1998 (no copy).
- The Duquesne thesis "Common techniques in graceful tree labeling" (403).
- Younso 2026 (not found online).
- Koh–Rogers–Tan, Stanton–Zarnke and Burzio–Ferrarese: seen only through the summaries in Gallian and Edwards–Howard.

Downloaded texts are in `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/lit8dl/`: Gallian's survey as `ds6.txt`, Edwards–Howard as `eh.txt`, Superdock as `sd.txt`, Van Bussel as `vb.txt`, Dagal–Hugo as `dag.txt`, and Sethuraman–Ragukumar as the scanned `sr.pdf`.
