# Lobsters with enough leaves are graceful

> **Correction (23 Dec 2026).** Written before its referee reports ([`lobster_A`](../../tools/meet/referee/lobster_A.md), [`lobster_B`](../../tools/meet/referee/lobster_B.md)). Theorems 1 and 2 are **Proved**; README §40. False below: the gap with every arc above it for a spine of **one** node with three or more arms (smallest 7 nodes); it holds from two spine nodes on. The reports add an explicit "enough". Literature: partly known, Ghosh, [arXiv:1306.2932](https://arxiv.org/abs/1306.2932).

**Result.** Take a [lobster](../../GLOSSARY.md#lobster) and look at its [spine](../../GLOSSARY.md#spine). If every spine node carries at least one
[arm](../../GLOSSARY.md#arm) (a node with leaves of its own) and enough single leaves, the lobster is graceful. The arms can be of any sizes, in any
number, in any order. "Enough" depends only on the arms nearby, never on how long the spine is. The labelling even has a gap with every arc above it
(an [α-labelling](../../GLOSSARY.md#alpha-labelling)).

Status: the argument below is complete and by hand, and every step was tested by computer, but **no independent referee has read it yet**. So it is not
entered as **Proved**. Lobsters in general (Bermond 1979) stay open.

![handing leaves over](../../figures/lobster_hand_over.png)

**The idea in one picture.** Start with only leaves on two spine nodes x1 and x2; that is easy to number. Now hand some leaves to an arm. A leaf that goes
from x2 to an arm of x1 gets a longer edge, always by the same amount. A leaf that goes from x1 to an arm of x2 gets a shorter edge, always by the same
amount. If the ups and downs close up into a loop, the set of lengths is the same as before, and the tree is the one we wanted.

## What exactly is covered

**Theorem 1 (leafy lobsters).** For any arm sizes there is a number C, depending only on the arms of the group, such that the following works. Cut
the spine into groups of neighbours, each of one of these kinds:

1. one node without arms (any number of leaves, also none);
2. two nodes in a row that both have arms;
3. three nodes in a row; the first and the last have arms, the middle one has any arms or none.

If in every group of kind 2 and 3 each node has at least C leaves, the lobster is graceful, with a gap with every arc above it.

* If every spine node has an arm, groups of two and three always suffice. If arms have at most M leaves and there are at most m per node, one C serves all.
* One armed node may be left over at one end of the spine: any number of leaves if it has one arm, at least 5m − 4 leaves if it has m arms. Then the
  labelling is graceful, but the gap with every arc above it is lost.
* Not covered: spines that cannot be cut this way, for example a lone armed node with two armless nodes on each side, or armed, armless, armed, armless, armed in the
  middle of an armless stretch; and nodes with too few leaves.

**Theorem 2 (explicit numbers, same number of arms).** Two spine nodes in a row, each with m ≥ 1 arms: sizes a₁…aₘ on x1 and b₁…bₘ on x2, all at least 1. Let g divide all
of them. Then the group works as soon as x1 has at least (b₁+…+bₘ)/g − m leaves and x2 at least (a₁+…+aₘ)/g − m. With one arm each, of a and b leaves: at
least b/g − 1 and a/g − 1. Equal arms need no leaves at all.

**Example.** Every spine node has exactly one arm, with 1 or 2 leaves, and at least one leaf of its own; an even number of spine nodes: graceful, by four rings.

**How many leaves are enough** (`enough.py`; walks found by a random search, so these are upper bounds):

| arms per node | leaves per arm | two in a row | three, middle has arms | three, middle has none |
|---|---|---|---|---|
| 1 | up to 2 | 1 | 5 | 1 |
| 1 | up to 3 | 2 | 8 | 2 |
| up to 2 | 1 | 2 | 9 | 2 |
| up to 2 | up to 2 | 5 | 21 | 5 |

![rings inside each other](../../figures/lobster_rings.png)

## Words

| Word | Plain meaning | Small example |
|---|---|---|
| spine node x1, x2, x3 | the nodes of the group, in order along the spine | red in the first picture |
| arm centre | the node of an arm that is joined to the spine | blue in the first picture |
| K1, K2, K3 | number of single leaves at x1, x2, x3 | x1 has 1, x2 has none in the picture on the right |
| near, far | left of the gap, right of the gap (x1 is the first near node) | slots 0–2 near, 3–7 far |
| ring | a line of one group with a gap with every arc above it, x1 at the outer end and the last spine node beside the gap | either half of the first picture |
| position | how much longer an edge is than the edge x1x2 | the edge of length 6 has position 3 when x1x2 has length 3 |
| hand over | hang a leaf at an arm centre instead of at a spine node; the leaf stays on its slot | green: from x2 to the arm of x1, up by 4 |
| walk | the list of positions you visit by ups and downs | −1, 3, 1, back to −1 |
| letter (K, L) in the code | a spine node with K leaves and one arm of L leaves; L = 0 is just one more leaf | (1, 2) |

## The argument

**Step 0: rings nest.** Let a ring have n nodes and put it into the gap of another ring. The outer arcs all grow by n, the inner arcs have lengths 1 to n − 1.
The missing length n is the joining edge: the last spine node of the outer ring is beside the gap, and the first spine node of the inner ring goes to the
far end of the gap (turn the inner ring around if needed). One node with only leaves is a ring too: the node, the gap, the leaves. So a cut of the
spine into groups with rings gives the whole lobster.

**Step 1: the starting line for two nodes.** Slots: x1, then p leaves of x2, the gap, then x2, then q leaves of x1. Put P = p + 1, the length of x1x2. The leaf of x2 on slot
j has length P − j (position −j). The leaf of x1 that is i slots after x2 has length P + i (position i). All lengths from 1 to P + q occur once.

**Step 2: handing over.** Pick a leaf of x1 at position f as an arm centre. Hand it the leaf on slot j: the length becomes P + f − j, so the position rises from −j to
−j + f. Pick a leaf of x2 on slot h as an arm centre. Hand it the leaf at position i: the position falls from i to i − h. The edges of the arm centres
themselves do not move. So the line stays graceful exactly when the positions left are the positions reached.

**Step 3: a loop exists.** Arms a₁, a₂, … on x1 want ups f₁, f₂, …, used a₁, a₂, … times. Arms b₁, b₂, … on x2 want downs h₁, h₂, …, used b₁, b₂, … times. Choose
positive numbers with a₁f₁ + a₂f₂ + … = b₁h₁ + b₂h₂ + …; this is possible because both sides have at least one arm. First let all sizes have greatest common divisor 1.

* *Never stuck.* Start at a position x₀ with −(least h) ≤ x₀ < 0. Below 0 make any up still unused, above 0 any down. Suppose we are below 0 and only
  downs are left. We are at x₀ plus the downs left, so at least x₀ + (least h) ≥ 0, a contradiction. Suppose we are above 0 and only ups are left. We are at x₀ minus the ups left,
  below 0, a contradiction. So all moves get used, and we are back at x₀.
* *No position twice.* If a position came back early, a part of the moves would already balance: a′₁f₁ + … = b′₁h₁ + …. If the counts (a′, b′) are not a
  multiple of (a, b), this is one more linear condition, and almost every choice of f, h avoids it. If they are a multiple, by a factor between 0 and 1, then the greatest common divisor
  of the sizes could not be 1.
* *Not on top of 0 or an arm centre.* These are finitely many positions; almost every x₀ avoids them. Two arms on one node get different f (or h) in the same way.
* *Common divisor g > 1.* Divide all sizes by g and walk the loop g times, from g starts very close together. The copies do not meet.

All conditions are strict and the equation has whole coefficients, so there are rational choices; multiply up to get whole numbers. Take p and q large enough for every
position used. All leaves not handed over stay at x1 and x2, and more can be added at the outer end (x1) and beside the gap (x2) at will. That is C for two nodes.

**Step 4: three nodes.** Starting line: x1, p leaves of x2, x3, gap, r leaves of x3, x2, q leaves of x1. An arm centre among the leaves of x3, c slots before x2, takes leaves
of x2, and the position falls by c. So these downs c₁, c₂, … start *below* 0. Now balance the ups against the downs h and c together. Make all downs c first (we start below 0 and stay below),
then go on as in Step 3; the "never stuck" argument is the same, since the c-moves are all used. If x2 has no arms there are no h, and after the c-moves only ups are left, which stay below 0
until the end. x2's leaves on slots 1 to p can be as many as we like, so all three leaf numbers are free from C on. ∎ (Theorem 1)

**Theorem 2.** Put u = (a₁+…+aₘ)/g and v = (b₁+…+bₘ)/g. Near posts stand at slots 0, g+1, 2(g+1), …, u(g+1), far posts in the same way from x2 on, v(g+1) at the last. The
first near post is x1, the first far post x2; all other posts hang at x1 or x2. Their edges take exactly the lengths 1, g+2, 2g+3, …, 1 + (u+v)(g+1). Between posts there are bunches of g slots: u near, v far. Hand bunches
out from the gap outwards: b₁/g far bunches to the last near post, a₁/g near bunches to far post number b₁/g, the next b₂/g far bunches to near post number u − a₁/g, and so on in
turn. After n near and f far bunches the next bunch takes the g lengths between the post lengths number n + f and n + f + 1, whichever side it is on. So every length occurs once. Arm centres use m posts on each side; the
others are leaves: v − m at x1 and u − m at x2. Because the turns alternate, starting far and ending near, all these posts are different and none is x1 or x2. ∎

**One armed node left at the end.** Put the node at 0, with K leaves and arms a₁…aₘ, n nodes besides it. m = 1 is a double star. For m ≥ 2 put the arm centres at the m
largest even numbers y₁ > y₂ > …. Give each arm pairs s, y − s, with s = 1, 2, 3, … running on from arm to arm, plus y/2 if the arm is odd. The lengths used by a pair are y − s and s: the
same two numbers. Skip an s if y − s is an arm centre (at most m − 1 times). For K ≥ 5m − 4 the small s, the halves y/2 and the large y − s do not meet. All other numbers are leaves of the node at 0.

## Checks

| Check | Result |
|---|---|
| whole lobsters from `leafy.py`, tested on the bare tree by `checkleafy.py` (lengths, numbers, connected, right shape) | 4,500 random lobsters, sizes asked for 50, 200, 1,000; largest 1,430 nodes; most leaves on one node 540; 0 wrong, 0 without a plan |
| lobsters from Theorem 2 alone (`checkpair.py`) | 3,000, largest 1,341 nodes; 0 wrong |
| pairs exactly at the bound of Theorem 2 | 1,129 of 1,129 right |
| last pieces with K ≥ 5m − 4 | 1,638 of 1,638 found |
| controls (one leaf moved, one number changed) | caught every time |
| is Theorem 2 least for one arm each? (`below.py`, exact, arms up to 5 leaves) | **Observation**: yes; in all 71 cases with one leaf too few on one node, and up to 2 more than needed on the other, no ring exists |
| two arms each (`least.py`, exact, arms up to 3 leaves) | **no**: far fewer leaves often suffice, e.g. arms 1, 2 against 1, 3 need none |

The random lobsters are made so that they satisfy the condition on leaves; they test the builder, not lobsters in general. A lobster with fewer leaves is mostly out of reach.

## What was tried first, and where it stopped

The brief was a finite table of rings, each standing for all larger leaf numbers. With no condition on leaves it did not close:

| Arms allowed (one per node; "0" = just one more leaf) | Longest ring | Patterns done for all leaf numbers | Stopped at |
|---|---|---|---|
| exactly one leaf | 5 | closed (522 rings, not re-checked independently) | |
| 1 or 2 leaves | 6 | 62 of 64 | arm of 1 on a node without leaves, then four or more arms of 2 |
| 0 or 1 leaf | 7 | 120 of 128 | arm of 1, then three nodes without arms |
| 1 or 2 leaves, every node has a leaf | 6 | **64 of 64, with four rings** | |
| 0, 1 or 2 leaves, every armed node has a leaf | 5 | 231 of 243 | an arm, then two nodes without arms |

* The four rings in the fourth row had both leaf numbers free. Looking at why gave Theorem 2, and Theorem 2 gave the walks.
* The wall in the last row fits the picture. An arm on x1 lengthens edges, and only an arm later on can shorten them again. With two armless nodes between, the up and the down happen in
  different stretches of lengths. I expect no cure with rings alone; not proved.
* The wall in the second row: with K1 = K3 = K4 = K5 = 0, K2 ≤ 4, K6 ≤ 2 the line needed for the shortcut below provably does not exist in 21 of 30 cases; 9 undecided.
* *Cap rule* (`cap.py`): x1 without leaves and with an arm of one leaf can be put in front of a ring whose slot 1 holds a centre on the same side as x2; then x2's leaf number is free. Useful, but not enough.
* Wrong guesses are kept in [expected.md](expected.md): I expected the leaves needed to grow with the difference of the arms, and no line at all for unequal numbers of arms. Both were wrong.

**Targets of the brief.** (1) Any leaf numbers, at most one arm: closed when every spine node has an arm and enough leaves; open for few leaves and for lone arms. (2) Two arms per node: the same. (3) All
lobsters: not reached.

## Literature (short check, 22 Dec 2026)

Not found: any theorem covering lobsters with arms of unrelated sizes on every spine node and a leaf condition that does not grow with the spine. The search was three web searches, the lobster passages of
[Gallian's survey](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6), and the theorem statements of two papers. That is a light search.

| Source | What it covers | Against ours |
|---|---|---|
| [Ghosh 2013](https://arxiv.org/abs/1306.2932), Thm 4.9, Cor. 4.12 | α-labelling of pairs with equally many arms and any leaves, if the sizes satisfy his equations (4.1), (4.2) | closest. One arm each: sizes must be equal. Two each: all four equal. Theorem 2 with g = that size gives those pairs. From three arms on he also has some unequal sizes that need no leaves at all; Theorem 2 asks for leaves there |
| [Mishra–Panigrahi 2010](http://dml.cz/dmlcz/140703) | all spine nodes but one end have even degree | ours has no parity condition |
| Morgan; Broersma–Hoede; [Krop](https://arxiv.org/abs/1402.3994) | perfect or almost perfect matching | a node with two leaves has no perfect matching |
| Ng; Chen–Lü–Yeh | at most two kinds of branch | ours: any number |
| [Younso, degree ≤ 3](https://hexagonmath.org/2611.01156v1) | lobsters of largest degree 3 | ours has large degrees |
| [Younso, many leaves](https://hexagonmath.org/2612.01813v1) | any tree with two nodes that have at least 16,000n leaves each, n the inner nodes | needs more leaves as the spine grows; ours does not |
| [Younso, all large trees](https://hexagonmath.org/2612.01789v4) | a claim, not peer reviewed, no size given | would cover every large member, without the gap |

Not read, blocked from here: [Barrientos 2019 on fences and lobsters](https://dergipark.org.tr/en/download/article-file/675268) and
[graceful lobsters with pendant vertices](https://indjst.org/articles/some-new-graceful-lobsters-with-pendant-vertices-with-central-paths). Both could overlap; read them before claiming anything.

**Smallest member not found there.** All trees up to 35 nodes are graceful by computer (Fang), so it has at least 36. One with 36: six spine nodes, one arm each with 1, 2, 2, 4, 1, 3 leaves, and 1, 2, 4, 0, 2, 2 leaves
of their own. The spine degrees are 3, 5, 7, 3, 5, 4. It is in none of the classes in the table that I could check.

## Run it

```sh
cd src/lobster                      # needs python3 with ortools (least.py, two.py) ; z3-solver for cert.py
python3 checkleafy.py 150 1 50,200  # random leafy lobsters
python3 checkpair.py 50 1           # Theorem 2 alone
python3 enough.py 2 1               # how many leaves are enough
python3 two.py 6 4 3                # least leaf numbers, one arm each
python3 below.py                    # nothing below the bound
python3 least.py two                # two arms each;  uneq: 1 against 2 arms
python3 ../figs/leafy_lobsters.py   # the pictures
```

`pair.py` is Theorem 2, `walk.py` Theorem 1, `leafy.py` the whole lobster. `enum`, `rings`, `cones`, `fin`, `cert`, `chain`, `capsat`, `build` belong to the table attempt; their data is not committed, and `least.py mid` was not run.
There is no table to replay: the result does not need one.
