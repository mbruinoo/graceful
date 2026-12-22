# Referee cycle_B: the free step down, and how long the cycles must be

**The prediction is right: no fixed bound works, and C5 Fails.** On paths, and on every family of trees with few leaves, the longest cycle is forced to grow like the logarithm of the size.
The reason is one exact identity: on a graceful line of a path, π(c) must stay close to |2c − N|, the folding (doubling) map, and that map has only about 2^(k+1) points on cycles of length at most k. There is no room for N slots near so few points.

| item | verdict |
|---|---|
| §1 (a) π is a permutation of 1..N | **NO GAP FOUND** |
| §1 (b) hanging a union of cycles onto v keeps the line graceful, v on slot 0 | **NO GAP FOUND**; the converse also holds (§1 below) |
| §1 (c) degrees and distances | **NO GAP FOUND** |
| §1 consequences: closed downwards, independent, room | **NO GAP FOUND** |
| §1 the move upwards | **GAP REPAIRED**: say that the far ends must lie in 0..N (one line) |
| "every fixed bound fails" | **Argued here for all sizes**, not refereed (§2). Largest degree of v does not help: for each fixed degree r there are counterexamples with v of degree r |
| **C5** | **FALSE.** The path on **149 nodes** has no line with all cycles at most 5, for *any* v on slot 0 (integer certificate, §3). Not shown to be the smallest; with v next to the end, 5 survives at 18 to 46 nodes |
| bound 4 with v of degree at least 3 ("no failure known") | **FALSE.** Every three-legged spider on 101 nodes, v the centre (certificate, §3) |
| growth law, v at the end of a path | at least ½ log₂ n − 2.3 always; exactly attained upper bound log₂ N + 1 at N = 2^m (§4) |
| trees with a fixed share of leaves (combs, cubic trees) | the argument does not reach them; no obstruction to bound 3 found (§5) |

I read no other report on this file. All code is mine, in [`work_cycle_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B); it shares nothing with [`src/pdstep`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/pdstep).
The file under review is [WRITEUP](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdstep/WRITEUP.md).

---

## 1. Job 1: the cycle lemma

The four steps are complete. Exactly what is used:

* **v on an end slot.** Then a node on slot c hung on v has length c, so the slots of Z and the lengths Z are the same set. For v on slot N read the line backwards. On an inner slot s the lengths |c − s| repeat, and π is not a map of a set to itself, so the lemma has no meaning there.
* **T a tree and the line graceful.** That gives one bracket per slot c ≥ 1 and each length once.
* **Z a union of cycles.** This is also **necessary**: Z frees the lengths π(Z) and needs the lengths Z. So "hang Z on v" gives a graceful line *exactly when* π(Z) = Z.
* **Not used:** that v has largest degree. It only matters for the remark that v stays of largest degree, which is right (v's degree never falls, no other rises).

**Repair, move upwards.** "Hang c_i on c_i ± c_{i+1}; graceful whenever it is a tree" needs each far end to be one of the slots 0..N. For j ≥ 2 the far end is never c_i itself.
A cycle of length 1 need not hang on v: π(c) = c also when c hangs on 2c. The write-up says so under "one branch"; (c) is worded correctly for it. But "all cycles of length 1" is not the same as "star".

**Break test** ([`lemma.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/lemma.cpp), everything tested from the definition): every graceful line on 3 to 12 nodes (1,112,032 lines and 5,426,888 cycles at 12), and random lines on 60 (20,000), 400 (1,500) and 3,000 nodes (60).
Every single cycle, two random unions per line, three random sets for the converse. **0 bad** in every item.

## 2. Why every bound fails: lines of paths follow the folding map

**Step 1, an exact identity.** For any graceful line of any tree on slots 0..N, over the brackets {u, w},

> Σ (u + w − N)² = N(N+1)/2 + ½ Σ_u (deg u − 2)(2u − N)².

*Why.* Put s_u = 2u − N. For one bracket (s_u + s_w)² + (s_u − s_w)² = 2s_u² + 2s_w². Add up: the s_u − s_w are ± twice the lengths, so their squares add to 4(1² + … + N²) = 2N(N+1)(2N+1)/3. The s_u² over all slots add to N(N+1)(N+2)/3. Subtract. ∎

For a path the last sum is ≤ 0. So **an average bracket misses "u + w = N" by only about √(N/2)**: a long path is always, nearly, a stack of nested brackets. With ℓ ≥ 2 leaves the right side is at most N(N+1)/2 + (ℓ−2)N²/2, because Σ (deg − 2) over the branching nodes is ℓ − 2.

```
 the folding map c -> |2c - N|          N|\          /      short cycles sit at its few periodic points:
 (length of c's bracket                  |  \      /        length 1:  N/3, N          length 2 adds N/5, 3N/5
  if its far end is exactly N - c)       0|____\/____       up to length k: Q_k points, Q = 2, 4, 10, 22, 52, 106
                                          0   N/2   N
```

**Step 2, cycles are near periodic points.** Let e_c = c + p(c) − N. Then π(c) = |2c − N − e_c|. Follow a cycle c₁ → c₂ → … and keep its signs σ_i, so c_{i+1} = σ_i(2c_i − N − e_i).
The same rule without the e_i stretches by 2 at each step, so it has exactly one closed orbit x₁ → x₂ → … with these signs. With δ_i = c_i − x_i we get δ_i = (e_i + σ_i δ_{i+1})/2, so δ_i² ≤ ½e_i² + ½δ_{i+1}². Add round the cycle: **Σδ² ≤ Σe²**.

**Step 3, no room.** If all cycles have length at most k, every slot 1..N has its own x among at most Q_k < 2^(k+1) points. N different whole numbers sharing Q points have Σδ² ≥ (N³/Q² − N)/12. With steps 1 and 2:

> N² ≤ Q_k² (6(ℓ−1)N + 7).

So a line with all cycles at most k needs about **N / (6 Q_k²) leaves or more**, and the longest cycle is at least **½ log₂(n/ℓ) − 2.3**. ∎

*Consequences.* For each k and each r: every spider with r legs and v at its centre fails bound k once it is long enough. By hand, k = 5: paths from 16,233 nodes, three legs from 32,465. The same for long brooms and for any tree with o(n) leaves.
So **"v of largest degree" cannot save a constant bound, for any degree.** A bound that could survive has to grow with n/ℓ, or assume a fixed share of leaves.

*Check.* [`tentcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/tentcheck.py) tests steps 1 and 2 in exact fractions on 3,000 random trees of 4 to 71 nodes and on zigzags; `lemma.cpp` tests step 1 on every line to 12 nodes. 0 bad.
I have not searched the literature for the identity, and claim no novelty.

## 3. Where the bounds really die

**Certificates.** "All cycles at most k" on a path is a packing: cover 1..N by short signed cycles, using each slot at most once as a far end. Already the *fractional* packing breaks. A certificate is a list of whole-number weights h(slot), g(far end): every closed walk of at most k brackets weighs ≥ 0, yet everything together weighs < 0.
[`certcheck.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/certcheck.cpp) checks this in integers; files in [`certs/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/certs).

| bound | path, any v: certified NO at | last feasible packing seen | three legs, v the centre: certified NO at |
|---|---|---|---|
| 2 | 10 nodes | 9 | |
| 3 | 20 | 19 | 33 (feasible at 29) |
| 4 | 52, 61 (floating point: 51 too) | 50 | 101 (feasible at 91) |
| 5 | **149**, 151 | 147 | not run |
| 6 | | 181, largest tried | |

Each certificate speaks for its own size only; between it and the sizes of §2, larger sizes were sampled (floating point, always infeasible: bound 3 to 201 nodes, 4 to 161, 5 at 161 and 201). The break sizes 10, 20, 51, about 148 grow by a factor near 2.6 to 2.9 per step: again a logarithm.

**Exact search, paths** ([`leg.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/leg.cpp); the identity of §2 prunes it). It agrees with brute force over all graceful lines for every spider with at most three legs on 8 to 12 nodes, and with the write-up's counts wherever compared.
Least possible longest cycle, **exhaustive for every inner v, 7 to 30 nodes**:

| nodes | v next to the end | v elsewhere inside |
|---|---|---|
| 7 to 10 | 3 | 2 or 3, except 4 at 9 nodes with v in the middle |
| 11 to 18 | 4 | 3 or 4 |
| 19 to 21, and 23 | 4 | 4 |
| 22, and 24 to 30 | **5** | 4 |

* Bound 4, v next to the end: 0 lines at 22 and at 24 to 40, exhaustive (1 line at 23). The search tree *shrinks* from 31 nodes on.
* Bound 4, v two steps from the end: 45, 7, 1 lines at 32, 34, 36, and **0 at 38, 39, 40**. So the failure moves inwards. With v further in, lines still exist at 40 nodes (at least 62 with v three steps in).
* Bound 5, v next to the end: 1,659, 2,162, 2,634, 2,988, 4,081, 4,781, 5,339 lines at 26 to 32 and 7,736 at 34, exhaustive. Found one by one at 33 and at 35 to 46. Clock ran out at 47 and 48. The growth per node falls from 1.3 to 1.2; it must reach zero by 149. The steady growth in the write-up is the same rise that bound 4 showed before dying.

**v at the very end** (degree 1, so not a C5 case), exhaustive, 4 to 22 nodes: 2, 3, 3, 5, 6, 4, 4, 9, 6, 11, 10, 9, 14, 5, 5, 12, 18, 12, 10. It jumps, because it follows the folding map closely (§4).

## 4. Upper side: the logarithm is reached

* **v at the end of a path.** The zigzag 0, N, 1, N−1, … has π(c) = N+1−2c for c ≤ N/2 and 2c−N above. So 2c−1 goes to ±2(2c−1) modulo 2N−1, and the longest cycle is the order of 2 modulo 2N−1, up to sign (also compared for N = 3 to 1,499). **At N = 2^m it is m + 1.** Together with §2 the least longest cycle is of order log n at these sizes. ∎
* **v next to the end**, the C5 case. Put a leaf of v on slot a = (N+1)/3 and let the zigzag skip that slot. **Observation:** at N = 4^m + 1 the longest cycle is 2m + 1, for m = 2 to 7 (5 at 18 nodes, 15 at 16,386).
* Open: a logarithmic upper bound at *every* size and for every v. For general sizes these explicit zigzags have much longer cycles.

A replacement for C5 that is not refuted: *longest cycle at most C·log n*, C fixed. For now this is only a question, not a conjecture with evidence.

## 5. Trees of largest degree 3

| family | what was run | least longest cycle |
|---|---|---|
| spiders with three legs, v the centre | all 274 of them on 4 to 22 nodes, exact | 1 to 3; one spider at each of 15 to 22 nodes needs 4 |
| broom, v with two leaves and one leg | 5 to 34 nodes, exact | 4 from 15 on |
| combs, a leaf on every spine node | 8 to 20 nodes, every v of degree 3, exact | 2 or 3 |
| caterpillar, a leaf on every second spine node | 8, 11, 14, 17, 20 nodes, exact | 2 at 8, then 3 |
| random trees with inner degrees 3 | one tree at each even size 8 to 20, every v of degree 3; a sample | 2 or 3 |

(The last three rows by a SAT solver, [`satcyc.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_cycle_B/satcyc.py); every YES is re-checked, NO rests on the solver, no run timed out.)

Spiders and brooms have few leaves, so §2 applies: they will pass every bound, only later. **Combs and cubic trees are different.** Half their nodes are leaves, and the identity then leaves plenty of slack.
For "at most two children, v of degree 3" the packing breaks for bound 2 (at 41 and 81 nodes, floating point) but is feasible for bound 3 at 41, 81 and 131. That shows no obstruction; it does not show that lines exist.

## 6. What to change in the write-up

1. Findings 2 and 4: C5 **Fails** at 149 nodes. Strike "C5 implies the conjecture" as a route; the implication is true but its premise is false.
2. Finding 3 ("largest degree is what makes it work"): true to 18 nodes, not in general (§2).
3. "Where to push" (a), explicit C5 lines for paths with v next to the end: impossible at 149 nodes and from 16,233 on.
4. §1 stands and does not depend on any bound. The step down is free with cycles of *any* length.
5. What may be useful: §2 says that *every* graceful line of a long thin tree nearly follows u + w = N. That is a strong hint about the shape to aim for, and a fast pruning rule for searches.

**Dead end.** Using the certificate weights as an extra pruning rule in `leg.cpp` changed the search size by about 1 % or less at 24 to 34 nodes (code not kept), so the smallest path that kills C5 (between 47 and 149 nodes with v next to the end) stays open.

## 7. Commands

```sh
cd tools/meet/referee/work_cycle_B; pip install scipy python-sat networkx; O=/tmp
for p in lemma leg brute certcheck; do g++ -O3 -march=native -o $O/$p $p.cpp; done
for n in $(seq 3 12); do $O/lemma $n; done; $O/lemma -60 20000 1; $O/lemma -400 1500 2; $O/lemma -3000 60 3     # job 1
$O/certcheck certs/*; python3 mkcert.py 5 2 148 out.txt                 # check / make a certificate (bound, degree of v, N)
python3 fluid.py 5 2 1 146 150 160 200                                  # overflow of the packing; 0 means feasible
$O/leg 5 0 60 1 1 32; $O/leg 5 1 60 5 1 44                              # count all / find one: bound mode seconds seed legs
./least.sh $O/leg 10 1 20; python3 satcyc.py comb 8 8 12 16 20; python3 cap.py; python3 zigzag.py; python3 tentcheck.py
```
