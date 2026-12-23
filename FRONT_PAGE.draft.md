<!-- Draft of the front page for `main`, laid out from the author's sketch of 23 Dec 2026.
     The words are the author's; nothing here goes to `main` until he approves it. -->

# Notes on Graceful Trees

A working notebook on the [Graceful Tree Conjecture](https://en.wikipedia.org/wiki/Graceful_labeling) (Ringel, Kotzig and Rosa, 1963–1967), visualizing edge labels as lengths, to scale, on a linear diagram. Builds on work by Golomb, Gallian, Koh, Rogers, Tan, Chen, Lu, Yeh, Hrnčiar, Haviar, Cattell, Fang, Huang, Van Bussel, Superdock, Brinkmann, Arnold, Vitor, et al. (see [Attribution](#attribution)).

Latest finding:

This notebook found 11 new terms for the integer sequence, "Number of trees with n nodes which have nodes that cannot be gracefully labeled 0," originally published as [OEIS A373721](https://oeis.org/A373721) by M. Arnold (2024):

0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14, **16, 19, 19, 26, 26, 34, 34, 39, 43, 53, 53**

*(New terms in **bold**. [Details](oeis/A373721/README.md))*

Visual summary:

<p align="center">
  <a href="web/index.html"><img src="figures/card_moves.gif" alt="A tree drawn with its nodes on a line and one arc per edge length; one arc at a time is lifted and put down elsewhere" width="640"></a>
</p>

Attribution:

Written with Claude (Anthropic) and others where noted.

- Ringel (1963, printed 1964), Kotzig, and Rosa, *On certain valuations of the vertices of a graph* (1967): the conjecture and the labellings.
- Golomb, *How to number a graph* (1972).
- Koh, Rogers and Tan, *Interlaced trees: a class of graceful trees* (1979) and *Products of graceful trees* (1980).
- Huang, Kotzig and Rosa, *Further results on tree labellings* (1982).
- Chen, Lu and Yeh, *Operations of interlaced trees and graceful trees* (1997).
- Hrnčiar and Haviar, *All trees of diameter five are graceful* (2001).
- Van Bussel, *0-centred and 0-ubiquitously graceful trees* (2004).
- Cattell, *Graceful labellings of paths* (2007).
- Fang, [*A computational approach to the graceful tree conjecture*](https://arxiv.org/abs/1003.3045) (2010).
- Brinkmann, Crevals, Mélot, Rylands and Steffen, *α-labelings and the structure of trees with nonzero α-deficit* (2012).
- Superdock, [*The graceful tree conjecture: a class of graceful diameter-6 trees*](https://arxiv.org/abs/1403.1564) (2013; arXiv 2014).
- Arnold and Vitor, *A flexible edge search algorithm for graceful tree labeling* (2026); [OEIS A373721](https://oeis.org/A373721) (Arnold, 2024).
- Gallian, [*A dynamic survey of graph labeling*](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6).
- Everything else read or used: [LITERATURE.md](LITERATURE.md).

Writing, figures and data: [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Code: [Apache 2.0](LICENSES/Apache-2.0.txt). © 2026 Matthew Bruinooge. [How to cite](CITATION.cff).
