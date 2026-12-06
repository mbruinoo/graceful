<!-- Helper hand-back, saved verbatim by the coordinator. -->

**I did not find a formula. There is no closed-form placement of the spider with J legs of length 5 (S(J,4,1)) for any infinite class of J.** What I did get:
- Computer-found M = 1 placements that extend the known range from J ≤ 22, 24, 26 to **every J ≤ 47**.
- Several counting identities that rule out the natural layered skeletons, each with a short written argument.
- Some dead ends, listed below.

## 1. New range for M = 1 (Observation; Proved for each listed J, given the stored data)
- **What makes it easy:** at M = 1 the hub carries no dealt leaves (R = 0). So Lemma 22.1's proof never uses (P), and the offsets δ can be dropped. Without (P), CP-SAT solves the one-sided q = 1 core quickly: J = 23..47, each in 7–43 s on 4 workers.
- **The core conditions used (no (P)):**
  - (T) top {u1, u3} = [0, 2J−1]
  - (B) bottom {b2, b4, f} = [1, 3J]
  - (S) |b4 − f| = [1, J]
  - (K) co-lengths {u1, u1+b2, u3+b2, u3+b4} = [0, 4J−1]
  - (O) u3 > u1 and b4 > b2
- **Where it stops:** J = 48 timed out at 150 s, and the run was stopped there.
- **Data:** `certs_m1.jsonl`, J = 23..47, one stem (u1, b2, u3, b4, f) per line. The leg is 0, 5J−u1, b2, 5J−u3, b4, f.
- **Checks:** my own checker `check_m1.py` works from the tree definition: labels 0..5J once, lengths 1..5J once, 5 edges per leg, lengths strictly decreasing away from 0. Every J = 23..47 also passes `stems3/coord_core.ok` at M = 1. A leaf-swap negative control was rejected every time.
- **Limits:**
  - These have no δ, so they say nothing about M ≥ 2. That case is already covered by Theorem 22.16.
  - `coord_core.ok` at M = 2, 3 does not apply to them.
- **Combined with Corollary 22.2:** S(J,4,1) has a centre-0 growth placement for every 3 ≤ J ≤ 47. By Lemma 22.4, the hub-at-0 version holds for K = 4..48.

## 2. Counting identities for A = 4, q = 1 (argument written, not refereed)
For one-sided cores, Corollary 22.10 gives no congruence condition (A ≡ 0 mod 4). With (P), Dn = J(J−1)/2 and the upward leaf lengths sum to exactly Up = J. **So a one-sided q = 1 core never needs an opposite-side leaf.**

The identities below are new (not in the README). Throughout, one-sided cores with (T), (B), (K), (S) and no (P):
- **(a) The basic identity:** (K) and (T) give 2Σb2 + Σh = 4J², where Σh is the sum of the hubs. Then 2Dn = (3/2)Σh − 2J² − J.
- **(b) Four exact layers fix the sums.** If the co-lengths sit in four exact layers [kJ, (k+1)J−1], then Σb2 = J² and Σh = 2J² whether or not (P) holds. So Up = J again.
- **(c) Every leaf below its hub needs 3 | J.** Up = 0 forces Σh = 2J² + 4J/3. CP-SAT finds such cores at J = 6, 9, 12; J = 8 and 10 time out, as the identity predicts. At J = 6, Σh = 80 matches the identity.
- **(d) Layered with n top leaves forces n ≤ 1.** Put the n opposite-side leaves' coordinates in [2J, 2J+n−1] and their co-lengths in [4J, 4J+n−1]. Then Dn = J(J−1)/2 always, and Up = N(N+1)/2 − J(J−1)/2 with N = J − n. So n ≤ 1. With n = 1, Up = 0, and the top-leaf stem has u_f = 2J and hub 2J. CP-SAT: infeasible at J = 8..13.
- **(e) Moving one top coordinate by s:** replacing 2J−1 by 2J−1+s in the top set, with layered co-lengths, gives Up = J + 3s/2. So s must be even. The 20.10-style hook, s = 1, is impossible.
- **(f) Theorem 22.8's skeleton cannot give M = 1.** With the odd-J skeleton (b2 = odd numbers, hubs J+1+2j), the even leaves 2 and 4 both need length J−1. More generally, b2 = all odd numbers below 2J fails at the leaf in cell 4.

## 3. Residual puzzle (not solved)
The most regular skeleton that is feasible across many J is u1 = i, u3 = 2J−1−i. CP-SAT finds it at J = 8, 9, 10, 12, 14; J = 7 is infeasible; J = 11, 13, 16 time out. The puzzle it leaves:
- Split [J, 4J−1] into J triples x_i < y_i < z_i with y_i − x_i = 2J−1−2i (each odd difference once).
- Set b2 = x_i − i and b4 = z_i − 2J + 1 + i, with all b's distinct.
- Fill the rest of [1, 3J] with leaves at distinct lengths 1..J (|b4 − f|).

I found no block pattern for this puzzle.

## 4. Dead ends (all CP-SAT, all without (P))
- **Four exact layers:** infeasible at J = 6, 8..13. Fewest out-of-layer co-lengths found: 4 at J = 8, 10, 12, with irregular placement.
- **Layer 3 exact plus any other layer** (pairs 03, 23 at J = 10; triples 013, 023, 123): infeasible. Pairs 01 and 12, and the triple 012, time out.
- **Layered with one or two top leaves:**
  - n = 1: infeasible at J = 8..13.
  - n = 2: only timeouts (J = 8..12).
  - n = 3, 4: infeasible at J = 8..12, as (d) requires.
- **Layered with a free top/bottom label split within a margin of 2:** timeouts at J = 10, 12.
- **u1 = i, u3 = J + i:** feasible at J = 7 only; infeasible at J = 8..16.
- **u1 = i, u3 = 2J−1−i, plus one more rule:** each of these makes it infeasible at J = 8, 9, 10, 12:
  - any single exact layer (1, 2 or 3; also checked at 11, 13, 14);
  - b4 = b2 + J, b2 + i + 1, or b2 + J − i;
  - leaf length i+1 or J−i.

## 5. Status summary
- **Formula for an infinite class:** none.
- **M = 1 for J ≤ 47:** Proved for each listed J, given the stored data. It is Lemma 22.1 at M = q = 1 without (P), checked directly against the tree definition. Two independent referees have not seen it.
- **Identities (a)–(f):** argument written, not refereed. Their consequences for the solver runs are Observations for the J listed.
- **Most promising direction:** the "all leaves below their hub" form for J ≡ 0 (mod 3). Its leaf pairing is a pure Skolem-type puzzle, hub minus length, with lengths 1..J. A layered path is impossible here, since by (b) it forces Up = J. So it needs a non-layered skeleton, which I did not find.

Nothing is committed and nothing outside the new directory was edited. All files are under 25 KB.

Files are in /home/user/graceful/src/attack2/explore/m1a4/:
- certs_m1.jsonl
- check_m1.py
- batchN.log
- n1lay.log
- m1sat.py
- m1side.py
- m1hook.py
- skel.py, skel2.py, skel3.py
- updown.py
- batch.py
- look.py
