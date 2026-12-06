<!-- Helper hand-back, saved verbatim by the coordinator. -->

I did not find a family of cores for general A. What I found is a sum identity that rules out the guessed generalisation of Theorem 22.8. It shows that no fixed q, and no family with every core leaf on the hub's side, can work for all A. It also explains where the A = 3 cores get their irregularity. The full-layer guess fails for every A except 4.

All files are in /home/user/graceful/src/attack2/explore/anyA/. Nothing else was edited, nothing was committed, and no binaries or logs are left. Rerun everything with `python3 -B verify_all.py` (a few seconds).

**1. Downward-length identity** (argument written, not refereed)

Take core data for (J, A, q) in which every core leaf is on the hub's side. Call Dn the total length of the core leaves whose coordinate lies below their hub's. Then

  **Dn = A·J·(J−1)/8**, for every q. So 8 divides A·J·(J−1).

Argument for even A = 2a, which is four sums:
- (P): Σh = J(B−s) = aJ².
- (K) and (T): every path coordinate except the hub appears in two co-lengths, so 2(P_top + P_bot) − Σh = Σ[0, AJ−1]. With P_top = Σ[0, aJ−1] this gives P_bot = a(a+1)J²/2.
- (B): the leaves sum to Σ[1, (a+q)J] − P_bot.
- (S): U + Dn = Σ[1, qJ] and U − Dn = Σleaves − qΣh. Solving gives Dn = aJ(J−1)/4.

For odd A, use Σh = J((a+1)J−1) and the fact that the bottom side is exactly the path bottoms, [1, aJ]. The same steps give AJ(J−1)/8.

With opposite leaves the identity has a correction term:
- 4Dn = AJ(J−1)/2 + AJn − n(n−1)/2 + X − 3H for even A;
- 4Dn = AJ(J−1)/2 + n((A+2)J−4) − n(n−1)/2 + X − 3H for odd A.

Here n is the number of opposite leaves, X the sum of their coordinates, and H the sum of their hubs. The odd-A formula was fitted numerically, not derived by hand.

Checks:
- The general formula holds on all 75 stored cores (`stems3/certs_*.jsonl`, `referee_stems_M/certs_A3q1_mixed.jsonl`), including the A = 3 cores with leaves on both sides.
- The same-side case holds on the 28 stored cores of that form, on the Theorem 22.8 family for odd J < 200, and on every new core below.

Consequences:
- (a) With every leaf on the hub's side:
  - odd A needs J ≡ 0, 1 (mod 8);
  - A ≡ 2 (mod 4) needs J ≡ 0, 1 (mod 4).

  This contains Proposition 22.3 (A = 3, q = 1) and the J ≡ 0, 1 (mod 4) condition of Theorem 20.6 as special cases. It explains why A = 3 cores must mix sides, and why A = 6 with J = 7 found nothing.
- (b) **Hole bound** (argument written, not refereed). By (P) every hub lies in a window of 2J−1 cells. By (O) every path coordinate on the hub's side lies below its hub. So exactly J−1 cells below the top of the window are same-side leaves ("holes"), their sum is fixed by the sums above, and Dn ≥ Σ(hub − hole) over the holes.

  The condition this gives, in closed form: **((12 − A)J − 8)(J − 1) ≥ 0**. So a core with every leaf on the hub's side needs **A ≤ 11**, and A = 9, 10, 11 need J ≥ 3, 4, 8. I checked the closed form against direct sums for A ≤ 40, J ≤ 300.
- (c) For even A with n opposite leaves (and s ≥ J−1), the same argument together with "every opposite co-length is at least the minimum hub" gives ((6−a)J − 4)(J−1) + n((a+1)J − 1) ≥ 0. So for A ≥ 12, about (a−6)J/(a+1) opposite leaves are needed, which approaches one per stem.

  A rough sum count also suggests why. The opposite-leaf co-lengths must be small, so for large A the stems would have to occupy nearly contiguous runs of co-lengths rather than layers. This is a heuristic, not an argument.

**2. Why the layer guess fails** (arguments written, not refereed)

- **Odd A:** no core has every path co-length in its own layer, for any q and any sides (J ≥ 2). Full layers force Σ c_A = aJ² + J(J−1)/2, but (P) forces J((a+1)J−1). These are equal only for J ≤ 1. The tops cannot help here, because T − s is the number of path tops.
- **The Theorem 22.8 path continued to any A** (odd J, first layer reversed, the others in order):
  - A ≡ 2 (mod 4): fails for every q and every number of opposite leaves, by a parity count. The leaves of the parity opposite to the hubs number (J−1)/2 + ⌈s/2⌉, but they must give exactly ⌈s/2⌉ odd lengths.
  - A ≡ 0 (mod 4), A ≥ 8, all leaves on the hub's side: fails for every q. The holes at the even cells [2, J−1] alone give Dn ≥ (J−1)((2a−3)J+1)/4, which is more than aJ(J−1)/4.

  So that path pattern only works at A = 4.
- **Layers with free orders, A = 6, q = 2** (CP-SAT): no core at J = 5 for any number of opposite leaves from 0 to 5. No core at J = 7 and 9 with J opposite leaves; J = 9 with none timed out. Dropping (S) makes it solvable, so the leaf lengths are the obstruction.
- Also infeasible (CP-SAT):
  - A = 6 with the first two layers as in 22.8, plus u5 = u3+J, or b6 = b4+J, or b4 = b2+J, or u3 = u1+J: J = 5, 9 (two runs at J = 9 timed out);
  - A = 6 with the first four layers as in 22.8 and the last two free: J = 5, 7, 9;
  - A = 8 with the first four layers as in 22.8: J = 5, 7.

**3. New individual cores** (checked for these J only)

These are certificates in `found_cores.py`, not families. Each passes the hypothesis checker in `core.py`. The direct tree check passes for M = q..q+40: labels 0..m once, lengths 1..m once, the shape S(J,A,M), and lengths strictly decreasing away from label 0. A negative control is rejected.

- A = 6, q = 2, all leaves on the hub's side: J = 5 (two cores) and J = 9.
- A = 8, q = 2, all leaves on the hub's side: J = 5 and J = 7. A = 8 had no stored cores before.
- A = 3, q = 2, first two layers as in 22.8 (u1 = J−1−j, b2 = 2j+1), J opposite leaves: J = 5, 8, 9. None at J = 3, 4, 6, and J = 7 timed out. These may interest the A = 3 helper.

By Lemma 22.1 each gives S(J,A,M) for every M ≥ 2 at that J.

**4. Open, with reasons**

- No explicit family for any A ≠ 4.
- A uniform family for all A cannot keep every leaf on the hub's side (A ≤ 11), and for A ≥ 12 it needs about one opposite leaf per stem with small co-length. That is the reduced problem I would attack next.
- Timed out: A = 10, q = 3, J = 5 with no opposite leaves; A = 12, q = 2, J = 3 with 1–5 opposite leaves. A = 12 with none is infeasible, as the hole bound predicts.

**Files**
- Checker, lift and tree checker: `core.py`
- CP-SAT model: `coresat.py`
- The reduced pairing problem: `reduced.py`
- Identity and correction formula: `identity.py`
- Certificates: `found_cores.py`
- Full re-check: `verify_all.py`
- Experiments: `exp1.py`–`exp6.py`
- Exploratory bounds, superseded: `bound.py`, `bound0.py`

I have not checked the literature for the identity.
