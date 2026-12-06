<!-- Helper hand-back, saved verbatim by the coordinator. -->

## P(k) tables for k ≡ 3 (mod 4) and k ≡ 5, 13 (mod 16)

**Result.** There are now explicit block tables for P(k) in two more classes:
- **k ≡ 3 (mod 4):** k = 27 and every k ≥ 35, split into four subclasses mod 16.
- **k ≡ 5, 13 (mod 16):** k = 21, k = 29, and every k ≥ 37.

Together with Families I–III this covers every odd k ≥ 33, so 23 of every 24 values of k now have a table. The only odd k without one are 5, 7, 9, 11, 13, 15, 19, 23 and 31. **k ≡ 10 (mod 12) is still open.**

**Status.**
- The coverage argument below is written for general k but has **not been refereed**.
- The exact checks are an **Observation**:
  - **Pairings:** every k in the new classes with k ≤ 10000 (3745 values) passes the exact hub, leaf and length check against `resP.data`.
  - **Full trees:** 629 trees pass, covering every class k in [21, 399] and every class k in [1003, 1099], at several M.

Everything is in `src/attack2/explore/pk2/`. The directory is git-ignored, nothing was committed, and nothing outside it was edited.

### One design for all odd k (the "one swap")

**Why a swap is needed.** The identity from the earlier report says the hubs going up must sum to (k−3)/2 less than "all upper hubs go up". The smallest fix is one swap: hub p = (3k+5)/2 goes up and one copy of hub 2k+1 comes down. Family III makes the same swap. It failed for k ≡ 3 (mod 4) only because 2k+1 took the wrong leaf. Here 2k+1 takes leaf 1 instead.

**Lower half (same for every odd k).** "X → c" means every hub h in X gets leaf c − h.

| block | hubs | c | leaves | lengths |
|---|---|---|---|---|
| L1 | [k+1, (3k+3)/2] | 2k | [(k−3)/2, k−1] | even 2..k+3 |
| L2 | [(3k+7)/2, 2k−1] | 2k+1 | [2, (k−5)/2] | odd k+6..2k−3 |
| L3 | 2k+1 | 2k+2 | 1 | 2k |
| L4 | p = (3k+5)/2 | 5k+1 | (7k−3)/2 | 2k−4 |

So all lower leaves are used. The lengths left over are the odd lengths 3..k+4 and the even lengths k+5..2k−2 except 2k−4.

**What is left on the upper side.** Write upper hub h = 3k+1−i and upper leaf f = 3k+1+j; the length is then i+j. A block "i ∈ X, d" means j = i + d, which is the same as hubs 3k+1−X → c = 6k+2+d. The remainder is:
- hubs I = [1, k−4] ∪ {k−2, k} (here i = k is the second copy of 2k+1);
- leaves J = {0} ∪ [2, k−1] minus {(k−5)/2};
- sums = the odd numbers 3..k+4 together with the even numbers k+5..2k−2 except 2k−4.

CP-SAT found the remainder feasible only for leaf j = (k−5)/2 or (k−1)/2 (scan at k = 29, 37, and at t = 7, 8 for k = 4t+3). I used j = (k−5)/2.

### Table A: k = 4t+3 (k ≡ 3 mod 4), with m = (k−1)/2 = 2t+1

| block | i | d (c = 6k+2+d) | j | sums |
|---|---|---|---|---|
| U1 | [1, 2t−4] | 1 | [2, 2t−3] | odd 3..4t−7 |
| U2 | [2t−3, 2t+1] | 3 | [2t, 2t+4] | odd 4t−3..4t+5 |
| H0 | 2t+9 | −11 | 2t−2 | 4t+7 |
| Z | 4t−5 | −(4t−5) | 0 | 4t−5 |
| U3 | [2t+2, top] minus the holes 2t+9+8s | 4 | | |
| H | 2t+17+8s, s = 0..S−1, last hub = last | −12 | | |

Each subclass sets `top`, `last` and a top block:

| t mod 4 | k mod 16 | top | last | S | top block |
|---|---|---|---|---|---|
| 2 | 11 | 4t−6 | 4t−3 | (t−6)/4 | {4t−4, 4t−2} d=4; 4t−1 d=0; 4t+1 d=−8; 4t+3 d=−2 |
| 0 | 3 | 4t−8 | 4t−7 | (t−8)/4 | {4t−6, 4t−4, 4t−2} d=4; {4t−3, 4t−1} d=0; 4t+1 d=−12; 4t+3 d=−2 |
| 1 | 7 | 4t−11 | 4t−9 | (t−9)/4 | 4t−10 d=12; [4t−8, 4t−6] ∪ {4t−4, 4t−2} d=2; 4t−3 d=−10; {4t−1, 4t+1, 4t+3} d=−2 |
| 3 | 15 | 4t−15 | 4t−13 | (t−11)/4 | 4t−14 d=16; [4t−12, 4t−8] ∪ {4t−6, 4t−4, 4t−2} d=2; 4t−7 d=−10; {4t−3, 4t−1, 4t+1, 4t+3} d=−2 |

In every subclass last = 2t+9+8S, and S ≥ 0 gives k ≥ 27, 35, 39, 47 respectively. That is why k = 31 is missing.

**Coverage argument (written, not refereed).**
1. **Odd sums.** U1, U2, H0 and Z give 3..4t−7, 4t−5, 4t−3..4t+5 and 4t+7: every odd sum 3..4t+7 = k+4. The leaves they use are {0} ∪ [2, 2t+4] minus 2t−1, the leaf taken by p.
2. **The chain.** U3 gives j = i+4 and sum 2i+4. The holes in the chain are 2t+9+8s for s < S. H hub i = (hole)+8 has j = i−12 and sum 2i−12 = 2(hole)+4. So every sum a hole skips is put back. The leaves telescope: H takes 2t+5, 2t+13, …, while the holes skip 2t+13, …, last−4.
   - Net, U3, H0 and H give every even sum in [4t+8, 2·top+4].
   - They use the leaves [2t+5, top+4] minus {last−4}.
   - They use the hubs [2t+2, top] together with H.
3. **The top block.** It must take every hub of I above top except last and 4t−5, every leaf in [top+5, 4t+2] plus last−4, and every even sum in [2·top+6, 8t+4] except 8t+2 = 2k−4, which is p's length. Each subclass's top block is a finite check, done symbolically:
   - k ≡ 11: the sums 8t−6..8t (even) and 8t+4; the leaves 4t−1..4t+2 and 4t−7.
   - k ≡ 3: the sums 8t−10..8t (even) and 8t+4; the leaves 4t−3..4t+2 and 4t−11.
   - k ≡ 7: the sums 8t−16..8t (even) and 8t+4; the leaves 4t−6..4t+2 and 4t−13.
   - k ≡ 15: the sums 8t−24..8t (even) and 8t+4; the leaves 4t−10..4t+2 and 4t−17.
4. **The missing hubs.** The top blocks never use i = 4t (k−3) or 4t+2 (k−1), which are not hubs.
5. **Totals.** Upper hub i = k is 2k+1's second copy (L3 is its first), and i = k−2 is hub 2k+3. The lengths from L1–L4 and the upper side together are [2, 2k] minus {2k−1}.

### Table B: k ≡ 5, 13 (mod 16), with m = (k−1)/2

| block | i | d | j | sums |
|---|---|---|---|---|
| U1 | [1, m−5] | 1 | [2, m−4] | odd 3..k−10 |
| U2 | [m−4, m+1] | 3 | [m−1, m+4] | odd k−6..k+4 |
| Z | k−8 | −(k−8) | 0 | k−8 |
| H | m+9+8s, s = 0..S, last hub = last | −12 | | |
| U3 | [m+2, top] minus H | 4 | | |

- **First hole.** Unlike Table A, the first hole also has d = −12. It takes leaf m−3 and sum k+5, the smallest even sum needed.
- **k ≡ 13 (mod 16):** last = k−6 and top = k−9, with 8S = (k−29)/2, so k ≥ 29. Top block: {k−7, k−5} d=4; k−4 d=0; k−2 d=−8; k d=−2. It covers the sums 2k−12..2k−6 and 2k−2, and the leaves k−4..k−1 and k−10.
- **k ≡ 5 (mod 16):** last = k−10 and top = k−11, with 8S = (k−37)/2, so k ≥ 37. Top block: {k−9, k−7, k−5} d=4; {k−6, k−4} d=0; k−2 d=−12; k d=−2. It covers the sums 2k−16..2k−6 and 2k−2, and the leaves k−6..k−1 and k−14.
- **Coverage.** The argument is the same telescoping as in Table A. H adds the leaves m−3 and m+5 and leaves last−4 for the top block; the sums become every even number in [k+5, 2·top+4].
- **k = 21.** Here S would be negative, so k = 21 is outside the argument and correct by computer check only.

### What was run
- **Pairings:** `python3 -B pk2.py 3 10000` checks every class k ≤ 10000 against `resP.data`, about 104 values per residue mod 16: no failures.
- **Full trees:** `verify_pk2.py` sends each pairing through `construct.core(2k, P)`, then through `treecheck.hyp` and `treecheck.tree`, then through my own tree check written from the definition. That check covers graceful labels and lengths, the S(J,4,M) shape with centre 0, hubs with exactly M leaves, connectivity, and strict decrease along every path from 0. No failures:

  | k range | M | trees |
  |---|---|---|
  | every class k in [21, 199] | 2, 3, 4, 6, 9 | 330 |
  | every class k in [203, 399] | 2, 3, 5 | 225 |
  | every class k in [1003, 1099] | 2, 4 | 74 |

- **Negative control:** `negctl.py` built 258 pairings by swapping two leaves at random; every checker rejected all of them.

### Not covered, and dead ends
- **k ≡ 10 (mod 12) is not solved.**
  - With one swap for even k, the cross pair is forced: (5k−2)/2 → k/2−1 with length 2k, which is Family I's block C.
  - With lower blocks [k+1, 3k/2] → 2k and [3k/2+1, 2k−2] → 2k−1, the upper remainder (`uev.py`) is feasible for k = 22, 34, 46, 58. Its solutions are a d = −4 chain with "jumps" (d = 16, 8, 4, …) taking the top leaves, and they do not settle into a pattern.
  - Fixing the bottom and a d = −4 chain from i = k/2+9 (`e7.py`) made k = 70, 82, 94 infeasible.
  - For k ≡ 0, 8 (mod 12) the same remainder has a 5-block solution, which is one more sign that this residue class needs a different lower half.
- **Small odd k without a table:** 5, 7, 9, 11, 13, 15, 19, 23, 31. CP-SAT with the one-swap lower half solved P(k) at k = 19, 23 and 31 (`e4.py`). These are single-k solver solutions, not tables.
- **Dead ends on the way:**
  - Two lower hubs sent up, with A-type lower blocks, need p1 + p2 + f = 7k+8. It holds only at isolated k, such as k = 23 and k = 35 (`e1`–`e3`).
  - Leaf choices for p other than (k−5)/2 and (k−1)/2 were infeasible in the scan.
- **Possible simplification:** the k ≡ 1 (mod 4) design probably extends to k ≡ 1, 9 (mod 16) too, since the tops look like the t-odd tops of Table A. I did not try it, because Family III already covers those classes.
- **Literature:** no literature search was done and no novelty is claimed.

### Files (`/home/user/graceful/src/attack2/explore/pk2/`)
- `pk2.py`: the tables, with `table(k)`, `classes(k)`, `pairs(k)` and `check(k, P)` as in `pk.py`. The upper blocks are generated from the mirrored (i, d) form, with c = 6k+2+d.
- `verify_pk2.py`: the pairing, construct and tree checks.
- `negctl.py`: the negative control.
- Exploration scripts: `cps.py`, `usub.py`, `usubk.py`, `uev.py`, `e1.py`–`e7.py`, `scanjp.py`, and `try_a.py` (the first prototype of Table A).

A slip during the run: one `cat >` briefly wrote `negctl.py` at the repository root. I moved it into `pk2/`, and `git status` shows the root clean.
