# Referee slot_B: hubs with long arms ([`src/hub/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/WRITEUP.md))

## 1. Verdicts

**Theorem 1 and Corollaries 2 and 3 hold.** I found no gap in any of the three. My own programs give the same finite check. Corollary 3 can be made much stronger (§3).

| Claim | Verdict |
|---|---|
| Three moves (ring lemma, inside out, chip) | **NO GAP FOUND** |
| Theorem 1, induction step | **NO GAP FOUND**; own program, same thresholds 22 and 18 |
| Theorem 1, base | **NO GAP FOUND**; own program, same word counts. One harmless slip in `base.cpp` (§2) |
| The six impossible words | **NO GAP FOUND**; exact search, all half-combs to 16 nodes: these six and no others |
| Hanging rule, arm with a throat | **NO GAP FOUND** |
| Hanging rule, *last arm*: "d ≤ o + c − 1 is enough" | **GAP REPAIRED**: right if the arm starts with a bare node. If not, add "d ≤ o − 1 or d ≥ c". The corollaries use only bare-first arms |
| Corollary 2, four arms | **NO GAP FOUND** |
| General rule for k arms; five arms | **NO GAP FOUND** (all arms start bare) |
| Corollary 3, factor 8, "any node" | **NO GAP FOUND**. Any node is right, leaves and deep nodes included. The factor drops to 4, or to about 2, and the start can be **any** graceful tree |
| Closed rounds, k = 2 to 6 | **NO GAP FOUND**; all replayed. The case k = 3, r = 3, left open there, **exists** (ring of 18) |
| Excluded rounds | **NO GAP FOUND**; own solver model agrees on each |
| Candidate "two free ends", as worded | **FALSE at every size**: the corner pairs of §5 are missing. A corrected wording survived everything I threw at it |

**Literature, in one line:** for bare arms the method and nearly all the trees are in print (Shan and Zhong, May 2026). For arms with leaves I did not find Theorem 1, nor most trees of Corollaries 2 and 3. The search was moderate, with several papers out of reach (§6).

## 2. Theorem 1, line by line

A line is written by distances to the throat. A bracket between nodes at distances a and b has length a + b − 1.

* **Ring lemma.** Say w is at depth t, and x on slot t of a piece with o + c = n nodes. Between w and x lie t nodes, then the c nodes of w's side, then o − 1 − t nodes. So the bracket has length n. Every old bracket passes over the whole piece, so it grows by n. **w sinks by exactly c**, the number of nodes of the piece in w's own colour. So does every node on w's side. Nodes on the other side sink by o.
* **Which side the entry slot is on.** x lands opposite w, and its slot is counted from outside on its own side. This is what Theorem 1 supplies. Side and slot are both right.
* **Inside out.** L goes to n − L, slot s to l − 1 − s. The middle slot is the only fixed one.
* **Reduction to T ≤ R.** From 2t < l − 1 we get 2T ≤ l. If x is bare, R = l − T ≥ T. If x is an F node, at least T F nodes are still to come and a bare node stands before each, so R ≥ T.
* **The table for T′ and R′** is right in both rows. The chip ends at an F node, so the slot asked of the rest is c_y − 1 − e with c_y the number of F nodes in the chip.
* **The induction.** The rest starts with a bare node and has R′ ≥ 10 nodes of that colour, so it has more than 11 nodes. The slot is off the middle, and the word is shorter. Words with at most 22 such nodes are in the base, larger ones in the step. The rest always starts bare, so F-first words are needed only once, at the front.
* **Look-ahead past the end of the word.** The write-up does not discuss this. It is harmless: a usable cut has R′ ≥ 10, so it lies strictly inside the word.
* **Caps in the finite machine.** For large counts, the condition for all R ≥ T is linear, and a chip meets the middle at a single R. I tested this numerically instead: 48 values of the F count, every R to T + 90 and beyond, for every set of options that occurs.

| Check | Worker | Mine ([`mystep.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/mystep.cpp), [`mybase.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/mybase.cpp)) |
|---|---|---|
| Largest T + R not covered, bare-first / F-first | 22 / 18 | 22 / 18 |
| Base words | 3,945,289 and 6,542,365 | the same |
| Words the moves miss | 15 | 7 |

**Why 7 and not 15.** `base.cpp` tests `z<ls` where it means `z<lx`: it compares the slot in the chip with the size of the *rest*. This only throws options away, so nothing proved is affected. With that one character changed, the worker's program also misses only one word of 14 or more nodes, `0000000102020`. So `more2.txt` needs 2 lines, not 18. All 18 lines are correct.

**The middle slot.** Exact search to 16 nodes: from 11 nodes on, it is missing only for `000020000` (11), and for `0000000000000` and `000000000001` (13).

**Whole lines** built by my own [`build_B.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/build_B.py) and tested from the definition: 51,620 lines to 240 nodes, 0 wrong, 0 not built.

## 3. The hub

**Last arm: the gap and its repair.** Let the arm have m = o + c nodes on neighbouring slots, and v have d nodes between itself and the block. The bracket v–x must have length m, so x stands m − 1 − d places from v's end of the block. A throat line puts x on place t or m − 1 − t with t ≤ o − 1. So we need d ≤ o − 1 or d ≥ c. If c ≤ o this is no condition. If the arm starts with an F node, c can exceed o: for `20202020`, o = 4 and c = 12, so depths 4 to 11 are not served by this argument. The statement itself may still be true, by lines without a throat: exact search found one in all 763 such cases on 11 to 13 nodes.

**Corollary 2.** With the k = 4 numbers: v has depth t₀ in 0 … 5. The later starts are t₀, t₀ + c₂ and t₀ + c₂ + c₃, each inside its bound. The forbidden values are at most 1 + 1 + 1 + 2 = 5 of the 6. The general rule for k arms forbids at most k + 1 of k + 2 values. Five arms need c₁ > 5: this holds, since c + 7 ≤ 2c gives c ≥ 7. My builder, at the smallest allowed sizes and above: 74,666 trees with four arms and 37,791 with five, 0 wrong, 0 not built.

**Corollary 3 as stated.** The depth is at most N − 1, o ≥ n/4 ≥ 2N, so the slot exists and is before the middle. The ring lemma holds for *every* node w. So "any node" is right.

**A stronger form (argument in full).**

> Let G be **any** graceful tree on N nodes, throat or not, and v any node of it. A half-comb with n ≥ 11 nodes, o of them in the colour of its first node x, can be hung on v if **o ≥ N + 1**, or if **o is even and o ≥ (N + 1)/2**. The result is graceful.

*Argument.* Put the graceful line of G into the throat of the arm, instead of the arm into a throat of G. All arm brackets grow by N and G keeps 1 … N − 1. Let p be the number of nodes of G on one side of v. If x is on the other side of G at depth p, then between v and x lie N − 1 − p nodes of G and p nodes of the arm, so v–x has length N. We may read G from either end, so take p ≤ (N − 1)/2. Slot o − 1 − p exists if p ≤ o − 1, and it is off the middle if 2p ≠ o − 1. Both conditions on o ensure this: the first by size, the second by parity. Theorem 1 gives the arm's line. ∎

* **The factor.** A half-comb has o ≥ n/4, and o ≥ n/2 if it starts bare. So n ≥ 4N + 1 is always enough. If o is even, n ≥ 2N + 2 is enough. If moreover the arm starts bare, n ≥ N + 1 is enough.
* **The start.** By this and the check to 35 nodes, one can start from any tree on at most 35 nodes, not just from a half-comb.
* **Repetition.** The new line has no throat in general, and none is needed.
* This is Shan and Zhong's Theorem 2 with a path replaced by a half-comb (§6).
* Tested on whole trees: 1,711 steps at the tight even bound to 3,745 nodes, 682 steps at o ≥ N + 1 to 5,966 nodes, starting from random graceful trees; 1,011 steps with a throat and o ≥ N to 5,905 nodes. 0 wrong.

## 4. Closed rounds

[`rounds_B.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/rounds_B.py) is my own model. [`replay_B.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/replay_B.py) replays pictures printed by the worker's programs. Each round was stacked six times and all lengths checked.

| Leaves per spine node | k = 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 1: replayed | r = 2 | r = 4, and **r = 3** | r = 3 | r = 4 | r = 3 |
| 1: excluded | r = 1 | r = 1, 2 | r = 1, 2 | r = 2 | |
| 2: replayed | r = 2 | r = 2 | r = 2 | r = 2 | |

* **k = 3, r = 3 exists.** The round may close to its own mirror image, and then the next one is laid mirrored. That is what the worker's program could not ask for. Ends at left 0, left 2, right 4:
  `a1 A2 c2 a3 C3 b1 b3 C1 B2 | B3 B1 A3 b2 C2 c1 a2 c3 A1`
* k = 5, r = 3 stays undecided (30 s for each split).
* **Leaves k − 1 farther out on average:** right. By the exact depth law of [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), the ring's leaf depths minus its spine depths add to (k − 1)·kr, over kr leaves. The words "add to 2 − k a round" should read "add to 2 − k in total": within one round leaves and spine nodes cancel.
* "Had to grow exponentially" for rings serving one arm at a time is stated without an argument. I did not check it.

## 5. Trying to break "two free ends"

**As worded it fails at every size.** The exceptions listed there are a parity rule, x and y on the same slot, and small words. These are missing:

1. **Even number of spine nodes, at least 4.** x and y are on opposite sides. They cannot both be outermost: the longest bracket joins the two outermost nodes, and x, y are not neighbours. They cannot both be beside the throat: the bracket of length 1 joins those two.
2. **Odd number of spine nodes, at least 5, both ends bare.** x and y are on the same side with one bracket each. They cannot be on slots 0 and 1. Say x is on 0. Then its only bracket is the longest, to the outermost node r opposite. The next length joins slot 1 to r, or slot 0 to the node after r. The second would be another bracket at x. The first makes r a neighbour of both ends. By turning inside out, the two innermost slots fail as well.

**Corrected wording (Observation).** *In a half-comb where every F node has 1 or 2 leaves, every pair (slot of x, depth of y) occurs, except same slot, 1 and 2 above, and small words.*

* Exact, all such words to 17 nodes: from 12 nodes on there is no other exception.
* 423 random and near-corner pairs on words up to 56 nodes, plus 17 pairs that composition had missed (22 to 56 nodes): **all exist**. Every line was tested from the definition ([`attack.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/attack.py)).
* I could not break it.

**"Bushy" must be defined.** With few leaves the ends stay locked. Share of pairs missing among all half-combs with the given number of leaves (exact; same-slot pairs left out, corners counted):

| Leaves in all | 0 | 1 | 2 | 3 | 5 | 7 |
|---|---|---|---|---|---|---|
| 12 nodes | 83% | 42% | 35% | 20% | 7% | |
| 14 nodes | 86% | 39% | 28% | 18% | 8% | 0% |
| 16 nodes | 88% | 37% | 24% | 16% | 8% | 3% |

## 6. Literature

### What was opened

| Source | How read | What it gives here |
|---|---|---|
| Gallian, [DS6](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6), 29th ed., 6 Nov 2026 | **opened**, tree and α sections read | the map for the rows below |
| Shan, Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) | **opened**, Theorems 2 and 3 read | **The closest relative.** Thm 2: a path on n nodes, n not 1 mod 4, joined to any node u of any graceful graph with f(u) + ⌊n/2⌋ + 1 ≤ n. Thm 3: spiders whose legs about double |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) | **opened**, §2.1–2.7 read | states the results of the next five rows |
| Rosa 1967, 1977 | via Superdock | caterpillars; class F (caterpillar arms at v, all but one alike); two bare arms and one caterpillar arm |
| Cattell, [Discrete Math. 307 (2007)](https://www.sciencedirect.com/science/article/pii/S0012365X07001215) | via Superdock, Shan–Zhong, DS6; paper blocked | **Theorem 1 for bare paths**, for every node: all slots but one middle slot |
| Flandrin, Fournier, Germa | via Superdock | paths, any node, any label, throat not asked |
| Huang, Kotzig, Rosa 1982; Hrnčiar, Haviar 2001 | via Superdock | gluing at label 0; a caterpillar can be glued on there; trees with at most 4 leaves |
| Chung, Hwang; Stanton, Zarnke; Burzio, Ferrarese; Sethuraman, Jesintha | via Superdock and DS6 | equal-degree caterpillars have every node at 0; copies of one tree; edges subdivided; equal-diameter caterpillars with degrees of one parity |
| Koh, Rogers, Tan; Bahls, Lake, Wertheim; Jampachon, Nakprasit, Poomsa-ard; olive, bamboo and banana trees | DS6 entries only | equal pieces, or bare arms, or stars |
| Saengsura, Poomsa-ard 2025 | search snippet and Shan–Zhong | spiders with doubling legs |
| Dumitru, Nacu, [2612.05303](https://hexagonmath.org/2612.05303v1), not peer reviewed | **opened**, first pages | spiders with at most 11 legs of length 2 or more |
| Younso | [`younso_read.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/younso_read.md) | marked-node bridge (2611.01156 §6); many nearly equal bare arms; "all large trees", no size given |
| [MathWorld](https://mathworld.wolfram.com/GracefulTreeConjecture.html) | **opened** | cites Fang's blog post of 2012: all trees to **39** nodes, called unpublished there |

**Wanted, not reached:** Venkatesh and Balasubramanian 2018 and Guruswamy and Varadhan 2020 (both on joining caterpillars: **the main risk to "not found"**); Barrientos and Minion; Kotzig 1973; Koh, Rogers and Tan. From DS6 and snippets, the recursive attachment method hangs a copy at *every* node of degree 2 or more, which is a different class. There was no MathSciNet or zbMATH.

### Which trees were known

* **Corollary 1 (Theorem 1).** The trees are caterpillars, so graceful since Rosa 1967. The prescribed slot is Cattell's for bare paths. For words with leaves: slot 0 is Classical; every other slot **not found**.
* **Corollary 2.** Known: at least three of the four arms alike (Rosa's class F); all arms of equal length with only 0 or 2 leaves on each node, and none on v (Sethuraman and Jesintha, as DS6 describes it). The rest **not found**.
* **Corollary 3.** Known: all arms bare on one hub (Shan and Zhong); bare arms on arbitrary nodes follow from their Theorem 2 with Cattell's exception avoided. One arm on a host whose node v can carry label 0: gluing (Huang, Kotzig and Rosa). Van Bussel checked such labels to 18 nodes outside his exceptional class ([`LITERATURE.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/LITERATURE.md)). Arms with leaves on larger hosts: **not found**.

### Smallest trees not found

"Not found" means: not in a published class I could identify, after a moderate search. It is not a claim of novelty.

| Set | Nodes | Example (arms at v) |
|---|---|---|
| General rule of Corollary 2 with **three** arms, beyond the published check to 35 | **36** | `01010101`, `0101020`, `01020100` |
| The same, beyond the unpublished check to 39 | **40** | `01010101`, `0101020`, `010100010100` |
| Corollary 2 as headlined, four arms (65 is its smallest size) | **65** | `0101010102`, `0101010201`, `0101020101`, `0102010101` |
| Corollary 3 with factor 8 | about 171 | host of 19 nodes with an arm of 152; I did not chase Van Bussel's exceptional hosts |

Below 36 nodes every tree is graceful by Fang's check. Lines for all three examples were built and tested ([`hub_B.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_slot_B/hub_B.py)). The one on 36 nodes, v on slot 4:

```
4-28 3-28 3-29 3-30 2-30 2-31 2-32 1-32 1-33 1-34 0-34 0-35 | 4-27 5-27 5-26 5-25 6-25 6-24
6-23 7-23 7-22 7-21 7-20 | 4-16 9-16 9-15 9-17 8-17 8-19 8-18 8-13 10-13 10-14 10-12 11-12
```

## 7. Suggested changes to the write-up

1. Last arm: add "for an arm that starts with a bare node; otherwise d ≤ o − 1 or d ≥ c".
2. Corollary 3: state the stronger form of §3, and credit Shan and Zhong for the bare case and Cattell for bare paths.
3. `base.cpp`: `z<ls` to `z<lx`.
4. Two free ends: add the corner exceptions, and define "bushy".
5. §5: add k = 3, r = 3, and mend "2 − k a round".

## 8. Commands

```sh
cd tools/meet/referee/work_slot_B && mkdir -p /tmp/sb
for f in small mystep mybase dump lastarm twofree twobig byleaves; do g++ -O3 -march=native -fopenmp -w -o /tmp/sb/$f $f.cpp; done
/tmp/sb/mystep; /tmp/sb/mybase b 22; /tmp/sb/mybase m 18     # induction step; base
/tmp/sb/small 16; /tmp/sb/lastarm 13; /tmp/sb/twofree 17; /tmp/sb/byleaves 16
/tmp/sb/dump > /tmp/sb/table.txt
for w in slots arms4 arms5 grow growany growtight; do python3 build_B.py /tmp/sb/table.txt 1 40 $w; done
python3 hub_B.py /tmp/sb/table.txt 01010101,0101020,01020100
python3 rounds_B.py 3 3 1 40; python3 replay_B.py            # needs ortools
python3 attack.py /tmp/sb/table.txt 1 75
```
