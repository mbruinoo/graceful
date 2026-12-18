# Literature leads on "0 at a prescribed vertex" and adding leaves (18 Dec 2026)

Sources: the author's Google Scholar listing of works citing Van Bussel 2004; a list relayed from the author's other chat
session (not verified by us unless marked); two web searches and one page-reading helper from this session.
Nothing below has been read in full by us. Statements are as reported by the reader, paraphrased.

## Read from the source page this session (abstract / README / one Lean file)
* **B. Liu, "A linear threshold for graceful leaf extensions of trees", arXiv:2612.24069 (15 Dec 2026, 77 pp., Lean 4).**
  Thm 1.1: for any tree H on n vertices and any numbers a_v >= 0 of new leaves at each vertex, H(a) is graceful once its
  edge count N >= 10^1500 n. Cor 1.5 ("Prescribing zero"): if N >= 10^106 (n - 1 + L_u), where L_u = leaves added away
  from u, there is a graceful labelling of H(a) with 0 on u. Thm 1.3: two vertices with >= 1680n + 2549 leaves each suffice.
  Relevance: closest published statement to "add leaves and keep 0 on v"; it needs very many leaves at v itself.
* **J. Dumas, "Almost all trees are graceful" (Lean 4 repo github.com/udoj/almost-all-trees-are-graceful; no arXiv id seen).**
  Claimed: all but an exp(-cn) share of tree classes on n vertices have, for every vertex, a graceful labelling with 0
  there (i.e. are 0-rotatable). Sufficient condition for one tree (DegreeTail.lean, `graceful_with_two_densities`):
  a positive share of vertices at the end of a path v-x-y with deg x = 2, y a leaf; a positive share of degree >= 8;
  small total degree above a cutoff k. Not checked by us.
* arXiv:2611.29448, "On the 0-rotatability of regular spider trees of leg length 4": T(k,4) is 0-rotatable (abstract only).
* Letzter, Pokrovskiy, Williams, "On the gracesize of trees", arXiv:2511.11331: every large tree has a labelling with
  >= (1 - eps) n distinct edge differences. Not about leaves.

## Relayed, not opened by us
* Edwards & Howard, survey (2006): 0-ubiquity lets a new leaf hang on the 0 vertex with label n.
* Superdock, diameter-6 class (2014): transfers of leaves.  * Zhou, UFRJ dissertation (2016): m -> 0 leaf transfers.
* arXiv:2605.02303, Lemma 3 "pendant extension at the zero label": leaves added AT the 0 vertex (our end insertion).
* Duquesne thesis "Common techniques in graceful tree labeling...": hanging k leaves on every vertex except the top-labelled one keeps gracefulness.
* K. Johnson (Duke, 2018), "Constructing graceful graphs by extending paths from graceful graphs".
* Rofa, arXiv:2312.16235: 0-rotatability of rooted symmetric trees.
* Van Bussel's thesis "Towards the Graceful Tree Conjecture" (online).

## What was NOT found
A statement that a leaf can be added AWAY from the 0 vertex while 0 stays put, for general trees or by an insertion move.
(Liu's Cor 1.5 adds leaves everywhere but needs N >= 10^106 (n - 1 + L_u).)  Not found is not the same as absent.
