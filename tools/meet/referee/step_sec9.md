# Referee, short pass: section 9 of `notes/proofs/step_B_30dec.md` (A-cordial trees), 30 Dec 2026

**Verdict: stands.** No repair needed to the proof. One credit nit. `check_step_B` was not opened.

Scope: section 9 and the places in sections 2 to 8 it changes or leans on. Sections 2 to 8 in the cyclic case were not re-refereed for their own sake.

## Read by hand
| item | finding |
|---|---|
| definition | matches Hovey's (node counts and counts of x(a)+x(b) each differ by at most 1), going by secondary sources; his 1991 paper not read |
| finite check | k leaves at v, each element once: every node count and every edge count rises by 1, so balance is kept |
| section 2 | free nodes of one colour, so no edge joins two of them; "top" is not needed; sum of edge values = sum of deg(u)x(u) |
| section 3 | with H = {alpha = alpha0 - delta chi, beta = beta0 + chi}: F_z = alpha0 + delta beta0 + sum chi(z_i); converse holds with z1+h |
| section 4 | (C) rederived; image of x -> sum c_u x_u is gcd(c_u, exponent) A = dA, hit uniformly, probability >= 1/k; delta = 2: a leaf gives d = 1 |
| balanced N, M (delta = 1) | totals n and m, both balanced, differ only at 0, so sigma(N) = sigma(M); b = 0 and b = 1 are fine |
| section 5 | sums along a forest are independent and uniform (elements of order 2 included); the bound 2n + 2k <= 3n holds |
| section 6 | a, a', h independent and uniform; sum of abs(g-hat)^4 step holds on any finite abelian group; 203 + pi^2 < 220 unchanged |
| sections 7, 8 | only the listed facts are used; the dual lattice still contains the projections of H; dimension 2k - 2 unchanged |

## Own programs (`work_step_sec9/`)
* `ref9.py` (3 s). Lattice index in W∩Z^{2k} is k for Z2², Z2×Z4, Z2³, Z3², Z2×Z6, Z4², Z3×Z6, Z2²×Z4, Z5² (delta = 1 only), Z5, Z6, both delta where run.
  (C) against true lattice membership on random trees of up to about 50 nodes: no disagreement; (C) solvable every time with the chosen N, M (delta = 1) and random balanced ones (delta = 2); d > 1 occurs often. Control (right side replaced by 0) disagrees.
  Balanced choice: 19713 cases, groups up to order 49, every n from 2 to 6k+2.
* `brute.py` (40 s), all trees. Z2×Z2, n <= 10: only the paths of 4 and 5 nodes fail. Z4 and Z5, n <= 9: none fail. Z2×Z4, Z2³, Z3², n <= 9: some small trees fail (no conflict: the theorem is about large trees).

Not tested: an end-to-end labelling of a large tree for a non-cyclic group; the Lemma by hill climbing.

## Nit
The failure of the 4-node path for Z2×Z2 is due to Pechenik and Wise ("all paths are V4-cordial except P4 and P5"). The file cites Patrias and Pechenik (arXiv 2006.13764), a later paper; name the original.
