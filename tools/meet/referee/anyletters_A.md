# Referee A on Statement T: lobsters with any letters, both spine ends on chosen places (26 Dec 2026)

**Verdict: stands with repairs.** Every way a word of class K can begin and end, with every pair of T, has a block or a cut whose rest is a shorter word of class K with a pair in T that parity allows. My programs, written before I opened the writer's code, find this with no exception, and they find the base (19 to 37 nodes) with no pair open. No counterexample. The repairs are to wording: §3 "Why 46 is enough" leaves out two reasons, and §2 one. By the house rule T is not **Proved** yet: reader B still has to write the clean proof.

Under review: [`ANYLETTERS.md`](../../../src/lobster/ANYLETTERS.md). Programs: [`work_anyletters_A/`](work_anyletters_A/); they share no code with the writer's.

| Part | Verdict |
|---|---|
| Tools 1 and 2 (block, cut) | **NO GAP FOUND** |
| Reduction to p ≤ 4 from the bottom | **NO GAP FOUND** |
| Step without parity, 28 inner and 260 far pairs | reproduced: 0 failing ways |
| Promised places exist, and are different | true; the reason for "different" is missing (repair 1) |
| Parity: rule, shape of bound words, sweep to 46 nodes | reproduced; same 259 bound rests, 0 failures |
| "Why 46 is enough" | true; two reasons missing (repairs 2, 3) |
| Base 19 to 37 nodes | reproduced: see §3 |

## 1. Lines to repair

1. **§2, "A pair asked from the rest must exist there."** The text shows that places up to 5 exist. If both ends of the rest are on one side, the two places must also be *different*. Add: "and a pair with two equal places on one side is not used". Both programs do this. (In the place q − G ≥ 5 against d ≤ 4 it is automatic.) The smallest side is right: 6 nodes, and 7 if a spine end is on it, by my own count.
2. **§3, "each rest is still of the same shape".** It must be said that the first 3 and last 3 letters of *every* rest used stay the same, since only they carry known places. Reason: let M' have at least 47 nodes. Its two irregular ends have at most 9 nodes each. Another tool takes at most 19 nodes in all, so at least 47 − 9 − 19 = 19 nodes of the regular stretch (all 1, or 2 0 2 0 …) are in its rest M″. Take 8 nodes out there: at least 11 are left, which is at least 5 letters. So the first and last 3 letters of M″ stay as they are, whether the stretch begins inside them or not. (The bound "from either end it reads fewer than 20 nodes" alone does not give this.)
3. **§3, "with q − 4 in the shorter word otherwise".** Say why the tool found for the shorter word is then a cut: the blocks used put the end on a place at most 11, and here q − 4 is at least 13: the shorter word has a bound part of at least 39 nodes, whose sides have at least 18 nodes each (my count), and q is at most one below its top or higher. A block found for q − 4 would not serve q.
4. **§3, "takes at most 20 nodes".** It is 19 (cuts to 19, blocks to 19).
5. **Opening, "TAILS.md had this (with within 2) only for tails".** Not quite: the tail theorem (README §43) also promises (0, 4), which T leaves out. So T does not contain it. Everywhere else in the overlap the two promise the same, with the same parity rule.

## 2. The step

| What | Program | Result |
|---|---|---|
| all blocks to 16 nodes, by complete search | `blocksA` | 171,206 pairs of ends; 235,007,322 labellings; no search cut short |
| step without parity | `stepA` | inner: 0 of 28 pairs fail with blocks to 16. Far: 9 of 260 need larger blocks; **119 blocks** of 17 to 19 nodes settle them (the writer keeps 530). 1,193,971 branches closed, 0 failing |
| shape of bound words | `parityA` | all words of 15 to 25 nodes: 115 bound, none of another shape |
| parity sweep, bound rests of 19 to 46 nodes | `parityA` | 259 rests; 523,250,583 questions; 62,704 pairs excluded themselves; 1,708 settled only by a block of 17 to 19; **0 failures** |
| the same at 47 to 56 nodes (not needed) | `parityA` | 98 more rests, 275,214,819 questions, 0 failures |

The pairs in the write-up that need larger blocks, and mine, are in the far part only. The parity sweep also covers the words settled by my 119 larger blocks when *their* rest is bound.

**Why the exhaustion is complete.** Tools in the step use at most 19 nodes from each end. From 38 nodes on the two readings cannot overlap (for the inner pairs, blocks to 16 nodes and n ≥ 35 do), and the rest has at least 19 nodes. It is shorter than w and lies in T, so the induction is well founded.

**Shape of bound words, by hand.** Known nodes lie in the first and last 3 letters. In between, a 1 puts an odd node on each side, so no unknown two-node may exist: only 1s. Without 1s: 0 on side c is a two-node on c; 2 on side c is a two-node on the other side and odd nodes on c. Two equal neighbours 0 0 or 2 2 give both sides a two-node, so no 2 may occur; then only 0s are left, and 0 0 0 is not allowed. So 0 and 2 alternate. This needs at least 3 letters in the middle, true from 25 nodes on; the smaller sizes are listed above.

**The parity rule** is the one of [`lobster_tails_26dec.md`](../../../notes/proofs/lobster_tails_26dec.md) §2, written for both sides. Excluded pairs are impossible: complete search of all 812 excluded pairs at 4 to 14 nodes, none met; and in my tables to 25 nodes no excluded pair was ever met.

## 3. The base

| Nodes | Program | Result |
|---|---|---|
| 19 to 25 | `tabA`, own tables | 83,466,258 pairs of T asked (words up to reversal), 1,424 excluded, **none impossible, none open** |
| 26 to 34 | `baseA` | every word, every pair with p ≤ 4 (inner pairs too): none open |
| 35, 36 | `baseA` | far pairs (inner ones are in the step): none open. Excluded: 106 and 114, as in the write-up |
| 37 | `baseA` | 449,330,785 words, 249 pairs excluded, as in the write-up; 9,484 pairs needed a search; **none impossible, none open** |

At 2 to 16 nodes my tables and the writer's agree entry by entry; at 17 to 19 mine hold no entry that is missing in the writer's.

**19 is the right start.** At 18 nodes T fails: 0 0 2 0 0 1 2 2 2 with (0, 6) is impossible and not excluded.

## 4. Hunting for a counterexample

* `buildA` takes a long word apart by the two tools and tests the whole labelling from the definition. Words: long runs of 1, 2 0, 0 0 1, 0 0 1 2, 1 2 0 and others between awkward ends, mixtures of runs, random words. **35,294 labellings** at 38 to 78 nodes (273 words), every one built, none wrong; 1,296 pairs excluded.
* A plain search on the whole word at 38 to 60 nodes, without the tools, is too weak to say anything: 9 found, 10 given up in 70 seconds.
* The family of Brinkmann et al. with 1 to 11 legs: for odd numbers of legs *every* pair is excluded, for even numbers none. T promises nothing false there.
* 0 0 1 0 0 2 0 2 0 2 0 2 0 with (0, 4): impossible, as the write-up says.

## 5. Own lead: both ends away from the extremes

**Dead end as it stands.** I asked whether blocks alone, of at most 16 nodes, settle pairs with p on 5 to 9 and q on 5 to 11 (65 pairs, rests in T, free of parity). **None of the 65 closes.** For (5, 5) on different sides 573 branches close before the first failure, at 0 1 0 1 0 1 0 1 0 0 1 … 0 0 1 0 1 0 1 0 1 0 1. From (5, 9) on not one does: with 0 0 1 0 0 1 … at both ends a block of 16 nodes cannot reach so high. This says that the method needs larger blocks, not that such pairs are impossible. Larger blocks with (5, 5) would be the first thing to try. (`blocks5A`, then `OFF=5 stepA`; it stops each pair at its first failure.)

## 6. Not checked

* `larger_free.lst` and `larger_parity.lst`: not tested by me. The programs `witness.cpp`, `special.cpp`, `recheck.cpp`: not run. My argument uses none of these.
* `core.cpp`, `far.cpp`, `base.cpp`, `brute.cpp`, `parity.cpp`: read after mine were written, not run. I saw no error in them.
* The table of `sides.py` was replaced by my own count, to 40 nodes; for longer words a side only grows.
* Which pairs (0, 1) to (0, 3) fail (§1, "sharp"), and the literature (§7).
* Existence as such: nothing here goes beyond what the write-up credits.

## 7. How to run

```sh
cd tools/meet/referee/work_anyletters_A; for f in blocksA stepA parityA tabA baseA buildA exclA blocks5A; do g++ -O3 -march=native -pthread -o $f $f.cpp; done
./blocksA 16 B16                                  # 11 min on 4 cores, 50 MB
./stepA B16 19 16 38; ./stepA B16 19 19 38 bigA.lst   # under 1 s each: without and with larger blocks
./tabA 25 T25 B16                                 # 90 s, 114 MB
TAB=T25 BIGL=bigA.lst ./parityA B16 19 46 25      # about 6 min
for n in $(seq 26 37); do ./baseA T25 $n B16; done    # seconds to 25 min each
./buildA 38 60 25 1 60; ./buildA 38 60 25 7 90; ./buildA 60 78 25 9 40; UNI=1 ./buildA 38 60 25 11 130; ./exclA 14
OFF=5 ./stepA B5 16 16 35                         # own lead, after ./blocks5A 16 B5
```
