# T(a,b,L) with L ≡ 1 (mod 3): three all-sizes families, and where they stop

**Result.** For the open case of T(a,b,L) (L ≡ 1 mod 3, b − a odd or |b − a| ≥ 4), three explicit chain families
built on one core close the cases below for every size. Each comes with a complete bracket count, below.

* **R3.** L ≡ 7 or 13 (mod 15), and L = 1: every a, b. So these residue classes are closed. The smallest open triple
  (1,2,1) is in this family: line `B x A p1 y w y`.
* **R4.** L ≡ 1 (mod 15), L ≥ 16: every T(a,b,L) with a or b even.
* **F1.** Every L ≡ 1 (mod 3), L ≥ 4: with h = (L−1)/3 and d = ⌈h/2⌉, every T(a,b,L) in which a or b is at least d
  and has the parity of d.

Together they build and check **10,092 of the 11,396** open triples with a, b ≤ 30 and L ≤ 40 (`python3 gen.py 30 40`).
They also build and check chains with 314 to 605 dots (`python3 gen.py big`).
Status of R3, R4, F1: argument written, not refereed. Chains checked by `../families/check.py` and
`../peelreplay/replay.py`, as an Observation (bound as above).

**What is not covered.** These are the open triples with L ≡ 4, 10 (mod 15), and L ≡ 1 (mod 15) with d even, in
which neither star is "at least d with the parity of d". The smallest is (2,6,4); the list continues (2,8,4),
(1,5,10), (2,10,4), (4,8,4), (1,7,10) (`python3 coverage.py 30 40`). These are not cases without chains. Search finds
chains for every open triple tried (step 1 below). What is missing is a rule. Every variant tried for the other
parity of a kept a ≡ d. One structural limit is now known: the reduction behind all three families (end with B on
an end slot, then add the y's free) cannot cover everything. **T(3,0,13) and T(5,0,25) have no chain whose final
line has B on an end slot.** This was checked twice, by `csearch.cpp` and by the independent `endcheck.py` (section 5).

Attribution: the families, the reduction and the negatives were found in this session by search plus hand
derivation. They use the end-insert step of caterpillar chains (T6a, `tools/meet/PROOFS.md`) and the zigzag core of
`../families/WRITEUP.md` §2–3. T(a,b,L) itself was not searched in the literature here, so no novelty is claimed.

## 1. Find (step 1)

Free search (`csearch.cpp`, a copy of `../families/chainsearch.cpp` with one switch: `ENDB=1` demands B on an end of
the final line) finds a chain within seconds for every open triple tried. These include (1,2,1), (1,2,4), (2,3,4),
(1,4,4), (1,2,7), (2,3,7), (3,4,7), (2,7,7), (1,2,10), (4,5,10), (3,8,10), (5,6,13), (1,10,13), (6,7,16),
(8,13,19), (12,17,22), (10,15,25), (9,22,19) and (25,30,46), which has 104 dots. It did not finish (20,31,49) within
60 s. No triple was found without a chain.

**Reduction seen in the data.** If a chain for T(a,c,L) ends with B on an end slot, every further y is an end insert
on B (new top dot joined to slot 0, a new longest bracket; T6a). So one such chain gives T(a,b,L) for every b ≥ c.
All three families below are of this kind. Because the A and B names can be swapped, a family that builds the x side
for some a, with any number of y's, covers T(a,b,L) and T(b,a,L) for every b.

## 2. The core C1(M) and the bracket bookkeeping

C1(M) is the line `B A p1 p3 p5 … p4 p2 w` on n0 = M+3 dots, slots 0..T with T = M+2. B is on 0, A on 1 and w on T.
The path q_0 = w, q_i = p_i is in zigzag order: q_i with i odd sits on slot 2 + (i−1)/2, and with i even on slot
T − i/2. It is built by end inserts: the path from its far end, then A on slot 0, then B on slot 0. Brackets:
B–w = T, A–w = T−1, and e_i = q_i q_{i+1} has length T−2−i (i = 0..M−1). That is 1..T once each.

*Gaps.* "Gap g" is the place just before core slot g. Take a **left gap** g, with 2 ≤ g ≤ 2+⌈M/2⌉ and 2g−5 ≤ M−1.
It is crossed by B–w, A–w and the e_i whose odd end (index 2⌊i/2⌋+1, slot 2+⌊i/2⌋) is left of g, that is
i ≤ 2g−5. These are exactly the **2g−2 longest** brackets. A **right gap** c = T−j (j ≤ ⌊M/2⌋, c ≥ 2+⌈M/2⌉) is
crossed by B–w, A–w and e_0..e_{2j}: the **2j+3 longest**.

*Two blocks.* Put a block of t leaves at each of two such gaps, crossed by the k_1 < k_2 longest brackets. Then the
k_1 longest core brackets grow by 2t, the next k_2 − k_1 grow by t, and the rest keep lengths 1..T−k_2. The line has
n0 + 2t dots. So it is graceful iff the two blocks supply exactly the two missing intervals
[T−k_2+1, T−k_2+t] and [T−k_1+t+1, T−k_1+2t]. A block of leaves on hub slot h is contiguous, so its lengths are t
consecutive numbers. The start of that run depends on t only if the other block lies between the hub and this block.

## 3. The families and their arguments

**R3, L ≡ 7 (mod 15).** Core C1(L). Put the y-block (hub B, slot 0) at left gap s = (L+8)/5 and the x-block (hub A,
slot 1) at right gap c = T−j with j = 2s−4. Each two-leaf step adds one x and one y. The crossing counts are
k_y = 2s−2 and k_x = 2j+3 = 4s−5, which is larger. The y's sit on slots s..s+t−1 and have lengths s..s+t−1. These
equal the first interval because 5s = T+6 = L+8. The x's sit on slots c+t..c+2t−1 (the y-block is left of them),
with lengths c+t−1..c+2t−2. These equal the second interval because c = T−2s+4. Range: s ≥ 2,
j = (2L−4)/5 ≤ ⌊L/2⌋, and c = (3L+14)/5 ≥ 2+⌈L/2⌉ for every L ≥ 7. So both gaps are where section 2 says.

**R3, L ≡ 13 (mod 15).** Swap the roles: the x-block is at left gap s = (L+7)/5 (lengths s−1.., equal to T−4s+4
because 5s = L+7), and the y-block at right gap c = T−(2s−3) (lengths c+t.., equal to T−2s+3+t). Range:
j = (2L−1)/5 ≤ ⌊L/2⌋ and c = (3L+11)/5 ≥ 2+⌈L/2⌉.

**R3, L = 1.** The line `B x^t A p1 y^t w` has B–w = 2t+3, A–w = t+2, p1–w = t+1, A–x 1..t and B–y t+3..2t+2.

In all R3 cases, after the a two-leaf steps B is still on slot 0, so the remaining b − a y's (a ≤ b) are end
inserts. Swapping the names gives a > b.

**R4, L ≡ 1 (mod 15), L ≥ 16.** Core C1(L). Two x-blocks, at left gap s = (L+9)/5 and at right gap c = T−(2s−4).
Each step is a two-leaf step putting one x in each block. Left block: lengths s−1.. = T−4s+6 (5s = L+9). Right
block: slots c+t.., lengths c+t−1 = T−2s+3+t. Range: c = (3L+12)/5 ≥ 2+⌈L/2⌉. This gives every even a, then any
number of y's on the top slot.

**F1, every L ≡ 1 (mod 3), L ≥ 4.** Take h = (L−1)/3 and core C1(L−1), so M = 3h, T = 3h+2 and n0 = 3h+3. The
gap s = h+2 is a left gap crossed by the 2h+2 longest brackets, lengths h+1..3h+2. The chain:
1. x's one at a time into gap s (d of them). With t of them the lengths are: uncrossed 1..h; x–A, with A on
   slot 1, h+1..h+t; crossed h+1+t..3h+2+t. Graceful.
2. p_L into gap s, left of the x's (word p_L x^d).
3. Two-leaf steps, each putting one x immediately left of the word and one immediately right of it. The word is
   x^u p_L x^(u+d) after u steps.
4. The b y's on the top slot (B is on slot 0).

*Bracket count for the word x^u p_L x^v at gap s.* Uncrossed: 1..h. Left x's: h+1..h+u. Right x's: h+u+2..h+u+v+1.
Crossed: h+u+v+2..3h+u+v+3. The one missing length is h+u+1, and p_L must supply it. Its parent p_{L−1} = q_{3h}
sits on core slot π = 2+(3h−1)/2 (h odd) or π = 3h/2+2 (h even). In both cases π ≥ s, so p_{L−1} is right of the
word and moves to π+u+v+1. The bracket is π+u+v+1−(s+u) = π+v−h−1. It equals h+u+1 iff v−u = 2h+2−π. That is
(h+1)/2 for h odd and h/2 for h even, which is **d = ⌈h/2⌉** either way. So the word x^u p_L x^(u+d) gives a
graceful line for every u ≥ 0, and a = 2u+d. Steps 1–4 are legal single or two-leaf inserts, each new dot a leaf on
an old vertex (A, p_{L−1}, B).

**How they were found.** For R3 and R4, exhaustive two-block search on C1(L) (`explore/catcore.py`,
`explore/blocks.py`) gave the exact residue list 1, 7, 13, 22, 28, 37, 43, 52, 58 among L ≤ 61 for x/y blocks.
This is L ≡ 7, 13 (mod 15) plus L = 1. The two-block count of section 2 then predicted the classes before they were
read off, including the x/x class L ≡ 1 (mod 15) (`explore/recipes2.py 19 1,4,…,31`). For F1, free chains for
T(a,0,10) showed the line C1(L−1) + x-block + p_L. A scan of where p_L fits (`explore/lastp.py`) gave exactly one
slot when a ≡ d (mod 2) and a ≥ d, and none otherwise, for every L ≡ 1 (mod 3) up to 25 and a ≤ 12. The hand count
above explains it.

## 4. Mining: what the chains have in common, and the dead ends for the rest

* **Period.** Two equal blocks on the zigzag core always lead to a condition 5s = n0 + const, which gives period 15
  in L, not 3. A single x-block with p_L inside leads to period 2 in a (parity of a ≡ ⌈(L−1)/6⌉). No period in b − a
  appeared: the y's are free once B is on an end.
* **Common shape of found chains.** B and A on adjacent end slots (or mirrored), w on the other end, the path in
  zigzag, and the x's in one or two blocks inside the zigzag. The last path dot is either in the zigzag or inside
  the x-block.
* **Other parity of a (dead ends, all exhaustive within the stated shape).**
  - C1′ (A on slot 0, B on slot 1) takes a lone x-block at gap (L+5)/3 for every L, but B is then not on an end.
    After the x-block, neither y/y nor x/y nor interleaved blocks grow, for L = 4, 10, 19, 25 and a ≤ 6
    (`explore/c1p.py`).
  - Any base reached from C1(L−k), k ≤ 3, by single and two-leaf steps of path dots and up to d+2 x's (the B-end
    bases) admits x/x growth only for x-counts ≡ d, at L = 13, 22, 25. At L = 19 the other parity occurs through a
    D(p_18, x) base (`explore/bases2.py`). That D(p_{L−1}, x) shape gives the other parity only at L = 16, 19
    (`explore/fam2.py`).
  - F1 line plus an x/y block pair, plus x/x elsewhere, plus a y inside the word: growth only in the d-parity
    (`explore/f1xy.py`, `explore/yword.py`, `explore/xyfam.py`, `explore/ymix.py`).
  - A second x-block at another gap next to the word: one growing family at L = 22 (sizes (3,2,0), (5,3,1),
    (7,4,2)), but its intermediate lines are not graceful, so it is not a chain (`explore/twogap.py`).
  - C1(L−2) with both missing path dots inside the x-block: no growth (`explore/word2.py`).
* **Exact data (csearch, ENDB=1).** Least c with a chain for T(a,c,L) ending with B on an end slot, for a = 1..7:
  c = 0 throughout at L = 4 and L = 10. At L = 13: c = 1 for a = 1 and 3, and c = 0 for a = 2, 4, 5, 6, 7. At L = 25:
  c = 1 suffices for a = 1 (c = 0 not run), c = 4 for a = 3 (none for c = 1, 2, 3), and c = 2 for a = 5 (none for c = 1). So a chain ending
  with B on an end always existed with c ≤ a+1 in this data. That would suffice for every open triple, but no rule
  for it was found.

## 5. Negative results (exact)

The final line of T(a,c,L) can **not** have B on an end slot, over all chains of single and two-leaf inserts from
one edge, for: (3,0,13), (5,0,25), (7,0,25), (3,1,25), (3,2,25), (3,3,25), (5,1,25)
(`ENDB=1 ./cs a c L 1 1`, exhaustive DFS with a dead-state memo).
(3,0,13) and (5,0,25) were confirmed by `endcheck.py`, an independent breadth-first enumeration of all reachable
lines, sharing no code with `csearch.cpp`. Positive controls (1,1,4), (2,0,10) and (1,0,7) report True.
Consequence: a chain of the R3/R4/F1 kind (all y's added free at the end) does not exist for T(3,b,13) with
b = 0, or for T(3,b,25) with b ≤ 3; any rule for those cases must place some y's before the end.

## Files

| File | What |
|---|---|
| `gen.py` | R3, R4, F1 chains; checks every covered open triple (`python3 gen.py 30 40`, `python3 gen.py big`); writes `gen.chain` for `replay.py` |
| `coverage.py` | covered and uncovered open triples per L (`python3 coverage.py 30 40`) |
| `csearch.cpp` | free chain search, `ENDB=1` for B on an end (`g++ -O2 -o cs csearch.cpp; ENDB=1 ./cs a b L K seed [maxD [CORE]]`) |
| `endcheck.py` | independent exhaustive check of "chain ending with B on an end" (`python3 endcheck.py 3 0 13`) |
| `explore/` | scans behind sections 3–4 (`blocks.py`, `catcore.py`, `recipes2.py`, `lastp.py`, `lastpD.py`, `bases2.py`, `fam2.py`, `c1p.py`, `f1xy.py`, `yword.py`, `xyfam.py`, `ymix.py`, `twogap.py`, `word2.py`; run from inside `explore/`) |

Replay: `python3 gen.py 30 40 && python3 ../peelreplay/replay.py < gen.chain` (7 chains, 7 to 51 dots). Generated
`.chain` files and binaries are not committed.
