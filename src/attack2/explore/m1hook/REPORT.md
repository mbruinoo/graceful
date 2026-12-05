<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Explicit centre-0 deals now exist for the spider with J legs of length 3 when J ≡ 3 (mod 4), J ≥ 7, and when J ≡ 2 (mod 4), J ≥ 10

**Result.** For every J ≡ 3 (mod 4) with J ≥ 7, and every J ≡ 2 (mod 4) with J ≥ 10, the spider with J legs of length 3, S(J,2,1), has an explicit growth placement with the centre at label 0. **Status: argument written (given in full below), not yet refereed.** The independent checker passes both families for every J from 7 to 2000 in these classes (997 values).

Taken together with Theorem A at M = 1 (J ≡ 0,1 mod 4, J ≥ 4) and the README §20.3 families for J = 3 and 6, every J ≥ 3 now has an explicit centre-0 deal. I re-checked Theorem A at M = 1 for J ≤ 400, and J = 3 and J = 6, with the new checker. This closes the case left open in `allJ/REPORT.md`. README §13 says no explicit dealing rule had been found for any new family; this, with Theorem A, is one.

Novelty: not found in this repo; not checked against the literature. One thing to check: the leaf pairing below is a hooked Skolem sequence of order J (O'Keefe 1961, existence for J ≡ 2,3 mod 4). Explicit hooked Skolem sequences are classical, so the leaf halves may already be in print. The slot condition coupled to them may not be.

### 1. The M = 1 hooked rule (argument written)

Notation:
- L = [1, 2J−1] ∪ {2J+1}
- E = {J} ∪ [J+2, 2J]
- D = [1, J−1] ∪ {J+1}

**Lemma.** Suppose we have:
- H ⊂ L with |H| = J;
- a slot pairing: a bijection e: H → E whose differences d = e(h) − h take each value of D once;
- a leaf pairing: a bijection f: H → L∖H whose differences |f(h) − h| take each value 1..J once.

Then the legs (mid J + e(h), hub h, leaf f(h)), with the centre at 0, form a growth placement of S(J,2,1).

Proof:
- **Labels.** The mids J + E are {2J} ∪ [2J+2, 3J]. H ⊔ f(H) = L. With 0 these give exactly 0..3J.
- **Lengths.**
  - Centre–mid lengths are J + e, which is {2J} ∪ [2J+2, 3J].
  - Mid–hub lengths are J + e − h = J + d, which is [J+1, 2J−1] ∪ {2J+1}.
  - Leaf lengths are 1..J.
  - Together these are exactly 1..3J.
- **Decrease.** J + e > J + d because h ≥ 1, and J + d > J ≥ |f − h|. By README Theorem 7 this is a growth placement. ∎

The mids are the "hooked top" {3J, .., 2J+2} ∪ {2J}.

**Necessity.**
- ΣH = ΣE − ΣD = J² − 2.
- The total length of the leaves that lie below their hub is (J² − J − 10)/4.
- That is an integer only when J ≡ 2,3 (mod 4). So the rule is exactly complementary to Theorem A.

### 2. J = 4s+3, k = 2s+1, s ≥ 1 (argument written)

Here 2J = 4k+2, L = [1,4k+1] ∪ {4k+3}, E = {2k+1} ∪ [2k+3, 4k+2], D = [1,2k] ∪ {2k+2}.

**H = {k, k+1} ∪ [k+3, 3k+1].**

Slot pairing:

| hubs | slot e | d |
|---|---|---|
| k | 2k+1 | k+1 |
| k+1 | 2k+3 | k+2 |
| [k+3, k+s+3] | 4k+8−h | 2k+2, .., k+3 (even) |
| [k+s+4, 2k+2] | 4k+6−h | k−1, .., 2 (even) |
| [2k+3, 2k+s+1] | 6k+5−h | 2k−1, .., k+4 (odd) |
| [2k+s+2, 2k+s+3] | 5k+6−h | 3, 1 |
| [2k+s+4, 3k+1] | 6k+7−h | k, .., 5 (odd) |

- The slot ranges are 2k+1, 2k+3, [2k+4, 3k+2−s], [3k+3−s, 3k+4−s], [3k+5−s, 3k+5], [3k+6, 4k+3−s] and [4k+4−s, 4k+2]. Together they are E.
- The d values are every even number in [2, 2k+2] and every odd number in [1, 2k−1]. Together they are D.

Leaf pairing:

| hub(s) | leaf | length |
|---|---|---|
| k | k+2 | 2 |
| k+1 | 1 | k |
| k+2+j, j = 1..s−1 | k−j | 4, .., 2s = k−1 |
| k+s+2 | 3k+s+2 | 2k |
| k+s+2+j, j = 1..s | k−s+1−j | k+2, .., 2k−1 |
| 2k+2 | 4k+3 | 2k+1 |
| 2k+2+j, j = 1..s | 4k+2−j | 2k−2, .., k+1 |
| 2k+2+s+j, j = 1..s | 4k+1−s−j | k−2, .., 1 |

- **Hubs.** The hub column covers H.
- **Leaves.**
  - Low leaves: 1, [2, k−s] and [k−s+1, k−1], which is [1, k−1].
  - Then k+2.
  - High leaves: [3k+2, 4k−s], 3k+s+2 (= 4k+1−s), and [4k+2−s, 4k+1], which is [3k+2, 4k+1].
  - Then 4k+3.
  - Together the leaves are L∖H.
- **Lengths.** The evens are 2, [4, k−1], [k+1, 2k−2] and 2k. The odds are [1, k−2], k, [k+2, 2k−1] and 2k+1. Together they are 1..2k+1. ∎

### 3. J = 4r+2, k = 2r+1, r ≥ 2 (argument written)

Here 2J = 4k, L = [1, 4k−1] ∪ {4k+1}, E = {2k} ∪ [2k+2, 4k], D = [1, 2k−1] ∪ {2k+1}.

**H = {1, k} ∪ [k+3, 3k].**

Slot pairing (four blocks):

| hubs | slot e | d |
|---|---|---|
| 1 | 2k | 2k−1 |
| k | 3k+1 | 2k+1 |
| [k+3, 2k+1] | 4k+3−h | 2k−3, .., 1 |
| [2k+2, 3k] | 6k+2−h | 2k−2, .., 2 |

- The slots are 2k, 3k+1, [2k+2, 3k] and [3k+2, 4k], which is E.
- The d values are D.

Leaf pairing, common to both classes mod 8:
- 1 → k+1 (length k).
- k → k+2 (length 2).
- Tail: 3k−i → 3k+1+i for i = 0..r−1, giving lengths 1, 3, .., k−2.

**Case r = 2q (J ≡ 2 mod 8):**

| hub(s) | leaf | length |
|---|---|---|
| k+2+j, j = 1..r−1 | k−j | 4, .., k−1 |
| k+r+2 | 3k+r+2 | 2k |
| k+r+2+j, j = 1..r | k−r+1−j | k+2, .., 2k−1 |
| 2k+2+2m, m = 0..q−1 | 4k−2−2m | 2k−4, 2k−8, .., k+1 |
| 2k+3+2m, m = 0..q−1 | 4k+1−2m | 2k−2, 2k−6, .., k+3 |

- **Leaves.**
  - Low leaves: [2, k−r] and [k−r+1, k−1], which is [2, k−1].
  - Then k+1 and k+2.
  - The tail covers [3k+1, 3k+r] = [3k+1, 4k−r−1].
  - The even leaves are [4k−r, 4k−2].
  - The odd leaves are 3k+r+2 = 4k−r+1, the stride-2 block [4k−r+3, 4k−1], and 4k+1.
  - Together these are L∖H.
- **Lengths.** The two stride-2 blocks are the two residue classes mod 4 of the evens in [k+1, 2k−2] (they work because k−5 = 4q−4).

**Case r = 2t+1, t ≥ 1 (J ≡ 6 mod 8, k = 4t+3):**

| hub(s) | leaf | length |
|---|---|---|
| k+2+j, j = 1..3t | k−j | 4, .., 6t+2 |
| k+3t+3 | 3k+3t+3 | 2k |
| k+3t+3+j, j = 1..t | t+2−j | 6t+6, .., 8t+4 (even) |
| 2k+1 | 3k+2t+2 | 6t+4 |
| 2k+1+j, j = 1..t−1 | 4k−j | 8t+3, .., 6t+7 |
| 2k+t+1 | t+2 | 8t+5 = 2k−1 |
| 2k+t+1+j, j = 1..t | 4k−t−j | 6t+3, .., 4t+5 |
| 2k+2t+2 | 4k+1 | 6t+5 |

- **Hubs.** The hub column covers H, using k+4t+3 = 2k.
- **Leaves.**
  - Low leaves: [2, t+1], t+2 and [t+3, k−1].
  - High leaves, written with 4k = 3k+4t+3: [3k+1, 3k+2t+1] (tail), 3k+2t+2, [3k+2t+3, 3k+3t+2], 3k+3t+3, [3k+3t+4, 4k−1], and 4k+1.
- **Lengths.**
  - Evens: 2, [4, 6t+2], 6t+4, [6t+6, 8t+4] and 8t+6.
  - Odds: [1, 4t+1], k, [4t+5, 6t+3], 6t+5, [6t+7, 8t+3] and 8t+5.
  - Together they are 1..2k. ∎

### 4. Checks
- **`check.py`** is a new, independent checker. It builds the abstract spider and tests the definition directly:
  - shape;
  - labels are 0..3J, each once, with the centre at 0;
  - lengths are 1..3J, each once;
  - longest-first edge growth;
  - strict decrease from the centre.
- **`run_check.py`** runs, for every J ≤ 2000 in the two classes:
  - the pairing conditions, tested directly;
  - `check.py`;
  - the allJ `checkall.py`, as a second checker.
  - **Result:** 997 values, 0 failures (about 16 s).
  - It also runs a mutation test: 3000 of 3000 random label swaps are rejected.
- **Edge cases.**
  - The even formula fails at J = 6 (t = 0). J = 6 and J = 3 are covered by README §20.3, re-checked here at M = 1.
  - Theorem A at M = 1 was re-checked for J ≤ 400.

### 5. How it was found, and dead ends
- **What worked.**
  1. Fix the mid–hub lengths as J + d (the M = 1 hooked rule above). This turns the problem into the slot and leaf pairing conditions.
  2. Choose interval-like hub sets with ΣH = J² − 2 and minimise CP-SAT blocks.
  - The odd family: H = [k, 3k+1]∖{k+2}. Its pattern was read directly off J = 19 and J = 23.
  - The even family:
    - I hand-adapted the odd family's low half.
    - That forced H = {k, k+1} ∪ [k+3, 3k], whose hub sum is k too large.
    - Flipping the single pair (k+1 → 1) to (1 → k+1) fixes the sum.
    - CP-SAT then gave the four-block slot pairing at once.
    - For J ≡ 6 mod 8, I fixed the tail and read the rest off J = 54 and J = 62.
- **Dead ends** (kept for the record):
  - *Unconstrained joint min-block search.* It returns one-off coincidences at J ≤ 30, for example the J = 22 and J = 26 solutions. Each one fails at the next J in its class.
  - *Hub set [k, 3k]∖{2k+2} for even J.* The slot pairing is generic (seven blocks, read off J = 34). The leaves, however:
    - need period-3 structures once the high part is fixed;
    - become infeasible under several natural fixings (`subleaf.py`, `subleafH.py` modes e3b, e3c, and `highfree.py` with the sum condition).
  - *Hub set {k−1, k} ∪ [k+2, 3k]∖{2k}.* The slot pairing is generic (seven blocks), but the optimal leaf block counts grow with J.
  - *Two-hole sets [k−1, 3k]∖{x, 3k+1−x}.* At J = 50 they need 13 or more blocks.
  - *Affine "template" CP-SAT search (`template.py`).* The model is correct: it accepts the known odd family. But it is too slow to find anything new.
  - *Odd-r high part with the r-even low part.* It is infeasible for r = 5..15 (`highab.py`), which is why J ≡ 6 mod 8 needed a different low half.

### Files
All in `/home/user/graceful/src/attack2/explore/m1hook/`. Nothing is committed, no other repo files were edited, and no binaries or caches are left.
- `family.py`: the formulas `odd_3mod4`, `even_2mod4` and `legs`.
- `check.py`, `run_check.py`: the checks.
- Searches: `hsat1.py`, `hsat1b.py`, `slotmin.py`, `leafmin.py`, `fixH.py`, `subleaf.py`, `subleafH.py`, `holes.py`, `holes2.py`, `highfree.py`, `head.py`, `highab.py`, `f1leaf.py`, `f1sub.py`.
- Template-search dead end: `template.py`, `tmpl_even.py`, `tmpl_odd.py`, `tmpl_e1.py`.

**Suggested next steps for the coordinator:**
1. Send §2 and §3 to two referees.
2. Compare the leaf pairings against O'Keefe's and Shalaby's explicit hooked Skolem sequences before any novelty claim.
3. If they hold, update README §13 and the `INTUITION.md` attribution row.
