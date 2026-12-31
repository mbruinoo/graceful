# Referee A on LAYERS.md, sections 1 to 3 (31 Dec 2026)

**Verdict: stands, with small repairs.** The numbering, the estimates (1) to (3) and the sum 12T + B + 3·(paths) + 2 are correct,
provided the class holding the root is not counted as regular. The printed hypothesis does not say that.

## The first gap (statement)

"Regular: all parents of its nodes lie in one other class p, and every node of p has the same number m of children in it."
The root has no parent, so a class holding the root and other nodes can pass this test. Then q_o = m·q_p + 1, "the numbers fit"
is false and section 2 cannot be carried out. Smallest case tried: root r, its one child x (a class alone), three children of x
in the class of r. So m = 3, q_p = 1, and class o has 4 nodes, not 3. The program's construction stops at "numbers fit".

**Repair:** add "a regular class does not contain the root" (`layers.py` already does this: `0 in vs`). Such a class then counts
as remaining, or as a path. Nothing downstream changes: in the symmetry classes the root is alone, and in T_b it starts the path.
I did not show that the bound itself is false for such a class, only that the proof does not cover it.

## Smaller repairs

* Section 1, "within T of its ideal time": the real time is u + ideal + [−T, T]. Say "after the u odd nodes".
* Say that for N_p = 0 there is no plan part (g is undefined), and for μ = 0 (m = 1, or p with no odd node) no part (3).
* m ≥ 1 should be said (classes are not empty).

## The points attacked, all found correct

* **(2).** r = i − ⌊iμ/N_o⌋ gives y in ((r−1)g, rg]. The low child is h ≤ g earlier. The e values are
  [2(j−1)m+1, (2j−1)m] and [(2j−1)m+1, 2jm], so 1..2mN_p once each. The counts [−1, 2] and [−2, 3] hold.
* **(3).** Both ranges, the split at x = n′/2, and the counts [−2, 0], [−1, 1], [−3, 1] hold, endpoints included (a slot equal to n′ too).
* **Ties.** High before low makes each path run low₁, high₁, low₂, …, parent first. So the counting lemma's "open" edges are at most
  one per path. Ties between classes do not matter.
* **Parent class a path or a remaining class:** only its low and high times are used. One class as parent of several regular classes,
  regular under regular, singletons, m = 1: no trouble.
* **(1) and the sum.** D ≤ 1; shifts [−T−1, u+T] and u + [−T, T]; upper 11T+1, lower −9T; then 1 + T + B + 3·paths + 11T + 1.
  The clamp outside [0, n′] is harmless.
* **"About F/12":** follows, T ≥ (F − 2)/12, the root alone being a remaining class with no edge upward.
* **T_b:** T = 3, B = 0, one path: 41.

## Own program

[`work_layers/check.py`](work_layers/check.py), written from the text (I read `layers.py` as well). It checks the numbering from the
definition, then (1), the slot shift, the per-class counts in (2) with (3), and the combined −9T..11T+1.

* About 160,000 random class structures on at most 400 nodes (two seeds; path tops hung anywhere, remaining classes with random
  parents, several regular classes under one): no failure. Largest combined slot/tag difference 1.83·T (proved: 11T+1).
* About 100,000 larger ones, up to 15,000 nodes, final bound only: no failure.
* Control: T₂₀ has error 2; with the same ideal times shuffled among the nodes, error 1158 against the bound 41. The check can fail.

**Not checked:** the table in section 4 (not re-run), section 5, the outside sources in section 6. The counting lemma was read
(Lemma 1 of below_half_B) but not re-refereed beyond its short proof.
