# Brief: a smaller bound than 10²⁴k⁴ (30 Dec 2026)

**Model:** Sonnet; known route, one constant to improve. A stronger reader only if a proof comes out. **Time:** two hours. **Files:** `src/gracious/BOUND.md`, checks beside it. The author asked for this one.

**Serves** the mod k line (README 46): every tree with at least 10²⁴k⁴ edges and fewer than k leaves at every node is k-gracious. The smaller the bound, the closer "for each k a finite check" comes to a check one can do, and the
closer k comes to the size of the tree, where the conjecture is.

**Read first:** [`step_B_30dec.md`](../proofs/step_B_30dec.md), above all sections 6 to 8 and the table of where each power of k comes from (the bound on Rem is the only place that needs q of order k⁴; its author guesses that averaging Rem over the
Gaussian gives about k³). Twenty minutes in LITERATURE.md and the web for: Halász's inequality mod p, local limit theorems in growing dimension, and lattice local limit theorems for contingency-type counts.

**The tool the author pointed out:** a mean-value bound of Halász type, uniform in the prime: [`Halasz.lean`](https://github.com/constantterm/gln/blob/main/GaussianModel/AllRanks/SmallDirections/Halasz.lean) (anonymous repository, Apache 2.0). In words:
if x takes no value mod p with probability above 2/3 and φ(j) = |E e(jx/p)|, then for each ε there is a number of steps m, **not depending on p**, with Σ over j ≠ 0 of φ(j)^(m+1) at most ε Σ φ(j)².
Prove what you use on paper from the published sources (Halász; Cauchy–Davenport): nothing counts because that repository says so, and no code is copied.

1. Say plainly which step of our proof this could replace. Candidates: the starting point (random numbers on the tree nearly even) and the characters far from the dual lattice. Those may not be the steps that cost k⁴: check before investing.
   If it helps nowhere, say so in one paragraph and go to 2.
2. Do the averaged Rem properly: what power of k comes out, with a constant.
3. The numerical constant: 10²⁴ to whatever honest bookkeeping gives (10²¹ is already noted). For k = 8, 9, 11 write the bound out as a number of edges.
4. What is the true size? The step's local limit should already hold with q about k² or k·log k free nodes. Measure on random trees at k = 5, 11, 31 where the counts first look Gaussian, and say which steps of the proof lose the rest.
5. A fifth of the time for your own lead.

**Expected by the helm:** the Halász bound does not touch the k⁴ step; averaging gives k³; the constant falls by several powers of ten and stays far out of reach of a check.

**Ends** with a written improved theorem (status: first version, unrefereed) or the reason why each of 1 to 3 fails. README 46 is not changed by the worker.
