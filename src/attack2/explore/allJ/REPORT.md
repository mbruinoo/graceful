<!-- Helper hand-back, saved verbatim by the coordinator. -->

## S(J,2,M) has a centre-0 growth placement for every J ≥ 3 and M ≥ 2, and for M = 1 whenever J ≡ 0,1 (mod 4)

**Result (argument written, awaiting referees).** For every J ≥ 3 and every M ≥ 2, S(J,2,M) has a growth placement with the centre at label 0. The same holds for M = 1 when J ≡ 0,1 (mod 4), and for J = 3, 6, 7.

**What is left.** M = 1 with J ≡ 2,3 (mod 4) and J ≥ 10. That tree is the spider with J legs of length 3. A placement exists for every such J with 10 ≤ J ≤ 35 (CP-SAT search, each one re-checked; status: Observation, J ≤ 35). There is no formula for it yet.

The route is not an infinite family of oriented Skolem sequences. It is a weaker condition I call the **hub-set rule**. Theorem S of the centre0 report is the special case where each hub's two partners sit at the same distance. The hub-set rule has explicit solutions in all four residue classes mod 4, including J = 8 (which has no oriented Skolem sequence) and J ≡ 2 (mod 4).

Two consequences:
- **Equal-leg spiders (README §13).** At M = 1 the rule gives explicit centre-0 deals for the spider with J legs of length 3, for every J ≡ 0,1 (mod 4), J ≥ 4. §13 says no explicit dealing rule had been found for any new family.
- **Opening reduction.** Through the reduction stated in `centre0/REPORT.md`, S(K,2,M) has a growth placement for every K ≥ 4 and M ≥ 2, and for M = 1 when K ≡ 1,2 (mod 4) or K ∈ {4, 7, 8}. I built the reduced placement and checked it against the definition for K = 5..60 (K ≠ 7, which uses the J = 6 family) and M ≤ 15.

### 1. The hub-set rule (argument written)

Notation: J stems, m = J(M+2), cells 1..2J, and T = [J+1, 2J].

**Theorem A (layered, J ≡ 0,1 mod 4).** Suppose we have:
- a set H ⊂ [1,2J] of J cells (the hubs);
- a **slot pairing**: a bijection e: H → [J+1,2J] whose differences d(h) = e(h) − h take each value 1..J once;
- a **leaf pairing**: a bijection f: H → [1,2J]∖H whose differences |f(h) − h| take each value 1..J once.

Then for every M ≥ 1 the following is a centre-0 growth placement:
- stem h has mid JM + e(h), hub h, and leaves f(h) and e(h) + Jt for t = 1..M−1.

Proof:
- **(P) Labels.** [1,2J] = H ⊔ f(H). The progressions e + Jt (e ∈ [J+1,2J], t = 1..M−1) tile [2J+1, JM+J]. The mids fill [JM+J+1, m].
- **(L) Lengths.**
  - First leaves give 1..J.
  - Progression leaves have length d + Jt, which tiles [J+1, JM].
  - Mid–hub lengths are JM + d, which is [JM+1, JM+J].
  - Centre–mid lengths are JM + e, which is [JM+J+1, m].
- **(D) Decrease outward.**
  - Centre–mid JM + e > JM + d, because h ≥ 1.
  - Mid–hub JM + d > d + J(M−1), the top progression leaf.
  - Mid–hub JM + d > J ≥ every first-leaf length, even when M = 1.
  - So lengths strictly decrease away from 0, which is a growth placement by README Theorem 7. ∎

Theorem S is the case f(h) = h ± d(h). The rule is strictly weaker: at J = 8, `layer2 8 1` finds at least 1000 such placements, while there is no oriented Skolem sequence of order 8.

**Necessity.**
- The slot pairing forces ΣH = J².
- Then Σ(f − h) = J, and the sum over leaves below their hub, Σ(h − f), equals J(J−1)/4.
- So J ≡ 0,1 (mod 4).

**Theorem B (hooked, J ≡ 2,3 mod 4, M ≥ 2).** The data are the same as in Theorem A, except:
- J and J+1 are both in H, with e(J) = J+1 (d = 1) and e(J+1) = 2J (d = J−1);
- hub J gets no first leaf, hub J+1 gets two, and every other hub gets one;
- the leaves are exactly [1,2J]∖H, and their lengths are exactly 1..J.

The stems are:
- **hub J:** mid JM+J+2; leaves J+1+Jt, t = 1..M.
- **hub J+1:** mid JM+J; its two low leaves and 2J+Jt, t = 1..M−2.
- **every other hub h:** mid JM+e(h)+1; leaves f(h) and e(h)+Jt, t = 1..M−1.

Proof:
- **(P) Labels.**
  - The progressions cover [2J+1, JM+J+1] except JM+J. The J+1 class runs one step higher (up to JM+J+1); the 2J class stops one step early (at JM).
  - The mids are JM+J, JM+J+2, and JM+e+1 for e ∈ [J+2, 2J−1], which together with the rest fill [JM+J+3, m].
- **(L) Lengths.**
  - First leaves give 1..J.
  - The progressions give [J+1, JM+1] except JM−1.
  - The mid–hub lengths are:
    - JM−1 for hub J+1;
    - JM+2 for hub J;
    - JM+d+1 for d ∈ [2, J]∖{J−1}, which is [JM+3, JM+J+1] except JM+J.
  - The centre–mid lengths are JM+J, JM+J+2, and [JM+J+3, m].
  - Together these are exactly 1..m.
- **(D) Decrease outward.**
  - Hub J: JM+J+2 > JM+2 > JM+1.
  - Hub J+1: JM+J > JM−1 > max(J, J−1+J(M−2)); this needs M ≥ 2.
  - Other hubs: JM+e+1 > JM+d+1 > d+J(M−1), and JM+d+1 > J. ∎

**Necessity.** Here ΣH = J² again, and the sum below the hubs is (J² − J + 2)/4. That is an integer exactly when J ≡ 2,3 (mod 4). This is the hooked analogue of the Skolem mod-4 condition.

### 2. Explicit pairings for all J (argument written)

Each family gives the slot pairing (d = e − h) and then the leaf pairing as blocks. Every block is a "reversed" run: hub h+1 pairs with leaf f−1, so lengths step by 2. In each family, three things are checked by hand from the bounds below: the leaves tile [1,2J]∖H, the lengths tile 1..J, and the hubs tile H.

**J = 4s+1, k = 2s, s ≥ 1.** H = [k+1, 3k+1].
- Slots:
  - i = 1..k+1: hub J−1+i → slot J−1+2i;
  - i = k+2..J: hub i−1 → slot 2i−1.
  - So d = i in both cases.
- Leaves:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | k+j, j = 1..s | k+1−j | 1, 3, .., k−1 |
| B | k+s+1 | 4k+2−s | J |
| C | k+s+1+j, j = 1..s | s+1−j | k+2, .., 2k (even) |
| D | 2k+2 | 3k+2 | k |
| E | 2k+2+j, j = 1..s | 4k+3−j | 2k−1, .., k+1 |
| F | 2k+2+s+j, j = 1..s−1 | 3k+2+s−j | k−2, .., 2 |

- The left leaves are [1, 2s]. The right leaves are [3k+2, 4k+2], using 4k+2−s = 3k+2+s.

**J = 4s, k = 2s, s ≥ 1.** H = [k, 3k] ∖ {2k}.
- Slots:
  - h ∈ [k, 2k−1] → 4k−h (d = 2k, .., 2);
  - h ∈ [2k+1, 3k] → 6k+1−h (d = 2k−1, .., 1).
- Leaves:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | k−1+j, j = 1..s | k−j | 1, 3, .., k−1 |
| B | k+s | 3k+s | 2k |
| C | k+s+j, j = 1..s−1 | s−j | k+2, .., 2k−2 |
| D | 2k+j, j = 1..s | 4k+1−j | 2k−1, .., k+1 |
| E | 2k+s+j, j = 1..s−1 | 3k+s−j | k−2, .., 2 |
| F | 3k | 2k | k |

**J = 4s+3, k = 2s+1, s ≥ 1 (hooked).** H = [k+1, 3k+1].
- Slots:
  - h ∈ [k+1, 2k+1] → 4k+3−h (odd d);
  - h ∈ [2k+2, 3k+1] → 6k+4−h (even d).
- Leaves:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | k+j, j = 1..s+1 | k−j | 2, 4, .., k+1 |
| B | k+s+2 | 3k+s+3 | J |
| C | k+s+2+j, j = 1..s−1 | s−j | k+4, .., 2k−1 |
| D (hub J+1) | 2k+2 | k and 4k+2 | k+2 and 2k |
| E | 2k+2+j, j = 1..s−1 | 4k+2−j | 2k−2, .., k+3 |
| F | 2k+2+s | 3k+s+2 | k |
| G | 2k+2+s+j, j = 1..s | 3k+s+2−j | k−2, .., 1 |

- Hub 2k+1 = J has no leaf.

**J = 4r+2, k = 2r+1, r ≥ 2 (hooked).** H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k].
- Slots:

| hubs | slots | d |
|---|---|---|
| k−1 | 2k+2 | k+3 |
| [k+1, k+r−1] | 4k+2−h | 2k, .., k+5 |
| [k+r, 2k−2] | 4k+1−h | k+2, .., 5 |
| 2k | 2k+1 | 1 |
| [2k+1, 2k+r−1] | 6k+1−h | 2k−1, .., k+4 |
| 2k+r | 2k+r+3 | 3 |
| [2k+r+1, 3k] | 6k+2−h | k+1, .., 2 |

- Leaves:

| hub(s) | leaf(s) | length(s) |
|---|---|---|
| k−1 | k−2 | 1 |
| k+j, j = 1..r−1 | k−2−j | 4, .., k−1 |
| k+r | 3k+r | 2k |
| k+r+j, j = 1..r−1 | r−j | k+2, .., 2k−3 |
| 2k+1 (= J+1) | 2k−1 and 4k−1 | 2 and 2k−2 |
| 2k+1+j, j = 1..r−1 | 4k−1−j | 2k−4, .., k+1 |
| 2k+r+j, j = 1..r−1 | 3k+r−j | k−2, .., 3 |
| 3k−1 | k | 2k−1 |
| 3k | 4k | k |

- The left leaves are [1, k−2] ∪ {k}, plus 2k−1 in the middle. The right leaves are [3k+1, 4k], using k−1−r = r and 4k−r = 3k+r+1.

**Coverage.**
- J = 4, 5, 8 and up: all M ≥ 1 (Theorem A).
- J = 7, 10, 11 and up with J ≡ 2,3: all M ≥ 2 (Theorem B).
- J = 3 and 6: the existing K4-translation and J = 6 families, all M ≥ 1.
- J = 7, M = 1: the existing J = 7 family.

### 3. Checks
- **`checkall.py`** is new and independent: it builds the tree and tests the definition directly (shape, labels 0..m once, lengths 1..m once, longest-first growth, strict decrease from 0).
  - Every family passes for J = 4..60 (J ≠ 6) and every M up to 100 (M ≥ 2 for the hooked ones).
  - It rejected 1931 of 1931 random label swaps.
- **`check_pairs.py`** tests the pairing conditions directly for every J from 4 to 2000 (J ≠ 6), and builds full trees for J ≤ 120 at M ∈ {1 or 2, 3, 7}. Everything passes.
- **`opening.py`** passes as described above.

These numbers back up the written arguments as an Observation (J ≤ 2000).

### 4. Literature: not found in this repo
Searched: Skolem / hooked Skolem sequences used for graceful trees; banana trees; symmetrical trees; "regular bamboo tree" (no hits); spiders with equal legs; diameter-6 trees.

**Opened:**
- Gallian's survey (1998 version, text extracted).
  - Lists symmetrical trees as graceful [Bermond–Sotteau 1975]. S(J,2,M) *is* a symmetrical tree, so its gracefulness is **Classical**; the repo already notes this in `stems/LOG.md`.
  - Cites Skolem, Math. Scand. 1957, for the mod-4 existence result.
- Superdock, arXiv:1403.1564 (Princeton senior thesis, read).
  - Theorem 2.22 (Stanton–Zarnke): a symmetrical tree has a graceful labelling with the root at 0, built by the Δ+1-construction.
  - I re-implemented that labelling for S(J,2,M) (`stanton_zarnke.py`). Labels and lengths are correct, but it is **not** a growth placement for any J = 2..8, M = 1..5 tried.
  - The thesis has diameter-6 classes done by transfers; I did not compare them in detail.

**Seen only cited or in abstracts, not opened:**
- Morgan's MSc thesis (Memorial University, 2001): "Gracefully labelled trees from Skolem and related sequences". Skolem sequences give graceful trees on 2n vertices with a perfect matching; hooked ones give trees on 2n+1 vertices. The PDF returned 403.
- arXiv:1705.06736, (k,d)-hooked Skolem graceful graphs.

**Verdict.**
- No source found for growth placements, or centre-0 deals, of S(J,2,M) or of equal-leg spiders with legs of length 3.
- No source found for the hub-set / slot-and-leaf pairing condition, or for "Skolem sequences with every pair having exactly one end in a middle interval".
- Morgan's thesis is the closest thing to check before any novelty claim.

### 5. Dead ends
- **Oriented Skolem sequences have no regular structure.** I asked CP-SAT for oriented Skolem sequences maximising the number of stems whose hub and orientation continue an arithmetic progression in i (step 1, 2, 3, 4 or 6). The proven optimum is only 4 to 6 stems at J = 16 and 17. So no infinite family built from affine blocks appears to exist (`osat.py`, `osat2.py`, `reg_steps.py`). The hub-set rule removes the obstacle by letting the leaf length differ from the slot difference.
- **Block-minimising searches return one-off coincidences.** For J ≡ 2 (mod 4), several block-minimal leaf pairings only work at one k (for example k = 11 or k = 19). The general family was read off the J = 46 solution and then proved.
- **Simplified hooked rule at J = 3 and 6.** Theorem B's condition has no solution at J = 3 or J = 6 (`hsat.py`). Those two stay with the existing families.
- **M = 1, J ≡ 2,3, J ≥ 10.** Theorem B needs hub J+1 to have two low leaves, so it cannot work at M = 1. Searches confirm that placements exist, including ones with the hooked top (mids {3J, .., 2J+2} ∪ {2J}) at J = 7, 10, 11, 14, 15 (`m1hook.py`). Several of those have the stem (2J, 2, 2J−1), which looks like a lead. No rule yet.

### Files
All in `/home/user/graceful/src/attack2/explore/allJ/`. Nothing is committed; no binaries are left there. The `.txt` files are raw run logs and should stay uncommitted.
- `allj.py`: the formulas (`pairs_0mod4`, `pairs_1mod4`, `pairs_2mod4`, `pairs_3mod4`, `layered`, `hooked`, `placement`).
- `checkall.py`, `run_check.py`, `check_pairs.py`, `opening.py`: the checks.
- `csk.py`, `csk0.py`, `jsat.py`, `lsat.py`, `hsat*.py`, `blocks.py`: the CP-SAT searches that produced the families.
- `m1sat.py`, `m1check.py`, `m1hook.py`, plus logs `m1_small.txt`, `m1_big.txt`, `leaf2mod4_big.txt`: the M = 1 work and raw outputs.
- `stanton_zarnke.py`: the classical labelling test.
- `osat.py`, `osat2.py`, `reg_steps.py`: the oriented-Skolem regularity dead end.
