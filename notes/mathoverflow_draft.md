# Draft MathOverflow question (not posted)

**Title:** Growing graceful trees two leaves at a time — is this insertion rule known?

**Tags:** co.combinatorics, graph-theory, trees, graph-labeling, reference-request

---

A *graceful labelling* of a tree with $m$ edges puts the labels $0,\dots,m$ on the vertices so that the edge
differences $|f(u)-f(v)|$ are exactly $1,\dots,m$. Draw the labels on a line; each edge is an arch, and graceful
means one arch of every width.

**One leaf.** Open a gap before label $g$ (labels $\ge g$ move up by one), put a new vertex there and join it to an
old vertex. Arches spanning the gap get one wider. The result is graceful if and only if the arches spanning the gap
are exactly the widest ones, widths $r,\dots,m$, and the new edge has width $r$ (so the new vertex hangs on old label
$g-r$ or $g+r-1$). This step appears in Dagal–Hugo (arXiv:2105.01514, Algorithm 3.1) and on MathWorld's "Graceful
Tree Conjecture" page (credited there to E. Pegg Jr.), without the if-and-only-if as far as I can see.

Call a tree *buildable* if some graceful labelling of it can be reached from a single edge by such steps. Not every
tree is: by exhaustive search, 1,514 trees on 12–17 vertices have no buildable labelling (the smallest has 12 vertices).

**Two leaves.** Open two gaps $g_1\le g_2$ at once and hang one new leaf on each new point. Each old arch widens by
$c\in\{0,1,2\}$, the number of new points under it. Read $c$ by width, $c_1c_2\cdots c_m$.

> **Lemma.** The widened widths are pairwise distinct iff the word $c_1\cdots c_m$ has the form
> $0^a\,(1\mid 20)^*\,2^b$. In that case exactly the widths $a+1$ and $m-b+2$ are free, and the result is graceful iff
> the two new edges have these two widths.

(The proof is a page; a Lean 4 formalisation is at **[link to lean/TwoLeaf.lean]**, and of the one-leaf rule at
**[link to lean/LeafInsert.lean]**.)

A two-leaf step that uses an end gap is always two one-leaf steps; the new freedom is entirely interior. With it:

* every tree on $\le 17$ vertices can be grown from a single edge (or the path $0$–$2$–$1$) by two-leaf steps alone,
  including the 1,514 trees above;
* two-leaf steps alone do **not** suffice in general: the spider with legs $6,13,20$ has no such build (exhaustive
  search), though it has one when one-leaf steps are also allowed;
* spiders $S(a,b,b+1)$ are built by two-leaf steps alone for all $a,b$ (explicit recipe).

**Questions.**

1. Is the two-leaf insertion, or the lemma above, in the literature? I could not find it in Gallian's survey
   (2026 edition), Edwards–Howard, or Superdock's thesis.
2. Is anything known about the statement "every tree has a graceful labelling reachable from one edge by one-leaf and
   two-leaf insertions"? It implies the Graceful Tree Conjecture, so I am asking for references, obstructions, or
   known counterexample candidates, not for a proof.

Code, animations and the written arguments: **[repository link]**.

*Disclosure: this was worked out with substantial help from an AI system (Claude); the lemmas above have
machine-checked or independently re-derived proofs, and the search claims are reproducible from the repository.*
