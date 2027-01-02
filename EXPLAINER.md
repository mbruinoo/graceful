# The Graceful Tree Conjecture, in moving pictures

*For a reader with no background in graph theory. Swipe down: one picture, one idea. Last updated 2 January 2027; the pictures move.*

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

### Large trees, and every tree

Also **Proved** here, and read in the same way. These are about trees with any number of edges at a node. The first row covers every large tree, and so includes the large trees of the next three rows.

| Which trees | What is shown | Details |
|---|---|---|
| **Every** tree with at least n₀ nodes, n₀ smaller than a tower of 19 tens, 10^10^…^10 | graceful. That all large trees are graceful is [F. Folz's theorem](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) (December 2026), whose plan we follow; ours is the number. [C. D. Long](https://hexagonmath.org/2612.09063v4) claims a far smaller one, 10^550000, not yet refereed | [argument](notes/proofs/one_size.md) |
| Large trees with at least a fixed share of [leaves](GLOSSARY.md#leaf), say 1 node in 100, and no [busy node](GLOSSARY.md#busy-node) | graceful, from some size on; builds on the random placing of [Adamaszek, Allen, Grosu and Hladký](https://arxiv.org/abs/1608.01577) | [argument](notes/proofs/leafy_B_31dec.md) |
| A tree drawn at random | the chance that it is graceful gets closer to 100% the larger it is (partly by computer); [Dumas](notes/dumas_second_read_31dec.md) had announced much the same by another road | [argument](notes/proofs/almost_all_B_31dec.md) |
| Some huge trees with two extra piles of leaves | graceful; also checked by [Lean](lean/STATEMENTS.md#large-trees-with-two-leafy-nodes-are-graceful), a program that checks a proof line by line | [argument](notes/proofs/two_stars_B_31dec.md) |
| **Every** tree, at every size | at least 10/13 of the edge lengths can be made different (partly by computer; in print it was 5/7 since 1995) | [argument](notes/proofs/climb_B_31dec.md) |
| Trees with a fixed limit on the longest path | nearly graceful, with an error that, for enormous trees, grows far more slowly than in general | [argument](notes/proofs/depth_log_B_31dec.md) |

**The first row, in one picture.** Every large tree is one of three kinds, according to how many of its nodes are leaves, and each kind has its own method. (The small trees only show the shapes.) A tower of 4 tens already has more zeros than there are atoms in the visible universe.

<p align="center"><img src="figures/three_kinds.png" width="760" alt="A bar split into hardly any leaves, plenty of both, and nearly all leaves, with a small graceful tree under each part"></p>

**For every tree without exception: nearly graceful.** Number the nodes of any tree 0, 1, 2, …, each number once. Sort the edge lengths from shortest to longest and hold them against the list 1, 2, 3, …. Graceful means the two lists are the same. For **every** tree on n nodes there is a numbering in which they never drift apart by more than **4√n** ([argument](notes/proofs/every_tree_B_31dec.md), also checked by [Lean](lean/Nearly)). For a million nodes that is 4,000, less than half of one percent of the longest length; with more care it drops to [about 2,168](notes/proofs/tighter_B_31dec.md). For enormous trees the drift grows more slowly than [any power of n](notes/proofs/small_power_B_31dec.md).

<p align="center"><img src="figures/explain/10_every_tree.gif" width="760" alt="A tree of 21 nodes: two nodes are taken out and numbered 0 and 1, the six small pieces take the next free numbers at both ends of the line one by one, their arcs appear, and the list of lengths fills up next to 1 to 20, never more than 2 away"></p>

## 10. The newest result: in large trees, you choose where 0 goes

*Newest as of 2 January 2027. This section is replaced when something bigger comes along.*

From here on count from 0: the numbers on a tree are 0, 1, 2, …, and the differences are the same as before. A [leaf](GLOSSARY.md#leaf) is a node at a loose end, with one edge.

> Take a large tree that is not nearly all leaves. Point at any node that is not a leaf. Some [graceful labelling](GLOSSARY.md#graceful-labelling) puts 0 right there. **Proved.**

**Think of a Sudoku.** In an empty grid you may write a 1 in any square you like and still finish the puzzle. This is the same freedom for trees: you write the first number, and the rest can still be filled in. The difference: for a Sudoku grid that is easy to see, while for trees it took a long argument, works only on nodes that are not leaves, and only on very large trees.

<p align="center"><img src="figures/explain/10_you_choose_zero.gif" width="760" alt="A tree of 12 nodes: four times a different node is chosen to get 0, and each time a graceful labelling appears with its linear diagram; at the end, two stars whose middle node can never get 0"></p>

The 12-node tree in the GIF only shows what the statement *means*. It is far too small to be covered by the theorem; its four labellings were found and checked by [a program](src/figs/explain_zero_anywhere.py).

**Small trees really can refuse.** The last picture is two stars joined through a middle node. That node can never be 0: the program tried every way. This exception, and the question of which nodes can carry 0, are Frank Van Bussel's (2004).

**Why care where 0 is?** It is a place to build. If a node carries 0, hang a new leaf on it and give the leaf the next number: the new edge has exactly the one length that was missing. The bigger tree is graceful too.

**How "not nearly all leaves" is meant.** Pick any share, say 1 node in 100. Then from some size on, every tree with at least that share of nodes that are not leaves has this freedom. That size is far beyond what any computer can check, and we have not written it as a number.

**What it does not do.** Small trees are open. Large trees that are nearly all leaves are open too (one case, right next to a single big pile of leaves, is [done](README.md#61-next-to-one-big-pile-0-can-go-anywhere-but-between-two-stars): only two stars fail there). Choosing a *leaf* for 0 is a different matter, and some leaves never can. This does **not** prove the Graceful Tree Conjecture.

**Who did what.** The method is [F. Folz's](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), who showed that large trees are graceful. J. Dumas had a chosen node for large trees with many nodes of 8 or more edges ([our reading](notes/papers_read_7.md)). The two arguments: [trees with very few leaves](notes/proofs/theoremN_B.md) and [all the others](notes/proofs/theoremM_B.md), read by AI readers only.

## 11. An idea that is resting: is the path the hardest tree?

*From 1 January 2027. A guess (**Conjecture**), not a result. Work at the moment goes into the last case of section 10: large trees that are nearly all leaves.*

A **path** is the plainest tree: nodes in a row. Count every [graceful labelling](GLOSSARY.md#graceful-labelling) it has, and do the same for other trees with the same number of nodes
(two labellings that are mirror images count as two). On 9 nodes the star has 80,640, this tree with three legs has 240, and the path has 120.

<p align="center"><img src="figures/explain/11_path_race.gif" width="760" alt="Graceful labellings of a star, a three-legged tree and a path of 9 nodes counted one after another: 80,640, 240 and 120"></p>

**The guess:** from 7 nodes on, no tree has fewer than the path. (On 6 nodes two trees do, and all trees that small are graceful anyway.) A path always has a graceful labelling (Rosa, 1967),
so the guess would give every tree at least one, and that is the whole puzzle.

**Why might the path come last?** In a graceful labelling, mark the middle of every arc and see how far it is from the centre of the line. Square the distances and add them up. There is an exact
[midpoint rule](GLOSSARY.md#midpoint-rule) for that total (**Proved**, [argument](notes/proofs/midpoint_B.md)): on 9 nodes it is 9,
minus something for each leaf (half the square of how far its number is from 4), plus something for each [branch node](GLOSSARY.md#branch-node) (with three edges, half the square of how far its number is from 4).
A path has no branch node, so its total is never more than 9: the middles stay near the centre. A branch node makes room.

<p align="center"><img src="figures/explain/11_path_room.gif" width="760" alt="The arcs of a path and of a three-legged tree on 9 nodes appear one by one with their middles marked; the squared distances from the centre add up to 8 and 16"></p>

Less room should mean fewer labellings. That is a likely reason, not an argument that the guess is true. On average the path does have the least room of all trees (**Observation**, 7 to 11 nodes). (The two labellings shown are, for each tree, among those with the largest total; for the three legs, among those with 0 on the branch node.)

- **Proved:** number the nodes at random, and on [average](notes/proofs/path_mean_B.md) the path gets the fewest different lengths; the path alone has the fewest ways of numbering that use all of the 3 longest lengths (from 6 nodes on), or all of [any fixed number of the longest](notes/proofs/longest_lengths_B.md) (large enough trees); the midpoint rule; and the guess itself for graceful trees with [big piles of leaves](notes/proofs/midpoint_B.md#c-piles-of-leaves), such as a caterpillar of 100 nodes with 60 leaves at one node.
- **Only checked by computer** (**Observation**): the guess itself, for all trees of 7 to 17 nodes.
- **Missing:** trees with few leaves. The closest case is the path with its end leaf moved one step in.

Nobody outside this notebook has reviewed this; the readers are AI models. Details: [README 59](README.md#59-the-path-has-the-fewest).

*The idea tried just before was [a game](figures/explain/11_game.gif): number the nodes while an opponent reveals the tree box by box.*

## 12. What is left

- The trees from 36 nodes up to the size n₀ of section 9. Trees up to 35 nodes have been checked by computer ([Fang, 2010](https://arxiv.org/abs/1003.3045)).
- Choosing where 0 goes in large trees that are nearly all leaves.
- Bringing that size down. It is nowhere near what a computer can reach.
- One proof for all trees, small and large.

---

**Words:** [Glossary](GLOSSARY.md), one picture each. **Everything, with proofs:** [README](README.md). **Who did what:** [LITERATURE](LITERATURE.md) and [INTUITION](INTUITION.md).
The picture on the line is Matthew Bruinooge's; much of the text, code and proofs was written by Claude (Anthropic) under his direction.
Older versions of this page: [8 December](notes/explainer_8dec.md).
