# Has the linear diagram been drawn before? (search of 27 December 2026)

**Yes.** Putting the nodes on the number line at their numbers, with an arc for each edge, is in print, and so is
reading an edge's number as its length. So [README §5](../README.md)'s "not found" no longer holds. An
[α-labelling](../GLOSSARY.md#alpha-labelling) as one gap under every arc is in print in words. Moving an arc while keeping its
length is in print in close forms; the one-step slide that keeps a tree a tree, and its islands, were not found.

Brief: [`briefs/2026-12-27_linear_diagram_search.md`](briefs/2026-12-27_linear_diagram_search.md). Searched by AI
readers (five helpers, then the decisive passages re-checked by the session).

## The four parts

| Part | Verdict | Where |
|---|---|---|
| Nodes on the number line, edges as arcs | **Found in print** (2023, 2026) | Alemany-Puig and others; Li |
| An edge's number is its length on the line | **Found in print** | the same; Frucht's intervals |
| α = one gap under every arc | **Found in print, in words**; drawn once without remark | Frucht, as reported by Gallian |
| Sliding an arc at fixed length, as a move | **Found close** | Kotzig 1984; Rosa 1967; Sheppard 1976 |

### 1 and 2. The drawing and the length

* **L. Alemany-Puig, J. L. Esteban, R. Ferrer-i-Cancho**, [arXiv:2312.04487](https://arxiv.org/abs/2312.04487)
  (first version 7 December 2023), Figure 1.1(c), p. 3 of version 6. Read on the page image. "place the vertices of
  the graph along consecutive integer positions of the real line, starting at 1 and ending at n … and draw the edges
  of the graph as semicircles above the line. The value δ associated to an edge uv ∈ E can be interpreted as the
  length of said edge in the arrangement … Figure 1.1(c) illustrates the graceful labeling in Figure 1.1(a) as a
  linear arrangement." The figure is our linear diagram of a caterpillar with 11 nodes, arcs marked 1 to 10.
* The same authors, [arXiv:2206.06924](https://arxiv.org/abs/2206.06924) (version 1, 14 June 2022), in words: "a
  graceful tree is one that can be arranged such that there is exactly one edge of length 1, one of length 2, and so
  on, until n − 1."
* **Shisheng Li**, [arXiv:2610.34877](https://arxiv.org/abs/2610.34877) (26 October 2026), Figure 1: nodes 0 to 6 in
  a row, arcs marked with their lengths. It differs from ours in three ways: arcs are directed, drawn above or below
  by direction, and the edge {0, 6} is left out of the picture.
* **Knuth**, [pre-fascicle 7A](https://cs.stanford.edu/~knuth/fasc7a.ps.gz), exercise 105, p. 122 (after N. Elkies,
  2002): a small figure of nodes 1 to 4 on a line with every possible arc, weighted by its length. It draws all edges
  that could be used, not one labelling. Seen as extracted text; a helper viewed the figure.
* **Frucht** (below) treats each edge as the interval [f(x), f(y)] of the real line. That is the diagram in words.

In our readable copies (43 files, surveys included) no paper draws it. The nearest there: two parallel rows, each in order (Kotzig's
π-representation: [Kotzig 1973](../LITERATURE.md), Cattell 2007, Rosa 1967 Fig. 1b, Chen–Lu–Yeh 1997); nodes on a
line in *path* order; and nodes on a line with arcs for labellings that are **not** graceful (Van Bussel 2000,
Figs. 1.2 and 1.3, bandwidth and cutwidth).

### 3. α as one gap under every arc

* **Gallian's survey**, first edition 1998, pp. 21–22, and still in the 29th edition, p. 76, reporting **R. Frucht**,
  *Nearly graceful labelings of graphs*, Scientia 5 (1992–93) 47–59 (**Frucht's paper not reached**): "For each edge
  xy in E, let [f(x), f(y)] (where f(x) ≤ f(y)) denote the interval of real numbers r with f(x) ≤ r ≤ f(y). Then the
  intersection ∩[f(x), f(y)] over all edges xy ∈ E is a unit interval, a single point, or empty. Indeed, if f is an
  α-labeling of G then the intersection is a unit interval …" (the rest: a point for a weakly α-labeling, empty
  otherwise). The unit interval is our gap.
* In Alemany-Puig and others, Figure 1.1(c), every arc is over the gap between positions 4 and 5. Neither the
  caption nor the passage quoted says so.
* Between two rows the same fact is the condition of Kotzig's π-representation.

### 4. Moving an arc at the same length

* **Kotzig 1984**, pp. 200 and 204 (σ-transformation): exchange one edge of a gracefully labelled tree for another of
  the same number, keeping it such a tree. His Conjecture 1: these exchanges connect all of them. Our slide is the
  special case "one step along"; [README §3](../README.md) already records that our slide graph is a subgraph of his.
* **Rosa 1967**, p. 353: "By a turning of an edge (vᵢ, vⱼ) … we understand the increase of both indices by one …
  the indices taken modulo n." That is the one-step slide, on a circle, used to copy graphs around a complete graph,
  not to pass from one labelling to another. Also in Kotzig 1973, p. 262, and Luiz's thesis, p. 22.
* **Sheppard 1976** (paper **not reached**; read in [Knuth](https://cs.stanford.edu/~knuth/fasc7a.ps.gz), p. 23): a
  labelling is one left end LO[d] for each length d. Changing one LO[d] by 1 is a slide; no move is named there.
* **A. Younso**, [*Reconfiguring gracefully labeled trees with a unit-edge exchange*](https://github.com/Aky-lab/graceful-tree-reconfiguration)
  (12 December 2026, not refereed, not checked by us; first two pages read): claims all gracefully labelled trees of
  a size are connected by moves replacing the edge of length 1 and at most one other edge. That is near Kotzig's
  Conjecture 1 and **the helm should see it**.

Not found: the move "one arc, one step, tree before and after" studied as a move, its graph, or its islands.

## The sentence the note can carry

For [`note_placement/note.md`](note_placement/note.md) §1.2, in place of the sentence that begins "The data that a
linear diagram of a graceful tree encodes":

> The linear diagram is in print: Alemany-Puig, Esteban and Ferrer-i-Cancho draw a graceful caterpillar with its
> vertices at consecutive integers of a line and its edges as semicircles, and read each label as a length
> (arXiv:2312.04487, 2023, Figure 1.1(c)); Li draws a graceful tree with arcs marked by their lengths
> (arXiv:2610.34877, 2026). That the edges of an α-labelling, taken as intervals of the line, share a unit interval
> was observed by Frucht (reported in Gallian's survey). One position for each length is Sheppard's labelling
> sequence (1976).

The note's present "drawn as a chessboard by Haviar and Ivaška (2015)" rests on a source we have not opened; keep it
only with that understood. The note should claim nothing about the diagram as ours. What remains ours to say,
elsewhere, at full strength: *the one-step slide of a single arc between trees, and the islands of its graph, were not
found in what we have read.* Also: CLAUDE.md's example sentence "the linear diagram was not found in what we have
read" is now out of date.

## Worth fetching

1. Frucht, *Nearly graceful labelings of graphs*, Scientia 5 (1992–93) 47–59: has it a picture? (no open link found)
2. [Sheppard 1976](https://doi.org/10.1016/0012-365X(76)90051-0): any figure, any operation on the sequences.
3. Haviar and Ivaška, *Vertex Labellings of Simple Graphs*, 2015 ([contents](https://www.heldermann.de/R&E/RAE34/contents.pdf)),
   or [Haviar and Kurtulík 2021](https://cubo.ufro.cl/index.php/cubo/article/view/2729): how is the "labelling
   relation" drawn? If as arcs, it is an earlier linear diagram.
4. [Wikipedia](https://en.wikipedia.org/wiki/Graceful_labeling) and the Commons file
   [Graceful labeling of linear graphs.svg](https://commons.wikimedia.org/wiki/File:Graceful_labeling_of_linear_graphs.svg)
   (blocked from here).
5. [Whitty 2008](https://doi.org/10.1016/j.disc.2007.07.054); Gardner, *Scientific American*, March 1972; Golomb,
   *How to number a graph*, 1972 (ruler drawings).

## Sources and how far each was read

**Full** = the text read through; **part** = searched and the relevant pages read; **abstract**; **snippet** = search
result text; **not reached**. Figures in our copies were judged from the transcribers' descriptions except where "page
images" is said. The arc drawing was looked for; "none" means none seen.

### Our readable copies

| Source | Read | How it draws |
|---|---|---|
| Rosa 1967 | full; page images | two columns in order; turning on a circle |
| Kotzig 1973 | full; page images in part | two rows in order (π-representation); turning |
| Kotzig 1984 | full; some page images | two lines in order, circle; exchange graph |
| Huang, Kotzig, Rosa 1982 | full; some page images | two columns; ordinary trees |
| Rosa 1977 | full; page images | paths in path order; two columns |
| Flandrin, Fournier, Germa 1983 | full; page images in part | paths in path order; two columns |
| Chen, Lu, Yeh 1997 | full; page images in part | two rows in order |
| Cattell 2007 | full (graph data skipped) | π-representations; one row in path order |
| Van Bussel 2000 thesis | full; thumbnails | trees; line with arcs for bandwidth and cutwidth only; circle |
| Van Bussel 2004 | full | ordinary rooted trees |
| Luiz 2018 thesis | part (thumbnails of all pages) | two rows, circle, ruler; line with arcs for other labellings |
| Gallian 1998 | part | no drawings; Frucht's intervals |
| Gallian 2026 (29th ed.) | part (searched) | words only; Frucht's intervals |
| Luiz, Campos, Richter 2020 | part | caterpillar and path-order drawings |
| Arnold, Vitor 2026 | part; page images in part | trees, matrices; arcs over paths in path order |
| Barrientos 2025 | full | line with arcs in path order; two rows |
| Barrientos, Minion 2016, 2017, 2018, 2019, 2020 | full (2019 has one reading) | two rows, grids, ordinary trees |
| Superdock 2013 | part | no figures |
| Brinkmann and others 2012 | full | trees; matrix |
| Ghosh 2013; Shiue, Lu 2012 | full | matrices; ordinary trees; two lines |
| McGill, Ollis 2019; Rosa, Širáň 1995; Liu 2026; Rosa 2021 | full | no drawing of a labelling on a line |
| Anick 2016; Broersma, Hoede 1999; Lapierre, McGuinness 2015; Vietri 2012 | full | ordinary trees; two rows (Lapierre) |
| Hrnčiar, Haviar 2001; Cahit 2002; Chung, Hwang 1981; Morgan 2005; Krop 2014; Mishra, Panigrahi 2006; Makadia and others 2019; Wang and others 1994; Younso 2026; Shan, Zhong 2026 | full | ordinary trees or none |

Gallian's 28th edition was not read again (superseded by the 29th).

### Outside

| Source | Read | Finding |
|---|---|---|
| [arXiv:2312.04487](https://arxiv.org/abs/2312.04487) | part, page image | the linear diagram |
| [arXiv:2206.06924](https://arxiv.org/abs/2206.06924) | part | lengths, in words |
| [Li, arXiv:2610.34877](https://arxiv.org/abs/2610.34877) | part, figure | arcs on a line |
| [Knuth, pre-fascicle 7A](https://cs.stanford.edu/~knuth/fasc7a.ps.gz) | part | exercise 105; Sheppard's positions |
| Rosa's 1965 thesis ([scans](https://cs.stanford.edu/~knuth/A.Rosa-thesis-page43-63.pdf)) | part (scans; Slovak not read through) | paths in path order, two columns, circles |
| Knuth, [Amazing grace](https://cs.stanford.edu/~knuth/papers/amazing.pdf), [Coups de grâce](https://cs.stanford.edu/~knuth/papers/coups.pdf) | part / full | no arcs on a line |
| [Montgomery, Pokrovskiy, Sudakov](https://arxiv.org/abs/2001.02665) | part | circle; rotation keeps lengths |
| [Ollis and others](https://arxiv.org/abs/2402.08736) | part | "linear length", words |
| [Burrill, Yen](https://arxiv.org/abs/1301.6424) | part | arc diagrams of Skolem pairings, not graceful trees |
| [Adamaszek](https://arxiv.org/abs/math/0608513) | full | paths as permutations; no picture |
| [Younso, reconfiguration](https://github.com/Aky-lab/graceful-tree-reconfiguration) | part | move graph, above |
| [Rideout](https://prideout.net/blog/graceful-moves/) | part | leaf transfers; trees drawn freely |
| MathWorld pages on graceful graphs, labellings, trees, permutations | part | no line drawing |
| OEIS [A006967](https://oeis.org/A006967), [A033472](https://oeis.org/A033472), [A337274](https://oeis.org/A337274), A005488, A238587 | entry text | no drawing |
| GitHub: about a dozen public graceful-labelling projects | READMEs, some source | no line-and-arc view seen |
| Skolem-sequence and linear-realization preprints; Gnang; Adamaszek and others | part (text searched) | nothing |
| [Whitty 2008](https://doi.org/10.1016/j.disc.2007.07.054); Minion and others (JIS 18); Wikipedia | snippet | chessboard or triangle; Wikipedia's figures unseen |
| Sheppard 1976; Frucht 1992–93; Haviar, Ivaška 2015; Morgan's thesis; Gardner 1972; Golomb 1972; Bloom, Golomb 1978 | not reached | |
