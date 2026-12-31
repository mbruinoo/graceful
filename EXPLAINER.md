# The Graceful Tree Conjecture, in moving pictures

*For a reader with no background in graph theory. Swipe down: one picture, one idea. Last updated 31 December 2026; the pictures move.*

**In one line:** a number puzzle about trees has been open since 1967. It is easy for small trees, and nobody knows a rule for all of them. This
notebook draws the puzzle on a line, cuts trees into pieces, and shows how to put labelled pieces back together for larger and larger kinds of trees.

---

## 1. The puzzle

A **tree** is a set of nodes joined by edges, with no loops. Give the nodes the numbers 1, 2, 3, … so that the *differences* along the edges are also
1, 2, 3, …, each exactly once. Such a numbering is called **graceful**.

<p align="center"><img src="figures/labelling.gif" width="420" alt="Gracefully labelling a tree of six nodes, one number at a time"></p>

The **Graceful Tree Conjecture** says that every tree has one. It goes back to Ringel, Kotzig and Rosa (1963 to 1967).

## 2. The same puzzle on a line

Put each node on a line at its number. Each edge becomes an arc, and its difference is now something you can see: the arc's **length**. Graceful means
*one arc of every length*. This drawing, the **linear diagram**, is how everything in this notebook is done.

<p align="center"><img src="figures/five_1_linear.gif" width="760" alt="A labelled tree of five nodes is laid down on a line and becomes a set of arcs"></p>

## 3. Why it gets hard

One small tree is a napkin puzzle. The trouble is *how many* there are, and that they never stop:

| nodes | different trees | time for one computer to check them all |
|---|---|---|
| 5 | 3 | a blink |
| 20 | 823,065 | 11 seconds |
| 25 | 104,636,890 | 52 minutes |
| 30 | 14,830,871,802 | 10 days |
| 35 | 2,262,366,343,746 | about 8 years (volunteers shared the work) |
| 40 | | about 2,000 years |
| 50 | | about 170 million years |

*Times to 30 nodes and the estimate for 35: [Fang, 2010](https://arxiv.org/abs/1003.3045), on one core of a 2006 laptop chip. 40 and 50 are his growth rate carried on by us.*

<p align="center"><img src="figures/explain/03_race.gif" width="760" alt="Random trees of 4 to 35 nodes, one per size, with the number of trees and the time to check them all; then the times for 40 and 50 nodes, and dominoes: knocked over one by one, then each knocking over the next"></p>

So every tree up to 35 nodes is known to be graceful, by brute force. A faster computer buys a few more nodes, never all of them.

**Think of dominoes.** Checking trees one by one is knocking over dominoes by hand. A proof shows that *each domino knocks over the next*: then one push is enough,
to infinity. What is missing is that link. In the picture, one new leaf forces at least 5 of the 7 old numbers to change, so a solved tree does not simply pass its solution on.

<p align="center"><img src="figures/explain/03_hard.gif" width="760" alt="A numbered tree of 7 nodes gets one more leaf, and most of its numbers have to change"></p>

## 4. A kind of tree that has a rule: caterpillars

A **caterpillar** is a path, called the spine, with leaves hanging straight off it. For these there is a rule: walk along the spine and hand out numbers
alternately from the bottom and the top. The arcs nest, longest outside, and it works at every size (Rosa, 1967).

<p align="center"><img src="figures/explain/04_caterpillar.gif" width="760" alt="Numbers are handed out along a caterpillar from the bottom and the top, and the arcs appear on the line, longest first; then the same on a longer one"></p>

## 5. The next step: lobsters

A **lobster** is a caterpillar with one more step: every node is at most 2 edges from the spine. The easy rule stops working here. In 1979 Jean-Claude Bermond
[conjectured that all lobsters are graceful](https://mathworld.wolfram.com/BermondsLobsterConjecture.html), and that is still open in general.

**Why start there?** A lobster is a road: long, but with only a few kinds of thing at each step along it. That turns endlessly many trees into a short list of patterns, which is
what made the next problem solvable.

(The name "caterpillar" was
[suggested by Arthur Hobbs](https://en.wikipedia.org/wiki/Caterpillar_tree). We have not found who first said "lobster".)

<p align="center"><img src="figures/explain/05_lobster.gif" width="760" alt="A path grows leaves and becomes a caterpillar, then a lobster; the caterpillar rule repeats a difference on a tree of 7 nodes, and other numbers work"></p>

<p align="center"><img src="figures/lobsters_who_proved_what.gif" width="760" alt="One lobster, coloured by who showed which part to be graceful"></p>

## 6. A famous problem that was solved this way: colouring maps

Four colours are enough for any map, so that neighbours always differ. That was a guess in 1852 and a theorem only in 1976. There are endlessly many maps, so nobody coloured them all.
The proof needs two lists of small patches:

- **Must contain:** patches such that *every* map has at least one of them.
- **Can take out:** patches that can be cut out of a map, and put back once the rest is coloured.

If the lists meet, so that everything on the first is also on the second, the problem is solved: keep taking patches out until the map is tiny. (Dominoes again.)

In 1879 Alfred Kempe had a very short first list, and thought he could take out everything on it. One item, a country with five neighbours, does not come out that way; the mistake was found
in 1890. It took until 1976 for [Appel and Haken](https://mathshistory.st-andrews.ac.uk/HistTopics/The_four_colour_theorem/) to make the lists meet, with nearly two thousand patches and a computer.
Later work needed [633](https://thomas.math.gatech.edu/FC/fourcolor.html).

<p align="center"><img src="figures/explain/06_maps.gif" width="760" alt="A map coloured with four colours; the plan of the proof, with one true patch from the list (the Birkhoff diamond); and the easy case, a country with three neighbours taken out and put back"></p>

## 7. Where trees stand: between 1879 and 1976

**On the road, the lists meet.** For long lobsters with at most 3 edges at each node, every one contains a piece from a finite list, and every piece on it can be taken out and put back. That is the map
proof in miniature, and it is done.

**For all trees, they do not meet yet.**

- *Must contain* is easy, but the pieces are tiny. With at most 3 edges per node, every tree of 4 or more nodes has either two leaves on one node, or a leaf at the end of a short tail.
- *Can take out* works, but the pieces are big: for example certain caterpillars holding about three fifths of the whole tree.

**That is the whole difficulty in one line: what every tree must contain is small, and what we can take out is large.** Everything below is about making the second list smaller. After the road
come the crossroads: spines that fork.

<p align="center"><img src="figures/explain/07_lists.gif" width="760" alt="Two shelves, what every one must contain and what we can take out: they do not meet for maps in 1879, meet for maps in 1976 and for long lobsters, and for all trees the pieces above are tiny and the pieces below are large"></p>

## 8. The move that makes it work: cut, label, stack

Label each piece by itself, in a slightly stronger way: there is one gap on the line with *every* arc above it. (The literature calls this an
[α-labelling](GLOSSARY.md#alpha-labelling).) Then one labelled piece fits inside the gap of the next, and each cut edge gets exactly the length that is still free. The joining
rule is Kotzig's (1973). What we add is control over *where the ends of a piece land*, which is what lets pieces meet.

<p align="center"><img src="figures/explain/08_stack.gif" width="760" alt="A lobster of 20 nodes is cut into four pieces; each is labelled on its own small line, the pieces slide inside one another, and the three cut edges take the lengths 6, 11 and 13; at the end the tree rises out of the arcs"></p>

## 9. What this notebook has shown

Everything in this table is **Proved** in this notebook, partly by computer, and read by at least two independent AI readers. No outside mathematician has reviewed it.
All of it is about trees with at most 3 edges at each node, and gives the stronger labelling of picture 8.

| Kind of tree | In words | Details |
|---|---|---|
| Lobsters | all of them, except five small trees and one family that cannot have this labelling | [README 43.3](README.md) |
| One step past lobsters | every node within 3 edges of the spine; the same five small trees and the family type are the only exceptions | [README 43.7](README.md) |
| Three long arms | three lobster arms at one node, whatever their lengths; about 30 nodes per arm can be enough | [README 43.9](README.md) |
| Spines that branch, one heavy side | any number of forks, if each fork has one stretch that outweighs a neighbouring side | [README 43.8](README.md) |
| Spines that branch, balanced or lopsided | forks on forks, any number of levels, see just below | [README 43.10](README.md) |

*For lobsters with at most 3 edges per node, that they are graceful was claimed first by Younso (2026 preprint), whose method we use; the stronger labelling and the exact exceptions are ours.*

**Forks on forks on forks.** Take a spine that splits in two, and splits again, as many times as you like. If the two sides of each fork are of comparable size (they may even be equal), the stretch leading into each fork
is much shorter than the ones after it, and all the stretches are long and well mixed, the tree is graceful. **Proved.**

<p align="center"><img src="figures/explain/10_newest.gif" width="760" alt="Two branches drawn as bars with arcs: the gap beside one root opens, a short stretch and a fork slide in, the other branch goes on the end, and the new root has room beside it too; then the same move twice more, giving a tree of forks"></p>

Each bar is a whole branch, already labelled. Its **root** is the node where it will be attached. One rule repeats itself: if a branch has room beside its root, two such branches can be joined at a fork, and the bigger branch *again* has
room beside its root. The sides no longer have to be balanced: lopsided forks can sit above one another if each small stretch is at most half as long as any small stretch below it (**Proved**, partly by computer;
[a real 28-node example of the shape](figures/long_arms16_example.png), much smaller than the sizes the proof needs). The catch: the trees it covers are enormous, and the stretches have to be long.

**Counting mod 6, and mod any k.** This part is about all trees, however many edges meet at a node. Keep only the remainder after dividing by 6, so that 6 counts as 0 and 7 as 1. Then *every* tree works: its nodes and its edges can be spread evenly over the six remainders. This was known mod 2, 3, 4 and 5 (Grannell, Griggs and Holroyd, 2001, who call such trees *k-gracious*); 6 and 7 are **Proved** here. The way: cut off a small piece that uses every remainder equally often, number the rest, put the piece back.

![a tree, the orange piece put back, and the same tree on a line](figures/gracious6_B.png)

**The newest step: hang many leaves at once.** Count mod 5, and pick five nodes of one colour whose numbers add up to a multiple of 5. Then five new leaves can be hung on them so that each remainder is used once more by the nodes and once more by the edges. The same goes for every k in place of 5 (it rests on a theorem of Marshall Hall, 1952). With this, *every large tree* works mod k, unless k or more leaves hang at one node: for k = 8, from about 3 million edges on. **Proved.** It is not the conjecture, which needs every number exactly once. And the last condition is gone too: from some size on, *every* tree works mod k. If a huge tree has nearly all its leaves at a few nodes, put 0 on all the inner nodes and let the leaves do the rest. **Proved.** With sums in place of differences this settles a conjecture from 2022 (Erickson and others).

![five leaves added at once, mod 5](figures/add_leaves.png)

**And mod *k*, for any *k*,** large trees work (as long as no node has *k* or more leaves; such trees can be trimmed first). **Proved.** Number the tree at random, as if rolling dice: on a big tree every remainder comes up nearly equally often. Then change only a few nodes that are far apart, until the counts are exactly even.

![random numbers on a 21-node tree, then five nodes changed](figures/mod_step.png)

This is not the puzzle itself: there *k* would have to be more than twice the number of edges, and each number is used only once.

## 10. The newest result: every large tree with enough leaves and no busy node is graceful

*Newest as of 31 December 2026. This section is replaced when something bigger comes along.*

Choose two limits first, as generous as you like. For example: at least 1 node in every 100 is a leaf (that is the [share of leaves](GLOSSARY.md#share-of-leaves)), and no node has more than 10 neighbours (no [busy node](GLOSSARY.md#busy-node)). Then **every** tree within those limits is graceful, from some size on. **Proved** ([argument](notes/proofs/leafy_B_31dec.md)), building on the random placing of [Adamaszek, Allen, Grosu and Hladký](https://arxiv.org/abs/1608.01577), who showed that such trees are nearly graceful.

<p align="center"><img src="figures/explain/10_leafy.gif" width="760" alt="A tree of 40 nodes beside its linear diagram: the longest lengths, 39 down to 28, are placed layer by layer (blue), then almost everything else (green), and last five leaves (orange), so that every length 1 to 39 is used once"></p>

*A small tree, to show the order of the work: longest lengths first, layer after layer, then a few leaves kept back. Its numbers were found by computer search; the plan itself is made for enormous trees.*

**How is this better than "almost every tree"?** Think of a raffle. "Almost every ticket wins" is a promise about a ticket drawn at random; it tells you nothing for certain about the ticket in your hand. "Every blue ticket wins" is a promise about every ticket of a kind: look at its colour and you know. Here the colour is the two limits, and the one catch is that the raffle has to be enormous.

**What is left out.** Trees with very few leaves, which look like long paths; trees with busy nodes; and every tree below a size far beyond anything one could write down.

### Before it: almost every tree is graceful

Write the numbers 1 to n on n dots and join them into a tree at random. The larger n is, the closer to 100% is the chance that this tree is graceful: every length exactly once, no error at all. **Proved**, partly by computer ([argument](notes/proofs/almost_all_B_31dec.md)). A few weeks earlier [Dumas](notes/dumas_second_read_31dec.md) had announced much the same, by another road; this proof does not use it.

<p align="center"><img src="figures/explain/10_almost_every.gif" width="760" alt="A tree of 35 nodes: small stars take the ten longest lengths, then most nodes and leaves are numbered; a prepared pair of leaves takes in one more leaf, and every length 1 to 34 is used once"></p>

Small stars supply the longest lengths, most of the tree is placed at random, and leaves come last. Some pairs of leaves are prepared so that they can **take in one more leaf, or not**, whichever is needed (the purple pair and the orange leaf; [another one, close up](figures/switches.png)). Again the numbers in the GIF were found by computer search.

### For every tree without exception: nearly graceful

Number the nodes of **any** tree 0, 1, 2, …, each number once. Sort the edge lengths from shortest to longest and hold them against the list 1, 2, 3, …. Graceful means the two lists are the same.
We cannot promise that yet. What we can promise is how far the two lists can drift apart: for **every** tree there is a numbering where the distance grows more slowly than *any* power of n. Not just more slowly than √n: more slowly than the tenth root, the hundredth root, and so on. **Proved.**

<p align="center"><img src="figures/explain/10_small_power.gif" width="760" alt="A tree of 31 nodes is cut three times (red, blue, green) until nothing is left; then whole groups of nodes take numbers from both ends of the line, arcs appear, and every length ends within 1 of its place in the list 1 to 30"></p>

**How.** Take out a few nodes, so that the tree falls into much smaller parts and each part touches at most two of the nodes taken out. Do the same inside every part. After a few rounds nothing is left, even if the tree is one enormous path. So every tree is built from small sets of nodes in a few layers. (In this small picture the order was found by trying; the plan itself is made for enormous trees.)
Then the sets go onto the line one group after another, each set all at once: colour the nodes in two colours so that every edge joins both, and one colour goes in from the left end, the other from the right, on a timetable that keeps both ends in step. ([Full argument](notes/proofs/small_power_B_31dec.md). The proof-checking program [Lean](lean/SmallPower/PLAN.md) has checked this result too.)

**What does it mean for a real tree?** At sizes we can draw, nothing yet: this promise only starts to bite for unimaginably large trees. For ordinary ones there is an older promise from the same day: never more than **4√n** away. **Proved**, and short:

<p align="center"><img src="figures/explain/10_every_tree.gif" width="760" alt="A tree of 21 nodes: two nodes are taken out and numbered 0 and 1, the six small pieces take the next free numbers at both ends of the line one by one, their arcs appear, and the list of lengths fills up next to 1 to 20, never more than 2 away"></p>

**How big is 4√n?** For 100 nodes it is 40, which is not much of a promise. For a million nodes it is 4,000, less than half of one percent of the longest length. The bigger the tree, the nearer to graceful. (The small tree in the picture does far better: never more than 2 away.)

It works for every tree, with no conditions on its shape or size, and the argument is short. The proof-checking program [Lean](lean/Nearly) has also checked it. [Letzter, Pokrovskiy and Williams](https://arxiv.org/abs/2511.11331) had shown that in large trees almost all the lengths can be made different.
That already puts every length within any fixed percentage for large enough trees; new here is the distance 4√n, at every size. [Full argument](notes/proofs/every_tree_B_31dec.md).

**Better at ordinary sizes too.** With more care about the order, 4√n becomes about 1.77√n for large trees: [2,168 in place of 4,000](notes/proofs/tighter_B_31dec.md) at a million nodes.
One idea behind all the later steps: two busy nodes, one numbered from each end, share the numbers between them; on the left of this picture they use every length exactly once:

![a low and a high node share the numbers between them](figures/below_half.png)

**And for trees that are not deep, far better.** Fix any limit on the longest path, say 6 edges, or 20. For all trees within that limit the distance grows only like a power of the *number of digits* of n. **Proved** ([6 edges](notes/proofs/uneven_B_31dec.md), [any limit](notes/proofs/depth_log_B_31dec.md)). The guaranteed number is still huge for trees of ordinary size; in two real trees with paths of at most 6 edges, of 748,178 and 2,859,864 nodes, the plan came within 36 and 54.
Busy nodes are placed in groups. Line up all the children of a group and cut the line once: one part goes in before the group, the other after it.

![three busy nodes, their children in one line, cut once](figures/uneven_B.png)

**And how many lengths are different?** In every tree, at every size, **at least 10/13 of n** (all of them, if the tree is tiny): 77 for a tree of 100 nodes, where graceful means 99. **Proved** (partly by computer); in print it was 5/7 since 1995. Number two halves of the tree, then slip one inside the other, so that their lengths cannot clash:

![two numbered trees joined by an edge, one inside the other](figures/five_sevenths.png)

**And for some very large trees: exactly.** Take a huge tree without very busy nodes, in which a small share of the nodes have two leaves. Hang extra leaves on any two nodes, as few as 1% of the tree, or 0.001% if the tree is large enough. The new tree is graceful, with no error at all. **Proved** ([argument](notes/proofs/two_stars_B_31dec.md)); how large is not worked out. This one has also been checked by [Lean](lean/STATEMENTS.md#large-trees-with-two-leafy-nodes-are-graceful), a program that checks a proof line by line. It checked both the theorem and the step about hanging extra leaves.
The two leafy nodes get the two end numbers. In the picture a leaf of node 0 has a length equal to its number, and a leaf of node 14 has 14 minus its number, so together they can use up almost anything left over. Node 9 takes the leaves 2 and 7: since 2 + 7 = 9, their lengths are 7 and 2.

![a tree of 15 nodes numbered gracefully, with leaves on 0, on 14 and on 9](figures/exact.png)

**What is still missing, for all the other trees:** some lengths may be used twice and others not at all. Graceful is the case where the distance is 0, every time.

## 11. What we are trying now: a game

*Started 30 December 2026. An idea being tested, not a result.*

How do you label **every** tree, when there are endlessly many? Turn it into a game. The tree arrives in closed boxes, like a building set where the label only tells you how many pieces are in each bag.
You number the nodes you can see, then an opponent opens the next box, choosing any contents that fit its label. You may never change a number.

<p align="center"><img src="figures/explain/11_game.gif" width="640" alt="A play on 9 nodes: boxes open one at a time, the new nodes get numbers, the arcs appear on the line below, and every length from 1 to 8 is used once"></p>

**Why a game?** If you can win whatever the opponent does, you can label every tree of that size with one plan. A plan that wins at **every** size would prove the conjecture.

**What must the label say?** If it only gives a count, you lose already at 6 nodes:

<p align="center"><img src="figures/explain/11_game_count.gif" width="640" alt="With 6 nodes and only a count: numbering the top node 0 loses to two stars, numbering it 1 loses to one star"></p>

**Where it stands** (checked by computer, one or two programs): labels that show 2, 3 or 4 levels of sizes win up to 10, 15 and 17 nodes, and lose at 11, 16 and 18. No fixed kind of label is known to win for ever, and perhaps none does.
Letting the label also name familiar pieces (a stem, a path, a star, a caterpillar) helped a lot: with two levels the first loss moves from 11 to 18 nodes, and with three levels there is no loss through 19. Adding detail only where the player still loses did not settle down: from the two-level label the patches grow, 1, 4, 32 at 18, 19 and 20 nodes, so we have dropped that version. But if the longest edge always goes in first, two levels are enough through 19, with no need to remember which lengths are used. Awkward, symmetric trees of 20, 23 and 26 nodes did not beat it either. What we have not found is a plan that can be said in one sentence for every size: the player needs slowly more freedom as trees grow.

![one real game, step by step](figures/disc_play.png)

## 12. What is left

- Trees with few leaves, which look like long paths.
- Trees with [busy nodes](GLOSSARY.md#busy-node).
- All the trees too small for the large-tree results.
- One proof for all trees.

---

**Words:** [Glossary](GLOSSARY.md), one picture each. **Everything, with proofs:** [README](README.md). **Who did what:** [LITERATURE](LITERATURE.md) and [INTUITION](INTUITION.md).
The picture on the line is Matthew Bruinooge's; much of the text, code and proofs was written by Claude (Anthropic) under his direction.
Older versions of this page: [8 December](notes/explainer_8dec.md).
