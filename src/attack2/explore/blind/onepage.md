# Growing graceful trees from the vertex labelled 0 (one page)

**Setting.** A tree with m edges is *graceful* if its vertices can be numbered 0..m, all different, so that the
edge differences are exactly 1, 2, ..., m, each once. Whether every tree is graceful is an open conjecture
(Ringel–Kotzig–Rosa, 1960s). Picture: put the numbers 0..m on a line and draw each edge as a bracket between
its two numbers; graceful means one bracket of every length.

**The idea.** Take ANY tree that already has a graceful numbering, with m edges. Look at the vertex numbered 0.
Hang new "arms" (paths) from that vertex, using only new numbers m+1, m+2, ..., m+N, where N is the number of
new edges. If the new edges have exactly the lengths m+1..m+N, the bigger tree is graceful, and the old tree
was never touched. Call such a bundle of arms a *block at height m*. A block depends only on the number m, not
on the tree underneath: it is a spider whose labels and lengths have been pushed up by m. The work is finding
exactly which spiders survive being pushed up, and by how much. The result again has 0 at the same vertex,
so the step can be repeated. (The stacking framework is in the literature, Superdock 2014; the cases with
m = 0, a bare centre, are known results about spiders.)

**What is proved** (written constructions, each read by two independent checkers). Claims 1 and 5 are exact
(fewer arms never work); claims 2 to 4 are sufficient counts, and smaller cases sometimes work too:

1. **Two-edge arms.** Any number k ≥ 2m+1 of arms of two edges is a block at height m.
2. **Three-edge arms.** Any odd number k ≥ 2m+1 of arms of three edges is a block at height m.
3. **Mixes of two and three.** Every split of 2m+1 arms into two-edge and three-edge arms is a block at
   height m. So is one two-edge arm with any even number b ≥ 2m of three-edge arms.
4. **Four- and five-edge arms.** Exactly 2m+2 arms, or exactly 2m+3 arms, all of four edges or all of five,
   form a block at every height m (other counts are not settled).
5. **Leaves as filler (exact).** a single-edge arms (leaves) and b two-edge arms, b ≥ 1, form a block at height
   m ≥ 1 if and only if 2a + b ≥ 2m+1 (b odd) or 2a + b ≥ 2m+2 (b even). One leaf is worth two arms.
   Example at m = 3: arms 0–9–4, 0–11–5, 0–10–6 and leaves 7, 8 use labels 4..11 and lengths 4..11.
   The odd case is also checked by a proof assistant (Lean 4).
6. **Leaves and three-edge arms (exact).** a leaves and an odd number b of three-edge arms form a block at height
   m if and only if a + b ≥ 2m+1. Example at m = 3: arms 0–14–5–9, 0–15–4–10, 0–16–6–11 and leaves 7, 8, 12, 13.
7. **When a leaf can come off (exact).** In the bracket picture, a leaf can be deleted and its cell closed, leaving
   a graceful tree, exactly when every bracket longer than the leaf's own passes over it and no shorter one does.

(Separately, on its own page: rules for hanging arms at a vertex other than 0, which do change old labels.)

**What is not proved.** That every tree can be reached this way. Measured only: with leaves and two-edge arms
added one at a time, every tree up to 18 vertices can be built from a single edge with every intermediate tree
graceful; one 19-vertex tree cannot. That tree can be built if a temporary arm
is added and later removed, or if single brackets are also allowed to move along the line.

**Why it might matter.** The thresholds are exact in several cases, the constructions are explicit and
drawable, and they apply on top of an arbitrary graceful tree rather than a bare centre.
