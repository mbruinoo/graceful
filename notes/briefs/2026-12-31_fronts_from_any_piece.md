# Brief: fronts from the pieces every leafy tree has (31 Dec 2026)
**Model:** the stronger one, the same writer (the one strong thread). **Serves:** every large tree with a share of leaves and no busy node. Two things are missing ([`LEAFY.md`](../../src/blurred/LEAFY.md)): Lemma M (any share of leaves) and a front without stars of 12. **The front first:** it decides whether the method can reach the class at all; Lemma M looks like work, not like doubt.
**Question:** for each piece of Lemma 2 there (busy nodes with short legs, forks, combs), can linearly many copies of that one piece, with some of the rest of the tree if needed, supply exactly the longest lengths? Start with the two smallest: a node with two leaves and one further edge; a comb whose nodes carry one leaf each.
**Leads (the helm's; drop them if they do not help):**
* A comb with single leaves is a caterpillar: its zigzag uses consecutive longest lengths. Starting the next copy loses exactly one length. So one needs one long edge from elsewhere for each copy: which edges can give it (the comb's own end edges? edges between copies, shifted?), and at what density?
* The balance inequality as the first test: sum of (neighbours − 2)·min(t, X) at most −X, now with the leaf ends placed freely.
* Blocks that triple, as in the star front: search a block for forks by a small exact search (whole numbers, one scale), then the tripling rule.
* A front with a few errors (n^(1−γ) lengths left to repair later) counts.
**First hour:** forks, density version, yes or no, with the reason.
**Ends:** a front for forks (with a picture of a real small tree), or a proof that forks alone cannot do it and what they need beside them. File: `src/blurred/FRONTS.md`. Prior work: [last two briefs](2026-12-31_every_leafy_tree.md); perfect systems of difference sets and graceful unions of small stars or caterpillars (Bermond, Kotzig, Turgeon; Rosa) are the nearest names: a ten minute search of our own notes for them.
