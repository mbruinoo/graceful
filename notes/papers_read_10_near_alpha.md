# El-Zanati, Kenig, Vanden Eynden 2000, "Near α-labelings of bipartite graphs" (read in full 30 Dec 2026)

Australas. J. Combin. 21 (2000) 275–285, [free PDF](https://ajc.maths.uq.edu.au/pdf/21/ocr-ajc-v21-p275.pdf); supplied by the author. One AI reading of a rough text layer; figures not viewed. Own words below.

* **Definition.** A graceful labelling with a two-colouring in which every edge goes from a smaller number of one colour to a larger number of the other: every node is above all its neighbours or below all of them.
  Same as *gracious* ([notes](papers_read_9_gracious.md)). **Conjecture 6: every tree has one.** No computer check is reported here.
* **Theorems 5, 6.** With one, a graph with n edges decomposes K(2nx+1) for every x, and K(n,n), cyclically. A plain graceful labelling gives K(2n+1) only.
* **Theorem 7.** The weak tensor product of two such graphs has one (not a tree operation).
* **Theorem 8.** Every spider whose legs all have 2 nodes has one, by an explicit formula (no α-labelling from 3 legs on). **Theorem 9.** So has every tree with a centre joined to three stars with m, n, n leaves.
  Both formulas re-programmed here and right for 2 to 21, 30, 31, 32, 60 legs, and for m, n below 30 (`python3 src/stardebt/published_2000.py`).

**Measured against our star-slicing rule (Observation).** The leg-spider labellings are one-way at every cut and each star has one leaf. The lengths left can be kept in at most two blocks, in a suitable cutting order,
for 2 to 8 legs; from 9 legs (19 nodes) no cutting order does it, for 9 to 21, 30, 31, 32, 60 legs. The solver finds other labellings of these spiders that do obey the block rule to 59 nodes (star-slicing unit, unrefereed).
The three-star labellings give two of the stars every second number, so their leaves are not consecutive.

**A step with no debt (p. 284, their case m ≡ 2 mod 3; general form by the same check).** If the joint has the largest number q, add 1 to every number, give the new star's centre 0 and its k leaves q + 2, …, q + k + 1:
the new lengths are q + 1, …, q + k + 1. It needs the joint on the end, so it cannot be repeated at the same joint.
