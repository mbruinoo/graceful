# The top junction takes three branches of any relative sizes (reader B)

**Result.** Take three branches of README §43.10 and join their roots to one new node u. The tree has an
[α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful, **however the sizes of the three compare**.
The one thing asked at u is a length w (below) that every end stretch dwarfs.

**Reader B's check: passed** (29 Dec 2026). Computer-assisted through Statement D only. **Status: Proved**
(README §43.10, the top node; set by the helm, 29 Dec 2026).

What is new is the case where **at least one of the three is a junction**. Three single stretches are already covered,
from far smaller sizes, by §43.9 (§4).

## 0. Words and inputs

All words, the rule inside a branch, and the passage from lengths to nodes are those of
[`long_arms_8_B_29dec.md`](long_arms_8_B_29dec.md), quoted here as [B8]. In short:

| Handle | Plain meaning | Small example |
|---|---|---|
| branch, height | one end stretch (height 0), or a junction with its parent stretch and two branches below it | junction over two stretches: height 1 |
| \|N\| | nodes on the stretches of N | |
| line, boundary | the blocks of N side by side, each as long as given (a junction: length 0); where neighbours meet | |
| rough labelling | a line with one cut edge for each boundary, the boundary exactly halfway between the edge's two points | |
| root on top at t | the root is at the top of its block, at position t, with [B8] §2.1 (a)-(d) | |
| root free at x | the root is on no edge of the branch and is a point inside its block, at position x | |
| G(N), Fr(N) | the t, and the x, that the rule of [B8] reaches; β(N), c(N) the lengths of [0, \|N\|] they miss | |

## 1. Statement

Let N₁, N₂, N₃ be branches of height at most H, with H ≥ 1 (any of them may be a single stretch). Let ℓ be the fewest
nodes on an end stretch of the three, and e ≥ 1. Suppose that inside each branch

1. (follows from the line on w below)
2. a junction's parent stretch has at least 8 times as many nodes as the parent stretch of the junction above it;
3. at every junction the larger of its two branches has at most 2.9 times the nodes of the smaller;
4. every parent stretch has at least 2^(H+1) (320 e + 1200) nodes;
5. no stretch has three 0s in a row, 15 letters in a row all 1 or 3, or 15 that are 0 and 2 in turn; and in every
   initial part of a stretch the two colours differ by at most e;

and that **there is a number w, at least the nodes of every parent stretch, with 2^(H+1) (320 e + 1200) ≤ w ≤
ℓ / (100·8^H)**. (If one of the three is a junction, take w = the longest parent stretch and ask only that it is at most
ℓ / (100·8^H).) Then the tree made by joining the three roots to a node u has an α-labelling.

The line on w cannot be dropped for three single stretches: with three stretches "1" the tree is the spider with three
legs of 2 nodes, 7 nodes, which has no α-labelling ([`spider.py`](check_top_junction_B/spider.py): 60 graceful
labellings, none α).

## 2. Rough labelling

Put μ = (fewest nodes on a parent stretch, or w if there is none)/20, and in each branch take m(X) = μ + the parent
stretches above X **inside that branch**. u has no parent stretch, so the roots' margins are μ.

**Inside the branches.** [B8] §§2.2-2.5 hold for each Nᵢ with w in the place of its W: they use only conditions 2, 3, a
bound W on the parent stretches with W ≤ ℓ/(100·8^H), and μ ≤ (each parent stretch)/20. So for a branch N of height h:

* end stretch: β(N) ≤ 3μ and c(N) ≤ 2μ, both at most 3w/20;
* junction: β(N) ≤ 8^(h+1) w − 3w and c(N) ≤ β(N) + w/2.

**At u.** Call the branch with the smallest |N| P and the other two F₂, F₃. Take P with its root on top at t, and F₂,
F₃ with their roots free at x₂, x₃. Order the line: **F₃'s line, then P's line with u inserted just above P's root
block A, then F₂'s line.** The three new edges are u to the three roots.

* u has length 0, so nothing inside any of the three lines moves relative to its own line. Every old boundary keeps its
  edge, still halfway. (P's boundary just above A, if any, is now the boundary just above u, at the same point with the
  same blocks on each side.) **No free point has to be repaired.**
* A | u: the edge is A-u; both its points are at the top of A, on the boundary.
* between F₃'s line and P's: the edge u-(root of F₃). u is at |F₃| + t, the boundary at |F₃|, the root at x₃. Halfway
  exactly when **x₃ = |F₃| − t**.
* between P's line and F₂'s: the edge u-(root of F₂). u is at |F₃| + t, the boundary at |F₃| + |P|, the root at
  |F₃| + |P| + x₂. Halfway exactly when **x₂ = |P| − t**.

That is one edge for each boundary. (b): the only new edge with two pinned ends is A-u, between neighbours. (c): each
free root's block has its other end pinned or unused; A's root is now pinned at the top, and its other end is free,
pinned at the bottom, or unused. (d): as inside the branches.

**A good t exists.** For 0 < t < |P| both x₂ and x₃ lie in their branches, because |P| is the smallest. t must be in
G(P), |P| − t in Fr(F₂), |F₃| − t in Fr(F₃). The places of [0, |P|] that fail have total length at most
β(P) + c(F₂) + c(F₃) < 3·8^(H+1) w = 24·8^H w ≤ 0.24 ℓ, and |P| ≥ ℓ. ∎ The sizes of F₂ and F₃ do not enter.

## 3. From rough to real: the count

[B8] §3 is used word for word (cut at letter boundaries, stack, give the end nodes their places, label each piece by
Statement D). u is one more junction. Its only new ingredient is the number of blocks K and the sum E of the blocks'
colour differences; it needs **μ ≥ 8K + 2E + 20**.

**Blocks.** In [B8]'s rule a junction branch is: first branch P (cut as it may be), second branch F with its root free,
the junction, the parent stretch (never cut). A single stretch used as F is one block; used as P it is at most two. So a
junction branch of height h has at most b(h) blocks, with b(1) = 2 + 1 + 2 = 5 and b(h) = 2 b(h−1) + 2, that is
b(h) = 3.5·2^h − 2; a junction used as F costs the same as used as P, since its free root is obtained from its own root
on top. A single stretch costs at most 2 ≤ b(1). Adding u:

**K ≤ 3 b(H) + 1 = 10.5·2^H − 5.** Junctions J ≤ 3(2^H − 1) + 1 = 3·2^H − 2; pieces at most K − J ≤ 7.5·2^H − 3.

A piece is a run of letters, so its colour difference is at most 2e; a junction's is 1. So E ≤ 2e (7.5·2^H) + 3·2^H, and
8K + 2E + 20 ≤ 84·2^H + 30 e·2^H + 6·2^H = 2^H (30 e + 90). By condition 4 and the line on w,
μ ≥ 2^(H+1) (320 e + 1200)/20 = 2^H (32 e + 120). ✓

(This agrees with referee A's count. [B8]'s own "K < 4·2^H" is for one branch and must not be carried over.)

Every piece has at least μ − 2 nodes and meets Statement D as in [B8] §3; no stretch has both ends unused. **So the tree
has an α-labelling.** ∎

## 4. Three single stretches: §43.9 does far better

With three single stretches H = 1 and e ≥ 1 force w ≥ 4·1,520 = 6,080 and ℓ ≥ 800 w = 4,864,000: the smallest tree this
theorem covers then has **14,592,001 nodes** (e = 1).

Theorem A of [`long_arms_short_B_29dec.md`](long_arms_short_B_29dec.md) (README §43.9) asks: one arm good after its
first 6 spine nodes, the other two good, where good means at least 26 nodes and the inner letters not all 1 or 3 and not
0 and 2 in turn. A stretch under condition 5 with at least 84 nodes has at least 21 letters, so at least 15 inner
letters, and is good; with at least 108 nodes it is good after 6 letters. So §43.9 covers **every** such triple from
108, 84 and 84 nodes, and contains the whole three-stretch case of this page.

## 5. Check

`sh notes/proofs/check_top_junction_B/run.sh`. [`check.py`](check_top_junction_B/check.py) is written from §§2-3 and
[B8]; the authors', referee A's and the earlier checkers' programs were not run or imported. It builds whole trees,
labels the pieces, stacks them, and tests the result from the definition (α, and graceful). The one borrowed part is the
piece labeller ([`oracle.cpp`](check_long_arms_8_B/oracle.cpp)), which only proposes; nothing it says is trusted.

| what | size | result |
|---|---|---|
| seven shapes, three seeds each: three junctions; one or two junctions with single stretches; one branch of height 2 | 119,900 to 336,546 nodes; largest branch up to 25.5 times the smallest | 21 of 21 right |
| the same with the theorem's relation μ = w_min/20 (two shapes) | 269,247 and 385,309 nodes; ratios 1.0 and 7.5 | 2 of 2 right |
| **controls** (two shapes each): one free end's place moved by one; colour counts ignored in the joining edges | 124,825 and 323,676 nodes | 4 of 4 wrong, as required |
| **control:** one free point moved by one before the rough test | the same two | 2 of 2 rejected |

With three junctions of height 1 the line has 16 blocks, the whole of 10.5·2 − 5.

**Limits.** The whole trees are far smaller than the theorem asks: μ = 210 (enough for §3's count, which the program
asserts), e = 1, parent stretches of about 1,000 nodes (two runs keep the theorem's relation μ = w_min/20), and end
stretches of thousands rather than millions of nodes. The hole estimate of §2 is therefore not tested at its own sizes
by this program (referee A did that, without whole trees). Junction shapes: heights 1 and 2. Statement D was not rerun.

## 6. Lead: the same node over branches of page twelve (not checked, and resting on an unchecked page)

[Page twelve](../../src/lobster/LONG_ARMS_12.md) claims, for its branches (kinds E, F, N), sets with ends lost of at
most 5W (root on top) and 6.5W (root free), and holes of length at most 14W and 17W. Then the step of §2 carries over as
it stands: the lost length is at most 24W + 2·30W = 84W, less than |P| ≥ ℓ ≥ 400W. The count: an end stretch used
first is three blocks, so K ≤ 12·2^H − 5 and 8K + 2E + 20 ≤ 2^H (36 e + 102) ≤ 2^H (40 e + 150), page twelve's
condition 4 read with 2^(H+1). So, **if page twelve stands**, its theorem holds with three branches of any relative
sizes at the top node, nearly equal junctions allowed inside.

## 7. Credit

Kotzig 1973, Lemma 5 (the joining rule, **Classical**). The top junction is the writers' of
[`WHAT_STOPS.md`](../../src/lobster/WHAT_STOPS.md) §1; the need for w and the new count are referee A's
([report](../../tools/meet/referee/what_stops_A.md)).
