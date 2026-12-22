# Referee report slot_A: any slot, and the hubs built from it (22 Dec 2026)

**Result.** Theorem 1 of [`src/hub/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/WRITEUP.md) holds, and so do its three consequences: hubs with four arms, hubs with five arms, and trees grown by hanging big arms.
The finite check does give all sizes; four sentences that the proof needs were missing and are written out in §2. The exact middle slot is excluded correctly in every consequence.
Nothing the theorem or a consequence uses is false. One general sentence of the hanging rule is a **GAP** as worded (arms that start with a leafy node). One remark is too pessimistic: **six equal arms can be done** when every even node carries 2 leaves and the spine is odd (from 79 nodes on, §5).

Own code, from the definitions only, in [`work_slot_A`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A). I did not read slot_B.

| # | claim | verdict |
|---|---|---|
| 1 | Three moves: ring lemma, inside out, chip (§3) | NO GAP FOUND |
| 2 | Turning so that 2t < l − 1; then R ≥ T | NO GAP FOUND |
| 3 | The step table (T′, R′ for both kinds of first node) | NO GAP FOUND; "R" must count the letter's own leaves as in §1 below |
| 4 | "Finitely many cases": from the finite check to every length | GAP REPAIRED (§2: four missing sentences) |
| 5 | [`step.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/step.cpp): a cut always exists, except T + R ≤ 22 (x bare), ≤ 18 (x leafy) | NO GAP FOUND: read line by line, and my own program gives the same bounds |
| 6 | [`base.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/base.cpp) covers what the step leaves; 15 words, 18 lines in `more2.txt` | NO GAP FOUND: all 10.5 million words rebuilt with explicit lines |
| 7 | The six true exceptions `0002`, `00010`, `00020`, `01020`, `00010000`, `00020000` | NO GAP FOUND: exact search, exactly these and exactly two slots each |
| 8 | **Theorem 1** | **NO GAP FOUND** with row 4 repaired |
| 9 | Hanging rule, arm that is not the last | NO GAP FOUND, for both kinds of arm |
| 10 | Hanging rule, last arm: "d ≤ o + c − 1 is enough" | GAP if c > o, which needs an arm starting with a leafy node. GAP REPAIRED (§3). Not used in that case |
| 11 | **Corollary 2, four arms** | NO GAP FOUND |
| 12 | General condition for k arms | NO GAP FOUND, for arms that start with a bare node |
| 13 | **Five arms** | NO GAP FOUND; the hub has at most 2 leaves here too (not said) |
| 14 | **Corollary 3, growing trees** | NO GAP FOUND; "hang" means: join the arm's first spine node to the chosen node |
| 15 | "Where it stops: six equal arms" (§1 item 6, "The limit" in §3) | **FALSE** as a statement about all six equal arms: a counterexample has 79 nodes, the smallest of its family (§5) |

Not refereed: §4, §5, §6 of the write-up. No literature search was made here.

## 0. What is proved, exactly

*Half-comb:* a spine x1 … xk in which every second node is bare and each of the others has 0, 1 or 2 leaves. o = nodes in the colour of x1, c = the rest.

**Theorem 1 (computer-assisted).** A half-comb of n ≥ 11 nodes in all has, for every slot t = 0 … o − 1 with 2t ≠ o − 1, a throat line with x1 on slot t of its side. For n ≤ 10 the same holds except for the six words above.

**Corollary 2.** Hub v with 0, 1 or 2 leaves and exactly four arms. Each arm has at least 10 spine nodes and at least 6 leaves; nodes at odd distance from v are bare, nodes at even distance have 0, 1 or 2 leaves. Such a tree is graceful. **Smallest: 65 nodes** (v bare, each arm 10 spine nodes and 6 leaves).

**Five arms.** The same with five arms, each with at least 7 more leaves than nodes at even distance. **Smallest: 141 nodes** (v bare, each arm 14 spine nodes and 14 leaves).

**Corollary 3.** Start: any half-comb with N ≥ 2 nodes. Step: join the first spine node of a half-comb with at least 8N nodes (either kind) to any node; N is the present size. Every tree so obtained is graceful and has a throat line. **Smallest with one step: 18 nodes**; first above 35 nodes, where trees are no longer covered by Fang's computer check: 36 (N = 4, arm of 32); smallest with two steps: 162.

**General condition, k arms starting with a bare node** (each at least 11 nodes, in the order they are hung): c₁ > k, k + 2 + c₂ + … + c_{j−1} ≤ o_j for 1 < j < k, and k + 2 + c₂ + … + c_{k−1} ≤ o_k + c_k. This is stronger than the two named corollaries. Smallest trees (all arm sizes to 60 nodes, [`small.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A/small.py)):

| k | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| nodes | 23 | 34 | 47 | 71 | 115 | 168 |

**Not proved:** the middle slot; 3 or more leaves on a node; leaves on both kinds of spine node; v on slot 0; hubs with many equal arms.

## 1. The moves and the table

*A throat line in numbers.* Write the two sides as lists, outermost first. An edge between place i of one and place j of the other has length n − 1 − i − j. So a throat line is a pair of lists in which **the sums i + j are 0 … n − 2, each once**.

* *Inside out:* i → l − 1 − i and j → c − 1 − j sends a sum s to n − 2 − s. ∎
* *Ring lemma:* w at depth t, x on slot t, on opposite sides. The bracket passes t slots, then the inner line from the far side in: length t + (m − 1 − t) + 1 = m, m the size of the inner piece. ∎
* *Chip:* the last node y of the turned chip has depth c_y − 1 − e, so the rest starts on that slot; x keeps its slot, because the rest goes inside. ∎

*The table.* The chip u has x on slot s; turned, x is on l_u − 1 − s. This must be t = T − 1, so l_u = T + s: the cut lies where x's colour has been met T + s times.

* x bare: y is an F node, c_y = F nodes in u, T′ = c_y − e. Left of x's colour: l − T − s = R − s. As in the table.
* x leafy: c_y = l_u = T + s, T′ = T + s − e. R counts the B-coloured nodes **after** the T-th F node *and its leaves*. The chip takes the later ones up to the cut away. As in the table.
* *R ≥ T.* 2t < l − 1 gives 2T ≤ l. x bare: R = l − T ≥ T. x leafy: l − T ≥ T F nodes follow, each with its own bare node before it. ∎
* *The rest* starts with a bare node. So only Theorem 1 for bare x1 is used inside the induction, and leafy x1 needs one step. The true exceptions have at most 6 nodes of x1's colour, so R′ > 9 avoids them. The other nine words the moves miss have their lines in `more2.txt`: I tested all 18 lines from the definition, 0 wrong.
* *Unturned chip (T ≤ 4):* x on slot T − 1 of u itself, T′ = e + 1, R′ as before. Not in the table, but said in the text and correct in the code.

## 2. From the finite check to every length: the four missing sentences

**(a) The count can jump over T.** If x is bare, an F node with 2 leaves adds two nodes of x's colour at once. Then the T-th one is met in the middle of a letter, and s starts at 1. `step.cpp` treats both cases (its variable z).

**(b) The word may end inside the look-ahead.** The program goes on reading letters that the real word does not have. This does no harm. Pad the real word with any letters. An option counts only if R′ > 9, and R′ is what remains of the real R after the cut. At a cut past the real end R′ ≤ 0 (x leafy), or R′ = R − s with s at least all that was left, so again R′ ≤ 0. So a cut that is accepted exists in the real word, with more than 9 nodes behind it.

**(c) All R above T + 60 (fewer than 13 F nodes read).** Some option serves R = T + 60. There T′ ≥ 1, T′ ≤ R′ and 2T′ < R′ + 1, since T′ ≤ 19 (T′ ≤ T + 3 with T ≤ 12 if x is leafy) and at most 24 nodes are removed from R. When R grows T′ stays and R′ grows, so the same option serves every larger R. The program checks here only that the list is not empty; that is enough because R = T + 60 was tested just before.

**(d) All T (13 or more F nodes read).** Let p be the number of F nodes read. An option has T′ = p + α and R′ = R − γ, with α, γ from a finite list that does not depend on p or R (|α|, |γ| ≤ 20, asserted in my run). It serves R unless R − p < α + γ, or R − 2p = 2α + γ − 1, or R′ ≤ 9, or T′ < 1.
The last two never happen for p ≥ 13 and the options accepted. The first is a condition on R − p alone, below 41. The second is on R − 2p alone, between −61 and 60. For p ≥ 102 the two zones do not meet, so the picture is the same for every p ≥ 102.
*Worker:* one option free of the first condition for all R ≥ T, and a second option, itself valid at the one bad R of the first. The code checks that validity; the write-up's "a second pair must hit the middle at another R" should say it.
*Mine:* every p = 13 … 140 and every R up to 2p + 80 by numbers, no formula. By the previous lines this covers all p.

*The capped number.* For p ≥ 13 the program keeps only a lower bound for (bare nodes + leaves − F nodes). That bound is used only in "R ≥ T ≥ p + bound", so a too small value can lose options but never invent one. The caps s ≤ 3, e ≤ 7 and rings ≤ 12 nodes also only lose options. The state keeps the letters of the last 11 nodes and the pair sets at each cut among them: exactly what the next ring of at most 12 nodes can read. ∎

**The base fits the step.** If x is bare, T + R = l, so all words with l ≤ 22 cover it. If x is leafy, T + R falls as T grows, so the test at the largest T, half the F nodes rounded down, finds every word with some T + R ≤ 18. Putting letters in front never lowers these numbers, so pruning loses no word.

**Own runs.**

| run | result |
|---|---|
| [`stepref.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A/stepref.cpp), x bare | 1,851,442 states; no case open with 13 or more F nodes; largest open T + R = 22 |
| the same, x leafy | 2,729,175 states; none open with 13 or more; largest open T + R = 18 |
| base, x's side ≤ 22 ([`every.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A/every.cpp)) | 3,945,289 words, 63,371,712 slots, every line built and tested, 0 wrong, 0 missing off the middle past 10 nodes |
| base, T + R ≤ 18 | 6,542,365 words, 121,653,580 slots, the same |

States and word counts equal the worker's. (The all-bare word is counted twice, once for each kind, in both programs.) With my slightly larger chips (s ≤ 7) only one word past 10 nodes is missed by the moves, `0000000102020`; exact search gives its two lines.

## 3. The hanging rule

*Not the last arm.* v at depth d, x1 of the arm on slot d, d ≤ o − 1, 2d ≠ o − 1. The arm's c nodes that are not of x1's colour come between v and the throat, so v goes to depth d + c. The result has a throat again, so the next arm may enter. This needs n ≥ 11 and nothing else, for either kind of arm. ∎

*The last arm.* It fills m = o + c neighbouring slots, and x1 must have d of them behind it. A throat line does this if d ≤ o − 1. A mirrored one does it if m − 1 − d ≤ o − 1, that is **d ≥ c**. The two together reach 0 … m − 1 **only if c ≤ o**.

* The arms of Corollary 2, of the five arms and of the general condition start with a bare node, so o ≥ c. No gap there.
* For an arm that starts with a leafy node, c > o can happen, and o ≤ d ≤ c − 1 is not reached. *Repair:* say "d ≤ o − 1 or c ≤ d ≤ o + c − 1", or ask for o ≥ c. Corollary 3 does not use the last-arm rule. I found no counterexample to the sentence itself: at 11 to 13 nodes a graceful line without a throat exists in all 763 such positions ([`lastarm.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A/lastarm.cpp)).

## 4. The consequences, and the middle slot

**Four arms.** Each arm has o ≥ c + 6, c ≥ 5, n ≥ 16. a₁ is any arm; the others are sorted, c₂ ≤ c₃ ≤ c₄. The word v·a₁ is a half-comb with leafy first node, *because v has at most 2 leaves*; it has c₁ + 1 ≥ 6 slots for v. With v at depth t₀:

| start | depth of v | room | forbidden t₀ |
|---|---|---|---|
| v·a₁ | t₀ = 0 … 5 | c₁ ≥ 5 | 1 (2t₀ = c₁) |
| arm 2 | t₀ ≤ 5 | o₂ − 1 ≥ 10 | 1 |
| arm 3 | t₀ + c₂ ≤ c₃ + 5 | o₃ − 1 ≥ c₃ + 5 | 1 |
| arm 4, last | t₀ + c₂ + c₃ ≤ 2c₄ + 5 | o₄ + c₄ − 1 ≥ 2c₄ + 5 | 2 |

At most 5 of 6 are forbidden, so the middle is handled. ∎ (On all trees built below at most 2 were.)

**k arms.** k − 1 starts forbid one value each and the last two: k + 1 in all, against k + 2 values t₀ = 0 … k + 1. This needs c₁ ≥ k + 1. The largest depth k + 1 + c₂ + … must be ≤ o_j − 1, and ≤ o_k + c_k − 1 at the end. These are the stated conditions. ∎

**Five arms.** leaves ≥ c + 7 and leaves ≤ 2c give c ≥ 7 > k. o ≥ 2c + 7 gives 7 ≤ o₂, 7 + c₂ ≤ o₃, 7 + c₂ + c₃ ≤ 2c₄ + 7 ≤ o₄, 7 + c₂ + c₃ + c₄ ≤ 3c₅ + 7 ≤ o₅ + c₅. ∎

**Growing.** A tree of N nodes with a throat has every node at depth ≤ N − 1. Arm of n ≥ 8N ≥ 16 nodes. Leafy x1: at most 3 nodes besides each F node, so o ≥ n/4. Bare x1: o ≥ n/2. So o − 1 ≥ 2N − 1 > 2d: the slot exists and lies *strictly* before the middle, and nothing has to be avoided. The result has a throat, so it repeats. The start has the zigzag line for every size. ∎

**Whole trees**, each tested from the definition: each label once, connected with n − 1 edges, differences 1 … n − 1 ([`trees.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_A/trees.cpp)).

| test | trees | nodes | not built | wrong |
|---|---|---|---|---|
| Theorem 1, every word, every slot | 4,493,432 words, 73,050,149 slots | 1 to 36 | 0 off the middle past 10 nodes | 0 |
| Theorem 1, random words, every slot | 2,981 words, 331,534 lines | 41 to 528 | 0 off the middle | 0 |
| four arms, **all** with 10 spine nodes each | 11,293,128 | 65 to 83 | 0 | 0 |
| four arms, random | 4,433 | 71 to 2,098 | 0 | 0 |
| five arms, **all** with 14 to 17 spine nodes each | 127,512 | 141 to 168 | 0 | 0 |
| five arms, random | 7,503 | 141 to 3,012 | 0 | 0 |
| general condition, 2 to 7 arms, random | 61,509 | 18 to 527 | 0 | 0 |
| growing, first step: **all** starts of 2, 3 nodes, one throat line for each slot of x1, all nodes, **all** arms of 8N and 8N + 1 nodes | 651,848 | 18 to 28 | 0 | 0 |
| growing, random, up to 3 steps | 160 | 1,458 to 8,101 | 0 | 0 |

Both worked examples of the write-up's §2 (20 and 16 nodes) pass the same test.

## 5. Remarks

* **The middle slot can be truly impossible past 10 nodes (Observation, n ≤ 20, exact search).** The words are `000020000` (11 nodes, leafy kind, slot 2), bare paths of 13 and 17 nodes, `000000000001` (13) and `0000000000000001` (17). So "except perhaps the exact middle one" cannot be dropped. From 21 to 36 nodes the moves miss 369 middle slots; search finds all but 19, which stay undecided.
* **Six equal arms.** Take six arms `0202…0`: 2c + 1 spine nodes, c ≥ 3, every even node with 2 leaves. Then o = 3c + 1. Start v at depth 0. Arms 2, 3, 4, 5 are hung at depths 0, c, 2c, 3c = o − 1, and the last at 4c = m − 1, which is slot 0 of the mirrored line. None is a middle slot, since o − 1 = 3c is not 0, 2c, 4c or 6c. So the tree is graceful, for every c ≥ 3 and v with 0, 1, 2 leaves. Smallest 6 · 13 + 1 = **79 nodes**. Built for c = 3 … 30: 84 of 84, 0 wrong. The argument for "the limit" says there is no room at the edge to avoid the middle; at the edge nothing has to be avoided. With seven such arms the method does stop (arm 6 at 4c > o − 1). For other equal arms the remark is about the method, not about the trees; the write-up should say so. (One reader so far.)
* Wording: Corollary 2 says "the number of leaves is not bounded". It is unbounded for the tree, but at most 2 for each node, v included.

**For the README.** With §2 added, the last-arm sentence repaired and the six-arms remark corrected, rows 8, 11, 13 and 14 can stand as **Proved (computer-assisted)** once the second referee agrees. Each program finishes in a few minutes at most, and nothing depends on a random run.

## 6. Commands

```sh
cd tools/meet/referee/work_slot_A && mkdir -p /tmp/slotA
for f in every stepref trees lastarm; do g++ -O3 -march=native -fopenmp -w -o /tmp/slotA/$f $f.cpp; done
/tmp/slotA/stepref 12 9 0; /tmp/slotA/stepref 12 9 1            # the induction step
/tmp/slotA/every 22 12 b; /tmp/slotA/every 18 12 m              # the base
/tmp/slotA/every 36 12                                          # Theorem 1, all words to 36 nodes (about a minute; 32: 13 s)
/tmp/slotA/trees four; /tmp/slotA/trees five; /tmp/slotA/trees grow; /tmp/slotA/trees six
/tmp/slotA/trees slot 1 40; /tmp/slotA/trees slot 2 40          # random words, every slot
/tmp/slotA/trees rnd 4 7 12 300; /tmp/slotA/trees rnd 5 7 12 300; /tmp/slotA/trees rnd k 5 15 6000; /tmp/slotA/trees rnd g 1 8 9000
/tmp/slotA/lastarm 13; python3 small.py
```
