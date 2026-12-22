# Leafy trees: one leaf per node is not enough for the machine, 6k leaves per node always are

**Found (22 Dec 2026).**

1. **Theorem 1** (argument in §3, not yet refereed). *Let T be a tree with k non-leaf nodes, each with at least 6k leaf
   neighbours. Then the two-stack machine builds T from every non-leaf node v.* So T is graceful with v on 0, every stage is a graceful
   line, and the nodes come off one by one. Nothing is assumed about how the k nodes are joined, and the leaf numbers may all differ.
2. **The target fails.** "One leaf on every non-leaf node, any non-leaf start" ([README §31](../../README.md), last bullet) **Fails** at 18 nodes:
   4 of 21,514 starts. The simplest is the comb with 9 spine nodes, started from its middle.
3. **The new tool is one line** (Lemma 3): *after a build, walk the same path back and then forward again, hanging leaves only.* So once a tree is
   built, any even number of extra leaves can go on each non-leaf node, as long as it is at least twice that node's number of children.

This does **not** settle "any tree plus one leaf on each node is graceful"; that stays open here.

## 1. The machine as a walk

From [closed/WRITEUP §2](../closed/WRITEUP.md) (**Proved** there). Two stacks L and H, counted from 0, a finger on each. Start: L = [v], finger on v; H empty, finger at −1.
A step hangs a new node on the node under one finger, the *active* one:

* **up**: the new node goes on the *other* stack, and the other finger moves up 1;
* **down**: it goes on the *same* stack, and the other finger moves down 1.

So the pair of fingers walks on a grid. A walk builds T exactly when every node is active once per child. Both fingers are always
the same distance D below the tops of their stacks, and D is the number of down steps so far.

```
  H    | . . . o . .          a column = a node on L, a row = a node on H
       | . . . |  .           vertical step   = a child for that column's node
       | . o-o-o  .           horizontal step = a child for that row's node
       | . |  .   .           down and left steps are allowed; each makes D one bigger
       +-----------  L
```

## 2. Where the target breaks

[`machine.cpp`](machine.cpp) is a new exact search (N = exhausted). It drops a state when `D·(h − 1)` plus the climb to an open node is more than the
steps left, where h is the longest chain of non-leaf nodes still hanging there. *Why this is safe:* a new node lands D above its stack's finger, so each link of a chain costs a climb of D or more, and D never falls.

| trees | result |
|---|---|
| every non-leaf node has a leaf, n = 7, 10, 12, 14 | no failure, as in the older run to n = 17 |
| the same, all 3,446 trees at n = 18 | **Fails** from 4 of 21,514 starts; every tree has a good start |
| the same, all 6,652 trees at n = 19 | fails from 14 of 43,905 starts; every tree has a good start |
| comb, 1 leaf each, from the middle, arms of 4, 5, 6, 7, 8 | **Fails** at each length; arms of 3 work |
| comb, 2 leaves each, from the middle | arms up to 6 work, 7 **Fails** (45 nodes), 8 undecided |
| random S on 11, 12, 13, 15 nodes (114 trees), one leaf on every node, *some* start | a good start found for every tree |
| spiders with one leaf on every node, legs 1,4,7 · 2,4,6 · 3,5,7 (26 to 32 nodes) | 8, 4 and at least 10 failing starts, some good ones |

What survives of the original statement: **Observation** (n = 18 and 19, all such trees, and n ≤ 17 from the older run): *some* non-leaf node works. Spiders with legs 4,8,12 (50 nodes) are undecided from every start.

*Heuristic for the comb.* While both fingers only go up and all nodes have c children, a node's non-leaf child is always the (2h − 1)-th node served after it, with the same h for all.
So an odd number of long branches can be built side by side, and a comb started in the middle has two. This does not prove failure for long arms: the fingers may return, which is how Proposition 4 gets round it.

## 3. The theorem

**Set-up.** Let S be the k non-leaf nodes, joined as in T. List S from v outward, parent by parent: t₀ = v, t₁, …, t₍ₖ₋₁₎ (the children in S of t₀, then those of t₁, and so on).
Write mᵢ for the number of children of tᵢ in S, and cᵢ for all its children in T. Even i go on L, odd i on H.

**Lemma 2 (first walk).** *Fix any parities for c₀, …, c₍ₖ₋₂₎. There is a walk in k − 1 turns that places all of S. In turn i only tᵢ is active, with one finger on tᵢ and the other going from
tᵢ₋₁ to tᵢ₊₁ (from −1 if i = 0). It takes δᵢ + dᵢ steps up, then dᵢ down, where*
* *dᵢ = mᵢ + 1 if mᵢ > 0, else 0;*
* *δᵢ ≡ cᵢ (mod 2) and 1 ≤ δᵢ ≤ Dᵢ + 2, with Dᵢ = d₀ + … + dᵢ₋₁.*

*Argument.* Suppose the first i turns went as planned.

* *Two windows.* Turn i fills δᵢ + dᵢ new places on the stack opposite tᵢ, and dᵢ on its own. These places are for the children of tᵢ.
* *Where the S-children go.* Take them in list order. Put t_l on its stack (L for even l, H for odd) in the lowest free place of the window above t₍l₋₂₎ whose distance from t₍l₋₂₎ has the parity of c₍l₋₁₎.
  All other places get leaves. (Count −1 as the place of "t₋₁".)
* *Room.* The first one uses one of the two lowest places, and each later one is 1 or 2 further on, so n of them need at most 2n places. The children alternate between the stacks, so
  n ≤ (mᵢ + 1)/2 on each. Hence mᵢ + 1 = dᵢ places are enough, on either side.
* *The rise.* δᵢ is the distance from tᵢ₋₁ to tᵢ₊₁, so it has the right parity and is at least 1. Is tᵢ₊₁ there? Its parent is t_j with j ≤ i.
  If j < i, it is already on the stack, at most Dᵢ above the finger. If j = i, it is the first S-child of tᵢ, on the opposite stack, at distance Dᵢ + 1 or Dᵢ + 2.
* *No circle.* In the case j = i the place is chosen first, that fixes δᵢ, and the window is then long enough as above.
* The active finger stays on tᵢ, and the other ends δᵢ higher, on tᵢ₊₁. ∎

**Lemma 3 (walk back and forth).** *Suppose the machine builds T′ from v, with c′(u) children on node u. Add to each non-leaf node u any even number, at least 2c′(u), of new leaves. The machine builds that tree from v too.*

*Argument.* Do the build of T′, then the same grid path backward, then forward. A step back uses the same active node as the step it undoes, and that node is there. Each of the two extra walks hangs c′(u)
leaves on u. New leaves go on the tops of the stacks, so nothing on the path moves. For two leaves more, insert "up, down" at a moment when u is active. ∎

**Proof of Theorem 1.** For k = 1, T is a star. For k ≥ 2:

1. Do the first walk with the parities of the cᵢ.
2. Walk back: turns k − 2, …, 0, where turn i is δᵢ steps down.
3. Walk forward again: turns 0, …, k − 2, where turn i is δᵢ steps up, with wᵢ pairs "up, down" put in.
4. The finger is now on t₍ₖ₋₁₎, which has only leaves. Hang them all, going up.

For i ≤ k − 2, node tᵢ has been active 3δᵢ + 2dᵢ + 2wᵢ times. This has the parity of cᵢ, so some wᵢ ≥ 0 makes it equal to cᵢ as soon as cᵢ ≥ 3δᵢ + 2dᵢ. The number of leaves on tᵢ is Jᵢ = cᵢ − mᵢ, and δᵢ ≤ Dᵢ + 2. So it is enough that

> Jᵢ ≥ 3Dᵢ + mᵢ + 8   (or 3Dᵢ + 6 if mᵢ = 0).

All the dⱼ together are at most (k − 1) + (k − 1). If mᵢ > 0 then Dᵢ + mᵢ + 1 ≤ 2k − 2, and the bound is at most 3(2k − 2) + 5 − 2mᵢ < 6k. If mᵢ = 0 it is at most 3(2k − 2) + 6 = 6k. ∎

**Theorem 2 (few leaves, but chosen by us).** *For every tree S on k ≥ 2 nodes and every node v of S, one can hang between 1 and k leaves on each node of S so that the machine builds the result from v.*

*Argument.* Run the first walk with no parity to respect: S-children take the lowest places. Let nᵢ and oᵢ be the numbers of S-children of tᵢ on its own and on the opposite stack, so oᵢ ≤ nᵢ + 1. Take dᵢ = nᵢ, but nᵢ + 1 if δᵢ = 1 and oᵢ = nᵢ + 1.

* There is room: dᵢ ≥ nᵢ and δᵢ + dᵢ ≥ oᵢ.
* tᵢ gets δᵢ + 2dᵢ − nᵢ − oᵢ leaves. In the special case that is 2. Otherwise it is δᵢ + nᵢ − oᵢ ≥ 1.
* Always dᵢ ≤ mᵢ, so Dᵢ + mᵢ ≤ k − 1, and δᵢ ≤ Dᵢ + 1 ≤ k. If nᵢ ≤ oᵢ there are at most δᵢ ≤ k leaves. If nᵢ = oᵢ + 1 then mᵢ ≥ 1, so there are at most Dᵢ + 2 ≤ k.
* The last node gets one leaf. ∎

**Proposition 4 (combs from the middle).** *Let A ≥ 5 be odd. Take a middle node v with two arms x₁..x_A and y₁..y_A.*
* *(a) With 1, 3, 1, 3, …, 1 leaves outward along each arm and any number V ≥ 0 on v, the machine builds the tree from v.*
* *(b) The same with J leaves on every spine node, for every odd J ≥ 11.*

*Argument for (a).* "ℓ" is a leaf, "=" a step down, everything else a step up.

* *Start.* v: V times ℓ, x₁, y₁. y₁: ℓ, y₂. y₂: =ℓ. x₁: =ℓ, x₂. y₂: y₃, ℓ, ℓ. Now D = 2, one finger is on y₂ with x₂ two places above it, and the other finger is on y₃.
* *Round, for i = 3, 5, …* yᵢ: ℓ, yᵢ₊₁ (the finger moves 2, to xᵢ₋₁). xᵢ₋₁: ℓ, xᵢ, ℓ, ℓ (moves 4, to xᵢ). xᵢ: ℓ, xᵢ₊₁ (moves 2, to yᵢ₊₁). yᵢ₊₁: ℓ, yᵢ₊₂, ℓ, ℓ (moves 4, to yᵢ₊₂). This is the same position with i + 2.
* *End.* x₍A₋₂₎ hangs x₍A₋₁₎ first and its leaf second, so x₍A₋₁₎ is one place above y₍A₋₁₎. Then y_A: ℓ. x₍A₋₁₎: ℓ, x_A, ℓ, ℓ. x_A: ℓ. ∎

*(b)* Take V = 1 and use Lemma 3. The nodes of (a) have 3 children (v), 2, 4 or 1 (the ends), and must get J + 2, J + 1, J + 1 or J. The numbers to add are J − 1, J − 1, J − 3 and J − 1. They are even, and at least 6, 4, 8 and 2. ∎

So with the same leaf number everywhere, started from the middle, the comb fails for J = 1 at the lengths in §2 and for J = 2 at arms of 7, and works for J = 11.

## 4. Checks

[`recipe.py`](recipe.py) runs the recipes with no search. It then checks the finger at each step, the tree, all labels and all brackets, and up to 150 edges (700 for combs) every stage with the hole closed up. No failure.

| recipe | trees |
|---|---|
| Theorem 1, 6k to 6k + 9 leaves, unequal | 276 trees, k = 2, 3, 5, 12, 40, 100; largest 60,597 nodes |
| Theorem 1, at the bound 3D + m + 8 of the proof, or one more | 450 trees, k = 3, 7, 10, 50; largest 8,369 nodes |
| Theorem 2 | 324 trees, k = 2, 4, 10, 50, 300; largest 44,745 nodes |
| Proposition 4 | (a) A = 5 to 41 with V = 0, 1, 2, 7, and 151; (b) A = 5 to 41 with J = 11, 15, and 501; largest 12,036 nodes |

S was, in turn: random, thin, bushy, a broom, a spider and a path. The start was random.

## 5. Literature (ledger-style, thin check, no claim of novelty)

* **One and the same number of leaves on every node.** If S is graceful, so is S with n leaves on each node (Barrientos 2005, as quoted in [README](../../README.md)). Theorem 1 does not need S to be graceful.
* **Many prescribed leaves, any distribution.** Younso, [hexagon 2611.01141](https://hexagonmath.org/2611.01141v1), is the closest claim: graceful once the tree has at least about 3,955,201·h⁷ edges, h non-leaf nodes. Known only from MathWorld (repo note `src/attack2/explore/lit5/REPORT.md`) and a search summary; **not opened**.
  It would cover every tree of Theorem 1 with enough leaves in all. Theorem 1 needs a spread-out supply, but from about 6k² leaves, and it puts any chosen v on 0. **Read it before saying anything about novelty.**
* **Leaves on one node only.** Enough leaves on one prescribed node give a graceful tree (Superdock 2014, from a search summary, not opened).
* **Adding nodes to a given tree.** Every tree with m edges lies in a graceful tree with at most 2m − diameter edges, root on 0 ([arXiv:2611.01340](https://arxiv.org/abs/2611.01340), Thm 1.1, web version read by a helper). Sethuraman, Ragukumar and Slater had fewer than 4m (cited there).
  In size this is far better than Theorem 2; there the added nodes may hang on added nodes, while in Theorem 2 they are all leaves on nodes of S.
* The machine is the transfer method of Hrnčiar and Haviar taken one leaf at a time (referee A of README §31, from memory). Going back and forth with transfers is probably standard (memory, not checked).

## 6. What to do next

* **Bring 6k down.** The waste is D, which counts all branchings so far. Is there a constant J such that J leaves on every node suffice for every S? Combs from the middle say 11 is enough for them. Not refuted.
* **One leaf per node.** Look for a tree with no good start at all; long unequal spiders are the candidates and need a sharper search.
* **Lemma 3 as a multiplier.** Any class the machine already builds (§5 of the closed write-up, for one) becomes a larger class at no cost.

## 7. Commands

```sh
g++ -O3 -march=native -o machine machine.cpp; g++ -O2 -o gen ../closed/gen.cpp      # do not commit the binaries
./gen 18 | python3 ../closed/leafy.py filter | BRIEF=1 MAXST=1000000 ./machine      # the first failures
python3 two.py 7 7 2 | ROOTS=zero MAXST=25000000 ./machine                          # arms 7, two leaves each: N, about a minute
python3 fam.py rand 11 60 1 | ROOTS=some BRIEF=1 MAXST=100000 RST=1 ./machine       # some start
python3 fam.py spider 2,4,6 1 | MAXST=1500000 ./machine
python3 recipe.py many 100 6 4; python3 recipe.py sharp 50 30 3; python3 recipe.py few 300 24 3
python3 recipe.py alt 151 4; python3 recipe.py comb 501 11
```
`?` = search stopped, undecided. [`inorder.py`](inorder.py) searches only builds that serve each non-leaf node completely in one visit. Predictions: [`expected.md`](expected.md).
