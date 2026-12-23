# Tips that come off alone, and any number of short legs on one node

> **Correction (23 Dec 2026).** Written before its referee reports ([`tips_A`](../../tools/meet/referee/tips_A.md), [`tips_B`](../../tools/meet/referee/tips_B.md)). §1 to §3 are **Proved** with the referees' repairs, the table's last rows computer-assisted; README §38. To correct below: a tip of H survives only if it is not q itself; the change for an odd number of legs of 3 and the bound for the pair swap are argued only in the reports; the missing m are limits of the method. As statements "this tree is graceful" all families of the table are Classical, and the nested pairs at depth 0 are in Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295).

**Found.** Take a tree with a chosen node v, and let one other node q carry K legs of 2 nodes. If the tree without those legs has a
[linear diagram](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#graceful-line) with v on 0, a gap with every arc above it, and q standing next to that gap or one
slot away from it, then the whole tree has a graceful labelling with v on 0, **for every K ≥ 1**, by an explicit rule. Legs of 3 nodes
on q can be mixed in. This is the spot where the search for statement (B) of
[README §38](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#38-the-current-candidates-w3-r-and-the-legs-first-order) was hardest, and it needs no search in K.

**(B) itself, for infinite families that are not spiders.** (B) asks for more: a tip that
[comes off alone](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#comes-off-alone). It holds with any number of leaves on v that gives v degree 3 or more, and a path of m nodes from v to q (q counted), when v also carries

| bare legs on v | path lengths m | legs of 2 on q | the rule for the legs |
|---|---|---|---|
| one leg of 2 nodes | every m except 2, 3, 6 | every K ≥ 1 | by hand |
| one leg of 3 nodes | every m except 1, 2, 5 | every K ≥ 1 | by hand |
| 5 and 3, or 7 and 3 | every m | every K ≥ 3 | table made by computer |
| 3 and 3 | every m ≥ 4 | every K ≥ 3 | table made by computer |
| one leg of 4, 5, …, 10 nodes | every m except a few (section 3) | every K ≥ 3 or 4 | table made by computer |

Status: argued, not refereed. The first two rows rest on six small diagrams printed below; the others also on a table that a separate
program checked. (B) for all trees stays an **Observation**, and the conjecture is open. No literature search was made for these
rules, so nothing here is claimed as new. Putting a piece into a gap with every arc above it is **Classical** (Huang, Kotzig and Rosa
1982) when q stands next to the gap.

![statement (B) on a small tree](../../figures/tips_b.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| throat | a gap with every arc above it (a labelling that has one is an α-labelling) | in 0–3, 0–2, 1–2: the gap between slots 1 and 2 |
| depth t of q | the number of slots between q and that gap | q on 0, gap between 2 and 3: t = 2 |
| H | the tree without the short legs on q | first drawing above |
| filling (K, t) | the K legs of 2 placed in the 2K new slots of the gap, using each length 1 to 2K once | K = 2, t = 1: legs 4–3 and 2–5, counted from q on 0 |
| nest | the filling by nested pairs, section 1 | K = 3, t = 0: 6–1, 2–5, 4–3 |
| patch | the few legs of a filling that leave the nest, section 4 | 37 to 51 legs, whatever K is |
| pair swap | three nested pairs become two legs of 3, section 2 | 8–1, 4–5, 6–3 become 8–1–5 and 6–3–4 |
| tip | the last node of a leg that does not lie on v | |

## 1. The nest: any number of legs of 2

Open 2K empty slots in the gap. Every old arc has the gap below it, so every old arc grows by 2K and the lengths 1 to 2K are free.
Count slots from q (q = 0, towards the gap). The new slots are t + 1, …, t + 2K. Pair them from the outside in: i with s − i, where
s = 2K + 2t + 1. As s is odd, one of the two numbers is even; that one is joined to q, the other hangs on it.

* **t = 0.** The first nodes sit on 2, 4, …, 2K: the even lengths. Inside the pairs the lengths are s − 2i = 2K − 1, …, 3, 1: the odd ones.
* **t = 1.** The slots are 2, …, 2K + 1, the even ones are again 2, …, 2K, and the insides are 2K − 1, …, 1.

So every length is used once, v has not moved, and this works for every K. ∎ For t ≥ 2 the bare nest fails: the even slots run up to
2K + 2 or more, so t/2 lengths (rounded down) are too long.

![the nest](../../figures/tips_nest.png)

**Path lengths.** A path of 2t + 1 new nodes in the same gap, on the slots 2t+1, 2t, 2t+2, 2t−1, …, 3t+1 (from q), uses the
lengths 2t+1, 1, 2, …, 2t, and its last node again stands at depth t beside the gap between 2t and 2t+1. So a start with path length m gives m + (2t + 1), and so on
(compare Lemma 2 of [src/escape](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md) and the [ring](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#ring)). **Leaves on v** go on at the far end, one by one: v is on 0,
so the new arc is the longest and lies above everything.

## 2. Legs of 3: the pair swap

Take an odd d with d ≡ s mod 4, d ≥ t + 1 and 5d < s. The nest has the pairs (first node, second node)

    s−d, d        (s−d)/2, (s+d)/2        (s+3d)/2, (s−3d)/2        lengths  s−d, s−2d · (s−d)/2, d · (s+3d)/2, 3d

and the two legs of 3 nodes

    s−d, d, (s+d)/2        (s+3d)/2, (s−3d)/2, (s−d)/2              lengths  s−d, s−2d, (s−d)/2 · (s+3d)/2, 3d, d

use the same six slots and the same six lengths. Two different d never touch the same pair: the pairs of d have inside lengths d, 3d,
s − 2d; here 3d′ ≡ −s and s − 2d′ ≡ s − 2 mod 4 are never ≡ s, and 3d + 2d′ < s. ∎

![the pair swap](../../figures/tips_swap.png)

An odd number of legs of 3 needs one more leg of 3, put in by a fixed change at the top (code: [hang.py](hang.py)). For t = 0 and 1, a legs of 2 and b legs of 3
fit whenever **a ≥ 7b/2 + 22**; often much earlier: for t = 0, b = 1 needs a ≥ 1, b = 2 needs 5, b = 4 needs 12.
Checked from the definition: 6,621 fillings and 4,000 random whole trees to 309 nodes, wrong 0.

## 3. The tip

A leaf comes off alone exactly when every longer arc lies above its slot and every shorter arc does not (bracket rule).

**A tip of H survives.** Let a tip of H come off alone in H, and let it not stand between q and the gap. After the legs go in, all old arcs are
longer by the same amount and lie above the same old slots. All new arcs are shorter and lie between q and the far end of the
new slots, so none is above the tip. So the tip still comes off alone. The same holds for the added path. A leaf added on v has the longest
arc, which lies above every slot but its own. ∎ This holds at every depth and for any filling.

So one start per row is enough, plus the step m → m + 3 at t = 1. The starts, exact search ([tipstart.cpp](tipstart.cpp)); slots of v, then the path to q, then the leg on v:

| leg on v | m | v | path to q | leg (its tip last) | gives m = |
|---|---|---|---|---|---|
| 2 | 1 | 0 | 3 | 2 1 | 1, 4, 7, … |
| 2 | 5 | 0 | 7 3 4 2 5 | 6 1 | 5, 8, 11, … |
| 2 | 9 | 0 | 11 3 8 2 9 5 6 4 7 | 10 1 | 9, 12, … |
| 3 | 3 | 0 | 3 2 4 | 6 1 5 | 3, 6, 9, … |
| 3 | 4 | 0 | 4 3 5 2 | 7 1 6 | 4, 7, 10, … |
| 3 | 8 | 0 | 8 3 9 2 6 5 7 4 | 11 1 10 | 8, 11, … |

Path lengths still missing, from [tipcover.py](tipcover.py) (depth at most 3, so K ≥ 4 is enough):

| leg on v | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| missing m | 2, 3, 6 | 1, 2, 5 | 2, 4, 5 | 1, 3 | 2, 6 | 1, 5 | 3 | 1 | none |

"Missing" means this construction does not reach them. It is not a counterexample to (B).

**Check of the whole construction** ([check_tip.py](check_tip.py)): 20,000 random trees to 368 nodes, 23 sets of one or two bare legs on v, up to 12 rings, 1 to 6 leaves, up to
120 legs of 2 and 3 of 3 on q. Each is graceful, has v on 0, has the right number of short legs, and the marked tip comes off when it is deleted and the slot closed. Wrong 0.

**When v has no bare leg**, or no tip of H is good, the tip must come from the new legs. In the nest, the leg 2y, y has a tip that comes off
alone exactly when s = 3y, so when 3 divides 2K + 2t + 1: K ≡ 1 mod 3 at t = 0, K ≡ 0 mod 3 at t = 1 (argued: longer first
arcs and pairs further out lie above y, shorter ones do not). For the other K this gives a graceful labelling with v on 0 but **no argued tip**. This is a real hole.

## 4. q deeper: tables for t = 2 to 9

For each t from 2 to 9 a fixed patch repairs the nest, the same patch for all K in one class mod 8 (mod 12 for half of t = 2). It
sits in windows at the fractions 0, 1/8, 1/4, 3/8, 1/2 of s (twelfths for the other). Why one check settles all K: when K grows by 8, a slot near the fraction z/8 moves by 2z,
so each length changes by a fixed amount; the patch must return exactly the lengths it took, growth included. [check_block.py](check_block.py), which shares no code with the
search, does this for all 66 entries of [table.jsonl](table.jsonl) and also checks ten sizes of each outright: wrong 0. Patches start at K = 65 to 123;
smaller K are in [small.txt](small.txt).

| t | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| filled for every K from | 1 | 1 | 3 | 4 | 6 | 7 | 8, not 76 | 10, not 76, 77, 81, 84, 88 | 108 (and most from 11) | 116 |

The listed gaps in the last four columns are cases the search did not finish, not impossibilities. Exact, for K = 1 to 10: the largest t with a filling is 1, 1, 2, 3, 3, 4, 5, 6, 6, 7, and
every smaller t works. **Observation**: the largest t is about 2K/3. A rule for all t at once is still missing.

## 5. Measurements

* **Which tip?** (exact, all trees of (B), called legs-only, 7 to 15 nodes; 905 at the largest size.) Every single tip comes off alone in some
  labelling, so no rule for choosing the tip failed. A tip with the most labellings can be found off v in 777 of the 905, on
  the branch node with fewest neighbours in 742, on a longest leg in only 405. The least count is 1: the only leg of 2 on v among leaves.
* **How much is covered?** (exact, 9 to 16 nodes.) Among pairs (T, v) with a node q ≠ v carrying k legs of 2, a graceful labelling with v on 0 follows from
  sections 1 and 4 for all of them when k ≥ 4; at 16 nodes 142 of 153 for k = 3, 367 of 629 for k = 2, 361 of 530 for k = 1. Trees without such a q (423 at 16
  nodes) are not touched. This counts labellings, not tips.
* **Random trees** ([walls.py](walls.py)): a random legs-only H of 8 to 16 nodes, all other nodes in legs of 2 and up to 4 of 3 on one random node (q = v allowed). Built
  and checked: 45 of 100 at 50 nodes, 54 of 100 at 100 nodes. I expected 90. Not built: too many or an odd number of legs of 3 for the depth (28, 31), no suitable
  diagram of H with q at depth 9 or less (18, 10), H too large to search (9, 5). For random legs-only trees with **no** crowded node the rule does not apply; the run at 50 nodes did not finish, so there is no number.
* **Several bare legs on v** push q deeper: never depth 0 or 1 with two or more, depth 2 or 3 with two legs from m about 7, 4 to 6 with three.

## 6. Dead ends

* **Blowing up a small filling** (each leg becomes a bundle of legs): every filling to K = 8 is rigid ([fat.cpp](fat.cpp)).
* **Patches only at the two ends and the centre**: a parity law leaves total error t/2 (linear programme, [lp_grid.py](lp_grid.py)). Windows at thirds do not
  help; fractions 1/5, 1/7, 1/9 alone do not either ([lp_odd.py](lp_odd.py)). Quarters clear the linear programme.
* The first patches found, at K near 50, were **accidents of that size** ([patch.cpp](patch.cpp)): lengths of different windows happened to be equal.
* **One exchange for all t** ([gadget.py](gadget.py)): the smallest has 8 legs, but the length it removes is tied to the length it returns, so it does not chain.
* **A patch with a good tip when 3 does not divide s**: none in windows at twelfths or twenty-fourths at the sizes tried ([tip_grid.py](tip_grid.py)). For K from 3 to 59 at t = 0 and 1 a tip was
  found by search each time (those files were not kept; rerun before quoting).
* **Two legs of 3 in a deep gap**: patches at ends and centre work for t ≤ 5, none for t = 6 to 10 in the windows tried ([mix.py](mix.py), not separately checked).
* I first wrote the exact range as t ≤ (2K + 1)/3. That is wrong at K = 8, where t = 6 works.

## 7. What is missing for (B)

1. A tip when v has no bare leg and 3 does not divide 2K + 2t + 1.
2. One rule for all depths t instead of a table to 9.
3. Trees with no crowded node; this construction says nothing about them.
4. An independent referee.

## Commands (from src/tips; each about a minute or less, except small.py)

    mkdir -p out; for f in tipstart shallow block2 fat; do g++ -O2 -o out/$f $f.cpp; done
    python3 check_hang.py; python3 check_swap.py                      # sections 1, 2
    sh tipstarts.sh; python3 tipcover.py; python3 check_tip.py 20000 3 tipstarts.txt   # section 3
    python3 check_block.py 10 table.jsonl; python3 check_small.py; python3 check_any.py # section 4
    python3 table.py ...; python3 small.py 2 3 4 5 6 7 8 9            # makes the tables again (needs ortools; long)
    python3 walls.py hub 100 100 2; python3 cover.py 16; python3 starts.py 9; python3 depth.py 8
    (cd ../.. && python3 src/figs/tips_nest.py)                       # pictures

What I expected before each run, and what came out: [expected.md](expected.md).
