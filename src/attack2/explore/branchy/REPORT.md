<!-- Helper hand-back, saved verbatim by the coordinator. -->

Branchy blocks: trees hung at the vertex labelled 0 (`src/attack2/explore/branchy/`)

## What was found

1. **Forks behave exactly like legs of length 2.** A fork is a root with two leaf children, hung at 0 by its root. `k` forks and `a` leaves stack on any graceful tree with `m` edges iff `k + 2a ≥ 2m+1` (`k` odd) or `k + 2a ≥ 2m+2` (`k` even). This is proved except for one residue class of `k` with no leaves; there the computer found a block in all 48 cases checked.
2. **The fork result rests on two constructions.**
   - Theorem S: an explicit residue-class construction that works for stars with any number `c` of leaf children.
   - Theorem L: the classical Skolem–Langford triples `x + y = z` read as forks.
3. **The necessary side is one charge identity, valid for every arm shape (Theorem Q).** It is exact for forks. It is **not** the only obstruction for other shapes. The smallest counterexample is a single chair at offset 2 (Theorem C1).
4. **Stars with `c ≥ 3` children beat the fork threshold,** but only when some root sits below its children (Q2).
5. **One broom costs exactly `3m` leaves (Theorem B1).** One chair costs `2m` leaves, or `2m − 1` for odd `m` (Theorem C1).
6. **Chairs are the cheapest shape found.** With no leaves they need only 2, 4, 5, 6 arms for `m = 1…4`, against `2m+1` for legs. (A chair is a root with a leaf child and a two-edge child.)

Why it matters: Corollary 15.5 and Theorem F hang only paths at 0. These results give new graceful trees of the form *any graceful tree + branched arms at the vertex labelled 0*, with exact thresholds for forks and for single arms.

## 0. Definitions, gluing, reduction

A **branchy block at offset `m`** with `N` edges is a forest of rooted trees ("arms").
- Each root is joined to the hub 0.
- The arm vertices carry exactly the labels `m+1…m+N`.
- The `N` edges, root edges included, have lengths exactly `m+1…m+N`.
- A leaf at the hub counts as a one-vertex arm.
- No decreasing condition is imposed.

**Shapes:**
- *fork*: root with two leaf children (= star with `c = 2`; also "a leg of length 2 with a leaf on its middle");
- *star c*: root with `c` leaf children (`c = 1` is a leg of length 2);
- *broom*: root – `x`, with two leaf children on `x` (this is also "the 2-path root–x–y with a leaf on its middle x");
- *chair*: root with a leaf child `z` and an inner child `x`, which has one leaf child `y`.

The two phrasings in the brief give the fork or the broom, so I added the chair: it is the remaining rooted tree on 4 vertices.

**Lemma G (gluing; Proved, awaiting referees).** Let `T` have `m ≥ 0` edges and a graceful labelling `f` with `f(v) = 0`. Hang a branchy block at offset `m` on `v`. The result is graceful, again with 0 at `v`.
- *Proof.* `T` uses labels `0…m` and lengths `1…m`. The block uses labels and lengths `m+1…m+N`. A root edge goes to `v`, whose label is 0, so its length equals the root's label, as the definition assumes. ∎
- *What is needed:* only that `f` is graceful with `f(v) = 0`.
  - The decreasing condition of top blocks is never used. It matters only for keeping a deal of a spider.
  - Using `m − f` instead, the vertex labelled `m` also works.
  - The result again has 0 at `v`, so blocks stack in towers.
- *Example:* `T` = path `1–2–0`, `m = 2`, with the Theorem S block of three forks `10;3,6`, `12;4,7`, `11;5,8` and a leaf `9`. The lengths `1,2 | 10,7,4 | 12,8,5 | 11,6,3 | 9` are exactly `1…12`.
- *Check:* `gluecheck.py 60 1` used 60 random gracefully labelled trees on 2–8 vertices; 45 of them are not stars centred at 0. Each was glued to Theorem S blocks for `c = 1…4` and every allowed `k`. All 2,304 glued trees are graceful (`gluecheck.out`).

**Reduction.** Root edges and leaves have length equal to their label. So a block exists iff the non-leaf arms can be placed in `[m+1, m+N]` so that **the non-root edge lengths are exactly the non-root labels**; the unused cells become leaves. Consequences:
- A leaf on the new top label `m+N+1` keeps a block, so more leaves are always free.
- Only the least number of leaves, `a_min(k)`, matters.

## 1. Tables (task 1)

How the tables were made:
- Each entry is `a_min`, from `scan.py SHAPE 5 13 60` (CP-SAT), stored as `scan_SHAPE.out`. Chairs used `scan.py chair 4 13 60`; the broom scan was stopped after `m = 5`, `k = 6`.
- `a/q` means the bound Q+ (§2) only proves `a ≥ q`. Bold marks entries below the fork value.
- Every `a_min ≥ 1` was re-checked: `a_min − 1` is impossible, either by the independent exhaustive search `brute.cpp` (no CP-SAT) or, where that timed out, by CP-SAT at 300 s (`confirm.py`; tallies in `confirm_*.out`). None of these checks gave an undecided case or a contradiction.
- Cases left open by the scan were settled by longer runs (`recheck.out`, `recheck_broom.out`, `recheck_broom2.out`), together with Q+ and Theorem S.

**fork** (identical to `leg2`, i.e. legs of length 2 without the decreasing condition, `scan_leg2.out`)

| m | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 4 | 4 | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 5 | 4 | 4 | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 0 |

**star3**

| m | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1/0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 3 | 2 | 2 | 1 | 1/0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 4 | 4 | 3 | 3 | 2 | 2/1 | 1 | **0** | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 5 | 4 | 4 | 3 | 3 | 2 | **1** | 1/0 | **0** | 0 | 0 | 0 |

**star4**

| m | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10–13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 3 | 2 | 2/1 | 1/0 | **0** | 0 | 0 | 0 | 0 |
| 4 | 4 | 4 | 3 | 3/2 | 2/1 | 2/0 | 1/0 | **0** | 0 | 0 |
| 5 | 5 | 5 | 4 | 4/3 | 3/2 | 3/2 | 2/1 | **1**/0 | **0** | 0 |

**star5**

| m | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10–13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 3 | 2 | 2/1 | 1/0 | **0** | 0 | 0 | 0 | 0 |
| 4 | 4 | 4 | 3 | 3/2 | 2/1 | **1**/0 | **0** | 0 | 0 | 0 |
| 5 | 5 | 5 | 4 | 4/3 | 3/2 | 3/0 | 2/0 | **1**/0 | **0** | 0 |

For `star5`, the entries `m=1, k=13` (= 0) and `m=5, k=6` (= 3) come from `recheck.out` (900 s; `a = 2` UNSAT, `a = 3` by Theorem S). Row `m = 0` is all zeros for every shape.

**broom**

| m | k=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9–13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6 | 5/4 | 3/2 | 2/1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 9 | 7 | 6/5 | 4/3 | 3/2 | 1/0 | 0 | 0 | 0 |
| 4 | 12 | 11/10 | 9/8 | 6 | 5 | 3 | 2/1 | 0 or 1 | 0 |
| 5 | 15/14 | 13/12 | 12/11 | 9 | 7 | 6 | – | – | – |

For `m = 4`, the entries `k = 6, 7, 8` and the `m = 5` entries at `k = 5, 6` come from the recheck files. At `m = 4`, `k = 8` the block with `a = 1` exists; `a = 0` is undecided after 1,200 s.

**chair**

| m | k=1 | 2 | 3 | 4 | 5 | 6–13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 4/3 | 2 | 1/0 | 0 | 0 | 0 |
| 3 | 5/4 | 3 | 2 | 1 | 0 | 0 |
| 4 | 8/6 | 5 | 3 | 2 | 1 | 0 |

**Least number of arms with no leaves** (from the tables; legs of length 2 need `2m+1`):

| m | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| leg2, fork | 3 | 5 | 7 | 9 | 11 |
| star3 | 3 | 5 | 7 | 8 | 10 |
| star4 | 3 | 5 | 6 | 8 | 9 |
| star5 | 3 | 5 | 6 | 7 | 9 |
| broom | 3 | 5 | 7 | 8 or 9 | – |
| chair | 2 | 4 | 5 | 6 | – |

*Observation* (`m ≤ 5`, `k ≤ 13`; chairs `m ≤ 4`; brooms as shown): once a shape has a leafless block at some `k`, it has one at every larger `k` checked.

## 2. The necessary condition (task 2)

**Theorem Q (charge identity; Proved, awaiting referees).**

Setup:
- Give each arm vertex the charge `q(v) = #(arm neighbours with a smaller label) − #(arm neighbours with a larger label) − [v is not a root]`. The hub is not an arm neighbour.
- Give it the rank `ρ(v) = label − m`.
- Let `r` be the number of arms, leaves included.

Then **`Σ ρ(v)q(v) = m(N − r)`**.

*Proof.*
1. By the reduction, the non-root edge lengths are exactly the non-root labels. So `Σ_{non-root edges}(upper − lower) = Σ_{non-root v} label`, which is `Σ label·q = 0`.
2. Every non-root edge adds `+1` and `−1` to the charges, and every non-root vertex adds `−1`, so `Σq = −(N − r)`.
3. Substitute `label = m + ρ`. ∎

*Picture.* Each bracket away from the hub pushes its upper end up one unit and its lower end down one unit. Each non-root vertex pays one unit. The rank-weighted balance must be exactly `m` per non-root vertex.

**Inequality Q.**
- The charges depend only on which end of each non-root edge is higher (the orientation).
- By rearrangement, a block needs some orientation with `m(N − r) ≤ Σ_i i·q_(i)`, the charges sorted increasingly.
- **Q+:** a non-root label is the length of an edge inside `[m+1, m+N]`, so it is at most `N − 1`. Hence the top `m+1` ranks hold roots or leaves. The best arrangement puts the `m+1` largest root charges there and sorts the rest (exchange argument).
- `branchy.py` (`best_charge`, `best_charge_plus`) computes Q and Q+ exactly over all orientations.

**Q1 (forks; Proved, awaiting referees).** `k` forks and `a` leaves need `k + 2a ≥ 2m+1`, and `≥ 2m+2` if `k` is even.

*Proof.*
1. A fork's charges are `(+2; −2, −2)` with the root above both children, `(0; −2, 0)` with the root between them, and `(−2; 0, 0)` with the root below both.
2. So only roots carry `+2`, and `Σq = −2k`. With `P ≤ k` entries equal to `+2`, there are `k + P` entries equal to `−2`.
3. Hence `Σρq ≤ g(P) = 2·(sum of the top P ranks) − 2·(sum of the bottom k+P ranks)`.
4. `g` increases with `P`: `g(P+1) − g(P) = 2(N − k − 2P − 1) ≥ 2(a+1)`, using `N = 3k + a`.
5. So `2mk ≤ g(k)`, which gives `m ≤ a + (k−1)/2`. Parity gives the even case. ∎

*Example:* `m = 3`, `k = 4` needs `a ≥ 2`; the table gives 2.

For legs of length 2, Theorem F's matching proof gives the same bound and never uses the decreasing condition. The `leg2` scan, run without that condition, matches Theorem F exactly.

**Q2 (stars below the fork value need a low root; Proved, awaiting referees).** If `k` stars (any `c`) and `a` leaves form a block with `k + 2a < 2m+1`, some root lies below at least one of its children.
- *Proof.* If every root is above all its children, the charges are `c` (roots), `−2` (children) and `0` (leaves). Then (Q) reduces to `k + 2a ≥ 2m+1`, exactly as in Q1. ∎
- In every bold table entry found, one root sits below all its children, often at label `m+1`.
- *Example:* star4, `m=3`, `k=6`, `a=0`: root 4 has children 18, 21, 27, 28 (lengths 14, 17, 23, 24).

**Is Q the only obstruction?**
- For forks and legs of length 2: yes in every case computed (`m ≤ 5`, `k ≤ 13`). For forks it is proved, outside the gap of F2.
- **Fails** for other shapes, even with Q+. The smallest counterexample by `N`: **one chair, `m = 2`, `a = 3` (`N = 7`)**. Q+ allows it, but there is no block (`./brute 2 3 chair 1` gives NONE, and Theorem C1 proves it).
- Further counterexamples, all NONE by `brute`:
  - broom `m=2, k=2, a=4` (`./brute 2 4 broom 2`);
  - star3 `m=2, k=4, a=0` (`./brute 2 0 star3 4`).
- Q alone also misses broom `m=1, k=1, a=2`; Q+ catches it.
- What the charges miss is exact arithmetic among the few labels involved (Theorems B1, C1).

## 3. Constructions (task 3)

**Theorem S (stars with leaf filler; Proved, awaiting referees).** Let `m ≥ 0`, `c ≥ 1`, and either `k = 2j+1 ≤ 2m+1` or `k = 2j+2 ≤ 2m`. Then `k` stars with `c` leaf children each, plus `a = m − j` leaves, form a block at offset `m`.
- With Q1, for forks (and legs of length 2) and `k ≤ 2m+1`, this is exact.
- For `c ≥ 3` it is an upper bound on `a_min`.

*Construction* (stars `i = 0…k−1`):
- Children of star `i`: `C_i = {m+1+i+kt : t = 0…c−1}`, the residue class of `m+1+i` in `[m+1, m+kc]`.
- Root of star `i`: `ρ_i = 2m+2+k(c−1)+i+p(i)`. Here `p(i) = (j+i) mod k` for `k = 2j+1`, and `p(i) = 2j−2i` (`i ≤ j`), `4j+3−2i` (`i > j`) for `k = 2j+2`.
- Leaves: all other labels of `[m+1, m+N]`, where `N = k(c+1)+a`.

*Proof.*
1. *Star edges.* `ρ_i − (m+1+i+kt) = m+1+p(i)+k(c−1−t)`. Over `t = 0…c−1` this is exactly `C_{p(i)}`. Since `p` is a permutation, the star edges have the lengths `[m+1, m+kc]`, which are the children's labels, each once.
2. *Roots.* The sums `i + p(i)` are `[j, 3j]` for odd `k`, and `[j, 3j+2] ∖ {2j+1}` for even `k`. So the roots are distinct.
3. *Roots above children.* Lowest root minus highest child is `m+1−j ≥ 1` (odd `k`) or `m−j ≥ 1` (even `k`).
4. *Count.* The cells between the children and the roots, plus the one hole for even `k`, are exactly `m − j` leaves. The highest root is `2m+1+j+kc` (odd `k`) or `2m+2+j+kc` (even `k`); in both cases this equals `m+N`.
5. Root edges and leaves have length equal to label. ∎

*Picture.* Draw the children `[m+1, m+kc]` as a grid with `k` columns and `c` rows. Each root reflects its own column onto column `p(i)`. The roots form a short run just above the grid, and the leaves fill the gap.

*Example* (`m=3`, `c=3`, `k=5`, `j=2`, `a=1`): stars `20;4,9,14`, `22;5,10,15`, `24;6,11,16`, `21;7,12,17`, `23;8,13,18`, and the leaf 19. Root 20 has lengths 16, 11, 6: the column of 6.

*Check:* `construct.py 40 8` built 40,344 blocks and checked each from the definition (`m ≤ 40`, `c ≤ 8`, least `a` and two more; `construct.out`).

**Theorem L (forks from sum-triples).** Status: the translation is Proved (awaiting referees); the existence of the triples is Classical.

Statement:
- If `[m+1, m+3k]` splits into triples `{x, y, x+y}`, the forks with root `x+y` and children `x, y` form a block with no leaves.
- If `[m+1, m+3k+1] ∖ {m+3k}` splits this way, the forks plus a leaf at `m+3k` form a block.

*Proof.* The edge `(x+y)–x` has length `y` and the edge `(x+y)–y` has length `x`; apply the reduction. ∎

*Existence.* These splittings are Langford sequences of defect `d = m+1` and order `k`: the pairs `(a_i, b_i)` with `b_i − a_i = i` give the triples `{i, a_i+d+k−1, b_i+d+k−1}`. This is **Classical** (Skolem 1957 for `d = 1`; Simpson 1983 for every `d`). I recalled it from memory; the paper was not at hand.
- Perfect sequences exist iff `k ≥ 2d−1` and `k ≡ 0,1 (mod 4)` for odd `d`, or `k ≡ 0,3 (mod 4)` for even `d`.
- Hooked sequences exist iff `k(k+1−2d)+2 ≥ 0` and `k ≡ 2,3 (mod 4)` for odd `d`, or `k ≡ 1,2 (mod 4)` for even `d`.
- *Own check:* `./triples 6 10` (`triples.out`, exhaustive with a node cap). It agrees with these conditions in all 209 cases it decided, including every case with `m ≤ 3`, `k ≤ 2m+10`. The 15 undecided cases have `4 ≤ m ≤ 6`, `k ≥ 15`.

*Examples.*
- `m = 1`, `k = 4`: forks `9;2,7`, `13;3,10`, `12;4,8`, `11;5,6` on the labels `2…13`.
- Hooked, `m = 1`, `k = 5`: `3+14=17`, `5+10=15`, `6+7=13`, `4+8=12`, `2+9=11` on `[2,17] ∖ {16}`, with the leaf 16.

**Corollary F2 (forks with leaves; Proved, awaiting referees).** For `m, a ≥ 0` and `k ≥ 1`: `k` forks and `a` leaves form a block **iff `k + 2a ≥ 2m+1` (`k` odd) or `≥ 2m+2` (`k` even)**. The "if" direction is proved except when `a = 0`, `k ≥ 2m+2`, and `k ≡ 2,3 (mod 4)` (`m` even) or `k ≡ 1,2 (mod 4)` (`m` odd).

*Proof.*
- "Only if": Q1.
- "If", small `k` (`k ≤ 2m+1` odd, `k ≤ 2m` even): Theorem S, then extra leaves on top.
- "If", `k ≥ 2m+1` in the perfect residues: Theorem L (perfect), then extra leaves.
- "If", `k ≥ 2m+1` in the hooked residues: Theorem L (hooked) gives `a = 1`, and more leaves are free. ∎

With Lemma G: any graceful tree with `m` edges plus `k ≥ 2m+1` forks at the vertex labelled 0 is graceful outside the gap residues, and with one extra leaf for every `k ≥ 2m+1`.

*Observation (the gap).* CP-SAT found a leafless block in every gap case with `m ≤ 7` and `2m+2 ≤ k ≤ 2m+12`: 48 cases (`forkgap.py 7 12 300`, `forkgap.out`; also `scan_fork.out`).
- These blocks cannot be triple systems: parity forbids it.
- Example, `m=1`, `k=5`: a 4-cycle of forks `7;10,11 → 12;3,4 → 14;8,9 → 16;5,6 → 7`, where each fork's lengths are the next fork's children, plus the triple `2+13=15`.

**Conjecture F2′.** `k` forks with no leaves form a block for every `k ≥ 2m+1`.

**Theorem B1 (one broom; Proved, awaiting referees).** One broom and `a` leaves form a block iff `a ≥ 3m`.

*Proof.*
1. Let `s1 < s2 < s3` be the labels of `x, y, z`, where `x` is the middle vertex. The lengths of `ρx`, `xy`, `xz` are exactly `{s1, s2, s3}`.
2. The edges `xy` and `xz` join two of the `s`'s, so both are shorter than `s3`. Hence `|ρ − x| = s3`, and `ρ = x + s3`.
3. Case `x = s1`: then `s2 = 2s1`, `s3 = 3s1`, `ρ = 4s1`.
4. Case `x = s2`: then `s2 = 2s1`, `s3 = 4s1`, `ρ = 6s1`.
5. Case `x = s3`: then `s3 = s1 + s2`, and `ρ = 2s3 ≥ 4m+6`.
6. In every case the top label is at least `4m+4`, so `N ≥ 3m+4` and `a ≥ 3m`.
7. Equality: `x = m+1`, `y = 2m+2`, `z = 3m+3`, `ρ = 4m+4`. ∎

*Example* (`m=2`): broom `12–3–{6,9}`, lengths 9, 3, 6, leaves 4, 5, 7, 8, 10, 11.

**Theorem C1 (one chair; Proved, awaiting referees).** One chair and `a` leaves form a block iff `a ≥ 2m` (`m` even) or `a ≥ 2m−1` (`m` odd).

*Proof.* Write `ρ` for the root, `x` for its inner child, `y` for the leaf on `x`, `z` for the leaf on `ρ`. The lengths `|ρ−x|`, `|x−y|`, `|ρ−z|` must be `{x, y, z}`. Split by which label `|x−y|` equals.
- (a) `|x−y| = y`: then `x = 2y`, and `ρ = x + z`. The chair is `(y, 2y, z, 2y+z)`, with top label at least `3m+4`.
- (b) `|x−y| = x`: then `y = 2x`, and `ρ = 3x = 2z`, so `x` is even. The top label is `3m+3` for odd `m`, and at least `3m+6` for even `m`.
- (c) `|x−y| = z`: then `ρ = 2x`, `y = 3x/2`, `z = x/2`, and the top label is at least `4m+4`.
- The other pairings in each case force two equal labels or a non-positive label.

So the least top label is `3m+3` (`m` odd) or `3m+4` (`m` even), and `a_min = top − m − 4`. ∎

*Examples.*
- `m=3`: `ρ=12`, `x=4`, `y=8`, `z=6`. At `m=3` Q+ only asks for 4 leaves; the true minimum is 5.
- `m=2`: `ρ=10`, `x=6`, `y=3`, `z=4`, leaves 5, 7, 8, 9. Q+ asks for only 3.

*Check (B1 and C1):* `single.py 9` is exhaustive for `m ≤ 9` (`single.out`):
- broom: `0, 3, 6, …, 27`;
- chair: `0, 1, 4, 5, 8, 9, 12, 13, 16, 17`;
- fork and star3: `a_min = m`.

**Scaling (Proved, elementary).** If some arms form a block at offset 0 with `N0` edges, multiplying every label by `m+1` gives a block at offset `m` with `m(N0−1)` leaves.
- This is optimal for one broom (B1 is the scaled broom `4;1,2,3`) and for one leg of length 2.
- It is not optimal for a fork (`2m` against `m`).

## 4. Status

| Statement | Status |
|---|---|
| Lemma G, reduction, Theorem Q, Q+, Q1, Q2 | Proved, awaiting referees |
| Theorem S | Proved, awaiting referees; checked `m ≤ 40`, `c ≤ 8` |
| Theorem L | Translation Proved, awaiting referees; Langford existence **Classical** (Simpson 1983), recalled, consistent with `triples.out` |
| Corollary F2 | Proved, awaiting referees, outside the gap |
| F2′ (gap empty) | **Conjecture**; Observation for `m ≤ 7`, `k ≤ 2m+12` |
| B1, C1, Scaling | Proved, awaiting referees; Observation `m ≤ 9` |
| "Q (or Q+) is the only obstruction" | **Fails**: one chair, `m=2`, `a=3` |
| Tables §1 | Observation, ranges as stated |

**Literature.** No web access, so nothing was searched.
- At `m = 0` the fork and star blocks are trees of diameter 4, which are graceful (Classical: Hrnčiar–Haviar, diameter ≤ 5).
- Superdock 2014 (README §15) already has the framework.
- Using Langford triples to hang forks on an arbitrary graceful tree is not claimed new.

## 5. Dead ends

- **Lifting Theorem 15.1's legs to stars by residue classes.** It works only when the second labels form the bottom interval, and a sum count (`Σ firsts = 2Σ seconds`) shows that forces `k ≤ 2m+1`.
- **Window blow-up** (each label becomes `c` cells). It works but costs `(c−1)k` extra leaves.
- **Hole insertion into Theorem S blocks.** A split point exists only for even `c`, at `T = m+1+kc/2`. The inserted block would sit at offset `m + kc/2`, far too large to help near the threshold.
- **Brooms as two layers** (a Theorem F layer over fork roots). This gives `3m+j+2` leaves for `k = 2j+1`, worse than B1 even for one broom.
- **Large brooms.** `brute.cpp` is too slow for large broom and star cases, and CP-SAT leaves broom `m=4, k=8, a=0` undecided.

## Files and commands (run in `src/attack2/explore/branchy/`)

```sh
python3 scan.py SHAPE 5 13 60 > scan_SHAPE.out        # tables; chair: 4 13 60
g++ -O2 -o brute brute.cpp                             # independent exhaustive search
python3 confirm.py scan_SHAPE.out 20 300 > confirm_SHAPE.out
python3 recheck.py 900 star5:1:13:0 star5:5:6:2 star5:5:6:1 > recheck.out
python3 recheck.py 1200 broom:4:6:3 broom:4:7:1 broom:4:8:0 broom:5:5:7 broom:5:6:6 > recheck_broom.out
python3 recheck.py 1200 broom:4:7:2 broom:4:8:1 > recheck_broom2.out
python3 tables.py leg2 fork star3 star4 star5 broom chair
python3 construct.py 40 8 > construct.out              # Theorem S
g++ -O2 -o triples triples.cpp && ./triples 6 10 > triples.out
python3 forkgap.py 7 12 300 > forkgap.out
python3 single.py 9 > single.out                       # B1, C1
python3 gluecheck.py 60 1 > gluecheck.out              # Lemma G
python3 branchy.py                                     # charge patterns per shape
```

Library: `branchy.py` (shapes, definition checker, CP-SAT model, bounds Q and Q+).

## Referee corrections (BH, BI; 7 Dec 2026)

Both referees found no gap in Lemma G, the Reduction, Theorem Q, Q1, Theorem S, the Theorem L translation, Corollary F2, B1 and C1, and re-ran the computable claims with their own code (`../referee_branchy_BH`, `../referee_branchy_BI`). Wording to read into the text above:

1. **Q1.** The step `g(P+1) − g(P) ≥ 2(a+1)` is for `P ≤ k−1`. The parity case is not separate: for even `k`, `k+2a` is even, so `≥ 2m+1` forces `≥ 2m+2`. The condition is the single inequality `k + 2a ≥ 2m+1`.
2. **Summary item 1 and F2.** "stack on any graceful tree iff" should read "form a block iff": the only-if direction rules out blocks, not every graceful labelling of the glued tree. The gap is two residues of `k` mod 4 (which two depends on the parity of `m`), not one. `k = 2m+1` is covered by Theorem S. Status of F2: Proved outside the gap, using Simpson 1983 (Classical; recalled from memory, citation not yet checked); inside the gap, Conjecture F2′.
3. **Theorem L credit.** Skolem 1957 covers perfect sequences with `d = 1` only; hooked Skolem sequences are O'Keefe 1961.
4. **B1.** Read "inner vertex" for "middle vertex". Step 2: `ρ = x − s3` is impossible because `x ≤ s3`. Case `x = s2`: the pairing `s2 − s1 = s2` would give `s1 = 0`.
5. **C1.** (a) `|ρ−x| = x` gives `ρ = 2x = 4y` and `|ρ−z| = z` gives `ρ = 2z`, so `z = x`; only `ρ = x+z` is left. (b) `|ρ−x| = z` with `|ρ−z| = 2x` has no positive solution. (c) `|ρ−x| = y` with `|ρ−z| = x` forces `y = z`, `x = 0` or a negative label. At `m = 0` the bound `3m+4` of case (a) is not attained; the minimum comes from case (c).
6. **§4 literature remark.** "Fork blocks exist at `m = 0` because diameter-4 trees are graceful" does not follow (0 need not sit at the hub). The search finds them directly for `m = 0`, `k ≤ 5`.
