# Fresh reader: the path bound 2·P(n) ([`notes/proofs/midpoint_B.md`](../../../notes/proofs/midpoint_B.md), sections B and C)

## Verdict

**The bound N(path) ≤ 2·P(n) holds, and so do what C gains from it (the factor 2, P(n) in place of U(n), the thresholds 60, 559, 526,434). No gap found.** Two wording points below; neither touches a result. The page's Status line and [README §59](../../../README.md) can stop saying that these wait for a fresh reader. The reader is an AI model.

Scope: B (with "the paths formed by the long arcs" and P(n) ≤ U(n)/2) and C. A, A′, L and U(n) itself were not read again. Correll's repository and README §57, §58 were not opened.

## By hand

| step | finding |
|---|---|
| next arc joins row x to column j−x, x = 0, …, j | right; all j+1 places lie on the line and are new arcs |
| a path gives at most 2 per row and per column; forgetting cycles and shared nodes | right: these only remove places or states, so the count stays an upper bound |
| count 1+p+B | right. A full row or a full column has number below j, so j+1−(s+u−B) places remain |
| p ≥ 0 | right: p = (rows used once + columns used once)/2 |
| lower bound: total x+r = j(j−1)/2 | right |
| first uses τ(j−s), τ(j−u) | right: that many different rows, columns |
| second uses: Bj, τ(s−B), τ(u−B) | right: in a blocked pair x + (j−x) = j, and B ≤ s, u |
| τ at half-integers | right: only convexity of the polynomial m(m−1)/2 on real numbers is used |
| algebra to (p+B)² + B² + 2B ≤ j | right, expanded again |
| at most 1+⌊√j⌋ places, product, factor 2 for the direction | right (at n = 2 equality: 2 = 2·P(2)) |
| split graph: no cycle, p components | right: splitting nodes of a forest makes no cycle and loses no component; points minus edges is (j−s)+(j−u)−j = p. "Paths" means those with at least one arc |
| direct proof of the paths statement, by distances from the centre | right: j+p used nodes, j−p of them inner; it gives p² ≤ j |
| P(n) ≤ U(n)/2 | right |
| C: the mirror labelling gives a second set of arcs | right for n ≥ 3: the arc of length n−2 is {0, n−2} or {1, n−1} and the mirror swaps the two |
| C and a tree with a symmetric labelling | no exception arises: since the mirrored set of arcs always differs (n ≥ 3), no graceful labelling has its mirror equal to itself followed by an automorphism. So N(T) ≥ 2·\|Aut T\| |
| C: N(T) ≥ 2·Πk_v! > 2·P(n) ≥ N(path) | right |
| C: share tends to ½; several piles | right |

## By own program (written before reader B's check was opened)

[`path_bound_check/run.sh`](path_bound_check/run.sh), one thread, standard C++ and Python.

* Every way of filling rows and columns, j ≤ 15: the count is 1+p+B every time, the inequality never fails, the largest number of places is exactly 1+⌊√j⌋ (B reaches 1 from j = 8).
* Own count of graceful paths to 16 nodes equals [A006967](https://oeis.org/A006967); no j longest arcs form more than ⌊√j⌋ paths there.
* G(n) ≤ 2·P(n) for n = 2 to 73 (A006967's b-file, not stored here; pass it to `run.sh` as the argument).
* The thresholds 60, 559, 526,434 with **exact whole numbers**: k! > P(n) and (k−1)! is not. The page calls this floating point; it is now checked both ways. 81, 697, 592,878 agree (floating point).
* Every graceful set of arcs on 3 to 9 nodes: none equals its mirror; N(T) ≥ 2·Πk_v! for every tree there.

Reader B's [check](../../../notes/proofs/check_midpoint_B/run.sh), run afterwards, passes and agrees.

## Wording (pages not edited)

1. "It is the case B = 0 of the computation above": the distance proof is a parallel computation, not literally that case (rows and columns against distances from the centre). "The same kind of computation" would be accurate.
2. [README §59](../../../README.md) gives 81 leaves as the example for 100 nodes. That is still true; with this bound 60 are enough, as [path_outside_in.md](../../../notes/path_outside_in.md) already says.
