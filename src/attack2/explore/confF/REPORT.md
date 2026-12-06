<!-- Helper hand-back, saved verbatim by the coordinator. -->

I couldn't find a uniform construction for every (p,q), but I proved Conjecture F for all odd p ≥ 2q−1 and for even p in two cones. Everything rests on one "folding" picture, and the region q > p+1 is still essentially open. All arguments below are written out in full but have not been refereed, so none of it is **Proved** in the README sense. The harness would not let me write `REPORT.md`, so this message is the report.

Notation: F(p,q) = {±2,…,±2p} ∪ {±1,±3,…,±(2q−1)}, n = p+q. Work is in `src/attack2/explore/confF/`; nothing outside it was edited and nothing was committed.

## What was found

1. **Folding Lemma.** Take a permutation τ of [1,n] and mark each x as D or A. Define ρ on [1,2n] by:
   - ρ(x) = τ(x) if x is D, and ρ(x) = 2n+1−τ(x) if x is A, for x ≤ n;
   - ρ(2n+1−x) = 2n+1−ρ(x).

   Then ρ is a permutation. Its jumps are ±v(x), with v(x) = τ(x)−x for D cells and v(x) = 2n+1−τ(x)−x for A cells.
   - *Proof.* For each y ≤ n, the points x and 2n+1−x (where τ(x) = y) take the values y and 2n+1−y, one each. The jump at 2n+1−x is −(ρ(x)−x). ∎
   - So F(p,q) is a jump multiset whenever some marked τ has |v| values exactly {1,3,…,2q−1} ∪ {2,…,2p}. Call such a τ a *folded design*.
   - Every centrally symmetric ρ arises this way, and gadget2's Lemma 4 is a special case.
   - Picture: in the matrix of τ, a D cell is read by its diagonal and an A cell by its anti-diagonal (2n+1 minus row plus column).
2. **Block Lemma.** Let τ map [u, u+ℓ−1] onto [w, w+ℓ−1].
   - Reversed and marked D, the values are (w−u)+(ℓ−1)−2t for t = 0..ℓ−1.
   - Translated and marked A, the values are 2n+1−(u+w)−2t.
   - Either way the values are an arithmetic progression with step 2. A construction is therefore a short list of blocks whose progressions tile the odds 1..2q−1 and the evens 2..2p.
3. **Theorem 1: F(p,q) holds for every odd p ≥ 2q−1 and every q ≥ 1.** It uses two families:
   - A, with 4 blocks, for 2q−1 ≤ p ≤ 4q−1;
   - B, with 6 blocks, for p ≥ 4q−3.

   Before this, odd p was proved only for p = 2q−1, q ∈ {p, p+1} and q = 1.
4. **Theorem 2: F(p,q) holds for even p ≥ 6q−2, and for even p with 2q ≤ p ≤ (8q−8)/3.** It uses three 6-block families:
   - C for p ≥ 8q−6;
   - D for 6q−2 ≤ p ≤ 8q−8;
   - E for 2q ≤ p ≤ (8q−8)/3.
5. **Still open by written argument.** Together with the earlier cases (p = 0, q ∈ {p, p+1}, p ∈ {2q−2, 2q−1, 2q}, q = 1), two regions remain:
   - (a) p < 2q−1 off those lines. This includes all of q > p+1, where only p = 0 and the single point (2,2) are proved.
   - (b) even p with (8q−8)/3 < p < 6q−2.
6. **Computer-assisted catalogue.** I enumerated every "block type" whose lengths come out as linear formulas in p and q:
   - all of them with at most 6 blocks;
   - about 1–2% of those with 7 blocks, before I stopped the run.

   A greedy subset of 67 families (`catalogue.txt`) covers much more of the grid. Each family is certified by an exact rational check of its tiling equations. That is a computer-checked argument, not one written out for a reader.
7. **Literature.** I read Nordh, "Perfect Skolem sets" (arXiv math/0506155). By his Theorem 15, Conjecture F is the same as saying {2n + j : j ∈ F(p,q)} is a perfect extremal Skolem set. That makes it a special case of his open Conjectures 10 and 8. Families A–E are not in that paper, but I made no wider search, so nothing is claimed as new.

## Theorem 1 tables (odd p)

**Family A.** p = 2k+1 with q−1 ≤ k ≤ 2q−1, n = p+q.

| block | mark | source | target | values |
|---|---|---|---|---|
| A0 | A | [1, k+1] | [2q, 2q+k] | evens [p+1, 2p] |
| A1 | D | [k+2, 2q] | [1, 2q−k−1], reversed | odds [p+2−2q, 2q−1] |
| A2 | D | [2q+1, 2q+k] | [2q−k, 2q−1], reversed | evens [2, p−1] |
| A3 | A | [2q+k+1, n] | same interval (fixed) | odds [1, p−2q] |

- Block lengths are ≥ 0 exactly when q−1 ≤ k ≤ 2q−1; empty blocks are allowed.
- The odds tile [1, 2q−1] and the evens tile [2, 2p].
- Example F(7,3): ρ = 15 14 13 12 2 1 5 4 3 11 10 18 17 16 20 19 9 8 7 6.

**Family B.** p = 2k+1, r = k−2q+2 ≥ 0, so p ≥ 4q−3.

| block | mark | source | target | values |
|---|---|---|---|---|
| B0 | A | [1, 2q−1] | [p−2q+3, p+1] | evens [p+1, p+4q−3] |
| B1 | A | [2q, k+1] (length r) | [1, r] | evens [p+4q−1, 2p] |
| B2 | D | k+2 | r+1 | 2q−1 |
| B3 | D | [k+3, k+2q] | [r+2, k+1], reversed | evens [2, 4q−4] |
| B4 | A | [k+2q+1, p+1] (length r) | [k+2, p−2q+2] | evens [4q−2, p−1] |
| B5 | A | [p+2, n] | fixed | odds [1, 2q−3] |

- Example F(11,2): ρ = 17 16 15 26 25 24 4 6 5 20 19 18 14 13 9 8 7 22 21 23 3 2 1 12 11 10.

A and B overlap, so together they cover every odd p ≥ 2q−1. ∎

## Theorem 2 tables (even p = 2h)

**Family C.** r = h−4q+3 ≥ 0, so p ≥ 8q−6.

| block | mark | source | target | values |
|---|---|---|---|---|
| C0 | D | [1, 2q−1] | [p−2q+3, p+1], reversed (τ(1) = p+1) | evens [p−4q+4, p] |
| C1 | A | [2q, h+2q−1] | [1, h] | evens [p+2, 2p] |
| C2 | D | h+2q | h+1 | 2q−1 |
| C3 | D | [h+2q+1, h+4q−2] | [h+2, h+2q−1], reversed | evens [2, 4q−4] |
| C4 | A | [h+4q−1, p+1] (length r) | [h+2q, p−2q+2] | evens [4q−2, p−4q+2] |
| C5 | A | [p+2, n] | fixed | odds [1, 2q−3] |

**Family D.** 6q−2 ≤ p ≤ 8q−8.

| block | mark | source | target | values |
|---|---|---|---|---|
| D0 | A | [1, h] | [2q, h+2q−1] | evens [p+2, 2p] |
| D1 | D | [h+1, 4q−3] | [1, 4q−h−3], reversed | evens [p−4q+4, 4q−4] |
| D2 | D | [4q−2, 8q−h−5] | [h+2q, 6q−3], reversed | odds [p−6q+5, 2q−1] |
| D3 | D | [8q−h−4, 6q−4] | [6q−2, h+4q−2], reversed | evens [2, p−4q+2] |
| D4 | D | [6q−3, h+4q−2] | [4q−h−2, 2q−1], reversed | evens [4q−2, p] |
| D5 | A | [h+4q−1, n] | fixed | odds [1, p−6q+3] |

**Family E.** 2q ≤ p ≤ (8q−8)/3.

| block | mark | source | target | values |
|---|---|---|---|---|
| E0 | A | [1, 4q−3h−3] | [2q, 6q−3h−4] | evens [5p−8q+8, 2p] |
| E1 | D | [4q−3h−2, 2q−h−1] | [6q−3h−3, 4q−h−2], reversed | evens [4q−2−p, p] |
| E2 | D | [2q−h, 4q−p−3] | [1, 2q−h−2], reversed | evens [2, 4q−4−p] |
| E3 | A | [4q−p−2, p] | [6q−2p−3, 2q−1] | evens [p+2, 5p−8q+6] |
| E4 | D | [p+1, 4q−h−2] | [2q−h−1, 6q−2p−4], reversed | odds [3p−6q+5, 2q−1] |
| E5 | A | [4q−h−1, n] | fixed | odds [1, 3p−6q+3] |

In each table the ranges tile [1, 2q−1] and [2, 2p], and the lengths are ≥ 1 exactly in the stated ranges (≥ 0 for C's boundary blocks). ∎ `symblocks.py` prints all five tables symbolically.

## Program and coverage

`python3 Fproved.py 150` builds and checks every instance of A–E and the earlier cases for p, q ≤ 150. It ran with 0 failures:

| construction | instances | region |
|---|---|---|
| A | 1,481 | odd p, 2q−1 ≤ p ≤ 4q−1 |
| B | 1,444 | odd p ≥ 4q−3 |
| C | 741 | even p ≥ 8q−6 |
| D | 210 | even p, 6q−2 ≤ p ≤ 8q−8 |
| E | 684 | even p, 2q ≤ p ≤ (8q−8)/3 |
| earlier cases | 746 | p = 0; q ∈ {p, p+1}; p ∈ {2q−2, 2q−1, 2q}; q = 1 |

`python3 Fcheck.py 150` adds the catalogue, checks every instance (0 failures) and writes the per-point map `coverage_150.txt`. Of the 22,650 grid points:

| status | points |
|---|---|
| covered by a written argument | 5,009 (4,710 of 11,325 with p ≥ q; 299 of 11,325 with p < q) |
| added by the catalogue | 11,892 |
| open | 5,749 |

The open points split as follows:
- 1,061 with p ≥ q, mostly in the even band of (b) and in odd p between q and 2q;
- 4,688 with p < q, including 2,076 of the 2,325 points with q > 5p.

No family with ≤ 6 blocks reaches q/p > 5.5. The partial 7-block lists add only 20 grid points with q > 5.5p.

## Dead ends (kept)

- **Appending fixed points to raise q.** Appending a fixed A block of length t raises every A value by 2t. This would give F(p,q) ⇒ F(p,q+t) from a "pure" design (A cells carry exactly the odds, D cells exactly the evens). Observation: no pure design exists for p ≤ 3, q ≤ 11 (`pure.py`).
- **Inserting any block at one cut cannot raise q at fixed p** (argument written).
  - The new block must have only odd jumps.
  - Write E_n for the even values on arcs that do not cross the cut and E_c for those that do. Then E_n ∪ (E_c+2t) must equal E_n ∪ E_c, and comparing sums forces E_c = ∅.
  - So the cut would have to separate exactly the odd arcs. No such cut exists for p = 2, q ≤ 8 (`cut.py`).
- **The identity is the only all-A design** (argument written: the sums 2, 4, …, 2n force τ(k) = k by induction). Heuristic consequence: a block family that covers q/p → ∞ must tend to the identity. None of the ≤ 6-block families does.
- **gadget2's Lemma 4 with one translated block on S fails for q > 2p+1** (argument written). Neither crossing cells nor same-side cells can reach the value p.
- **2P_p on the even positions of [1,4p], with an odd-jump permutation on the rest, is impossible.** An odd-jump permutation alternates parity, but that support has 2p more odd points than even ones (`embedP.py` agrees).
- **Few-block designs for q ≫ p are rigid.** Every case tried has a design with 4–8 blocks (`runpq.py`, `l4.py`). But each type pins q to p; for example, the Lemma-4 design of F(5,20) forces q = (7p+5)/2.
- **Families with an extra free length** (`extra.py`): the run was too slow and I stopped it, so this is undecided.
- **Full 7-block enumeration:** estimated over 15 hours, stopped after roughly 1–2% of the target orders.

## Literature: exactly what I opened

- Nordh, arXiv math/0506155, PDF read. Relevant parts:
  - Theorem 15 gives the equivalence with perfect extremal Skolem sets.
  - Conjectures 8 and 10 are open. He reports checking Conjecture 8 by computer for sets of cardinality ≤ 20, which corresponds to p+q ≤ 10 here.
  - For even p, the pairing version asks whether {1,3,…,2q−1} ∪ {2,…,2p} is a perfect Skolem set.
  - He cites Linek (Eur. J. Combin. 22 (2001) 79) for {1,3,…,2n−1} ∪ {2, 2j}; with j = 2 this is our p = 2 case. I did not open Linek.
  - His composition theorems (22, 23, 27) are block swaps and concatenations and do not produce symmetric sets like F.
- Web searches for Skolem-type sequences with odd-plus-even difference sets turned up nothing more specific.

## Target 2

Not reached. The folding and block machinery should carry over to opposite-parity pairs without the mirror, but I did not set up the split equations.

## Files (in `src/attack2/explore/confF/`)

- `Fproved.py`: Theorems 1–2 and the earlier cases, built and checked.
- `Fcheck.py`, `catalogue.txt`, `coverage_150.txt`: catalogue and coverage map.
- `symblocks.py`: prints the tables.
- `fold.py`, `probe.py`, `runpq.py`, `l4.py`: CP-SAT searches.
- `Ftypes.py`, `famlib.py`, `showfam.py`, `typeinfo.py`: type equations and builders.
- `enumtypes.cpp`, `enumdfs.cpp`: the enumerators. Their outputs are `types_K*.txt` and the partial 7-block lists `d7_*.txt`.
- `cover*.py`, `cones*.py`, `greedy*.py`, `select_catalogue.py`: coverage analysis and catalogue selection.
- `pure.py`, `cut.py`, `embedP.py`, `extra.py`: the dead ends.

I deleted large pickles that the scripts can regenerate. An accidental shell glob briefly wrote a 26 GB file inside `confF`; I deleted it.

Sources:
- [Nordh, Perfect Skolem sets (arXiv math/0506155)](https://arxiv.org/abs/math/0506155)
- [Linek, Note concerning an odd Langford sequence (record only, not opened)](https://portal.mardi4nfdi.de/wiki/Publication:1840830)
