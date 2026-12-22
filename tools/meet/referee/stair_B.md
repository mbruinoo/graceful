# Referee B: the staircase bubble sort (section 2 of `src/stairstep/WRITEUP.md`)

22 December 2026. Independent referee. [`stair_A.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/stair_A.md) was not read. My code was written from the definitions, before opening the author's programs.

## Verdicts

1. **[Section 2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/stairstep/WRITEUP.md) is correct: NO GAP FOUND**, in every line (table in §1). If the brackets longer than λ form a staircase and λ ≤ (N + 4)/3, single jumps join the line to the star. Carried out jump by jump on every eligible line to 13 nodes and on random lines to 200 nodes: 0 bad jumps.
2. **The open range (N + 4)/3 < λ ≤ N − 2: no counterexample, and no proof** (§2, §3). The local claim, Claim E and Claim X hold in every box I could do exactly, now up to λ = 12 for the tightest Claim E box (104,818,206 inner trees).
3. **The bubble sort does not reach N/2 as it stands.** With R = λ/2, trades of words alone **Fail** (λ = 8, R = 4; §3). One slot less room than section 2 asks (R = λ − 2) is reduced here to a question about words, not finished.
4. **Younso's theorem does not give Kotzig's statement, and its frozen form is false with single jumps** (his own 7-node example). What separates the two is exactly one configuration, the *stuck swap* (§4). When the frozen brackets are a staircase with λ free slots on one side, section 2 removes his helper bracket completely.
5. **New here (§4):** a one-line test for when freezing blocks single jumps at length 2. *Observation*, N ≤ 12: a block never starts at any other length.

Items 3 to 5 are argued by me alone and are not refereed. I did not search the literature for them.

---

## 1. Section 2, line by line

Notation as there: M is slots 0 .. λ−1, everything outside is O, L slots left, R slots right.

| Claim | Verdict | Why |
|---|---|---|
| Jump rule; "goal, then one jump of λ continues the staircase" | NO GAP FOUND | λ cuts off exactly B. (0, λ) needs R ≥ 1 and (−1, λ−1) needs L ≥ 1; both hold because bracket N is outside |
| Step 1: g moves to (u, u+g), u the largest slot of its branch G | NO GAP FOUND | u + g is above all of G. It is at most 2λ − 1, the last slot when R = λ |
| Step 1: never moves left, so it ends | NO GAP FOUND | the old foot in G is at most u, so the old left end is too. Equality only if the jump is idle |
| Step 1: ends at a word; every order is a word | NO GAP FOUND | each slot owns one bracket, each bracket one slot; everything runs right |
| Step 2: the trade, both jumps, and its reverse | NO GAP FOUND | in a word, all of the branch at v+k is at or below v+k, so v+g and v+2k are outside it |
| Step 3: claim for k from claim for k−1 | NO GAP FOUND | putting 1 .. k−1 between k and the next larger g makes the distance exactly k |
| (a) R ≥ λ: all inner trees joined | NO GAP FOUND | also true for L = 0, and for *any* tree on the outer slots, not only a staircase |
| (b) R = λ−1: only λ on (λ−1, 2λ−1) is missing | NO GAP FOUND | any length below λ ends at 2λ − 2 or earlier |
| (b) pushing is safe until the goal | NO GAP FOUND | if λ−1 is not in B, then u(B) ≤ λ − 2 |
| (b) the sort meets the missing seat only in a backward trade, whose first jump is already the goal | NO GAP FOUND | only trades move λ, and only a backward one moves it right. The first jump hangs λ−1 on v, the owner of λ |
| λ ≤ (N+4)/3 gives λ−1 slots on one side | NO GAP FOUND | ⌈(N+1−λ)/2⌉ ≥ λ−1 exactly when 3λ ≤ N + 4 |
| Next round has a smaller λ and more room; staircases join the star | NO GAP FOUND | [README Theorem 3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) read and run backwards, one slide at a time |
| By-product: at least k! fillings | NO GAP FOUND | different orders are different lines |

**My checks** ([`sec2.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/sec2.cpp)). After every jump the whole line is tested again: one bracket changed, all feet on the line, all slots connected.

| Lines | How many | Jumps | Bad |
|---|---|---|---|
| every eligible line on 12 nodes, to the star | 65,688 of 1,112,032 | 2,179,394 | 0 |
| every eligible line on 13 nodes, to the star | 161,092 of 8,733,628 | 6,273,900 | 0 |
| every eligible line on 4 to 11 nodes | 14,128 | 332,686 | 0 |
| random, 14 to 100 nodes | 1,220 | 351,676 | 0 |
| random, 200 nodes, any λ | 20 | 259,060 | 0 |
| random, 200 nodes, starting at the largest λ = 67 | 100 | 2,258,358 | 0 |
| random, 200 nodes, starting at λ = 5 or 6 | 16 | 204,920 | 0 |
| (a) and (b), every inner tree, λ = 2 .. 7, L = 1 | 186,508 | 3,911,697 | 0 |

The most jumps for one line at 200 nodes was 34,057. The author's own runs repeat exactly (3,213 trees, 57,030 jumps, longest 444).

*A remark, not a gap.* The proof gives no bound on the number of jumps. Reversing 1 2 .. λ into λ .. 2 1 took exactly λ(λ−1) jumps for every λ = 2 .. 22. I have no bound for the worst case.

## 2. The open range: exact searches

[`box.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/box.cpp) lists *all* inner trees of a box and finds the connected pieces.

**Whole boxes, all brackets free.** If a box is joined, the local claim and Claim X both hold in it, with no limit on the number of jumps. **Observation:** every box tried is joined.

| λ | boxes (L, R) | largest |
|---|---|---|
| 2 .. 7 | L = 0 .. 4, R = 1 .. 6, L ≤ R | 345,524 trees |
| 8 | (0,2) (0,3) (1,1) (1,2) (1,3) (2,2) (2,3) (3,3) (3,4) (4,4) | 1,963,772 |
| 9 | (0,2) (1,1) (1,2) (1,3) (2,2) (2,3) | 3,420,074 |
| 10 | (1,1) (1,2) (1,3) (2,2) (2,3) | 30,966,132 |
| 11 | (1,1) (1,2) | 36,773,666 |

**Claim E, λ held on e ~ e + λ.** A piece with no slot below e in B would be a counterexample. **Observation:** none.

| λ | boxes |
|---|---|
| 3 .. 7 | L = 1 .. 4, R = 2 .. 6, every e |
| 8 | (1,2) (1,4) (1,5) (1,6) (2,3) (2,5) (3,4), every e |
| 9 | (1,2) (1,4) (1,6) (2,2) (2,3) (3,2) (3,4), every e |
| 10 | (1,2), (1,3) with e = 1, 2; (2,2) with e = 1; (2,3) with e = 2 |
| 11 | (1,2) with e = 1; (2,2) with e = 1; (1,3) with e = 2 |
| 12 | (1,2) with e = 1: 104,818,206 trees |

With λ held, the inner trees do not always form one piece (up to three pieces for λ ≤ 7). Every piece still wins.

**Trees made as rigid as possible** ([`adv.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/adv.cpp)). Annealing drives down the number of legal jumps, then an exact search looks for a win. 13,500 trees in ten boxes, λ = 10 .. 20, down to 2 legal jumps: 0 counterexamples, 0 undecided, at most 5 jumps.

## 3. Can the sort be pushed to N/2?

If λ ≤ (N + 1)/2, the larger side has R ≥ λ/2. So the wanted statement is "R ≥ λ/2 and L ≥ 1 reach the goal". I could not prove it. This is where it stands.

**Words with less room.** A word now has to fit: v + f(v) ≤ λ − 1 + R. Call it *won* if one jump of a shorter bracket puts slot λ−1, or a slot below e, into B (e is the owner of λ), or if e = 0. Number of dead pieces, meaning no won word can be reached by trades ([`rword.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/rword.py), every word):

| λ | R with dead pieces | R without |
|---|---|---|
| 3, 4, 5 | none | 2 .. λ−1 |
| 6 | 2 | 3, 4, 5 |
| 7 | 2, 3 | 4, 5, 6 |
| 8 | 2, 3, **4** | 5, 6, 7 |
| 9 | 3, 4, 5 | 6, 7 |
| 10 | **5** | 6 |

(λ = 9 with R = 2 and 8, and other R at λ = 10, were not run.) So "trades alone suffice for R ≥ λ/2" **Fails**, first at λ = 8, R = 4: owners 4 8 3 7 6 2 5 1. The tree itself is not a counterexample to Claim E: §2 covers its box with L = 3, and other jumps win. A proof for N/2 needs jumps that leave the words.

**R = λ − 2 (argued).** *For λ ≥ 3 and L ≥ 1, every inner tree reaches the goal or a word with λ on slot λ−3 or lower.*

1. Push right as before. A bracket g with top slot u is blocked only if u + g ≥ 2λ − 2. Away from the goal that means g = u = λ−1, or g = λ with u = λ−2.
2. *Length λ−1 is never blocked at the end.* Its branch would hold slot λ−1. The owner's bracket there is λ−1 itself (any shorter one would have been pushed out to O, and λ is the goal), so it sits on 0 ~ λ−1. Then slot 0 has slot λ−1 below it, so its own bracket was not pushed, so it is λ: goal.
3. *If λ is blocked*, the same reasoning says slot λ−2 owns λ, and λ sits on −2 ~ λ−2 (so L ≥ 2). All other slots form a word. Look at the owner w of length 1.
   * w = λ−1: jump 1 to (λ−2, λ−1). Goal.
   * w < λ−2: trade 1 to the right until it is on λ−3. Each trade moves a longer bracket left, so it fits. Now λ−3 is in B. Jump λ to (λ−3, 2λ−3), then 1 to (λ−2, λ−1). A word. ∎

[`push2.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/push2.py) finds exactly these three outcomes on every inner tree, λ = 3 .. 6, L = 1 .. 3.

What is missing is the sort of such words. **Observation**, λ ≤ 9: every one reaches a won word. If proved for all λ, the bound moves only from (N + 4)/3 to (N + 6)/3. I did not pursue it: the gain is small and the case list is long.

**Why both sides do not help at once.** When R is well below λ, a long bracket h₀ can hang left inside M, from a high slot x₀ to a low slot x₁ = x₀ − h₀, and x₁ can hang right again by another long bracket h₁. Both are longer than R, and the ends of the line cut off their other seats. Pushing right cannot undo such a chain, and pushing left destroys the word. A proof for N/2 has to undo this chain with short brackets.

## 4. Younso's theorem and Kotzig's statement

Source: [Younso, hexagonmath 2612.01471v1](https://hexagonmath.org/2612.01471v1) (12 December 2026, not peer reviewed), read in full. **Theorem 1 there:** freeze any forest of brackets longer than d. Its completions are joined by moves that change at most one bracket longer than 1, and possibly bracket 1. I followed Lemmas 2 and 3 and the induction and found no gap.

**Does it give Kotzig's statement? No.** With frozen brackets the one-bracket version is false. His example, 7 nodes: freeze 0-6, 0-5, 2-6, 3-6. Then {1: 0-1, 2: 2-4} and {1: 3-4, 2: 1-3} are not joined by single jumps. So his induction, which freezes from the top, cannot be repeated with single jumps.

**What exactly separates them (argued).** Take one of his moves T → T′, changing lengths 1 and d. Remove both brackets: three parts.

```
            1           d                        d           1
 T :   P ------- Q ------- R        T' :    P ------- Q ------- R
```

* If either half-way line is a tree, the move is two single jumps.
* Otherwise the two brackets trade jobs, as drawn. This is a **stuck swap**.
* If length 1 or length d also has a seat between P and R, three jumps do it. For d: d to P–R, then 1 to Q–R, then d to P–Q. For 1: the same with the roles exchanged.
* So **Kotzig's statement for N holds exactly when the two ends of every stuck swap are joined by jumps**, and only swaps with no seat of 1 or d between P and R matter. Some longer bracket, or one inside a part, has to help.

**Freezing at length 2 (argued).** Freeze everything longer than 2: three parts are left. *The completions are split exactly when the seats of 1 and the seats of 2 join the same two of the three pairs of parts.*
Proof. A completion is a pair of different pairs, one for 1 and one for 2. The path 0-1-2-..-N meets all three parts, so length 1 has at least two pairs; length 2 has at least one (his Lemma 2). If both have the same two pairs a, b, the only states are (a, b) and (b, a), and no single jump leads across. In every other case the states are joined: if one length has a pair the other lacks, it can wait there while the other moves; if both have all three, the six states form a ring. ∎
Checked on every such forest, N = 3 .. 9 ([`younso_link.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/younso_link.py)): 0 wrong.

**Observation, N = 5 .. 12** ([`freeze.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_B/freeze.cpp), every frozen forest at every length):
* If the completions of a frozen forest are split, some choice of further brackets down to length 3 is already split at length 2. No split starts at length 3 or more.
* Call two seats of d *neighbours* if one jump of d joins some completion of one to some completion of the other. For N ≤ 2d + 1 all seats of d are linked this way. At N = 2d + 2 it fails: d = 2 at N = 6, d = 3 at N = 8, d = 4 at N = 10, d = 5 at N = 12.

| N = 12, frozen above d | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 or more |
|---|---|---|---|---|---|---|---|---|
| frozen forests | 740,396 | 130,604 | 21,108 | 3,352 | 536 | 100 | 22 | 6, 2, 1, 1 |
| split | 330,324 | 88,248 | 11,586 | 1,814 | 270 | 18 | 4 | 0 |
| split starting at this length | 330,324 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Can his freezing be combined with the staircase? Partly.**
* *With λ free slots on one side (section 2, part (a)):* freeze any tree on the outer slots. All completions are joined by single jumps. So his helper is not needed there, and the frozen brackets never move.
* *For every staircase, any L, R ≥ 1 (argued):* any two seats of λ are one single jump apart in suitable completions. Let x, y in M be their feet, x ≠ y. Then s = |x − y| is a length below λ. Follow his Lemma 3 down from λ − 1, choosing common brackets that join different parts of the union, but at length s take the bracket x–y. It closes a loop through both seats of λ. From there on the union has one part more than a forest would, so a common bracket exists at every length, *including length 1*. So the two trees differ in λ only. (If x = y the jump is always legal.) Checked: 9,659 pairs of seats, λ = 2 .. 14, L, R ≤ 6.
* *What this leaves:* one must first bring the given tree to such a completion, with λ frozen and single jumps. With e the slot of λ, that is Claim E again. So Younso's method and the staircase meet at the same missing step, and neither supplies it.

**So exactly this is proved or argued:** single jumps from any line whose brackets above (N + 4)/3 form a staircase (section 2); one bracket plus bracket 1 from any line (Younso); Kotzig's statement in between remains a **Conjecture**.

## 5. Commands

```sh
cd tools/meet/referee/work_stair_B; O=/tmp/stairB; mkdir -p $O
for p in sec2 box adv; do g++ -O2 -march=native -std=c++17 -o $O/$p $p.cpp; done
g++ -O2 -march=native -fopenmp -std=c++17 -o $O/freeze freeze.cpp
$O/sec2 all 12; $O/sec2 all 13; $O/sec2 box 7; $O/sec2 cost 22           # section 1
$O/sec2 rand 50 300 1; $O/sec2 rand 200 20 1; $O/sec2 rand 200 25 101 67        # seeds 101 to 104
$O/box X 10 2 3; $O/box X 11 1 2; $O/box E 11 1 2; $O/box E 12 1 2       # section 2; the last needs about 2 GB
$O/adv 12 1 2 1 10 1
python3 rword.py 8; python3 rword.py 9 5; python3 rword.py 10 5; python3 push2.py 6    # section 3
python3 younso_link.py; $O/freeze 11; $O/freeze 12                       # section 4
```
