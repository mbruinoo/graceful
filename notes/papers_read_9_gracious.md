# Grannell, Griggs, Holroyd 2001, "Modular gracious labellings of trees" (read in full 30 Dec 2026)

Discrete Math. 231 (2001) 199–219, [doi](https://doi.org/10.1016/S0012-365X(00)00318-6); supplied by the author. First reading from the text layer; since transcribed and second-read, with 145 program checks of their labellings, none failing ([record](transcriptions_30dec.md)). Own words below.

**What it proves.** Colour the nodes down / up. *Gracious*: graceful, and every edge's length is up minus down (each down node is below all its neighbours). Conjecture 1: every tree is gracious; checked by computer for all
trees of size (edges) at most 20, so to **21 nodes** (p. 201). *k-gracious*: only remainders mod k are kept, and numbers and lengths have the right count of each remainder. **Theorems 1 to 4: every tree is k-gracious
for k = 2, 3, 4, 5.** Every caterpillar is k-gracious for every k ≥ 2 (Lemma 1). Prop. 1: for k > 2q, k-gracious and gracious are the same thing.

**Theorem 5.** If every tree is gracious, the doubled complete graph on q nodes splits cyclically into q copies of any tree with q − 1 edges.

**How.** Take a smallest tree with no such labelling. Detach pieces with pk edges in total whose new nodes and edges carry every remainder exactly p times. Then the rest is a smaller tree with exactly the same
rule, so it has a labelling, and the pieces go back on. Facts that make it run:
* (Lemma 2, 3) z → az + b keeps a piece's labelling valid (a a unit mod k). So one piece alone fits at a node with **any** remainder.
* Two or more pieces detached at once need a labelling for every difference of the root remainders.
* When some difference is impossible (k = 4: two copies of a 7-node piece, only even differences), they also relabel the rest's node next to each cut (Theorem 3, Case 2); for k = 5 at one of the two cuts only (Theorem 4, Case 1).
* The list of pieces that no tree avoids comes from the ends of the tree: long bare legs, many leaves at a node, then two different ends used together.

**What it says about star cutting.** In our words: the debt is zero, because each bundle pays back complete sets. With exact numbers a star never pays complete sets, which is why the rest owes something;
rule S+ asks that what it owes stays simple. Their move "cut two ends at once" and their repair "relabel the node next to the cut" are not yet in our star-slicing rules and should be tried there.
It does not give the full conjecture: k would have to grow with the tree, and their pieces grow with k.
