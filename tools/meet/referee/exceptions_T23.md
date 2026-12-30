# Referee: T2 and T3 of src/alltrees/EXCEPTIONS.md (30 Dec 2026)

**Verdict: T2 stands. T3 stands.** No gap found in either proof and no counterexample. The surrounding text needs small repairs (below), chiefly a missed family at |A| that is already in print.

## Statements and hypotheses
x, y centres with d1, d2 edges, joined through w; k = |A|, e = exp(A). n = d1 + d2 + 1.
* **T2** (any finite abelian A, e | d1, d2, d1 + d2 = k): not A-cordial. Vacuous for the trivial group and every cyclic group (it needs k >= 2e); worth one sentence in the file. Smallest case Z2 x Z2, d = (2,2), is the path P5, already known not to be Z2^2-cordial (Hovey; Erickson et al.; seen as a quotation in the Cichacz preprint and a search snippet).
* **T3** (A = Z2^m, d1, d2 even, d1 + d2 = k - 2): not A-cordial. Needs m >= 3 (m = 1, 2 are vacuous); the file says so. Smallest case Z2^3, d = (2,4), 7 nodes.

## Proof steps
T2: the sum identity s = a + b - w; a != b; w not in {a, b}; both indicator equations; M has no repeats (edge sums at y differ); w and s in a + <c>; r >= 3; the four positions of the +1/-1; alternation forces t = -1; a in M against s = a + 2c. All correct.
T3: nodes differ, so 0 is a missed edge sum and there is exactly one other, v = u + a + b + w; the set identities; the coset count; a + v in {a, b}; u = w + c; v = 0. All correct.

## Own test (work_T23/, written before reading the writer's programs)
`stars.cpp`: exhaustive over both centres, the middle node and the two leaf multisets; only symmetry is translation and leaf order; witnesses re-checked. `brute.py`: no symmetry at all, on Z2^2 (n = k only), Z2^3 (n = k-1, k, k+1), Z4xZ2 and Z3^2 (k, k+1), Z8 (k, k+1).
Groups: Z2^2..Z2^5, Z4xZ2, Z3^2, Z6xZ2, Z4^2, Z4xZ2^2, Z8xZ2, Z6xZ3, Z10xZ2, Z3^3, Z5^2, Z4^2xZ2, cyclic Z2..Z10, Z12, Z16; all d1 <= d2, sizes k-2..k+3, joined directly and through w. Step limit 2e7 per tree, so some large ones are undecided.
* Every decided tree with T2's or T3's hypotheses is not cordial. Decided for T2: all groups of order <= 16, except (4,12), (6,10) for Z2^4 and (4,12) for Z4^2 and Z4xZ2^2; larger orders are mostly undecided, so no test there. T3 decided for Z2^3, Z2^4; Z2^5 undecided.
* Controls: joined through w at k+1 with e not dividing d, and at k-1 with odd degrees, every decided tree is cordial. No failures at k-2, k+2, k+3, or for cyclic groups (undecided ones aside).

## Repairs to the surrounding text
1. **The tree joined through w on exactly |A| nodes is missing, and it is known.** Cichacz, Krupinska, Wozniak (arXiv:2507.15083), Theorem 1.3, quoting Jamison and Kinnersley: for exp(A) > 2, C(h1,0,h3) on |A| nodes has an A-rainbow (= A-cordial) labelling iff h1 and h3 are both != -1 mod e, i.e. it **fails iff e divides d1 or d2** (one is enough; here d1 + d2 = k - 1). My runs agree exactly, and also find it for Z2^m (Z2^3: (1,6), (2,5), (3,4) all fail).
   For exp 2 the proof is T2's: say e | d2. The sum gives the missed edge sum z = 2a + b - w; with s := a + b - w the same equation 1_{M+c} - 1_M = d_a + d_b - d_{w+c} - d_s holds, the same walk forces a in M, and here all node numbers differ. So it holds for every finite abelian group.
2. **Lead, "at every other size tried (up to 2|A|+1) no decided case fails": false as worded.** `family.py` never ran "through w at n = |A|" (its list is (0,k), (1,k+1), (1,k-1), (0,k+1), (1,k+2), (0,2k), (1,2k+1)), and that shape fails as in 1.
3. Consequently several failures in the table's "at |A|" column that are "not explained here" are explained by 1 (e.g. Z2^3 (2,5), (3,4); Z3^2 (2,6), (3,5); Z4xZ2 (3,4)).
4. Related work: "its trees have exactly |A| nodes" is right, but say that its Theorem 1.3 covers both T1 and the |A|-node tree through w. T1 is also the first bullet of that theorem.

## In print?
About 5 minutes. Cichacz preprint: **read** (introduction and theorem statements; rest not). Jamison-Kinnersley itself: **unread** (quoted there). One web search: **snippets** only. LITERATURE.md and the survey: no hit on T2/T3 (Erickson et al. conjecture 6.3 and leaf lemmas only). **T2 (beyond P5) and T3 not found** in this; T2 has n = |A|+1 and T3 n = |A|-1, outside Theorem 1.3.
