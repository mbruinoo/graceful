<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee verdicts on `src/attack2/explore/confF/REPORT.md`

The Folding Lemma, the Block Lemma and both theorems hold up: I found no gap. Families D and E also work on a slightly larger range than stated, so Theorem 2 can be strengthened. Both "argument written" dead ends need fixing: the cut claim has a real gap and is false for p = 0, and the all-A argument leaves out the step that forces p = 0.

| claim | verdict |
|---|---|
| Folding Lemma | **no gap found** |
| "every centrally symmetric ρ arises this way" | **true, but no argument is written.** Suggested sentence: put τ(x) = min(ρ(x), 2n+1−ρ(x)) and mark x as D iff ρ(x) ≤ n. τ is injective, because τ(x) = τ(x′) means ρ(x) = ρ(x′) or ρ(x) = ρ(2n+1−x′), and the second is impossible for x, x′ ≤ n. So folding is a bijection between the 2ⁿn! marked τ and the 2ⁿn! centrally symmetric ρ. |
| Block Lemma | **no gap found.** The table "values" are \|v\|. Blocks A1, A2, B2, B3, C2, C3, D1, D4, E2 and E4 have all-negative signed values, which is harmless because jumps come as ±v. One step is unstated: no block's signed values cross 0. It holds in every family, because each odd/even tiling chain starts at 1 or 2 and increases. Suggested wording: "values means \|v\|; in every block all v have the same sign." |
| Theorem 1 (Families A, B) | **no gap found** |
| Theorem 2 (Families C, D, E) | **no gap found** for the stated ranges; the families reach further (below). |
| Dead end "Inserting any block at one cut cannot raise q at fixed p" | **gap.** True for p ≥ 1, but the written argument stops short; false for p = 0. |
| Dead end "The identity is the only all-A design" | **repair needed.** True, but the argument omits the step that forces p = 0. |

### Theorem 1
Checked symbolically in k and q:
- **(i)–(ii):** sources and targets each partition [1,n], and every target has its source's length.
- **(iii):** the Block Lemma values equal the table ranges, with the stated parity. The odds tile [1, 2q−1] and the evens tile [2, 2p].
- **(iv):**
  - A's lengths are (k+1, 2q−k−1, k, k+1−q).
  - B's lengths are (2q−1, r, 1, 2q−2, r, q−1).
  - All are ≥ 0 exactly on the stated ranges; I compared this for every k with q ≤ 300.
  - Empty blocks cause no trouble: an empty range has hi = lo−2, so the chain still closes.
- **(v):** A ∪ B is exactly the odd p ≥ 2q−1.
  - q = 1: A gives p = 1, 3; B gives every odd p ≥ 1.
  - q = 2: A gives p = 3, 5, 7; B gives p ≥ 5.
  - q = 3: A gives p = 5 to 11; B gives p ≥ 9.

### Theorem 2
- **(i)–(iii)** hold symbolically for C, D and E.
- **(iv):** the report says lengths are ≥ 1 exactly on the stated D and E ranges. That is correct, but both families stay valid with empty blocks over a wider range:
  - **D** has all lengths ≥ 0 exactly for **6q−4 ≤ p ≤ 8q−6**. At p = 6q−4, D5 is empty and D2 gives the odds [1, 2q−1]. At p = 8q−6, D1 is empty.
  - **E** has all lengths ≥ 0 exactly for **2q ≤ p ≤ 2⌊(4q−3)/3⌋**. This adds p = (8q−6)/3 when 3 divides q; there E0 is empty.
  - **C** at q = 1 also covers p = 2, which is outside Theorem 2's statement (it is already a q = 1 case).
- **(v):** C ∪ D is exactly the even p ≥ 6q−2, and E is exactly 2q ≤ p ≤ (8q−8)/3.
  - q = 1: C gives p ≥ 2; D and E are empty.
  - q = 2: C gives p ≥ 10; D and E are empty.
  - q = 3: C gives p ≥ 18 and D gives p = 16; E is empty. E first appears at (8,4).
- **Optional strengthening:** "even p ≥ 6q−4; even p with 2q ≤ p ≤ (8q−6)/3". Leaving out q = 1 and p = 2q, this adds p = 6q−4 for q ≥ 2 ((8,2), (14,3), …) and (8q−6)/3 for q ≥ 6 divisible by 3 ((14,6), (22,9), …). That is 78 new points for q ≤ 60, all inside the open band (b).

### Dead end: inserting a block at one cut
I used the model in `cut.py`'s docstring: insert an interval of length L at cut m, map it onto itself, and keep every other arc.
- **What the written argument shows:** the inserted block has only odd jumps, and no even arc crosses the cut (E_c = ∅). That is a necessary condition only.
- **Where it stops:** the step to "cannot" is not argued. It rests on `cut.py` (p = 2, q ≤ 8), and `cut.py` tests a stronger condition, "the crossing arcs are exactly the odd ones", which the argument never derives.
- **Smallest counterexample, p = 0, q = 1:** ρ = 21 with the cut after 1; inserting a reversed pair gives 4321, which realises F(0,2). The same works for the reversal of [1, 2q] for every q.
- **Repair for p ≥ 1** (my argument; it needs a second referee before it counts as Proved):
  1. Write L = 2t and let c be the number of crossing odd arcs. Comparing the sums of \|odd values\| gives 2(q+t)² = 2q² + 2tc + S_β. The footrule bound gives S_β ≤ L²/2 = 2t², so c ≥ 2q: every odd arc crosses.
  2. By induction, the arcs ±(2j−1) run between m−j+1 and m+j. So the odd arcs form the reversal of [m−q+1, m+q].
  3. The even arcs then form parity-preserving permutations of [1, m−q] and [m+q+1, D], of lengths a + b = 2p, with \|jumps\| 2, …, 2p each twice. Split each by parity of position and halve the jumps. The halved displacement must total p(p+1). The footrule bound caps it at (a²+b²+[a odd]+[b odd])/4 ≤ p² < p(p+1). Contradiction.
- **Suggested wording:** "For p ≥ 1, inserting a block at one cut never turns a realisation of F(p,q) into one of F(p,q′) with q′ > q (argument written); for p = 0 it does."

### Dead end: all-A designs
- **The gap:** the argument starts from "the sums 2, 4, …, 2n", which holds only when p = 0, and nothing shows p must be 0.
- **Missing step:** in an all-A design every v ≥ 1, and Σv = n(2n+1) − n(n+1) = n². The values of F(p,q) sum to q² + p(p+1) = n² + p(1−2q). Equality forces p = 0, and then the existing induction applies.
- **Suggested wording:** "The only all-A design is the identity, and it realises F(0,n) (argument written: Σv = n² forces p = 0; then the sums 2, 4, …, 2n force τ(k) = k by induction)."

### What my code checked
I transcribed the tables myself and wrote my own Folding-Lemma builder; I did not use the helper's code.

| script | what it checks | result |
|---|---|---|
| `symcheck.py` | (i)–(iii) in sympy; (iv) against every s with q ≤ 300 | All pass. Stated range = lengths ≥ 0 for A, B, C; = lengths ≥ 1 for D, E. |
| `buildcheck.py 200` | Builds ρ and compares the exact jump multiset with F(p,q) for all p, q ≤ 200 | A 2600, B 2550, C 1300, D 384, E 1225 instances, plus 58 extended-range D and 25 extended-range E; **0 failures**. Theorem 1 (5050 points) and Theorem 2 (2908 points) fully covered. |
| `buildcheck.py 150` | Same check at p, q ≤ 150 | A 1481, B 1444, C 741, D 210, E 684 — exactly the helper's counts. |
| `examples.py` | The report's worked examples | F(7,3) and F(11,2) reproduced exactly. |
| `foldbrute.py` | Folding Lemma | All 50,362 marked τ with n ≤ 6: 0 failures. |
| `foldbrute.py` | The converse | All permutations of [1,2n], n ≤ 5: every centrally symmetric one (2, 8, 48, 384, 3840) is in the image. |
| `foldbrute.py` | Block Lemma | 540 (n, u, w, ℓ) cases: 0 failures. |
| `foldbrute.py` | All-A designs | n ≤ 9: only the identity, always with p = 0. |
| `cutsearch.py` | Every realisation, every cut, insertions of length 2 and 4 | p = 0: succeeds. p = 1 (q ≤ 6), p = 2 (q ≤ 5), p = 3 (q ≤ 3): 0 successes. |
| `oddcut.py 12` | Cuts crossed by exactly the odd arcs | One for each p = 0 case, none for p ≥ 1. |

I stopped the `cutsearch` run at p = 3, q = 4 (D = 14) because it was taking long; the cases above are all complete, and `cutsearch.out` ends at p = 3, q = 3. Writing `REPORT.md` was refused ("subagents should return findings as text"), so this message is the report. Nothing outside the new folder was edited and nothing was committed.

Files are in /home/user/graceful/src/attack2/referee_confF_MM/:
- families.py
- symcheck.py
- buildcheck.py
- examples.py
- foldbrute.py
- cutsearch.py
- oddcut.py
- symcheck.out
- buildcheck.out
- foldbrute.out
- cutsearch.out
