<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Result: negative / partial. I found no A = 6 layered skeleton for any J.** The direct analogue of the A = 4 skeleton does not exist for J = 3..8, for any q ≤ 3 and any number of top (opposite) leaves. CP-SAT proved it infeasible. It is open at J = 9 and 13 (timeouts) and wherever the solver timed out, listed below. I found no cores, so I saved no certificates, and `a6/certs_A6.jsonl` was not created. I did not reach steps (b)–(d).

**1. The skeleton tested** (A = 6; argument written, not refereed)

This is the analogue of the even-J A = 4 skeleton, as asked: tops in three blocks, co-lengths in six full layers. For stem c = 0..J−1:

- u1 = c, u3 = J + c, u5 = 2J + c
- b2 = J + r(c) − c, b4 = 2J + w(c) − c, b6 = 3J + z(c) − c, where r, w, z are permutations of [0, J−1]
- δ = s + 1 + c

This makes four of the hypotheses automatic for every choice of r, w, z:

- **(T):** the tops fill [0, 3J−1], or [0, 3J+n−1] with n top leaves.
- **(K):** the co-lengths are c, J+r, 2J+r, 3J+w, 4J+w, 5J+z, i.e. six full layers. A top leaf on hub c has co-length 6J + y(c), so the tops fill [6J, 6J+n−1].
- **(P):** b6 + δ = B + 1 + z(c) fills the next row.
- **(O):** b4 − b2 = J + w − r ≥ 1 and b6 − b4 ≥ 1, and every top leaf has u_f ≥ 3J > u5.

So Lemma 22.1 reduces to two conditions:

- **Partition:** the three sets {kJ + p(c) − c} are pairwise disjoint (each is a permutation with distinct displacements).
- **Pairing:** with qb = q − nt bottom leaves per hub (nt = top leaves per hub; n = ntJ top leaves in all), the cells left in [1, (3+q)J − n] go to the hubs b6, qb per hub, with lengths exactly [1, qJ − n].

That pairing is the exact residual puzzle this skeleton would have had to solve.

The more general block form allows u3 = J + σ(c) and u5 = 2J + τ(c). Then:

- b2 = J + p1(c) − c, b4 = 2J + p3(c) − σ(c), b6 = 3J + p5(c) − τ(c), δ = s + 1 + τ(c).
- p2 = p1 − c + σ and p4 = p3 − σ + τ must be permutations.
- (O) has to be imposed: b4 > b2 and b6 > b4.

**2. What the computer found** (CP-SAT; INFEASIBLE means proved infeasible, UNKNOWN means timeout)

| Model | INFEASIBLE | UNKNOWN |
|---|---|---|
| u-block, q = 2, n = 0 | J = 3–8 | J = 9 (600 s), J = 13 (600 s) |
| u-block, q = 2, any n = 0..2J top leaves on any hubs | J = 5–8, every n; J = 9 with n ≥ 2 | J = 9, n = 0 and n = 1 |
| u-block, q = 2, one top leaf per hub | J = 3–12 (instantly) | |
| u-block, q = 1, n = 0 | J = 3–12 (instantly) | |
| u-block, q = 3, n = 0 | J = 3–6 | |
| u-block, q = 3, one top leaf per hub | J = 3–8 | |
| Block form with free σ, τ, q = 2, n = 0 | J = 4, 5, 6 | J = 7, 8 (40 s) |
| Same u-block model for A = 8, q = 2 | J = 3–7 (instantly) | |

- **The path part alone is not the problem.** With the leaf lengths (S) dropped, the disjoint partition B2, B4, B6 exists for J = 3 and 5..13 (only J = 4 fails).
- **The encoding is correct.** The same model with A = 4 solves J = 4..9 at once, and those cores pass `stems3/coord_core.ok` for M = 2..11.

**3. Counting explanations** (arguments written, not refereed)

- **q = 1, one-sided, fails for every J ≥ 6, in any A = 6 core.** By Prop. 22.9, Dn = 3J(J−1)/4. But Dn ≤ Σ[1, J], which forces J ≤ 5. More generally a one-sided core needs A(J−1) ≤ 4q(qJ+1).
- **q = 2 with one top leaf per hub, u-block skeleton, fails for J ≥ 6.** The bottom leaves are exactly the J holes of [1, 4J]. Their signed length sum is (2J² + 2J) − 3J² = 2J − J², while J distinct lengths in [1, J] give at least −J(J+1)/2. So J ≤ 5.
- **Parity, u-block, q = 2, one-sided, J odd.** Let e_i be the number of stems c with c even and the i-th permutation (r, w, z) odd at c. Counting odd lengths gives 2a = (1−J)/2 + 2e1 − 2e2 + 6e3, where a is the number of odd leaves on even hubs. So J ≡ 1 (mod 4), as Cor. 22.10 already requires. With r = w = z = reversal (the Theorem 22.8 path) a < 0, which is the known parity failure.
- **Why A = 6 is tighter than A = 4.** All J+1 leaves in [(a+1)J, (a+2)J] hang upward from hubs aJ + d_c. Since the displacements d_c of a permutation have positive part at most J²/4, their total upward length is at least J² + 3J/2. The available upward budget is U = 2J² + J − aJ(J−1)/4. That leaves slack of about J²/2 at A = 4, J²/4 at A = 6 and about 0 at A = 8, and none at all for A ≥ 10 (J ≥ 4). This is consistent with A = 4 being easy, A = 6 tight, and A = 8 instantly infeasible, but it does not prove the A = 6 or A = 8 infeasibilities themselves. Those are CP-SAT results only.

**4. Statuses**

- The skeleton reduction in §1 and the identities in §3: argument written, not refereed.
- Infeasibility of the layered skeleton: proved by computer only (CP-SAT), for the listed J only.
- I make no claim for J ≥ 9.

**5. What this suggests for even A**

The u-block layered skeleton that works at A = 4 (Theorems 22.8 and 22.13) does not carry over to A = 6 at small J. It is instantly infeasible at A = 8, and by the upward-budget count above it is impossible for A ≥ 10 (J ≥ 4). The stored A = 6 cores (J = 5, 9 in `anyA/found_cores.py`) are not layered. Their hubs b6 do lie in [2J+1, 4J−1].

A route for general even A probably has to give up full layering. Two options:

- Lay out the co-lengths in a staggered or interleaved way, so that the hubs can sit lower and the upward budget is relieved.
- Use opposite leaves with small co-lengths, which anyA's (c) bound already demands for A ≥ 12.

The open runs worth repeating with more time are u-block q = 2 at J = 9 and 13 (n = 0, and n = 1 at J = 9), and the σ/τ block form at J = 7, 8, 9.

**Files** (all in `/home/user/graceful/src/attack2/explore/a6/`; nothing else edited, nothing committed)

- Models: `lay6.py` (u-block, nt top leaves per hub), `mixed.py` (any n top leaves), `blocks.py` (σ/τ block form), `layA.py` (any even A; used for the A = 4 validation and the A = 8 test), `relax.py` (path part without (S)).
- Runner: `run1.py` (long single runs; would have appended to `certs_A6.jsonl` on success).
- Checker: `treecheck6.py`, an independent tree checker for A = 6 cores (labels 0..m, lengths 1..m, shape, strict decrease). It was written but never run, because there were no cores to check.
- Raw logs behind every table row: `q*.log`, `mixed2.log`, `r9.log`, `r13.log`.
