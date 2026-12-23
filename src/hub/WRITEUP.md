# Hubs: what replaces the depth when several arms are open

> **Correction (23 Dec 2026).** Written before its referee reports ([`slot_A`](../../tools/meet/referee/slot_A.md), [`slot_B`](../../tools/meet/referee/slot_B.md)). Theorem 1 and Corollaries 2 and 3 are **Proved (computer-assisted)** with the repairs in the reports; README §36. To correct below: "six equal arms" is not a limit in general, some work from 79 nodes on (`slot_A`, one reader); the last-arm rule "d ≤ o + c − 1 is enough" needs an arm that starts with a bare node; "two free ends" (§4) **Fails** as worded, the corner pairs are missing at every size.

**The question.** With one open end, a ring hands one number to the next: the depth of its last node ([`src/blocks`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/WRITEUP.md), [README §34](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). What does a hub with several long arms need? No literature search was made for this file, and it makes no claim of novelty.

## 1. What was found

1. **Do not keep several arms open. Finish them one at a time.** The price is that the hub sinks: after each finished arm it lies deeper. So the next arm must be able to start at *any* depth. Long arms can.

   **Theorem 1 (any slot).** Take a spine in which every second node is bare and each other node has 0, 1 or 2 leaves, in any pattern (a *half-comb*; either kind may come first). If it has at least 11 nodes, its first node can stand on **every** slot of its side of a throat line, except perhaps the exact middle one.
   *Status: a complete argument (§3) with a finite computer check ([`step.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/step.cpp), [`base.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/base.cpp), about half a minute; 18 single lines in [`more2.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/more2.txt)). Not refereed.* Everything called a theorem or corollary below has this status.

2. **Corollary 2 (four arms).** A node v with at most 2 leaves and four arms, **of any four lengths**. Every spine node at even distance from v has 0, 1 or 2 leaves, the others are bare, and each arm has at least 10 spine nodes and at least 6 leaves. Every such tree is graceful. The number of leaves is not bounded.
   **Five arms** of any lengths work too, if each arm has at least 7 more leaves than spine nodes at even distance from v.
3. **Corollary 3 (growing trees).** Start with any half-comb of at least 2 nodes. Again and again choose *any* node of the tree built so far and hang a half-comb on it, with at least 8 times as many nodes as the tree has. All these trees are graceful: any number of branch nodes, of any degree, with any number of long arms on one hub.
4. **What replaces the single depth** is not a tuple of depths but a *freedom*: for a bushy arm, the slot where it starts and the depth where it ends can be chosen almost independently. For a bare path they are locked together. (§4)
5. **Several arms open at once is possible too, for a fixed number of them.** Closed rounds exist for k = 2, 3, 4, 5, 6 open combs, with rings of 6 to 8 nodes for each arm. A ring must have more than ⌈k/2⌉ − 1 nodes, so no one ring size serves all k. (§5)
6. **Where it stops.** Six equal arms, and five with few leaves: the hub sinks too deep (§3). Unlimited leaves on one spine node: the any-slot statement **fails** (§6). More general arms are one lemma away (§6).

*A slip:* I did not write down the expected picture before looking, as the brief asked. For the record, I went in looking for a tuple of depths (item 5), and the useful answer was item 1.

## 2. Two examples, slot by slot

Made by [`ex.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/ex.py). A word such as `0101` lists the leaves on the spine nodes, first node first. b2′ is the leaf on b2.

**Throat line:** all brackets pass over one gap `|`, the throat. Left of it stand the nodes of one colour, right of it those of the other. The *depth* of a node is the number of slots between it and the throat. A new piece goes into the throat; all old brackets then grow by its size.

### Four arms on a hub, one after the other (20 nodes)

Arms a = `010`, b = `010`, c = `0100`, d = `0101`.

**Hub and arm a** (5 nodes). v on slot 1, depth 0.

```
slot   0   1  |  2   3   4
node  a2   v  | a1  a3  a2′        lengths 4 a2-a2′, 3 a2-a3, 2 a2-a1, 1 v-a1
```

**Arm b goes into the throat.** v has depth 0, so b1 must be on slot 0 of its own line. In that line b1 is outermost on the right.

```
slot   0   1   2  |  3   4   5   6   7   8
node  a2   v  b2  | b3  b2′ b1  a1  a3  a2′
new lengths 4 v-b1, 3 b2-b1, 2 b2-b2′, 1 b2-b3; the old ones are now 8, 7, 6, 5
```

The hub has sunk by 1: arm b has one node (b2) of v's colour. Depth 1.

**Arm c.** v has depth 1, so c1 must be on slot 1 of its own line, counted from outside: `c2′` is outside it.

```
slot   0   1   2   3   4  |  5   6   7   8   9  10  11  12  13
node  a2   v  b2  c2  c4  | c3  c1  c2′ b3  b2′ b1  a1  a3  a2′
new lengths 5 v-c1, 4 c2-c2′, 3 c2-c1, 2 c2-c3, 1 c4-c3; the old ones are 13 … 6
```

Arm c has two nodes of v's colour (c2, c4). Depth 3.

**Arm d, the last.** It needs no throat. It fills six neighbouring slots with a graceful line of its own, in brackets below. v has three slots between itself and the block, so d1 must have three slots of the block behind it (d2′, d3, d4′). Then v-d1 has length 6:

```
slot   0   1   2   3   4 [ 5   6   7   8   9  10] 11  12  13  14  15  16  17  18  19
node  a2   v  b2  c2  c4 [d4  d2  d1  d2′ d3  d4′] c3  c1  c2′ b3  b2′ b1  a1  a3  a2′
new lengths 6 v-d1, 5 d4-d4′, 4 d4-d3, 3 d2-d3, 2 d2-d2′, 1 d2-d1; the old ones are 19 … 7
```

All lengths 1 … 19 occur once.

### Any slot: put x1 on slot 3 (16 nodes)

Word `010001010001`; x1 has 10 nodes on its side.

**Step 1: a chip, the first five nodes `01000`, as a plain zigzag.** x1 on slot 0, x5 at depth 0.

```
x1  x2′ x3  x5 | x4  x2
```

**Step 2: turn it inside out:** reverse each side. A length L becomes 6 − L, so all lengths 1 … 5 still occur. Slot 0 becomes slot 3. Depth 0 becomes depth 3.

```
x5  x3  x2′ x1 | x2  x4            lengths 5 x5-x4, 4 x3-x4, 3 x3-x2, 2 x2′-x2, 1 x1-x2
```

**Step 3: the rest `1010001` goes into the throat.** x5 has depth 3, so x6 must be on slot 3 of the rest. That is the same question for a shorter word. Here a line is

```
x10 x8  x12 x6 | x7  x6′ x11 x12′ x8′ x9
```

and in the whole line it is read from the other side:

```
slot   0   1   2   3   4   5   6   7   8   9  | 10  11  12  13  14  15
node  x5  x3  x2′ x1  x9  x8′ x12′ x11 x6′ x7 | x6  x12 x8  x10 x2  x4
lengths 15 x5-x4, 14 x3-x4, 13 x3-x2, 12 x2′-x2, 11 x1-x2, 10 x5-x6, 9 x9-x10, 8 x9-x8,
        7 x8′-x8, 6 x11-x10, 5 x12′-x12, 4 x11-x12, 3 x7-x8, 2 x6′-x6, 1 x7-x6
```

## 3. The argument

**Three moves.** Let a piece of n nodes have a throat line, x its first node, y its last, l nodes in x's colour, c_y in y's.

* *Ring lemma.* If w is at depth t in one throat line and x on slot t of another, put the second into the throat of the first. The bracket w–x gets length n, the inner ones keep 1 … n − 1, the outer ones grow by n. The result has a throat.
* *Inside out.* Reversing both sides turns each length L into n − L. Slot s of x becomes l − 1 − s. Depth e of y becomes c_y − 1 − e.
* *Chip.* Cut the word into u and the rest r. Let u have a line with x on slot s, y at depth e. Turn it inside out, and put r into its throat. Then x stands on slot l_u − 1 − s of the whole, and the first node of r must be able to stand on slot c_y(u) − 1 − e of r.

**Proof of Theorem 1.** Call the bare spine nodes B, the others F. All leaves have the colour of the B nodes.

Let x be to stand on slot t, with T = t + 1, and 2t ≠ l − 1. By turning the whole line inside out we may take 2t < l − 1. Follow the word until x's colour has been met T times. Let R be the number of nodes of colour B after that. Then R ≥ T. (If x is a B node, R = l − T. If x is an F node, at least T F nodes are still to come, and before each there is a B node.)

Cut a few letters later, after an F node, with a chip that has x on slot s and y at depth e. The rest begins with a B node and has R′ nodes of that colour, and its first node must stand on slot T′ − 1, where

| first node x | T′ | R′ |
|---|---|---|
| B | F nodes in the chip − e | R − s |
| F | T + s − e | R − (B-coloured nodes in the extra letters) |

This is the same task for a shorter word, and we are done by induction if 1 ≤ T′ ≤ R′, 2T′ ≠ R′ + 1 (not the middle) and R′ > 9 (not a small exception).

*Why finitely many cases.* The pairs (s, e) that a chip can have come from chains of rings of at most 12 nodes ending at the cut. They depend only on the last 12 nodes and on the pairs available just before. So the word is read by a finite machine. T enters only through differences, once it is large, and R only through the one value that would hit the middle. For small counts, all R from T to T + 60 are tried; for large counts, one pair must work for all R ≥ T and a second pair must hit the middle at another R. [`step.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/step.cpp) finds a cut in every case, at most 6 letters further on (12 if T ≤ 4), except where T + R ≤ 22 (x is B) or T + R ≤ 18 (x is F). For T ≤ 4 it may also use a chip that is not turned.

*Base.* If x is B, T + R is the number of nodes in x's colour. [`base.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/base.cpp) goes through all words with at most 22 of them (3,945,289 words), and, if x is F, all words for which some T has T + R ≤ 18 (6,542,365 words). The moves above reach every slot off the middle, except two slots each in 15 words. Six of these words have 6 to 10 nodes, and there the slots are truly impossible: `00010`, `0002`, `00020`, `01020`, `00010000`, `00020000`. The other nine have 13 to 18 nodes, and a direct search ([`one1.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/one1.cpp)) finds a line for each slot ([`more2.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/more2.txt)). All six real exceptions start with a B node and have at most 6 nodes of its colour, so R′ > 9 avoids them. ∎

**Hanging rule.** Let v be at depth d in a throat line. A half-comb arm of at least 11 nodes, with o nodes in the colour of its first node and c in the other, can be hung on v if d ≤ o − 1 and 2d ≠ o − 1. The result has a throat, and v is now at depth d + c. *The last arm* needs no throat. It must only fill neighbouring slots, so a mirrored line will do as well: d ≤ o + c − 1 is enough, off the middle slot.

**Proof of Corollary 2.** In an arm, o = bare nodes + leaves and c = the other spine nodes. So o ≥ c + 6, and c ≥ 5. Number the arms so that c₂ ≤ c₃ ≤ c₄. The word v·a₁ is a half-comb starting with an F node, so v can have any depth t₀ = 0 … 5 (there are c₁ + 1 ≥ 6 slots), the middle excepted. Then:

* arm 2 is hung at depth t₀ ≤ 5 < o₂;
* arm 3 at depth t₀ + c₂ ≤ c₃ + 5 < o₃;
* arm 4, the last, at depth t₀ + c₂ + c₃ ≤ 2c₄ + 5 < o₄ + c₄.

Each of the four starts forbids at most one t₀, the last at most two (one for each way round). That is at most 5 of the six values t₀ = 0 … 5. ∎

*In the same way:* a hub with k arms of at least 11 nodes is graceful whenever c₁ > k, k + 2 + c₂ + … + c_{j−1} ≤ o_j for 1 < j < k, and k + 2 + c₂ + … + c_{k−1} ≤ o_k + c_k. So any number of arms, if the lengths about double. 

*Five arms.* If each arm has at least c + 7 leaves, then o ≥ 2c + 7. With c₂ ≤ … ≤ c₅ the conditions for k = 5 hold: 7 + c₂ + c₃ ≤ o₄ and 7 + c₂ + c₃ + c₄ ≤ o₅ + c₅. ∎

*The limit.* With at most 2 leaves on every second node, o is at most about 3c. For six equal arms the fifth would have to start at depth 3c or more, at the very edge or beyond it, with no room to avoid the middle slots. With one leaf, o is about 2c, and five equal arms meet the edge in the same way.

**Proof of Corollary 3.** The depth d of any node is at most N − 1, with N the size of the tree so far. A half-comb of n nodes has o ≥ n/4 (if x is F: every F node brings at most two leaves and one B node; if x is B even o ≥ n/2). With n ≥ 8N this gives o ≥ 2N, so 2d ≤ 2N − 2 < o − 1. ∎

**Test on whole trees.** [`build.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/build.py) builds the lines from the fixed table [`rings2_12.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/rings2_12.txt) (7,338 lines) and `more2.txt` and tests each whole line from the definition: all lengths once, tree connected.

| sampled test | cases | wrong | failed |
|---|---|---|---|
| any slot, words of 14 nodes or more, to 200 letters ([`t1.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/t1.py)) | 1,549,213 lines | 0 | 0 off the middle |
| 3 or 4 arms, equal and unequal ([`t2.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/t2.py)) | 13,268 trees | 0 | 0 |
| 5 arms, equal and unequal ([`t3.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/t3.py)) | 16,276 trees | 0 | 0 |
| grown trees, up to 3,128 nodes ([`t2.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/t2.py)) | 4,995 trees | 0 | 0 |

## 4. The candidate induction hypothesis: two free ends

The statement that carries the hub is about one arm with two ends, not about the hub:

> **Two free ends (Observation, not a theorem).** In a bushy arm, for every slot of the first node x and every depth of the last node y there is a throat line with both, except: a parity rule, x and y may not claim the same slot, and small words.

* For a **bare** path this **fails** as badly as it can: slot t forces depth t. The leaves are what makes the ends free. Each leaf shifts the balance of the two colours by one.
* One free end (Theorem 1) finishes the arms at a hub. Two free ends would let an arm be a *link* between two hubs.
* The middle slot is special because turning inside out leaves it where it is, so the main move is lost there. It is usually reachable all the same: in the run of `base.cpp` with 3,945,289 words, the listed moves miss it for 720 words of 14 or more nodes.

## 5. Several arms open at once

A **closed round** for k open combs: one ring holds r new spine nodes with their leaves for each arm, and the k open ends have the same depths after it as before. Then it can be repeated for ever. Found or excluded by a constraint solver ([`round.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/round.py)); all splits of the ends between the two sides were tried.

| one leaf per spine node | k = 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| r found | 2 | 4 | 3 | 4 | 3 |
| ring size | 8 | 24 | 24 | 40 | 36 |
| excluded | r = 1 | r = 2 | r = 1, 2 | r = 2 | |

The found r is not claimed to be the least. For odd k the program cannot ask for odd r (each end changes sides every step), so r = 3 is open for k = 3, 5.

With two leaves on every spine node r = 2 is enough for k = 2, 3, 4, 5 (rings of 12, 18, 24, 30 nodes).

* **Two ends, the whole round:** `A2 a1 b1 B2 | B1 A1 b2 a2` (capitals: spine nodes, small: their leaves). Open ends at depths 0 and 3, before and after.
* **How ring size grows with k.** A ring that serves an end at depth D has more than D nodes, and k ends on two sides reach depth at least ⌈k/2⌉ − 1. So at least linear in k; the rounds found are linear too, 6 to 8 nodes for each arm. For fixed k ≤ 6 the size is **bounded** in the length of the arms.
* **What the arms must do.** For a finished node with e brackets count 2 − e. For k open combs these numbers add to 2 − k a round, which forces the leaves to lie on average k − 1 farther from the throat than their spine nodes. Rings that serve one arm at a time, in turn, had to grow exponentially for 3 or more ends.
* **What is missing for a theorem "any k combs of any lengths":** entering the round from the hub, and closing the arms at different times. Rounds are for equal progress on all arms.

## 6. Where it breaks, and dead ends

* **Many leaves on one node.** A double star with many leaves on both nodes: the first node cannot stand on the inner slots of its side, for any size. So "any slot" **fails** without a bound on the leaves. With at most 2 extra nodes in each bush (all words to 15 nodes) the exceptions die out: 176, 159, 111, 59, 16 words for 11 … 15 nodes. With at most 3 they are still rising at 13 nodes.
* **Clones and siblings** (question 2c) do not mend this for several open arms. A leaf can be copied without limit only if it comes off the ring alone. Rounds in which every leaf does are excluded for k = 2 (r = 2, 3, 4, 6) and k = 3 (r = 2, 4, 6), and in pairs for k = 2 (r = 2, 3, 4) and k = 3 (r = 2, 4) ([`cleanround.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/cleanround.py), [`pairround.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/pairround.py)).
* **Half-combs with up to 3 leaves on a node.** Unfinished. The step does not close with rings of 12 or 13 nodes (the machine passed 16 million states with cases still open), and in the base (at most 17 nodes in x's colour, 366,341 words) the listed moves miss 870 slots off the middle. Larger rings are needed: going from 1 leaf to 2 needed rings of 12 where 10 had been enough.
* **Leaves on any spine nodes** (at most one each). By composition to 31 nodes ([`closure.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/closure.cpp)): every slot but the middle, for all words of 14 or more nodes outside the parity class (x of even degree, all others odd). **Observation, n ≤ 31.** Corollary 2 would follow for such arms, with the sizes balanced as in the general condition of §3. The proof above breaks on words like (10)^m(01)^m: leaves first on one colour, then on the other. A small chip is not enough there.

  **The exact missing step, the drift lemma.** For a word of even length let the drift be (nodes of y's colour) − (nodes of x's colour). *With x on slot 0, y can have every depth 0 … drift. With x on slot 1, every depth 1 … drift + 1, parity aside.* Checked by composition for all words to 26 nodes ([`blemma.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/blemma.cpp)), and 38 left-over cases of 14 to 20 nodes one by one ([`oneline.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/oneline.cpp); the 37 lines are in [`extra01.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/extra01.txt)). For slot 0 the exceptions are 11 cores of at most 13 nodes, with bare pairs `00` in front; for slot 1 the last one is `0000001111`, depth 2, 14 nodes. A long chip with the right drift would replace the small one. A first attempt at a finite check of the lemma did not close: behind a long bare stretch it has to look ahead without a bound, because there slot and depth are locked, and its machine has too many states.

## 7. Commands

```sh
cd src/hub && mkdir -p out
for f in step base slots closure longc blemma oneline one1 ringlines; do g++ -O3 -march=native -fopenmp -w -o out/$f $f.cpp; done
./out/step 2 12 9                      # induction step, both kinds of first node
./out/base 2 12 b 22; ./out/base 2 12 m 18     # base
echo 0002000100 2 | ./out/one1         # one line, exact search
./out/ringlines 2 12 > rings2_12.txt   # the fixed table
python3 ex.py                          # the two examples
python3 t1.py 1 50 30; python3 t2.py 1 50 60; python3 t3.py 1 40 60   # whole lines, tested from the definition
./out/closure 12 31                    # all words with at most one leaf per node
python3 round.py 3 4 2                 # closed round, k = 3, r = 4, 2 ends low (needs ortools)
```
