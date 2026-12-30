# Read: Bell and Cummins 2019, "Graceful pairings" (30 Dec 2026)

J. R. Bell, D. F. Cummins, Australas. J. Combin. 75(3) (2019) 343–356, [free](https://ajc.maths.uq.edu.au/pdf/75/ajc_v75_p343.pdf), CC BY 4.0. Read in full from the text layer, supplied by the author. README already cited it from
search summaries (Theorem 13, §§ on deals and blocks); **those credit lines agree with the paper as read.**

**Theorem 3.1.** Take 2k+1 graceful pieces of n edges each and a graceful graph G with k edges. If the pieces agree at 0 (same two-colouring of the numbers, same lengths at 0, same lengths whose first-colour end is the larger), glue all of them
to G at 0: the result is graceful, and gracious if all parts are. The pieces need not be equal graphs. Theorem 3.3: the same with the 0-nodes of all pieces and of G joined by edges to one new node (G with k − 1 edges); here the pieces need **not** have the same lengths at 0, only the other two conditions. That is the weaker requirement, so the better one for cutting bundles.
**How.** Multiply every number by m = 2k+1 and shift: x becomes mx + i on one colour and mx + f(i) on the other, i = −k … k, where f and i − f(i) are both one-to-one (a *graceful pairing*).
**Others.** 2k+2 copies of a tree with k edges at 0 (Cor. 3.2). For every l infinitely many gracious spiders with all legs of l edges (Thm 4.1); whether *all* such spiders are gracious is stated as unknown, known for l = 2.
Gracious glued to α at 0 is gracious (Prop. 4.4).

**Checked** with our own program, [`src/lit/graceful_pairings.py`](../src/lit/graceful_pairings.py): 5,000 random gluings (907 with different pieces) graceful, gracious where claimed; Example 4.5 (72 nodes) rebuilt.

**Use for us: a cut with no debt in exact numbers** ([picture](../figures/bundle_no_debt.png)). The bundle uses exactly the numbers and lengths k+1 to k+mn. The rest keeps 0 to k and 1 to k: a complete smaller problem, not a rest with a debt.
So a tree with 2k+1 compatible equal-size branches at a node v, whose remaining part has k edges, is graceful as soon as that part has a graceful labelling with 0 at v.
* It is the exact-number cousin of the 2001 paper's zero-debt pieces: there any size bundle, only remainders; here exact numbers, but the bundle must be large (2k+1 branches against k other edges).
* Limits: the number of branches is tied to the size of the rest; the rest needs 0 at v; branches need equal edge counts.
* Rulebook feature: *many equal branches at one node, cut together.* Star slicing: cut a bundle, not one star.
* Open question to try with the solver: are spiders with all legs of 3 edges gracious?

**Small slip.** They quote the 2001 check as "at most 20 vertices"; the source says size (edges) at most 20, so 21 nodes.
