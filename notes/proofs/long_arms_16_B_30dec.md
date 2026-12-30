# Lopsided junctions above one another (reader B, one file)

**Result.** Take a tree of long lobster stretches joined three at a time, as in [page eight](long_arms_8_B_29dec.md), and
let some junctions be **lopsided**: one branch a single small stretch S, the other the **big side**. Lopsided junctions
may be stacked, any number of them, each small stretch at most **half** of any small stretch below it, and the big side at
the bottom may be a balanced junction of two such stacks. The tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling),
so it is graceful, **with no bound on how many times a big side outweighs its small stretch**. Method: the joining rule
of Kotzig (1973, Lemma 5) as on page eight, one order that puts S inside the big side
([page fifteen](long_arms_15_B_29dec.md)), and the same order with the big side turned upside down
([page sixteen](../../src/lobster/LONG_ARMS_16.md), the first writer's).

**Reader B's check: passed** (§6). Computer-assisted through Statement D only. Referee A:
[stands with a small repair](../../tools/meet/referee/long_arms_16_A.md). Status is the helm's to set. **One change from
the first writer's statement:** with a top node, the small stretches must be 300 times 8^H shorter than the big ones, not
100 (§3.3; 200 is enough if the small stretches shrink by eighths, as the writer asked).

![the scheme of a stack, a real 28-node tree of that shape, and its linear diagram](../../figures/long_arms16_example.png)

The picture ([`long_arms16_example.py`](../../src/figs/long_arms16_example.py), the first writer's; re-run here, its
asserts pass) shows which part is which. Its stretches are far below the theorem's sizes and its block order is not that
of §2.

## 0. Words and what is used

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, root, height, rough labelling, (a)-(d), root on top at z, root free | as in [page eight](long_arms_8_B_29dec.md) ([8]) §§0-2 | |
| lopsided junction N = (S, B) | a junction with one branch a single end stretch S, marked small, and the other, B, the big side; w = the nodes on N's parent stretch | S 10⁶ nodes, B 10¹² |
| σ(N) | S + w: the length added to B's line when S is put inside it | |
| stack | a core, with any number of lopsided junctions above it: the core is one end stretch, or a junction of two end stretches | S′ over (S over (X, Y)) |
| balanced core, and class ℬ | the core is a junction of two stacks; a member of ℬ is a balanced core with any number of lopsided junctions above it | (S over (X, Y), Z) |
| m(Z) | [8]'s margin of the branch Z: μ plus the parent stretches above it | |
| r(Z) | the **room** asked of Z: the sum of σ over the lopsided junctions that have Z on their big side | 0 if Z is in none |
| R(Z) | the places z of [0, \|Z\|] at which the rows below give Z root on top at z **with room** | |
| lost | total length of [0, \|Z\|] missing from a set | |
| S*, Σ*, W | the largest small stretch; 2 S* + H W; the most nodes on a parent stretch | |
| ℓ₀ | the fewest nodes on an end stretch that is not marked small | |

"**Root on top at z with room**" means [8]'s (a)-(d) at margin m(Z), and in addition: each cut edge that crosses the gap
just above the root's block can have its free end moved by r(Z) and stay m(Z) inside its block. The direction is fixed:
**up** if the edge's boundary is at or above the root, **down** if it is below. (Put a length into the line at that gap:
everything above moves up; a boundary at or above the gap moves with it or not, and in both cases the free end must move
this way to keep the boundary halfway.)

Used from [8] (**Proved**, README §43.10): rough labellings, the joining rule (§2.4), the passage to real nodes (§3).
From [page twelve](long_arms_12_B_29dec.md): an end stretch in three pieces and the count of two cuts. From the
[top node](top_junction_B_29dec.md): §2. Through these, **Statement D** (README §43.4).

## 1. Theorem

Let T be one branch of height H ≥ 1 as in [8] §1, with some junctions marked lopsided. Suppose

1. the big side of every lopsided junction is a stack or is in ℬ;
2. every marked S has at most ℓ₀ / (100·8^H) nodes;
3. if a lopsided junction J′ lies inside the big side of a lopsided junction J, the S of J has at most half the nodes of
   the S of J′ (**the small stretches grow downward**);
4. conditions 1, 2 and 5 of [8] (S counts in ℓ there); condition 3 of [8] (neither branch more than 2.9 times the other)
   at every unmarked junction and **nothing at the marked ones**; condition 4 of [8] with 400 e + 1500 in place of
   320 e + 1200.

**Then T has an α-labelling.**

**Top node.** The same holds for three such branches (at least one of them a junction) joined at one node, with 2^(H+1)
in condition 4, and in condition 2 the number **300**·8^H in place of 100·8^H (200·8^H is enough if condition 3 is asked
with an eighth). Three single stretches are README §43.9.

The first writer's page asks an eighth in condition 3, which is a special case. Referee A measured that a half should
do; it is proved here.

*Consequences of 2 and 3, used throughout.* Along any path the σ's of the marked junctions add up to at most Σ* (they at
least halve going up), so r(Z) ≤ Σ* ≤ 2.1 S*. Every parent stretch is at most ℓ/(100·8^H), so W ≤ S*/800 and
H W ≤ S*/800. Also m(Z) ≤ 1.2 W.

## 2. The rows

Lengths are rough lengths ([8] §2.1: a junction counts 0).

### 2.1 The joining rule keeps room

In [8] §2.4, P has root on top at t and parent stretch w is put above it. **If P has room for r(N), so does N**, when the
other branch F goes below: the edges crossing the gap above N's root are those that crossed above P's root; they have
moved by w inside their blocks, which is exactly the difference m(P) − m(N) = w. If F goes **above**, one more edge
crosses, from the junction u to F's root; its free end moves up, so it asks F's root to be r(N) deeper below the top of
its block. An end stretch F, free at x, grants that for x ∈ [m(F), |F| − m(F) − r(N)].

### 2.2 An end stretch

Length s, parent stretch v of the join above it, r = its room, M = 1.4 v (v = 8 w and M₀ = 11.2 w when the stretch is
itself the big side of N = (S, stretch)). Two shapes, pieces listed from the root end:

| shape | pieces | stacked, bottom to top | root on top at t for |
|---|---|---|---|
| low | A = t, C = s − t | A, C | t ∈ [M, (s − r − M)/2] |
| three | p₀ = M, p₁ = s − t, p₂ = t − M | p₂, p₀, p₁ | t ∈ [3M + r, s − 2M − r] |

In *low* the cut edge is pinned at the bottom of A, has its boundary at t and its free end 2t from the bottom: up. In
*three*, one edge (p₀ pinned at its bottom, free end in p₁) has its boundary at t: up; the other (p₁ pinned at its
bottom, free end in p₂) has its boundary at t − M, below the root: down. In the three cases the free end is, from the
(bottom, top) of its block, (t, s − 2t), (M, s − t − M), (t − 2M, M): the margins and the room hold in the ranges shown,
and (a)-(c) are read off. Since s ≥ 3r + 7M the two ranges overlap, so **the places are [M, s − 2M − r]: lost at most
3M + r.** (So R has lost at most 4.2 W + r as a branch, 34 W + r as a big side.)

### 2.3 Inside (a marked junction, room kept)

N = (S, B). Let R_B be B's root block, of length v: B's parent stretch (v ≥ 8 w), or for an end stretch B its root piece
A or p₀ of §2.2 (v := 8 w). Take B with root on top at z_B and room r(B) = r(N) + σ(N), and set B's root **free**, v/2
below the top of R_B. Cut S in the *low* shape with its root piece t = v/2. Put into the gap just above R_B, from the
bottom: **A (S's root piece), the junction u, N's parent stretch R, C (the rest of S)**. Write b = z_B.

| boundary above | edge | why it is halfway |
|---|---|---|
| R_B | u to B's root | points b − v/2 and b + v/2 |
| A | u to S's root | both on the boundary |
| u | u to R (R's end at its bottom) | both on the boundary |
| R | S's cut edge, A to C | pinned at b, free at b + v + 2 w |
| C | the edge that was above R_B | below |

The length put in is σ = S + w. An edge of B that does not cross the gap above R_B moves as a whole. One that does has
its free end moved by σ, in its own direction (§0): that uses σ of the room r(B), and leaves r(N). S's free end is
v/2 + w above the bottom of C and S − v − w below its top, so it has room r(N) (≤ S(1 − 2^−H) + H W, by condition 3). (a)-(d) as in
[page fifteen](long_arms_15_B_29dec.md) §2.3. N's root is the top of R:

> **z = z_B + v/2 + w, with room.**

Hence R(N) ⊇ R(B) + (v/2 + w), and lost(R(N)) ≤ lost(R(B)) + σ(N). For an end stretch B the *low* shape needs
z_B ≥ 5 w for B's free root; §2.2's ranges start at M₀ = 11.2 w. In *three* the root piece p₀ has one end pinned at its
bottom and its root free.

### 2.4 Upside down (only for a marked junction with no marked junction above it on its big side, r(N) = 0)

Take B ∈ ℬ with root on top at z and room σ(N), and **reverse the line**, exchanging "bottom rim" and "top rim".
Halfway and (a)-(d) read the same mirrored; the root is now at the bottom of R_B, at y = |B| − z. Just below R_B put,
from the bottom: **S as one block with its root on top, u, R**; join S's root to u, u to R, and u to B's root, now free,
w above the lower rim of R_B.

S-u and u-R are pinned pairs between neighbours (b); R_B keeps one pinned end and has its root free (c); the new free
point is w deep (d). B's cut edges that straddle the insertion are the mirror images of those that crossed above R_B in
§2.3, and so is the insertion of length σ(N): their room pays for it. The three new edges take the three new boundaries.
Every edge crossing the gap above R has a free end (a). So N has its root on top at

> **z′ = |B| − z + S + w** (no room claimed; none is needed).

## 3. What each class reaches

### 3.1 Stacks: lost(R(Z)) ≤ 3 r + 4 Σ_Z + 34 W

Here r = r(Z) and Σ_Z is the sum of σ over the lopsided junctions of the stack Z.

**Core of two end stretches** X ≥ Y, X ≤ 2.9 Y, parent v, room ρ. Both stretches take the shapes of §2.2 with margin
and room passed on by §2.1. Page eight's four rows, z-ranges (x = the free root of the second branch; ρ is asked of x
only where it goes above):

| row | z = | t in | z runs over at least |
|---|---|---|---|
| Y first, X above | t + v | [M, Y − 2M − ρ], x = Y + v − t ≤ X − ρ − 1.2 v | [max(M, Y − X + ρ + 2.2 v) + v, Y − ρ − 1.8 v] |
| X first, Y below | Y + t + v | [M, min(Y − M, X − 2M − ρ)] | [Y + 2.4 v, min(2Y − 0.4 v, X + Y − ρ − 1.8 v)] |
| X first, Y above | t + v | [max(M, X − Y + ρ + 2.2 v), X − 2M − ρ] | [max(M, X − Y + ρ + 2.2 v) + v, X − ρ − 1.8 v] |
| Y first, X below | X + t + v | [M, Y − 2M − ρ] | [X + 2.4 v, X + Y − ρ − 1.8 v] |

Since X ≤ 2.9 Y and ρ + 4 v ≤ 0.1 Y, rows two and three together have no gap from Y + 2.4 v to X − ρ − 1.8 v. What can
be missed: the bottom, near Y, near X, and the top. All four can be (count corrected after the
[deciding read](../../tools/meet/referee/deciding_43_later.md)): if X − Y ≥ ρ + 0.8 v the total is at most
2.4 v + 2 (ρ + 4.2 v) + (ρ + 2.8 v) = 3 ρ + 13.6 v; otherwise at most 3 ρ + 10.2 v. Both are under 3 ρ + 15 v:
**lost ≤ 3 ρ + 15 v.**

**Levels.** By §2.3 each lopsided level costs σ and passes σ more room to what is below. With the core at room
ρ = r + Σ_Z: a two-stretch core gives 3 (r + Σ_Z) + Σ_Z + 15 W; an end-stretch core gives (r + Σ_Z) + Σ_Z + 34 W; no
level at all is §2.2. ∎

So a stack has every place but little. A lopsided junction over a stack needs nothing further.

### 3.2 A marked junction over ℬ (r = 0): lost ≤ 80 S*

Let the balanced core be B₀ = (Q₁, Q₂), stacks, Q₁ ≥ Q₂, parent v; let k ≥ 0 lopsided levels lie on B₀ to make B, and
N = (S, B) one more. Let T′ = the sum of σ over these k + 1 levels, which is r(B₀). Use **only the two rows of B₀ with
the second branch below** (they pass room on by §2.1):

* Q₂ first, Q₁ below: z = |Q₁| + t + v, t ∈ R(Q₂), x = |Q₁| − t a free root of Q₁;
* Q₁ first, Q₂ below: z = |Q₂| + t + v, t ∈ R(Q₁) with t ≤ |Q₂|.

A free root of an end stretch is anywhere m inside; of a stack F, take F with root on top at x + w_F/2 (no room from
above) and move the root's point to the middle of its parent stretch ([8] §2.3). So the set R₀ of these two rows is
[Q₂ + v, 2 Q₂ + v] ∪ [Q₁ + v, |B₀|] up to lost length

> h₀ ≤ Σ over i of [lost with room T′ + lost with no room] over Qᵢ, plus 2 W ≤ 6 T′ + 8 (Σ_{Q₁} + Σ_{Q₂}) + 140 W.

(Here Q₁, Q₂ also stand for their lengths.) Its **mirror** M₀ = |B₀| − R₀ is [0, Q₂] ∪ [Q₁ − Q₂, Q₁], with the same
loss. Now §2.3 applied k times shifts R₀ by Δ_k = Σ (v_i/2 + w_i), which is at most W: **shifts by half parent
stretches, not by S.** So:

* inside (§2.3, k + 1 levels): N has every place of R₀ + Δ_(k+1);
* upside down (§2.4): |B| − (R₀ + Δ_k) + S + w = |N| − R₀ − Δ_k, that is M₀ + c, where c = T′ − Δ_k.

**The two together have no gap.** The intervals [c, Q₂ + c], [Q₂ + v + Δ, 2 Q₂ + v + Δ], [Q₁ − Q₂ + c, Q₁ + c],
[Q₁ + v + Δ, |B₀| + Δ] (Δ = Δ_(k+1)) cover [c, |B₀| + Δ]: the first reaches the second because c ≥ S − W exceeds v + Δ;
the third starts before the second ends because 3 Q₂ − Q₁ ≥ 0.1 Q₂ ≥ c (**this is where 2.9 is used**); the third
reaches the fourth because c ≥ v + Δ. So

> lost ≤ c + (|N| − |B₀| − Δ) + 2 h₀ ≤ 2 T′ + 2 h₀ ≤ 14 T′ + 16 (Σ_{Q₁} + Σ_{Q₂}) + 280 W.

If Q₁ or Q₂ has a lopsided level, the lowest of our k + 1 small stretches is at most S*/2, so T′ ≤ S* + H W and each
Σ_Q ≤ 2 S* + H W: lost ≤ 78 S* + small. If neither has, T′ ≤ 2 S* + H W and Σ_Q = 0: lost ≤ 28 S* + small. The small
terms are multiples of W ≤ S*/800, under S* in all. **So lost ≤ 80 S* =: λ.** (With eighths in condition 3 the same count
gives 40 S*.) Stacks and marked junctions over stacks lose less than λ by §3.1. ∎

### 3.3 The joins above

Every lopsided junction not inside a big side now has β ≤ λ (β = length missed with root on top), and so c ≤ β + w/2
for a free root ([8] §2.3): it is an ordinary branch for [8]. At an unmarked junction outside every big side, [8] §2.5
gives β(N) ≤ 2 (β(X) + β(Y)) + 2 (c(X) + c(Y)) + 2 w ≤ 8 b + 14 W, b a bound for the branches below. So
b_h = 8^h (λ + 2 W) − 2 W bounds β at height h: end stretches have β ≤ 3 m ≤ b_0, marked junctions β ≤ λ ≤ b_h, and the
step closes exactly. Hence

> β(T) ≤ 8^H (λ + 2 W) ≤ 8^H · 81 S* ≤ 0.81 ℓ₀ < |T|,

so T has a rough labelling. (If T itself is inside no big side, nothing asks it for room.)

**Top node** ([top node](top_junction_B_29dec.md) §2). P the smallest branch, the other two with free roots; a good t
exists if β(P) + c(F₂) + c(F₃) < |P|. The left side is at most 3 b_H + 2 W; |P| ≥ ℓ₀ since every branch has an unmarked
end stretch. With S* ≤ ℓ₀/(300·8^H) it is below 0.82 ℓ₀. (With eighths, λ = 40 S* and ℓ₀/(200·8^H) gives below
0.61 ℓ₀.) ∎

*Where the first writer's number fails to follow.* At 100·8^H the three terms add to more than ℓ₀ by the estimate above.
The exact sets lose far less (§6: 23.5 S* at most), so 100 is probably true; it is not proved here.

## 4. From rough to nodes

[8] §3 applies: cut each stretch at the letter boundaries nearest the rough cuts, stack the pieces, give the end nodes
their places, label each piece by Statement D.

* **Margins and lengths.** Free points are at least m ≥ μ inside their blocks and pieces at least μ long (§2).
* **Ends.** No piece has two free ends, or two pinned ends at the same rim, or both ends unused; a root set free is the
  free end of its piece. Reversing the line exchanges the two rims, which Statement D treats alike. So the places asked
  are of [8]'s kinds.
* **Cuts.** A stretch is in at most three pieces, anywhere in the tree (two cuts: page twelve §4), so a piece is off by
  at most 4 nodes and the count below a boundary by at most 2K.
* **Count, one branch.** At most 2^H end stretches, each in at most 3 pieces, and fewer than 2^H junctions with their
  parent stretches: K < 5·2^H. A stretch cut in k pieces has colour differences adding to at most (2k − 1) e (referee A),
  a parent stretch at most e, a junction 1, so E ≤ 6 e·2^H + 2^H and
  8K + 2E + 20 ≤ 2^H (12 e + 52) ≤ 2^H (20 e + 75) ≤ μ (condition 4). ✓
* **Count, top node.** Three branches and u: K ≤ 15·2^H + 1, E ≤ 18 e·2^H + 3·2^H + 1, so
  8K + 2E + 20 ≤ 2^H (36 e + 141) ≤ 2^H (40 e + 150) ≤ μ (2^(H+1) in condition 4). ✓

**So T has an α-labelling.** ∎

In the field's idiom: *trees of maximum degree 3 obtained by joining long lobsters three at a time admit α-labelings
when at each junction the two branches are within a factor 2.9 of each other, except at marked junctions of one lobster S
and a big side, stacked with S halving at least going up, the big side being a stack or a balanced junction of stacks,
under the size conditions of §1*: the ratio of the branches at a marked junction is unbounded. Method: Kotzig 1973,
Lemma 5; pieces from README §43.4; reversing the line for the big side is from the first writer. Prior work as on
[page six](../../src/lobster/LONG_ARMS_6.md) §7; no new search.

## 5. What a machine still carries

**Machine-only: Statement D** ([8] §5). §§2-4 are by hand: no table, certificate or search beyond D. There is no other
small computation to replace.

**Not covered.** A big side with three levels of balanced junctions above its end stretches: with the rows of §2 about
62 % of the places are missed (§6); this is a limit of the rows, not a proof that such a tree has no α-labelling. S a
branch rather than a single stretch.

**Differences from the first writer's page.** (1) Top node: 300 (or 200) in place of 100, above. (2) The orders "S first"
and "B first" are not used; only *inside*, *upside down* and page eight's two "below" rows. (3) Its argument that ℬ is
closed (holes "of that order" that "do not pile up") is replaced by the explicit intervals of §3.2. (4) Small stretches
may shrink by halves. (5) An end stretch uses only the *low* and *three* shapes. (6) Rows of a two-stretch core carry an
explicit loss, 3 ρ + 15 v.

## 6. Reader B's check

`sh notes/proofs/check_long_arms_16_B/run.sh` ([`check.py`](check_long_arms_16_B/check.py)), written from this file and
[8]; no program of the writer, referee A or an earlier reader is imported. The one borrowed part is the piece labeller
[`oracle.cpp`](check_long_arms_8_B/oracle.cpp), which only proposes; every whole tree is tested from the definition.

**Passed: exit 0, 1181 s on 4 cores.**

| what | size | result |
|---|---|---|
| rows of §2 in exact fractions, built and re-checked from scratch (halfway, (a)-(d), room) | 300 trees at the theorem's size ratios, up to height 8, small stretches shrinking by 2, 8 or 10⁴ | 33,125 places built; 0 failures |
| the length bounds of §3, on the exact sets | the same trees | held; lost at most 7.6 S* on stacks and 23.5 S* over ℬ |
| the top node at the theorem's ratios, S ≤ ℓ₀/(300·8^H) | 150 triples | built; at least 99.9 % of the smallest branch is good |
| whole trees: a lopsided junction over a balanced pair (inside once, upside down twice), and one with a junction above it | 4 trees, 434,372 to 608,213 nodes | exact α-labellings, tested from the definition |
| whole trees: **top node** over lopsided branches, one over a balanced pair | 2 trees, 440,378 and 440,381 nodes | exact α-labellings |
| controls: two edges exchange boundaries; upside down without swapping the rims; far more room asked than there is | 39, 39, 69 labellings | all rejected |
| control: the inside row alone over a balanced big side; three levels of junctions | | 48 % and 62 % of places missed |
| controls: colour counts ignored in the joining edges; one free end's place moved by one | 1 tree each | both wrong, as required |

**How far below the theorem.** The rough rows are checked at the theorem's sizes; the whole trees are not. The smallest
tree with a lopsided junction over a balanced pair has end stretches of more than 10¹¹ nodes. The whole trees have under
610,000 nodes, parent stretches that grow by 3 instead of 8 per level, root pieces of §2.2 shortened (M = 2 v, and v for
an end stretch as big side is 2 w instead of 8 w), and small stretches only a few times smaller than the big ones. Each
finished labelling is tested, so this cannot pass a wrong one. Statement D was not rerun.
