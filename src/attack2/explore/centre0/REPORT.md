<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Centre-at-0 placements of S(J,2,M): an oriented-Skolem theorem, plus explicit families for J = 3..9, 12, 13, 16, 17

### What I found

**1. Theorem S (Skolem form): argument written, awaiting referees.** It reduces the main target to a small finite object.

An *oriented Skolem sequence of order J* is two things:
- pairs (a_i, b_i) with b_i − a_i = i (i = 1..J) that partition {1..2J};
- for each pair a mark L or U, such that the "targets" v_i = b_i (L) or v_i = b_i + i (U) are exactly J+1..2J.

If one exists, then for every M ≥ 1 the following is a growth placement of S(J,2,M) with the centre at 0 (m = J(M+2)):
- the centre is at 0;
- stem i has its hub at a_i (L) or b_i (U), and its first leaf at the other end of the pair;
- its other leaves are at v_i + Jt, t = 1..M−1;
- its mid is at JM + v_i.

Picture: the J pairs are J brackets tiling cells 1..2J. Each hub then deals its residue class of cells upward with step J. The mids are the top J labels.

Proof:
- **(P) Labels.** Cells 1..2J are exactly the pair ends, which are the hubs and first leaves. Because {v_i} = [J+1, 2J], the sets {v_i + Jt} for t = 1..M−1 tile [2J+1, JM+J]. The mids JM + v_i fill [JM+J+1, m].
- **(L) Lengths.** In both orientations v_i − h_i = i. So hub i's leaf lengths are i + Jt for t = 0..M−1; over all i these are 1..JM. The mid–hub lengths are JM+i, which is JM+1..JM+J. The centre–mid lengths are JM+v_i, which is JM+J+1..m.
- **(D) Strict decrease away from the root (README Theorem 7).** Centre–mid JM+v_i is greater than mid–hub JM+i, because v_i > J ≥ i. Every leaf length is at most i+J(M−1) < JM+i. ∎

**Which J have one.** Complete enumeration (`oskolem J`) gives these counts:

| J | 4 | 5 | 8 | 9 | 12 | 13 |
|---|---|---|---|---|---|---|
| count | 1 | 1 | **0** | 3 | 40 | 96 |

For J = 16 and 17 the search found at least one each. Necessity: Skolem sequences exist only for J ≡ 0,1 (mod 4) (classical; Skolem 1957, citation not checked).

There is a stronger necessity statement (argument written). Call a centre-0 placement **layered** if the mids are the top J labels and the leaf lengths are exactly 1..JM. Comparing Σ lengths = Σ labels gives two facts: Σ hubs = J², and the leaves lying below their hub have lengths summing to J(J−1)/4. So layered placements need J ≡ 0,1 (mod 4). That is why J ≡ 2,3 need a different ("hooked") shape.

**2. The translations asked for first.**
- **J = 4 from Theorem K5** (strip the opening, shift labels down by 1):
  - stems (mid, hub; leaves): (4M+8, 7; 8, 12, .., 4M+4), (4M+7, 3; 5, .., 4M+1), (4M+6, 4; 1 and 11, .., 4M+3), (4M+5, 2; 6, .., 4M+2);
  - this is exactly Theorem S with the unique oriented Skolem sequence of order 4: 1:(7,8)L 2:(3,5)L 3:(1,4)U 4:(2,6)L.
- **J = 3 from Theorem K4:**
  - stems: (m, 2; 7, 10, .., 3M+4), (m−1, 4; 5, 8, .., 3M+2), (m−3, 3; 1 and 6, 9, .., 3M), with m = 3M+6;
  - compared with Rule U: the same mid labels {m, m−1, m−3} and the same hub cells {2, 3, 4};
  - but the mids of hubs 3 and 4 are swapped, and the leaves are dealt round-robin mod 3 instead of hubs 4 and 2 alternating with a block on hub 3;
  - it also works at M = 1, where Rule U does not.

**3. The hooked families for J ≡ 2,3 (mod 4).** All have the same top: mids at m..m−(J−2), a leaf at m−(J−1), and the last mid at m−J. Each has a complete written residue argument (status: argument written, awaiting referees).
- **J = 3:** the K4 translation above, every M ≥ 1.
- **J = 6, every M ≥ 1** (m = 6M+12; notation c+6[lo..hi] = {6t+c : lo ≤ t ≤ hi}):
  - (6M+12, 5; 1 ∪ 9+6[1..M−1])
  - (6M+11, 7; 7+6[1..M])
  - (6M+10, 8; 4+6[1..M])
  - (6M+9, 4; 5+6[1..M])
  - (6M+8, 9; 6 ∪ 8+6[1..M−1])
  - (6M+6, 3; 2 ∪ 6+6[1..M−1])
- **J = 7, every M ≥ 1** (m = 7M+14):
  - (7M+14, 10; 6+7[1..M])
  - (7M+13, 11; 12 ∪ 3+7[2..M])
  - (7M+12, 7; 8+7[1..M])
  - (7M+11, 5; 3 ∪ 7+7[1..M−1])
  - (7M+10, 2; 2+7[1..M])
  - (7M+9, 6; 1 ∪ 4+7[2..M])
  - (7M+7, 8; 4 ∪ 5+7[2..M])
- **Argument for J = 7** (the J = 6 one has the same structure):
  - **(P)** Cells 1..12 are listed directly. From 13 upward each residue mod 7 belongs to one hub. Cell 7M+7 is the lowered mid, and 7M+9..7M+14 are the other mids.
  - **(L)** Residue classes of lengths mod 7:
    - r0: 7..7M (hub 2), then 7M+7 and 7M+14 (centre–mid);
    - r1: 1 (hub 11), 8..7M+1 (hub 7), 7M+8 (mid–hub of hub 2);
    - r2: 2 and 9..7M−5 (hub 5), 7M+2 (mid–hub of hub 11), 7M+9;
    - r3: 3..7M−4 (hub 10), 7M+3 (mid–hub of hub 6), 7M+10;
    - r4: 4 and 11..7M−3 (hub 8), 7M+4 (mid–hub of hub 10), 7M+11;
    - r5: 5 and 12..7M−2 (hub 6), 7M+5 (mid–hub of hub 7), 7M+12;
    - r6: 6..7M−8 (hub 11), 7M−1 (mid–hub of hub 8), 7M+6 (mid–hub of hub 5), 7M+13.
  - **(D)** Mid–hub lengths 7M+4, 7M+2, 7M+5, 7M+6, 7M+8, 7M+3, 7M−1 are below their centre–mid lengths 7M+14, .., 7M+9, 7M+7. Each hub's largest leaf is below its mid–hub length; the tightest case is hub 8: max(4, 7M−3) < 7M−1.
  - M = 1 was also checked by hand.
- **J = 8** has no oriented Skolem sequence. A layered placement with two low levels (`layer2 8 2`) works for every M ≥ 2:
  - stem k (k = 1..8) has mid 8M+8+k and hub h_k;
  - its two low leaves are listed in `J8_LOW` in `families.py`;
  - its other leaves are at 8+k+8t, t = 2..M−1;
  - the argument is a finite check of the low part (cells 1..24, lengths 1..16) plus the same residue argument as Theorem S.
  - M = 1 is covered by a search solution, which the checker accepts: (24,8;2) (23,9;1) (22,7;12) (21,10;13) (20,11;4) (19,6;16) (18,14;15) (17,5;3).

**Checks.** `check.py` is independent: it builds the labelled tree from the formula and tests the definition directly (labels a permutation, lengths 1..m once, longest-first growth). Every family passes for M = 1..100 (J = 8 for M = 2..100, plus M = 1 separately). It rejected 489 of 489 random label swaps. Status: Observation (M ≤ 100) on top of the written arguments.

### What is covered, and what is left
- **Covered for all M ≥ 1:** J = 3, 4, 5, 6, 7, 9, 12, 13, 16, 17. J = 8 is covered for M ≥ 2 by formula and M = 1 by search.
- **Through the unit-2 reduction** (opening for K ⇔ centre-0 for J = K−1): growth placements of S(K,2,M) for every M when K ∈ {4, 5, 6, 7, 8, 10, 13, 14, 17, 18}, and K = 9 for M ≥ 2 (M = 1 via the search solution).
- **What breaks a uniform rule in J.** I did not find an infinite family of oriented Skolem sequences. The standard Skolem constructions (n = 4s and 4s+1, checked numerically for n = 8..49) admit no orientation at all, and order 8 has none of any kind. So a uniform rule for J ≡ 0,1 (mod 4) needs either a new infinite family of oriented Skolem sequences or the two-low-level generalisation used for J = 8. Neither is done.
- **The hooked shape (J = 3, 6, 7)** has not been turned into a general combinatorial condition. The obvious analogue to try is the hooked Skolem sequences, which exist exactly for n ≡ 2,3 (mod 4). J = 10, 11 are untested.
- **Dead ends:**
  - "First-leaf flips only" (`layered.py`) finds J = 4 and 5 only.
  - Pure periodic extension from M = 1 finds nothing.
  - `c0res.cpp` (residue-pruned search) was too slow and gave no results.
  - `stemsearch 7 2 2 e0` hit its 3e8-node cap (undecided), while the restricted periodic search found J = 7 at M = 2.

**Novelty:** Theorem S, the oriented-Skolem condition and the hooked families were not found in this repo; not checked against the literature. Skolem sequences are a standard tool for graceful labellings, so a literature check is needed before any novelty claim.

### Files
All in `/home/user/graceful/src/attack2/explore/centre0/`. Nothing is committed; compiled binaries and the .txt run outputs should stay uncommitted.
- `families.py`: every formula above.
- `check.py`: the independent checker. Run `python3 check.py 100`.
- `oskolem.cpp`: `./oskolem J cap` enumerates oriented Skolem sequences; `PRINT=n` prints them. `skolem.py` is the Python version; `stdskolem.py` tests the standard constructions.
- `layer2.cpp`: `./layer2 J B` searches layered placements with B low levels.
- `c0search.cpp`: restricted centre-0 search.
- `c0ext.cpp`: the same search, keeping only solutions that survive 6 periodic band insertions, ranked by regularity. This is where the J = 6 and J = 7 families came from (J = 7: `./c0ext 7 2 7 12 30000000000 15`, about 9 minutes).
- `extend.py`: band insertion, for reading a family off one solution.
- `layered.py`, `c0res.cpp`: the dead ends above.
- Logs: `os9.txt`, `os12.txt`, `os13.txt` (all oriented Skolem sequences of those orders) and `j7m2.txt`.
