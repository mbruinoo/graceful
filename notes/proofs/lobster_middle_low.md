# The middle of a lobster, from 32 places on (instead of 1,000)

**Statement M32.** *Take an irregular word (§0 of the [Middle theorem](lobster_middle_26dec.md): spine nodes bare, or with one leaf, or with one leg of 2 nodes; no 0 0 0; none of 1 1 1 1 1 1, 2 0 2 0 2 0, 0 2 0 2 0 2). Choose a place for the first spine node and one for the last, each at least **32** places from the lowest and from the highest place of its side (two different places, if both ends are on one side). Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) puts the two ends there. No pair is excluded.*

*If both spine ends are on one side, 21 places are enough, and 16 from the lower and 16 from the higher extreme if the two places are not neighbours.*

**Why it matters.** The [Middle theorem](lobster_middle_26dec.md) (**Proved**) asks for 1,000. [Statement T](lobster_anyletters_26dec.md) (**Proved**) covers the places 0 to 4 from an extreme, except the corners. What stays open for irregular words is now a strip of 27 places (5 to 31) along each edge, where it was 995. Words of 130 nodes already have such pairs with the ends on opposite sides; before, a word needed 4,002.

**Status: Conjecture** (argued here in full by one writer, not refereed; computer-assisted). By hand: everything except Lemma 1 and the jump table (unchanged, cited) and the two finite tables of §6, which have two programs.

![which pairs of places are settled now](../../figures/lobster_middle_low.png)

**What is new, in three lines.**
1. The old proof stopped its search for a window 30 nodes before the end of the word. One node is enough on one side of the condition, 19 nodes on the other. The overshoot drops from 40 to 9, and with it the bound of the room lemma from 124 to 31.
2. At most 25 nodes follow the last heavy window that matters, so the step "38 or more nodes after it" is gone.
3. If the search stops because the word ends, a second table (*light window near the end*) finishes at once; no room is needed.

## 0. Words

All handles of [`lobster_middle_26dec.md`, §0](lobster_middle_26dec.md) are kept: a(x), b(x) (nodes of a piece on side 0, side 1), A, B, n, place, depth, low and high pair, stack, free, window, light, heavy, good. T, F1 to F4, Lemma 1, the Cut statement (§2), the Four-piece statement (§3) and Lemma 2 with its proof (§4, parts (a) and (b)) are used as they stand there. New:

| Handle | Plain meaning | Small example |
|---|---|---|
| C | the least of the four distances: p, q ≥ C, A − 1 − p ≥ C, B − 1 − q ≥ C. Here C ≥ 32 | |
| w_i | the word from the letter i on | w = 2 1 0 1: w_3 = 0 1 |
| usable letter | §3 | |
| light window near the end | a light window W_I with at most 18 nodes after it and b(w_I) ≥ q + 1 | |

## 1. Both ends on one side

[Part 1](lobster_middle_26dec.md) gives q ≥ p + 2 for p ≥ 16, q ≤ A − 17: that is distance 16. For q = p + 1 let p ≥ 21 and q ≤ A − 22.
* If some beginning x has a(x) = p + 1, §2.2 there applies.
* If the count jumps, the table of §2.3 there is used. It reads at most 13 letters. Before the jump there are p ≥ 21 nodes on side 0, after it at least A − p − 2 ≥ 21; 13 letters have at most 20 nodes on a side. So no reading leaves the word. M₁ and M₂ have at least p − 4 ≥ 17 and A − p − 6 ≥ 17 nodes on side 0, so at least 8 on side 1 (F3), at least 25 in all: free by Lemma 1.

Nothing else in §2.3 depends on the size of p. For p > q read the word backwards. **From here on the ends are on opposite sides,** p counts on side 0 and q on side 1.

## 2. The first and the last window

Suppose the Cut statement settles (p, q) neither for w nor for w read backwards. Then, as in §5 there:
* **C0.** W₁ is heavy.
* **C1.** An end z of the word with a(z) ≤ p has b(z) ≤ q.

*The only thing to check anew is the size of the pieces.* In the proof of C0 the first piece x has p + 1 to p + 3 nodes on side 0, the rest at least A − p − 3 ≥ 30. Both have more than 20 nodes, so both are free.

Places are counted from the bottom or from the top, whichever makes p + q ≥ n/2 − 1. This is used only in §5.

## 3. Where the search stops

Call a letter i ≥ 2 **usable** if b(w_i) ≥ q + 1, the window W_i exists, and at least 19 nodes follow W_i.

*The letter 2 is usable:* b(w_2) ≥ B − 1 ≥ q + 32. And a(w_2) ≥ A − 2 ≥ p + 31, so W_2 exists; it has at most p + 2 nodes on side 0, so at least 29 follow. *If i is usable, so is every letter from 2 to i,* since W_{i−1} ends no later than W_i.

Let i\* be the last usable letter. If b(w_{i\*+1}) ≥ q + 1, then a(w_{i\*+1}) ≥ p + 1 by C1, so the window W_{i\*+1} exists. Hence one of two things holds:
* **(S1)** b(w_{i\*+1}) ≤ q; or
* **(S2)** b(w_{i\*+1}) ≥ q + 1, W_{i\*+1} exists, and at most 18 nodes follow it.

**In case (S2) we are done by a table.** Look at the windows from W_{i\*+1} on. Each is followed by at most 18 nodes.
* If one of them is heavy, take the last heavy one: End statement H (§6).
* If all are light, W_{i\*+1} is a light window near the end: End statement L (§6).

**From here on (S1).** The letters 1, …, i\* have at least B − q ≥ 33 nodes on side 1. Two neighbouring letters have at most 3 (F4), so 21 letters have at most 32: i\* ≥ 22. The seven letters i\* − 6, …, i\* are all ≥ 16 and usable, so their windows exist.

**Let i be the last of these seven letters that is good or has a heavy window.** There is one: if all seven windows are light, Lemma 2 gives a good letter. Let L be the run of letters i, …, i\*.

> **Lemma A.** *b(L) ≤ 9 and |L| ≤ 17.*

*Proof.* The letters after i up to i\* have light windows and are bad. By part (b) of the proof of Lemma 2, a bad letter j whose next window is light and whose next letter is bad does not have exactly one node on side 0. So each letter strictly between i and i\* is a 2 on side 0 or a 0 on side 1. **Each of these has exactly one node on side 1.** There are at most five, and i and i\* have at most two nodes on side 1 each: b(L) ≤ 5 + 2 + 2. The five letters are 2 and 0 in turn, at most 2 0 2 0 2 with 11 nodes, and i, i\* have at most 3 each. ∎

*If W_i is heavy,* it is the last heavy window of the word: the later ones up to i\* are light, and from i\* + 1 on every run has at most q nodes on side 1. The rest R after W_i has b(R) = b(L) + b(w_{i\*+1}) − b(W_i) ≤ 9 + q − (q + 1) = 8, so a(R) ≤ 17 (F3) and **|R| ≤ 25.** End statement H (§6) applies.

*If W_i is light, i is good.* Then §4.

## 4. Four pieces

Let M be the run of the good letter i: a(M) = p, b(M) ≤ q − 1, and M is W_i without its last one or two letters. Let y be the rest after M, x the first letter, N the letters 2, …, i − 1. Put e₁ = b(M y) − q = b(w_i) − q. Then

**1 ≤ e₁ ≤ 9,**

since i is usable, and b(w_i) = b(L) + b(w_{i\*+1}) ≤ 9 + q.

*Conditions 1 and 2 of the [Four-piece statement](lobster_middle_26dec.md).*
* |M| ≥ p ≥ 32.
* W_i ends no later than W_{i\*}, so at least 19 nodes follow it, and y has at least one letter more: |y| ≥ 20.
* b(N) = B − b(x) − b(w_i) ≥ (q + 33) − 1 − (q + 9) = 23.
* q₁ = q − b(M) − b(x) ≥ 1 − b(x) ≥ 0; if it is 0, then b(x) = 1 and x is 1 or 2. And b(M) + b(y) ≥ q + 1 gives q₁ < b(y).

*Conditions 3 and 4 are the room.* If they hold, (p, q) is met. If one fails, one of these holds (a(x) ≤ 2, b(x) ≤ 1, a(x) + b(x) ≤ 3):
* **A**: p ≤ b(y) + 1; **B**: b(M) ≤ a(y) + 2; **D**: b(x N) ≤ a(y) + 2.

## 5. One of the two readings has room

Suppose the word read backwards also ends in (S1), with a good letter and without room. In the terms of w it gives a beginning y′, then M′ with b(M′) = q, then N′ and the last letter; and a(y′ M′) = p + e₂ with 1 ≤ e₂ ≤ 9.

> **Room lemma, new constants.** *This is impossible for C ≥ 32.*

*Order of the pieces.*
* The two readings overlap: |M y| + |y′ M′| = 2p + 2q + e₁ + e₂ + a(y) + b(y′) > n, since 2p + 2q ≥ n − 2 and e₁ + e₂ ≥ 2.
* y′ ends before M begins. Otherwise B ≤ b(y′) + b(M y), so at most e₁ ≤ 9 nodes on side 1 follow y′ M′, and at most 19 on side 0. But A − p − e₂ ≥ 33 − 9 = 24 follow it.
* M′ ends before y begins, in the same way: otherwise at most 9 nodes on side 0 and 19 on side 1 stand before M y, but there are B − q − e₁ ≥ 24.

So w = y′ N₀ O R₀ y with M′ = N₀ O and M = O R₀. Write (side 0, side 1): y′ = (u′, v′), N₀ = (m, n₀), R₀ = (r, s), y = (u, v). Then O = (p − r, q − n₀), and

v = e₁ + n₀ − s,  u′ = e₂ + r − m.

| reading 1 | reading 2 |
|---|---|
| **A**: p ≤ v + 1 | **A′**: q ≤ u′ + 1 |
| **B**: q − n₀ + s ≤ u + 2 | **B′**: p − r + m ≤ v′ + 2 |
| **D**: v′ + n₀ ≤ u + 2 | **D′**: u + r ≤ v′ + 2 |

Known besides: F3 for every run of neighbouring pieces; p, q ≥ C; e₂ + r + u = A − p ≥ C + 1; e₁ + n₀ + v′ = B − q ≥ C + 1; and from the choice of bottom or top

(H)  e₁ + e₂ + r + u + n₀ + v′ ≤ p + q + 2  (the left side is A + B − p − q).

**The worst case, D and D′, by hand.** Adding D and D′: n₀ + r ≤ 4. F3 for y′N₀ = (e₂ + r, v′ + n₀): v′ + n₀ ≤ 2(e₂ + r) + 1. Then:
* C + 1 ≤ e₂ + r + u ≤ e₂ + v′ + 2 ≤ e₂ + 2(e₂ + r) + 1 − n₀ + 2, so C ≤ 3e₂ + 2r − n₀ + 2.
* In the same way, with D and F3 for R₀y, C ≤ 3e₁ + 2n₀ − r + 2.

The sum is 2C ≤ 3(e₁ + e₂) + (n₀ + r) + 4 ≤ 54 + 4 + 4 = 62: **C ≤ 31.** ∎ (case D D′)

**The other cases** are one sum each. In the table "k ·" is the multiplier of an inequality; "F3b z" is b(z) ≤ 2a(z) + 1, "F3a z" is a(z) ≤ 2b(z) + 1.

| Case | Sum | Result |
|---|---|---|
| A A′ | 2·F3a y′ + 2·(m ≥ 0) + 4·(s ≥ 0) + F3b y + 4·H + (p ≥ C) + 2·(A − p ≥ C + 1) + 5·A + 4·A′ | 3C ≤ 18 |
| A B′ | 2·F3b y′N₀ + 2·F3b N₀O + 2·F3a R₀ + F3b y + 2·H + 3·(p ≥ C) + 2·(e₁ ≤ 9) + 2·(e₂ ≤ 9) + 5·A + 4·B′ | 3C ≤ 60 |
| A D′ | 7·F3b y′N₀ + F3b y′N₀O + 4·F3a R₀ + 5·F3b y + H + 10·(p ≥ C) + 7·(e₁ ≤ 9) + 15·(e₂ ≤ 9) + 13·A + 9·D′ | 10C ≤ 248 |
| B B′ | 12·F3b y′N₀ + 16·F3b N₀ + 8·F3b N₀O + 7·F3a OR₀ + 14·F3a R₀ + 18·F3a R₀y + 36·H + 3·(p ≥ C) + 12·(A − p ≥ C + 1) + 42·B + 48·B′ | 15C ≤ 315 |
| B D′ | 12·F3b y′N₀ + 3·F3a OR₀ + 6·F3a R₀ + F3a R₀y + 3·H + 9·(q ≥ C) + (B − q ≥ C + 1) + 21·(e₂ ≤ 9) + 18·B + 14·D′ | 10C ≤ 280 |

B A′, D A′ and D B′ are A B′, A D′ and B D′ read backwards. So C ≤ 31 in all nine cases. ∎

The sums are added in whole numbers by [`room_low.py`](../../src/lobster/low/room_low.py), which also solves the nine linear programs: 6, 20, 24.8, 20, 21, 28, 24.8, 28, 31. So with these inequalities alone 31 is the end.

**So far:** if neither reading gives (p, q) by one cut or four pieces, then in one of them §3 leads to a window near the end of the word: heavy with at most 25 nodes after it, or light with at most 18.

## 6. The two end tables

> **End statements.** *Let w = F W R be an irregular word with ends on opposite sides, all four distances at least 32, a(W) = p + da with da in {1, 2}, the last letter of W with at least da nodes on side 0. Suppose every run that starts after the first letter of W and has at most p nodes on side 0 without its last letter has at most q on side 1.*
> * **H** (heavy). *If b(W) = q + db with db in {1, 2}, the first letter of W has at least db nodes on side 1, and |R| ≤ 25, then (p, q) is met.*
> * **L** (light). *If b(W) = q + db with db ≤ 0, b(W) + b(R) ≥ q + 1, and |R| ≤ 18, then (p, q) is met.*

*They apply.* The last condition of the first paragraph holds because later windows are light and by C1. For H, db and the first letter are as in §6 of the [old proof](lobster_middle_26dec.md): take the first letter of W away; what is left has at most q nodes on side 1. For L, db runs over 0, −1, …, 1 − b(R), so there are finitely many start cases too.

*Proof, by program.* The table is of the same kind as in [§7 there](lobster_middle_26dec.md): a start case is (a(R), b(R), da, db, sides of the first and last letter of W); each step reads one more letter and splits into 0, 1, 2; each end is "no such word" or a layout with all its places as formulas in a(F), b(F), p, q. **Only the least sizes are different:**

p, q ≥ 32,  a(F) = A − a(W) − a(R) ≥ 33 − da − a(R),  b(F) ≥ 33 − db − b(R).

*Small sizes make one new test necessary:* a reading must not run out of the word. At most 6 letters are read just before W, and at most 8 inside W from one end. F has that many letters (a run with α nodes on one side and β on the other has at least (α + β)/3 letters, and k letters hold at most ⌈3k/2⌉ on a side; the program compares in each start case), W has at least 22. If two readings overlap, both are still true readings of w, and the sizes of the pieces, being true and not negative, keep the cuts in order.

*Result.*

| | H (heavy, R of 0 to 25 nodes) | L (light, R of 0 to 18 nodes) |
|---|---|---|
| start cases in which a word exists | 764 | 2,353 |
| **layouts, all right** | **360,066** | **2,853,874** |
| readings without a word | 419,972 | 1,966,088 |
| open | 0 | 0 |
| letters read, at most | 21 | 24 |
| letters read just before W; inside W from one end | 3; 6 | 6; 8 |

∎ (End statements, and Statement M32)

## 7. What is computed, and by whom

| Fact | First program | Second program |
|---|---|---|
| Lemma 1; the jump table | as in [§8 of the old proof](lobster_middle_26dec.md); unchanged | the same |
| room lemma | by hand (D D′); sums in `room_low.py` | linear programs in the same file |
| End statement H | search: [`endA_low.cpp`](../../src/lobster/low/endA_low.cpp) = referee A's `endA.cpp` with the new least sizes | [`check_low.cpp`](../../src/lobster/low/check_low.cpp) = reader B's `check.cpp` with the new least sizes; it searches nothing and believes nothing |
| End statement L | the same, with `LIGHT=1` | the same, with `LIGHT=1` |

The two programs share no code. Both are changed copies made by one writer (me), so the changes are the place to look: the least sizes, the range of db, the test for readings that leave the word. The table is written by [`make_low.cpp`](../../src/lobster/low/make_low.cpp).

**Tests** (no step rests on them). [`build_low.cpp`](../../src/lobster/low/build_low.cpp) follows §1 to §6 on whole words, writes the labelling down and tests it from the definition.

| Words | distance C | labellings built and right | which steps | wrong, argument fails, piece not built |
|---|---|---|---|---|
| 132 to 142 nodes | 32 | 67,202 | one cut 58,263; jump 3,652; H 4,093; L 1,194 | 0, 0, 0 |
| 167 to 179 nodes | 32 | 52,216 | one cut 48,067; jump 1,859; H 1,959; L 331 | 0, 0, 0 |
| 297 to 316 nodes | 32 | 34,656 | one cut 32,009; jump 1,179; H 1,164; L 303; four pieces 1 | 0, 0, 0 |
| 97 to 106 nodes, ends on one side | 21 | 57,816 | one cut 52,022; jump 5,794 | 0, 0, 0 |
| 147 to 420 nodes, **every** pair at distance 32 or more, built only where neither one cut nor a short end settles it | 32 | 4,020 | four pieces 4,020 | 0, 0, 0 |

*What the tests did not meet:* a word in which reading 1 has no room, and one that reaches table H through (S1). Those steps rest on the text and on the check of the table alone.

One digit was changed in half of the layouts: for H 166,969 of 179,810 damaged layouts are refused, for L 1,290,556 of 1,426,016. The rest pass every test; I did not look at them one by one (for the old table a referee found that all such were other right layouts).

## 8. Where the method stops

* **31 is the end of the room lemma** as it stands: D and D′ with e₁ = e₂ = 9. In such a word the beginning y′ and the end y are about as large as the middle, and N is nearly empty.
* **End table H** stops soon after: with distance 24 and 25 nodes after W some readings stay open after 30 letters (for example W starts with 001 or 010, R = 001101010…10101010). With distance 32 there is none.
* **No counterexample is known below 32.** In random irregular words (3,000 of 40 to 110 nodes, 12,000 of 26 to 70, 3,000 of 70 to 120) every pair outside T and the corners at distance 15 or more was met by one cut or by one stack of four pieces ([`probe.cpp`](../../src/lobster/low/probe.cpp), which counts sizes and pairs; no labelling is written down). At distances 5 to 14 these two tools alone miss some pairs, about 2,000 of several millions; the farthest is (14, 16) for 1002102122122222121211111021, 64 nodes. Earlier samples with all tools missed none ([`MIDDLE.md`](../../src/lobster/middle/MIDDLE.md)).
* **A lead for the strip.** Fix p and q and leave only the length of the word open. Then only letters near the two ends of the word matter, and a tree of readings can be finite. A first program ([`strip0.cpp`](../../src/lobster/low/strip0.cpp)) closes (6, 6) with 7,348 layouts and (8, 8) with 68,970, for all words with at least 300 nodes on each side; (5, 5) stays open at 24 letters. The cost grows about threefold per place, so the strip up to 31 needs a better reading order or readings that keep only counts. Short words need their own run.

## 9. Not checked

* Statement T, Lemma 1, Lemma 2 and the jump table are taken from the **Proved** files.
* §3 to §5 have been read by me only.
* Regular stretches of 6 to 9 letters are not covered. Lemma 2 has a form for them, Lemma 1 has not, so T can exclude pairs of the pieces.
* No new literature search. No claim of novelty beyond that of the Middle theorem. Not in Lean.

## 10. Commands

```sh
export SCRATCH_URL=…                                  # address of the scratch store
sh src/lobster/low/run.sh DIR                         # room sums; fetches the tables; both checks must end with ALL SHOWN
MAKE=1 sh src/lobster/low/run.sh DIR                  # makes the tables anew (about 45 minutes on 4 cores)
TESTS=1 sh src/lobster/low/run.sh DIR                 # the tests of §7
python3 src/figs/lobster_middle_low.py                # the picture
```
