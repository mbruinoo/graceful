# Lobsters with at most 4 edges per node: which have an α-labelling

**Conjecture (27 Dec 2026).** Every lobster with at most 4 edges per node and at least 26 nodes has an α-labelling,
unless it has the parity property (§2). Below 26 nodes there are exactly 201 further exceptions, with 8 to 25 nodes.

**Observation (3 to 27 nodes, every such lobster).** The trees with no α-labelling are exactly the parity family of §2
and the [201 listed trees](deg4/exceptions.txt). The last ones have 25, 24, 23, 23, 22, 21 and 21 nodes. At 26 and 27 nodes there is none but the
parity family. Two separate complete searches agree tree by tree up to 21 nodes; from 22 to 27 nodes the labellings are
stored and were tested by a second program, and the five exceptions there rest on complete search by two independent programs (§8).

**Why it matters.** If the Conjecture holds, the answer to Question 6.2 of Brinkmann, Crevals, Mélot, Rylands and
Steffen (2012), whether the parity property is the only obstacle for large trees of bounded degree, is yes for
lobsters at 4 edges per node, as [README §43.3](../../README.md) proves at 3. No family without the property was found that goes on for ever.

![the parity family, and the seven largest other exceptions](../../figures/lobster_deg4_exceptions.png)

**What is missing.** An argument for all sizes. The table used here labels every long tree it was given, but its finite graph was not
closed (§5).

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word | the lobster read along its spine, one letter for each inner spine node; both spine ends are leaves. Written with a last letter `e` for the far end leaf | `eaee`: 7 nodes, the spider with three legs of 2 nodes |
| letters `0`…`9` | two branches at the spine node; the two branches carry (0,0), (0,1), (0,2), (0,3), (1,1), (1,2), (1,3), (2,2), (2,3), (3,3) leaves | `0` = two leaves on the spine node |
| letters `a b c d e` | one branch carrying 1, 2, 3, 0 leaves; `e` = bare | `a` = a path of 2 nodes hanging at the spine |
| cap | the first end leaf of the spine | |
| own number | in an α-labelling, a node's number counted from 0 within its colour. An edge then has a sum of two own numbers, and the sums are 0, 1, 2, … once each | |
| place | the own number of the last spine node counted from the end of its colour where the next piece is joined | place 0: that node has the outermost number of its colour |
| block, row | a stretch of the spine with such numbers, from place p to place q; one line of the table | `B 0 e 0 1 0` |
| ending | the last few letters of a word | `d9e` |
| promise | "this ending can still be finished from here", carried along with the places | §5 |

## 1. Method

As in README §43.3: blocks joined along the spine. Two joins, both keep the gap with every arc above it
([check](../../tools/meet/referee/degree4_claim_check.md)): the ring step (Younso, hexagon 2611.01156) and the join at a shared spine node (the
degree-four repository of sparklesviii23, Dec 2026; the idea is used with credit, none of its code or data). All rows here are our own search
([`blocks.cpp`](deg4/blocks.cpp)).

## 2. The parity property, by hand (the obstacle is Classical: Brinkmann et al. 2012, Thm 1.1)

**Statement.** A lobster with at most 4 edges per node has the parity property exactly when it has a word x₀y₁x₁y₂…y_t x_t with each x bare or with two leaves
(`e`, `0`), each y with a path of 2 nodes or a node with three leaves (`a`, `c`), and **t odd**. Such a tree has no α-labelling.

*Why.* Let m be the number of edges, and k and l the sizes of the two colours. Add up the edge sums: 0 + 1 + … + (m−1) = Σ (edges at v) · (own number of v).
Suppose all nodes of the first colour have an even number of edges and all of the second an odd number. Mod 2 this
says m(m−1)/2 ≡ l(l−1)/2.

* *Which trees.* All leaves have the second colour. A spine node of the first colour has 2 or 4 edges; its branches have the second colour, so their own leaves would have
  the first colour, and there are none: `e` or `0`. A spine node of the second colour has 3 edges, and its one branch has 2 or 4: `a` or `c`. The spine starts and ends with a
  leaf, so the word starts and ends with the first kind.
* *The count.* Let there be e nodes `e`, z nodes `0`, a nodes `a`, c nodes `c`; e + z = t + 1, a + c = t. First colour: k = 2t + 1. m = 2(e + a) + 4(z + c), so
  m(m−1)/2 ≡ e + a. l = m + 1 − k = 2e + 4z + 2c, so l(l−1)/2 ≡ e + c. The two differ by a + c = t mod 2. So t odd
  means there is no α-labelling. ∎
* If all degrees are odd (`b`, `d` only), then m ≡ k ≡ l, l is odd, and the equation always holds; both colours even is impossible in a tree.

Trees in the family by number of nodes 7, 9, …, 25: 1, 1, 1, 1, 1, 3, 7, 10, 11, 12 (odd sizes only); the general test finds the same trees.

## 3. The exceptions

| Nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| parity family | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 3 | 0 | 7 | 0 | 10 | 0 | 11 | 0 | 12 | 0 | 24 |
| others | 0 | 2 | 3 | 7 | 10 | 16 | 20 | 23 | 27 | 25 | 24 | 19 | 13 | 5 | 2 | 1 | 2 | 1 | 1 | **0** | **0** |

The seven largest: `090e0e`, `09deeede`, `090eeede`, `090edede`, `090eee0e`, `090ede0e`, `090e0e0e`. Each has a spine node with two branches of three leaves, next to a spine node with two
leaves, near one end, and little else.

## 4. Checks

| Check | Result | Program |
|---|---|---|
| Complete α search, trees made leaf by leaf (no words), 3 to 21 nodes | 419,366 trees at 21 nodes; exceptions the same as in §3, tree by tree | `whole.cpp` of the [claim check](../../tools/meet/referee/work_degree4_claim) |
| Every word with n nodes run through the table; what it misses is searched directly | 22 to 27 nodes; at 27: 210,794,936 words, 62 parity words, 24,623 trees asked directly, all labelled; at 26: 94,916,890 words, 12,947 trees asked, all labelled | [`sizes.sh`](deg4/sizes.sh) |
| The exceptions with 22 to 25 nodes: complete search | none has an α-labelling | `blocks.cpp`; a second, independent program agrees on all five (§8) |
| Every row tested from the definition | 3,797,749 rows, 0 wrong | [`check_rows.py`](deg4/check_rows.py) |
| Whole trees built from the table and tested from the definition | 2,100 random long words (periodic, few letters, long bare stretches), 19 to 2,773 nodes: all built, 0 wrong | `build.py … alpha` |
| Long words through the table, no building | 6,000 random and periodic, 0 missed; 200,000 with the worst starts and endings: misses fall from 15% at 9 letters to 1 in 16,465 at 17 and 1 in 8,455 at 18; 0 of 75,024 at 21 letters and more | `tree.cpp`, `WORDS=` |

The count for 22 nodes and more is repeated by a second program in §8.

## 5. The closed argument: how far it got (open)

* **The exact finite graph** (keep everything the last blocks allow) passes 5,000,000 states and grows. Rounding the sets of
  places down to a few classes loses too much.
* **Forward from starting sets.** Say "the last spine node can take places {0,1}" (or {0,2}, {0,3}, {1,2,3,4}). Follow every continuation until one of these sets is reached again. With places alone the open
  branches stay level (about 700 to 1,500 for each of the three sets with 0, at six letters). But some endings cannot be finished from places alone: `d9e` from no place 0 to 5. So each arrival must also carry promises, about
  1,400 to 1,500 endings for each set. The promises are few: rounds at two letters stop producing new ones that are provably impossible. The cost is in the blocks that keep them: at four letters 2.8 million (word, ending) pairs were still to be asked when this stopped.
* **So** the wall is the size of the bookkeeping. No family of trees was seen to resist. A smaller set of promises, or treating the first and last few letters
  apart from the middle, is the next thing to try.

A trap on the way: trees in which every node of one colour has exactly 4 edges (`0x0x0…`, x one of `e c 9`) are missed by the table far more often than others, and three of
them, with 17, 21 and 25 nodes, are exceptions. It looks like a family with no end. It is not, as far as checked: all the others with up to 45 nodes that the table missed
got an α-labelling by direct search.

## 6. Placement: does the last spine node take chosen places? (own lead)

Not always. For two kinds of trees counting leaves only every second or every third number.

**Statement (argued by hand, not refereed).** Let T be a tree with an α-labelling and v a node of it that is to get one more edge. Count the numbers of v's colour 0, 1, …, k−1 from either end, and let x be the
number of v. Suppose that, *with the extra edge counted*, all nodes of v's colour have the same number of edges mod p, and so have all nodes of the other colour.

1. **p odd: x is a multiple of p.** For lobsters with at most 4 edges per node this happens for p = 3 with exactly these words, read from the first end leaf up to v:
   any word in `0 3 9` (every node has 1 or 4 edges); `e4e4…`; `d7d7…`.
2. **p = 2, all numbers of edges odd: x is even.** Words in `b d`.
3. **p = 2, one colour even, the other odd: x has the parity of t**, the number of branched spine nodes so far, v included. Words with `e` or `0` in turn with `a` or `c`,
   starting with `e` or `0`.

![two small examples, with every α-labelling listed](../../figures/lobster_deg4_places.png)

*Smallest examples (picture).* `ea`: a path of 5 nodes, v its middle; t = 1, so v never takes 0 or 2. `00`: 7 nodes; v takes 0 or 3, never 1 or 2.

*Why.* Let l be the size of the other colour and m = k + l − 1 the number of edges of T. Let the edges at a node number a in v's colour (the extra edge counted) and b in the other, mod p.

* *Two counts of the edges.* Each edge has one end in each colour, so m ≡ ak − 1 and m ≡ bl. T has a leaf other than v, so a ≡ 1 or b ≡ 1. If b ≡ 1, then l ≡ m = k + l − 1. If a ≡ 1, then k − 1 ≡ m = k + l − 1, so
  l ≡ 0, so m ≡ bl ≡ 0, so k − 1 ≡ 0. Both ways **k ≡ 1**. So x and k − 1 − x agree up to sign, and from which end we count does not matter.
* *One sum.* Number each colour from 0 so that the edge sums are 0, …, m−1. Adding them up node by node: m(m−1)/2 ≡ a·k(k−1)/2 + b·l(l−1)/2 − x. So x mod p is **fixed** by T, whatever the labelling.
* *p odd.* Turn the labelling round: k−1−x replaces x and it is an α-labelling again. So x ≡ k−1−x, 2x ≡ k−1 ≡ 0, x ≡ 0. ∎ (1)
* *p = 2, a ≡ b ≡ 1.* k is odd and l even. For m = k + l − 1, m(m−1)/2 = k(k−1)/2 + l(l−1)/2 + (k−1)(l−1), so x ≡ (k−1)(l−1) ≡ 0. ∎ (2)
* *p = 2, one colour even.* Write e, z, a, c for how often `e`, `0`, `a`, `c` occur; a + c = t.
  - v unbranched: e + z = t + 1, k = 2t + 1, m = 2(e+a) + 4(z+c) − 1, l = 2e + 4z + 2c − 1. The colour of v is the even one, so x ≡ l(l−1)/2 + m(m−1)/2 ≡ (e+c−1) + (e+a−1) ≡ t.
  - v branched: e + z = t, l = 2t, m = 2(e+a) + 4(z+c), k = m + 1 − 2t. Now x ≡ k(k−1)/2 + m(m−1)/2 ≡ (e+a−t) + (e+a) ≡ t. ∎ (3)

*Why no other words for p = 3.* One colour contains a leaf, so its nodes have 1 or 4 edges. The other colour then has all 1 or 4 (`0 3 9`), or all 2 (its spine nodes are bare, and the 4-edge spine nodes carry two branches with one leaf: `e`, `4`), or
all 3 (its spine nodes carry one branch, which has 1 or 4 edges; 4 would give leaves in the wrong colour, so a leaf: `d`; the others carry two branches with two leaves: `7`). The first end leaf fixes which comes first.

*What it gives.* (3) contains §2: when a tree of the family is one leaf short, x is odd, so the last node is never on an outer number. (1) never forbids a whole tree: with no extra edge, a ≡ 1 or b ≡ 1 makes the sum come out by itself.
Rules 1 and 2 hold for any tree; only the lists of words, and the count for rule 3, use that T is one of these lobsters.

*Checked.* All 522 stored places of such words (212 words, up to 17 nodes) obey the three rules ([`places.py`](deg4/places.py)).

Away from these words the places are free. **Observation**, start rows only (a place not found may exist), share of all words having each place:

| Nodes | words | 0 | 1 | 2 | 3 | 4 | 5 | all of 0 to 5 |
|---|---|---|---|---|---|---|---|---|
| 14 | 14,458 | 97.0% | 98.1% | 95.8% | 90.6% | 92.7% | 91.6% | 81.8% |
| 15 | 32,304 | 98.1% | 99.1% | 97.8% | 94.8% | 94.5% | 95.3% | 89.5% |
| 16 | 72,030 | 98.8% | 99.4% | 98.8% | 97.2% | 96.3% | 97.1% | 93.6% |
| 17 | 160,195 | 99.3% | 99.3% | 99.2% | 98.4% | 97.7% | 98.1% | 95.6% |

So a statement like README §43.1 (every place, for all but listed words) needs these forced kinds, and bare stretches after a small start, as its exceptions.

## 7. To run it again

The table (3.8 million rows, 46 MB) is in the scratch store: `python3 tools/scratch/scratch.py get deg4/alpha_rows_27dec.txt.xz rows.xz`. Rows `B p word q 1 numbers` (block) and `T S word q 1 numbers` (after the cap).

```sh
cd src/lobster/deg4; g++ -O2 -pthread -o blocks blocks.cpp; g++ -O2 -pthread -o tree tree.cpp
python3 -I check_rows.py rows.txt                       # every row from the definition, about 3 min
mkdir out; bash sizes.sh out 3 25 rows.txt              # §3; 26 and 27 take about 10 min more
python3 -I places.py rows.txt                           # §6
./blocks 4 62 6 LIMIT > table.txt;  python3 grow.py ANCHORS PROMISES DEPTH table.txt more.txt     # §5: search from nothing; one round
```

## 8. A second, independent program

[`second.cpp`](deg4/second.cpp) shares no code and no table with the others. It lists the lobsters by another description (the path left after deleting all leaves twice, with what hangs on it),
which gives every tree once with no comparison of trees. Its complete search settles the edge sums in the fixed order 0, m−1, 1, m−2, … (from both corners inwards), and
tries choices that look alike once (told apart by 64-bit hashes).

**The five exceptions with 22 to 25 nodes: none has an α-labelling** (complete search, about 17 s together).

| Nodes | Tree | Steps |
|---|---|---|
| 22 | `3.3.3-0.0-o-o-2` | 238,823 |
| 23 | `3.3.3-0.0-o-o-3` | 836,634 |
| 23 | `3.3.3-0.0-o-0-2` | 2,524,702 |
| 24 | `3.3.3-0.0-o-0-3` | 7,908,210 |
| 25 | `3.3.3-0.0-o-0.0-3` | 46,465,920 |

**The count, all trees again.** All 3 to 27 nodes, about 90 minutes on 4 cores: the same numbers as §3, and exactly the same 201 trees outside the parity family. At 27 nodes there are 50,252,663 trees, of which 24 have no α-labelling, all in the parity family; at 26 nodes there are 22,629,737, and all have one. Every labelling found is tested from the definition. (Over 21 nodes the trees with the parity property are counted by §2, not searched.)

```sh
cd src/lobster/deg4; g++ -O3 -march=native -std=c++17 -pthread -o second second.cpp
./second tree 3.3.3-0.0-o-o-2 3.3.3-0.0-o-o-3 3.3.3-0.0-o-0-2 3.3.3-0.0-o-0-3 3.3.3-0.0-o-0.0-3
./second 3 27 out.txt && python3 same.py out.txt        # the count; same.py compares the trees with exceptions.txt
```
