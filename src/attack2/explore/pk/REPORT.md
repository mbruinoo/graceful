<!-- Helper hand-back, saved verbatim by the coordinator. -->

I have explicit block tables solving P(k) for three residue families:
- **k ≡ 0 (mod 4), k ≥ 8**
- **k ≡ 2 or 6 (mod 12), k ≥ 14**
- **k ≡ 1 or 9 (mod 16), k ≥ 17**

In J = 2k these are J ≡ 0 mod 8 (J ≥ 16), J ≡ 4, 12 mod 24 (J ≥ 28) and J ≡ 2, 18 mod 32 (J ≥ 34). That is about 54% of all k, including 5/6 of even k. Through the a4even skeleton, these give a centre-0 core for S(J,4,M) at every such J with no solver.

The written arguments are below ("argument written, not refereed"). The checks are an Observation:
- **The pairings themselves:** hubs, leaves and lengths are each covered exactly for every k in a class with k ≤ 5000.
- **Full trees:** every class k ≤ 400 and every class k in [1000, 1040], each at M = 2..10, through `construct.core` plus two tree checkers.

**Caveat on shape.** Most blocks are the requested step-2 kind (hub +1, leaf −1). Some are not: a few take every second hub (lengths step 4), and one in the third family drops one residue class mod 4. Each such block is still a single formula "leaf = c − h", stated below.

**Statement vs code.** The REPORT.md statement of P(k) matches `resP.data` exactly, for both parities.

**Notation.** "hubs X → c" means every hub h in X gets leaf c − h.

**Identity used throughout.** Let H_up be the hubs, with multiplicity, whose leaf is above them. The total length is fixed, so H_up has size k−1 and its sum is forced: (5k²−4k)/2 for k even, (5k²−4k−7)/2 for k odd. "Every upper hub goes up" overshoots this by (k−4)/2 (even k) or (k−3)/2 (odd k). So every solution needs a long-range swap between the lower and upper hubs. That is why single-k solver optima always rest on numerical coincidences.

**Working picture.** Write lower hub k+i and lower leaf k−j, and mirror the upper side as hub 3k+1−i and leaf 3k+1+j. Every length becomes i+j, and a reflection block becomes a diagonal i − j = const.

### Family I: k ≡ 0 (mod 4), k ≥ 8

| block | hubs h | leaf | leaves | lengths |
|---|---|---|---|---|
| A | k+1 .. 3k/2 | 2k−h | [k/2, k−1] | even 2..k |
| B | 3k/2+1 .. 2k−2 | 2k−1−h | [1, k/2−2] | odd k+3..2k−3 |
| C | 5k/2−1 | k/2−1 | | 2k |
| D | 5k/2+1 .. 3k−1 | 6k+3−h | [3k+4, 7k/2+2] | odd 5..k+1 |
| E | 3k | 3k+1 | | 1 |
| F | 2k+1 | 3k+3 | | k+2 |
| G | even h in [2k+4, 5k/2] | 6k+4−h | even [7k/2+4, 4k] | ≡0 mod 4 in [k+4, 2k−4] |
| H | odd h in [2k+1, 5k/2−3] | 6k−h | odd [7k/2+3, 4k−1] | ≡2 mod 4 in [k+6, 2k−2] |

- **Hubs:**
  - A and B cover [k+1, 2k−2].
  - Hub 2k+1 is used twice, once in F and once in H.
  - In [2k+3, 5k/2] (5k/2 is even): odd hubs up to 5k/2−3 are in H, 5k/2−1 is C, and the even hubs are G.
  - D covers [5k/2+1, 3k−1] and E is 3k.
- **Leaves:**
  - B, C and A give [1, k−1].
  - E gives 3k+1, F gives 3k+3, and D gives [3k+4, 7k/2+2].
  - [7k/2+3, 4k] splits by parity: odd leaves to H, even leaves to G.
- **Lengths:**
  - Odd: 1 from E, 5..k+1 from D, k+3..2k−3 from B. That is every odd length except 3 and 2k−1, as required.
  - Even: 2..k from A, k+2 from F, [k+4, 2k−2] from G and H (residues 0 and 2 mod 4), and 2k from C.

### Family II: k ≡ 2 (mod 4), k ≡ 2 or 6 (mod 12), k ≥ 14

Parameters: h₀ = (k+3)/3 if k ≡ 6 (mod 12), and h₀ = (k+7)/3 if k ≡ 2 (mod 12). In both cases h₀ ≡ 3 (mod 4). Put x = (h₀−3)/4.

Blocks A, B, C are as in Family I. The rest:

| block | hubs h | leaf | leaves | lengths |
|---|---|---|---|---|
| D | [5k/2, 3k] minus {3k−1, 3k+1−h₀} | 6k+1−h | [3k+1, 7k/2+1] minus {3k+2, 3k+h₀} | odd [1, k+1] minus {3, 2h₀−1} |
| E | 3k−1 | 3k+2h₀−2 | | 2h₀−1 |
| F | 3k+1−h₀ | 4k+3−h₀ | | k+2 |
| G | 2k+1 | 3k+h₀ | | k+h₀−1 = k+4x+2 |
| H | odd h in [2k+1, 5k/2−2x], then every h in [5k/2−2x+1, 5k/2−2] | 6k−h | odd [7k/2+2x, 4k−1], and [7k/2+2, 7k/2+2x−1] | ≡2 mod 4 in [k+4x, 2k−2], and all even in [k+4, k+4x−2] |
| I | even h in [2k+4, 5k/2−2x−1] | 6k+4−h | even [7k/2+2x+5, 4k] | ≡0 mod 4 in [k+4x+6, 2k−4] |

- **Leaves:** E and F fill the two even leaves 7k/2+2x+1 and 7k/2+2x+3, in an order that depends on k mod 12.
  - k ≡ 6 (mod 12): E takes 11k/3 and F takes 11k/3+2.
  - k ≡ 2 (mod 12): F takes (11k+2)/3 and E takes (11k+8)/3.
- **Odd lengths:** D, E and B together give every odd length except 3 and 2k−1.
- **Even lengths:** A gives 2..k, F gives k+2, and H gives [k+4, k+4x−2]. Above that, H gives the ≡2 mod 4 values; G (k+4x+2), I and C (2k) give the ≡0 mod 4 values.
- **Hubs:** 5k/2 is odd and 5k/2−1 is the hub of C. Hub 2k+1 is used twice, once in G and once in H.

Where the mod 3 comes from: in the mirrored coordinates the last piece halves to a sum-matching with two missing b's and one missing sum. Two diagonals solve it only if 3h₀ = 2m+3 or 2m+7, where m = k/2.

### Family III: k ≡ 1 or 9 (mod 16), k ≥ 17

Parameters: a = (k−9)/4, q = (9k+3)/4.

| block | hubs h | leaf | leaves | lengths |
|---|---|---|---|---|
| A | [k+1, 2k−1] minus {(3k+5)/2} | 2k−h | [1, k−1] minus {(k−5)/2} | even [2, 2k−2] minus {k+5} |
| B | 2k+1 | (k−5)/2 | | (3k+7)/2 |
| C | (3k+5)/2 | (7k+5)/2 | | 2k |
| D | 3k+1−a .. 3k | 6k+3−h | [3k+3, 3k+2+a] | odd 3..(k−7)/2 |
| E | (5k+5)/2 | 3k+1 | | (k−3)/2 |
| F | q | (13k+3)/4 | | k |
| G | q−4 | (13k+7)/4 | | k+5 |
| H | every h in [L, 3k−a] except (5k+5)/2 and the h ≤ q with h ≡ q mod 4 | 6k+5−h | | odd [(k+1)/2, 2k−7 or 2k−5] minus {k} minus {(3k+7)/2 + 8t} |
| J | h ≡ q mod 4 in [L', q−8] | 6k−3−h | | (3k+23)/2 + 8t |
| K | k ≡ 1: 2k+3; k ≡ 9: 2k+1 | 4k | | 2k−3 |

- For k ≡ 1 (mod 16): L = 2k+6 and L′ = 2k+1.
- For k ≡ 9 (mod 16): L = 2k+5 and L′ = 2k+3. Block K's hub 2k+1 has leaf 4k−2.
- How the pieces interlock:
  - The hubs q, q−4, q−8, … (in F, G, J) form one class mod 4.
  - J is that class shifted by one step: J's hub q−8−4t takes exactly the leaf (15k+17)/4 + 4t and the length (3k+7)/2 + 8(t+1) that H leaves out at hub q−4t.
  - The bottom missing length (3k+7)/2 is B's. The other holes are filled by E (k), F, G (k+5) and K (2k−3).
  - Hub 2k+1 is used twice: in B and in J (k ≡ 1), or in B and K (k ≡ 9). At small k, G's hub q−4 can itself be 2k+1.

### Checks (all in src/attack2/explore/pk/)
- `python3 -B pk.py 4 5000`: every class value of k in [4, 5000] passes the exact hub, leaf and length check against `resP.data`.
  - Family I: 1249 values of k in [8, 5000].
  - Family II: 832 values in [14, 4998].
  - Family III: 623 values in [17, 4993].
- `python3 -B verify_pk.py 4 400 1 2 10` passes 1908 trees, and `verify_pk.py 1000 1040 1 2 10` passes 207 more. That is every class k ≤ 400 and every class k in [1000, 1040], each at M = 2..10, in three stages:
  - the pairing goes through `construct.core(2k, P)`;
  - `treecheck.hyp` and `treecheck.tree` then accept the core and the tree;
  - my own tree check, written from Lemma 22.1, also passes. It checks labels and lengths once each, the S(J,4,M) shape, connectivity, and strict decrease away from 0.
- Negative control (`negctl.py`): 294 randomly perturbed pairings (two leaves swapped), all rejected by every checker.

### Not covered, and dead ends
- **k ≡ 10 (mod 12):** `halfsub.py` shows Family II's halved residual has no solution for any admissible h₀ (m ≤ 59, m ≡ 5 mod 6). That rules out this design, not P(k).
- **k ≡ 5 (mod 8):** Family III's lower half fails by parity there. The upper side needs exactly one odd–odd and one even–even pair, and the length-(k+5) pair becomes even–even. Solver solutions with the lower half held fixed show 3-cycle hook clusters that need k ≡ 1 (mod 12).
- **k ≡ 3 (mod 4):** this lower half collides, because (3k+7)/2 is even. I did not get further.
- **Single-k solver optima:** block-maximising CP-SAT optima at k = 16..48, with or without fixed up/down hub splits, all rested on numerical coincidences, as the previous helper found. `typefit.py` solves the block-endpoint equations as affine functions of k; every optimum it tested was overdetermined.
- **Other designs that failed:**
  - Splitting by parity after sending lower hub 3k/2+3 up gives an infeasible residual for m ≥ 4 (`qsolve.py`).
  - Copying the four-block shape of Theorem 22.8's table R found nothing with up to 7 leftover hubs at k = 40, 48 (`scan2.py`).
  - Lower blocks with c = 2k and 2k−2 work only by coincidence, at k = 32 (`scan1.py`).
  - Random sampling of solutions with at most 18 blocks found nothing in 15 s per seed (`sample.py`).
- **Literature:** I did not run a web search and imported no classical tables. P(k) is a Skolem-type partition of hubs ∪ leaves into pairs with prescribed differences, but every pair must join a hub to a leaf. Leaf–leaf pairs inside the lower block or inside the upper block, and hub–hub pairs, are excluded; that is the constraint the classical Skolem and Langford constructions do not respect. No novelty claim is made.

### Files
Everything is in `/home/user/graceful/src/attack2/explore/pk/`; nothing outside it was edited, nothing was committed, and no binaries or logs were left.
- `pk.py`: the three tables, exactly as above.
- `verify_pk.py`: the construct.py and tree checks.
- `negctl.py`: the negative control.
- Exploration scripts: `blocks.py`, `cpfix.py`, `typefit.py`, `hook.py`, `scan1.py`, `scan2.py`, `qsolve.py`, `usolve.py`, `uodd.py`, `uoddX.py`, `uoddX2.py`, `u5.py`, `k1tmpl.py`, `k1scan5.py`, `k1cp5.py`, `k5cp.py`, `k1fam.py`, `k2try.py`, `halfsub.py`, `full2.py`, `try1-3.py`, `sample.py`, `testfit.py`. `k1try.py` is a deliberately failing test of a coincidental fit.
