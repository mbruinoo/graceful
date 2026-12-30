# Referee: sections 4 and 5 of notes/proofs/gracious6_B_30dec.md (commit 2702871), 30 Dec 2026

Model: Sonnet. Scope: the two written "every tree contains a listed piece" arguments. Not checked: the labellings,
sections 2, 3, 6, 7. No referee-B or author checker code was read; only the certificate format and the two short lists.

## Verdicts

* **Section 4 (k = 6, 109 pieces): stands.** No repair needed.
* **Section 5 (k = 7, 236 pieces): stands.** No repair needed.

## What was attacked by hand

* Lists: counts 48+13+14+16+4+14 = 109 and 113+47+36+30+4+6 = 236; every piece has a multiple of k edges.
* Lemmas 1-3 and 6: branch types complete (4, 9, 20 single branches of 4, 5, 6 edges); X and Y disjoint; neither cut
  lies in a taken branch; when the two cuts coincide the union is in F0/G0, and the exceptions A+S, B+C are never the
  union a step relies on; same/other colour correct in every line.
* Lemma 4 and 8: case splits complete, including total exactly k (k = 7, r = A+S); every "full" mark used
  (J2-J6, K1, M2-M6) is really full where it is used.
* Lemma 7: the seven subset cases are complete.
* Lemma 5 (both k): centroid bound n - 1 - |D| >= |D| - 1 holds for |D| <= n/2; the two ends are disjoint.
* 4.3 and 5.3: end shapes complete; the pair table covers every pair; pieces point away from each other.

Cosmetic only: Lemma 1 takes the existence of Y for granted (every use supplies one); in 4.3 the "A | 4L" case is
never needed (every end has an S or a B).

## What was run (own programs, work_gracious6_sec4/, one thread)

* `follow.py list`, `follow7.py list`: the text's lists equal the short certificates piece for piece (forests and
  same/other). k = 7 full marks agree. k = 6: J4's second full mark has no repair behind it in the certificate
  (harmless).
* `follow.py`, `follow7.py`: the proof followed step by step. Each piece the text names is built in the tree and
  checked (disjoint, cuts outside, colours, full marks, on the list); each "so it must be" is an assert. No failures:
  * k = 6: all trees with 7 to 17 nodes (81123); 39614 built ends/centres; 20000 random trees.
  * k = 7: all trees with 8 to 16 nodes (32483); 38807 built; 15000 random.
* `exhaust.py`, `follow7.py exhaust`: Lemma 4 at 346067 + 11607 centres; Lemma 8 at 850584 + 19410 centres; 4.3 on
  204032 and 5.3 on 280000 pairs-of-ends-with-distance (sampled beyond the smallest families). No failures.

The only failures met on the way were bugs in my own transcription (an unbounded recursion at Y = P4, a reversed
colour test for G1), not in the text.
