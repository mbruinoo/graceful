# All lobsters with at most 3 edges per node: a first test (Part 1)

**Found.** Two things are missing from [Statement T](ANYLETTERS.md) to reach every lobster with at most 3 edges per node, and they behave very differently.

* **The Y (a node that carries two leaves) looks like a bigger catalogue, not a new obstruction.** Nearly every ending tried has a block (§1: 5 were left when blocks stopped at 20 nodes), but blocks of 20 to 24 nodes are needed for the inner pairs, where Statement T needed 16 (and 19 for its far pairs).
* **Long bare runs at both ends are a real obstruction for low pairs.** In a block made of bare spine nodes the two depths obey an exact law, and it drives them to zero. The labellings themselves disappear too: the low pairs that are truly impossible spread as the runs get longer.

**Status.** Everything here is an **Observation** from a quick test with one program; the law in §2 has a two-line reason. Brief: [`2026-12-26_lobster_all_deg3.md`](../../notes/briefs/2026-12-26_lobster_all_deg3.md). Words as in [ANYLETTERS.md](ANYLETTERS.md) §6, with letter **3** = a spine node carrying a node with two leaves (4 nodes in all). An **ending** is one way of reading letters from both ends until each strand has 15 nodes or more.

## 1. Letter 3, no three bare spine nodes in a row

**Which pairs are missed at small sizes** (all words with a 3 and no 0 0 0; pairs parity excludes left out; [`missed.cpp`](deg3/missed.cpp) on the lists of [`pairs.cpp`](pairs.cpp)). In class K everything outside "one end at 0, the other at most 4" is possible from 19 nodes on. With a 3 this comes later:

| nodes | (2, 3) | (3, 5) | (4, 5) | (5, 6) | (0, 5) |
|---|---|---|---|---|---|
| 17 | 310 | 218 | 124 | 0 | 298 |
| 18 | 164 | 188 | 136 | 12 | 160 |
| 19 | 94 | 100 | 100 | 26 | 50 |
| 20 | 52 | 26 | 30 | 36 | 12 |
| 21 | 16 | 2 | 4 | 8 | 2 |

(Ordered pairs of 205,372 words at 21 nodes. The search left 103 pairs undecided there and 68 at 20, so the last two rows are upper bounds.) So a statement like T should start a little above 21 nodes. No lobster with a 3 and no 0 0 0 at 13 to 21 nodes is without an α-labelling.

**Blocks for the inner pairs** ([`caps.cpp`](deg3/caps.cpp), rests taken as free of parity). For ends on (2, 3), number of endings that no block of the table meets:

| largest block | class K (0, 1, 2) | with letter 3 |
|---|---|---|
| 13 | 55 | 376,311 |
| 14 | 0 | 360,391 |
| 15 | not run | 350,663 |

That looks hopeless but is not. The endings left over were then searched one at a time with larger blocks:

| letters | ends | endings left at 15 | searched | without a block | largest block used |
|---|---|---|---|---|---|
| 3 only | (2, 2) | 1 | all | 0 | 20 |
| 2, 3 | (2, 3) | 252 | all | 0 | 19 |
| 1, 3 | (2, 3) | 218 | all | 0 | 24 |
| 0, 3 | (2, 2) | 229 | all, blocks to 20 | 4 | 20 |
| 0, 1, 2, 3 | (2, 3) | 350,663 | 134 at random, blocks to 20 | 1 | 20 |
| 0, 1, 2, 3 | (2, 2) | 193,987 | 61 at random, blocks to 20 | 0 | 20 |
| 0, 1, 2, 3 | (1, 2) | 524,633 | 178 at random, blocks to 20 | 0 | 19 |
| 0, 1, 2, 3 | (1, 1) | 553,186 | 191 at random, blocks to 20 | 0 | 18 |

Most need 16 to 18 nodes. The single random failure starts 3 1 3 1 1 1, the family that needs 24 in the third row.

**Parity.** All nodes of letters 1 and 3 have 1 or 3 neighbours, so by the reason in ANYLETTERS.md §3 a word is bound when its middle uses **only 1 and 3, in any order**, or is 2 0 2 0 …. There are infinitely many middles without a period, so "four more letters change nothing" is not enough. It should be replaceable by a simpler fact (sketch, not checked): a block made only of 1s and 3s keeps the parity by itself, so only the first letters 0 and 2 at the ends matter.

**What it would cost.** The step needs a table of blocks to 16 nodes and some 10⁵ to 10⁶ single blocks of 17 to 24, a few to some tens of hours of computing. The harder part is the base. If T starts near 24 nodes and blocks have up to 24, the step starts near 48, and going through every word one at a time stops being possible near 34. Between them only the words with a hard ending may be listed, or the rest must be allowed below 24 nodes with its few exceptions known.

## 2. Bare runs of any length

**The law.** Take a block of k bare nodes, x on the left and y on the right, with c and c′ places used on the two sides, first ends on p, q and inner ends a and b below the top. When c = c′ = k/2:

> a + b = p + q + 1 − k/2.

*Reason:* add up the edge sums 0, …, k − 3. Every node counts twice except the four ends, which count once, and all places used are known. So the total fixes p + q + (places of the inner ends). ([`barelaw.cpp`](deg3/barelaw.cpp): 913 table entries to 14 nodes, unequal sides included, none against the law.)

So each two bare nodes cost one step of depth. If both ends of the word are bare runs longer than about p + q + 1 nodes each, no block made of the runs can get past them. The catalogue test says the same: with letters 0 and 1 and bare runs free, the pairs (1, 1), (1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (2, 4) fail, in one order or both, on the ending 0 0 0 … / … 0 0 0.

**It is not only the method.** Share of words for which the pair is truly impossible or excluded by parity, all lobsters with at most 3 edges per node and 17 or 18 nodes, by the shorter of the two bare runs at the ends:

| shorter end run | words (same side / different sides) | (1, 1) | (1, 2) same side | (1, 3) same side | (2, 3) same side |
|---|---|---|---|---|---|
| 2 | 3,072 / 3,073 | 0.01 | 0.00 | 0.00 | 0.00 |
| 3 | 828 / 826 | 0.51 | 0.02 | 0.00 | 0.00 |
| 4 | 222 / 223 | 0.52 | 0.08 | 0.00 | 0.00 |
| 5 | 60 / 60 | 0.53 | 0.36 | 0.06 | 0.00 |
| 6 or more | 21 / 21 | 0.57 | 0.33 | 0.14 | 0.00 |

So a statement that allows 0 0 0 at the ends cannot promise a fixed list of low pairs. Its corner must grow with the shorter end run. A bare run at *one* end, or in the *middle*, is not ruled out by any of this.

## 3. Side test: caterpillars (letters 0, 1), bare runs free

Blocks to 14 nodes, cuts to 17: of 288 pairs, 266 are met by every way of reading letters. The 22 others are 15 low pairs that fail because of two long bare ends (§2), and 7 with larger places ((0, 5), (4, 5), (3, 7), (4, 6) to (4, 9)) that may need larger blocks. The 266 are not yet a result: many of their steps ask the rest for one of the low pairs, and by §2 those are not always possible. A true statement for caterpillars needs a corner that depends on the end runs. If the end runs are kept short, the method should go through as for class K (not run). It says nothing about inner nodes, which is what the theorem with 14,000 is about.

## 4. Not checked

* Rests are taken as free of parity throughout; no base; one program; samples where the tables say "at random".
* The pairs with q ≥ 5 and letter 3 were run only with blocks to 15 and cuts to 17 nodes: most still fail for want of longer pieces. They were not searched further.
* Younso's preprint (hexagon 2611.01156) claims that all lobsters with at most 3 edges per node are graceful, so nothing here is new on existence.

## 5. How to run

```sh
cd src/lobster/deg3; for f in missed blocks caps barelaw; do g++ -O3 -march=native -pthread -o $f $f.cpp; done
cd .. && g++ -O2 -pthread -o pairs pairs.cpp && mkdir -p t && DUMP=t/L ./pairs 22 3 100000 Y22.txt 1 && cd deg3    # exact pairs with letter 3
./missed 2 < ../Y22.txt                                      # table of section 1
./blocks 15 W.lst b15 4                                      # block table, letters 0..3, 5 min
COUNT=1 PAIR=0,2,3 SAMPLE=3000 EFFORT=3000 ./caps 15 b15 ../t W.lst 3 13 20 out     # PAIR = side,p,q; ALPH=13 restricts the letters
BARE=1 LET=1 ./blocks 14 W.lst c14 4; BARE=1 LET=1 ./barelaw 14 c14 W.lst            # caterpillars, bare runs free
```
