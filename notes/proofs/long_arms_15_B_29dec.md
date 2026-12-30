# A lopsided junction inside a balanced tree (reader B, one file)

**Result.** Take a tree of long lobster stretches joined three at a time, as in [page eight](long_arms_8_B_29dec.md),
and let some junctions be **lopsided**: one branch a single stretch S, the other a junction over two much longer
stretches. The tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful, **with no bound on how
many times the big branch outweighs S**. Method: the joining rule of Kotzig (1973, Lemma 5) as used on page eight,
which only ever asks how much of a branch's length is missed, and one new order that puts S inside the other branch.

**Status: Proved** (computer-assisted; README §43.10; set by the helm, 30 Dec 2026).
**Reader B's check:** passed (§6). Computer-assisted through Statement D only. Referee A:
[stands](../../tools/meet/referee/long_arms_15_A.md). First writer: [`LONG_ARMS_15.md`](../../src/lobster/LONG_ARMS_15.md)
§§1-3; its §4 is a lead and is not covered here.

![the scheme, a real 67-node tree of the same shape, and its linear diagram](../../figures/long_arms15_example.png)

The tree in the picture only shows which part is which and how the first row of §2.3 stacks them; it is far below the
theorem's sizes. Its labelling is checked by [`long_arms15_example.py`](../../src/figs/long_arms15_example.py).

## 0. Words and what is used

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, root, height | as in page eight ([8]) §0 | three paths at one node: height 1 |
| rough labelling, (a)-(d), root on top at z, root free | [8] §2.1: pieces are blocks on a line, lengths are real, each boundary has its own cut edge, halfway | |
| S, B, N, X, Y | N a junction over the single stretch S and the junction B; B over the stretches X > Y; the letters also mean node counts | S = 10⁶, Y = 10⁹ |
| w, v | the nodes on N's and on B's parent stretch | 7,600 and 60,800 |
| μ, m(N) | [8]'s smallest margin; how far free points of N must stay from the rims of their blocks | m(N) ≤ w/5 |
| M | 1.4 v, the length of the root piece in a three-piece stretch | |
| σ | S + w, the room that putting S inside B takes | |
| R_B | B's parent stretch | |
| row | one order of stacking two branches | "B first, S above" |
| β(N) | the length of [0, \|N\|] where the root of N cannot be put on top | |

Used from [8] (**Proved**, README §43.10): the rough labelling (§2.1), the end stretch in two pieces (§2.2), the free
root (§2.3), the joining rule (§2.4), the induction on β (§2.5) and the passage to real nodes (§3). Used from
[page twelve](long_arms_12_B_29dec.md) (**Proved**): an end stretch in three pieces (§2 there, redone in §2.1 below)
and the two cuts per stretch (§4 there). From the [top node](top_junction_B_29dec.md) (**Proved**): §§2-3. Through these,
**Statement D** (README §43.4).

## 1. Theorem

Let T be one branch of height H ≥ 1, ℓ the fewest nodes on an end stretch, e ≥ 1, under conditions 1-5 of [8] §1,
except that at some junctions N = (S, B), B = (X, Y), with S, X, Y all end stretches, condition 3 (neither branch more
than 2.9 times the other) is **not** asked at N, and instead, with v the nodes on B's parent stretch,

> S + 5 v ≤ X − Y ≤ Y − 2 S − 6 v,  and  Y ≥ 4 S + 12 v.

**Then T has an α-labelling.** The same holds for three such branches joined at one node, under the conditions of the
[top node](top_junction_B_29dec.md) §1.

S counts among the end stretches in ℓ. At junctions above N, condition 3 is asked as usual, |N| being the nodes on all
of N's stretches.

*The first writer's form* asks 2 S + 6 v ≤ X − Y ≤ Y − 2 S − 6 v. It is a special case: it gives X − Y ≥ S + 5 v and
Y ≥ (X − Y) + 2 S + 6 v ≥ 4 S + 12 v. The weaker lower bound S + 5 v was suggested by referee A; it needs the second
inequality, Y ≥ 4 S + 12 v, stated with it (the three-piece ranges of §2.1 ask Y ≥ 3 S + 3 w + 11.8 v).

*The ratio is free.* S is only bounded below. Y may be a million times S with X = 1.5 Y.

Sizes used below: N has height 2, so H ≥ 2, and condition 1 gives **v ≤ ℓ/6400**, so S, X, Y ≥ 6400 v. Condition 2
gives **v ≥ 8 w**.

## 2. The rows of N

Lengths are rough lengths (a junction counts 0), so |B| = X + Y + v and |N| = |B| + S + w. By [8] §2.1, m(N) is μ plus
the parent stretches above N, at most w/20 + w/7 < w/5 ([top node](top_junction_B_29dec.md) case: m(N) = μ ≤ w/20), and
m(B) = m(N) + w ≤ 1.2 w. We show **β(N) ≤ 16 v** with (a)-(d) and margin m(N).

### 2.1 An end stretch whose cut edge can still move

Take an end stretch of length s, root on top at t. It will be the first branch of a join with parent stretch v (B's),
and afterwards its cut edges must still be able to move by σ (σ = 0: nothing asked). Three shapes, pieces listed from
the root end of the stretch with their lengths, and stacked bottom to top as said:

| shape | pieces | stacked, bottom to top | used for t in (σ > 0) | σ = 0 |
|---|---|---|---|---|
| low | A = t, C = s − t | A, C | [M, (s − σ − M)/2] | [M, (s − M)/2] |
| high | A = t, C = s − t | A, C | [(s + M)/2, s − v − σ − M] | [(s + M)/2, s − M] |
| three | p₀ = M, p₁ = s − t, p₂ = t − M | p₂, p₀, p₁ | [3M + v + σ, s − 2M − v − σ] | [3M, s − 2M] |

The root is at the top of A or p₀, at t. In *low* the cut edge has its pinned end on the bottom of A and its free end
in C; in *high*, pinned on the top of C, free in A; its boundary is at t. In *three* one edge (p₀ pinned at its bottom,
free point in p₁) has its boundary above p₀, at t, and one (p₁ pinned at its bottom, free point in p₂) above p₂, at
t − M. (a)-(c) are read off.

**After the join** (v of new parent stretch above the root piece) each free point has moved by v, and **after the
insertion** of σ just above R_B (§2.3) by σ more. The distances from the rims of its block, after both:

| edge | from the bottom | from the top |
|---|---|---|
| low | t + v + σ | s − 2t − v − σ |
| high | 2t − s + v + σ | s − t − v − σ |
| three, upper | M + v + σ | s − t − v − M − σ |
| three, lower (moves downwards) | t − 2M − v − σ | M + v + σ |

For t in its range each is at least M − v = 0.4 v ≥ 3.2 w (the low shape's top: s − 2t − v − σ ≥ M − v). So B's free
points stay far more than m(B) inside, even before σ is used (put σ = 0 above), and pieces are at least M ≥ μ long.

**The ranges cover [M, s − M − v − σ]** (σ = 0: [M, s − M], and t = s, the stretch whole), since s ≥ 3σ + 11.8 v:
then 3M + v + σ ≤ (s − σ − M)/2 and s − 2M − v − σ ≥ (s + M)/2. For X and Y this holds because
Y ≥ 4S + 12v ≥ 3(S + w) + 11.8 v.

### 2.2 B, with room σ

B is [8]'s join of P (from §2.1, root on top at t) and the other stretch F, one piece, root free at q. The junction u_B
and R_B go just above P's root piece; F goes above everything ("above": root of B at z = t + v, q = P + v − t) or below
(z = t + v + F, q = F − t). Just above R_B the edges that cross are P's cut edges (one, or two in *three*) and, if F is
above, the edge from u_B to F's root.

| row | P, F | F goes | z runs over | q lies in |
|---|---|---|---|---|
| b1 | Y, X | below | [X + v + M, X + Y − σ − M] | [X − Y, X − M] |
| b2 | Y, X | above | [M + v, Y − σ − M] | [2v + σ + M, Y + v − M] |
| b3 | X, Y | above | [X − Y + 2v + σ + M, X − σ − M] | [2v + σ + M, Y − σ − M] |
| b4 | X, Y | below | [Y + v + M, 2Y + v − M] | [M, Y − M] |

In each row t is in the range of §2.1: for b1, b2 by definition; in b3 t = z − v ≤ X − M − v − σ; in b4
t = z − Y − v ≤ Y − M, which is at most X − M − v − σ because X − Y ≥ S + 5v ≥ σ + v. In every row q is at least M from
both rims of F. Where F is above (b2, b3), also q ≤ F − σ − M, so that F's free point can move up by σ
(b2: Y + v − M ≤ X − σ − M, again X − Y ≥ σ + v).

**The rows overlap.** b2 reaches b3 if X − Y ≤ Y − 2σ − 2v − 2M = Y − 2S − 2w − 4.8 v, true by X − Y ≤ Y − 2S − 6v.
b4 starts before b3 ends if X − Y ≥ σ + v + 2M = S + w + 3.8 v, true by X − Y ≥ S + 5v. b1 starts before b4 ends if
X − Y ≤ Y − 2M. b1 ends at X + Y − σ − M = |B| − v − σ − M. Hence:

* **with room σ:** B has its root on top at every z in **U = [M + v, |B| − σ − v − M]**;
* **with σ = 0:** at every z in **U₀ = [M + v, |B| − v − M]** (the same rows with σ = 0, whose ranges are wider), and at
  z = |B|: row b1 with Y whole, X below, free at q = X − Y ∈ [M, X − M].

### 2.3 N: three rows

**S inside B** (the new order). Take z_B ∈ U and B as above with room σ. Take S in two pieces, *low*, with its root on
top at v/2: A = v/2, C = S − v/2. Put into the gap just above R_B, from the bottom: **A, the junction u, N's parent
stretch R (length w), C**. Call the top of R_B b = z_B. The edges:

| boundary above | edge | why it is centred |
|---|---|---|
| R_B | u to the root of B, now set free in the middle of R_B | points b − v/2 and b + v/2 |
| A | u to S's root (top of A) | both on the boundary |
| u | u to R (R's end at its bottom) | both on the boundary |
| R | S's cut edge: bottom of A to a free point of C | pinned at b, so the free point is at b + v + 2w |
| C | the edge that was above R_B (a cut edge of P, or F's edge) | below |

*Every other edge of B.* An edge not crossing the gap above R_B has both ends and its boundary on one side of it, and
they move together. An edge that crosses it has its boundary moved up by σ (the one at b now sits at the top of C) or
left where it was, so its free point moves by σ inside its own piece, up in the first case and down in the second (the
lower edge of a three-piece P). That is the room of §§2.1 and 2.2. There is one edge on each boundary.

*(a)-(d).* S's free point is v/2 + w above the bottom of C and S − v − w below its top; B's root is v/2 inside R_B.
Both are at least m(N). (a): the edges crossing above R are S's cut edge, P's cut edges and F's edge: each has a free
end. (b): the only new edges with two pinned ends join u to A and to R, its neighbours. (c): A is pinned at both rims,
opposite ones; R is pinned at its bottom and at the root, on top; R_B is pinned at its bottom and has its root free; C
has one free point. (d): A = v/2 ≥ μ, R = w ≥ μ.

The root of N is the far end of R, at z = z_B + v/2 + w. As z_B runs over U this gives
**every z in [M + 1.5v + w, |B| − S − M − v/2]**.

**B first, S above** ([8] §2.4, P = B with parent stretch w above it, F = S). z = z_B + w, and S is one piece, free at
q = |B| + 2w − z. B's free points move by at most w and were at least 0.4 v inside, so they stay m(N) inside. For
z_B ∈ U₀ and m(N) ≤ q ≤ S − m(N): **every z in [|B| − S + 2.2 w, |B| − v − M + w]**.

**S first, B below** ([8] §2.4, P = S, F = B). S has its root on top at t ∈ [1.2 w, S − 1.2 w], with margin
m(B) ≤ 1.2 w: the shapes of §2.1 with σ = 0 and margin 1.2 w in place of M, together with the three-piece shape for
[3M, S − 2M] ([8] §2.2 and page twelve §2). z = |B| + w + t. B is free at x = |B| − t, a point of R_B: take B with its
root on top at z_B and move the root's point down to x ([8] §2.3; the root is on no edge of B).

* 1.2 w ≤ t ≤ v/2: z_B = |B|. The point x is t ≥ 1.2 w below the top of R_B and at least v/2 above its bottom.
* 3v ≤ t ≤ S − 1.2 w: z_B = x + v/2, the middle of R_B under the root. Then z_B ≤ |B| − 2.5 v ≤ |B| − v − M, and
  z_B ≥ M + v because |B| > S + 3v. So z_B ∈ U₀.

This gives **every z in [|B| + 2.2 w, |B| + w + v/2] and in [|B| + w + 3v, |N| − 1.2 w]**.

### 2.4 What is missed

Outside the three rows there are only: [0, M + 1.5v + w], at most 4v long; (|B| − S − M − v/2, |B| − S + 2.2w), inside
(|B| − S − 2v, |B| − S + v); (|B| − v − M + w, |B| + 2.2w) and (|B| + w + v/2, |B| + w + 3v), inside
(|B| − 3v, |B| + 4v); and (|N| − 1.2w, |N|]. The four enclosing intervals have lengths 4v, 3v, 7v and at most 2v.
**So β(N) ≤ 16 v.** ∎

## 3. Into page eight's induction

[8] §2.5 bounds β on branches of height h by b_h ≤ 8^(h+1) W − 3W, W the most nodes on a parent stretch. Of a branch it
uses only β and, for a free root, c ≤ β + w/2, where w is its parent stretch. For N: β(N) ≤ 16 v ≤ 16 W ≤ b_2 = 509 W.
The free root: every row of §2.3 has R as the root's block, so N with root on top at x + w/2, the root's point moved to
the middle of R, gives x ([8] §2.3, w/2 > m(N)); hence c(N) ≤ β(N) + w/2. So every step above N is page eight's, or
the top node's, unchanged, whatever the number of lopsided junctions (they share no nodes). ∎

*(Rough lengths against node counts: X, Y, S, v are stretches and are counted exactly; the rest is [8] §2.1.)*

## 4. From rough to nodes

[8] §3 applies: cut at letter boundaries, stack, give the end nodes their places, label each piece by Statement D. What
it needs of the rough labelling:

* **Margins and lengths:** free points at least m(N) ≥ μ inside their blocks, pieces at least μ long (§2).
* **Block count.** N has at most 11 blocks: in §2.3's first row P in at most three pieces, F, u_B, R_B, A, C, u, R (10);
  in the third S in at most three, B's six, u, R (11). [8]'s count allows a branch of height 2 up to 14, so K < 4·2^H and
  E ≤ K(2e + 1) are unchanged. At the top node 11 ≤ 12 ([top node](top_junction_B_29dec.md) §3).
* **Cuts.** A stretch in three pieces is cut twice; each cut moves by at most 2 nodes, so a piece is off by at most 4
  and the nodes below any boundary by at most 2K (page twelve §4).
* **End places.** No piece has two free ends or two pinned ends at the same rim, and no piece has both ends unused. So
  the places asked of Statement D are of [8]'s kinds. ∎

**So T has an α-labelling.** ∎

In the field's idiom: *trees of maximum degree 3 obtained by joining long lobsters three at a time admit α-labelings
when at each junction the two branches are within a factor 2.9 of each other, except at junctions of one lobster S and a
junction of two lobsters X, Y with S + 5v ≤ X − Y ≤ Y − 2S − 6v and Y ≥ 4S + 12v (v the length of the path between the
two junctions), where the ratio of the branches is unbounded*, under the other conditions of README §43.10. Method:
Kotzig 1973, Lemma 5; pieces from README §43.4. Prior work as on [page six](../../src/lobster/LONG_ARMS_6.md) §7; no new
search.

## 5. What a machine still carries

**Machine-only: Statement D** ([8] §5). §§2-4 are by hand: no table, certificate or search beyond D. There is no other
small computation to replace.

**Where this differs from the first writer's page.** The statement includes the weaker lower bound. In the table of
shapes the pieces of the *high* shape are stacked A (the root piece) below C, not the reverse. A three-piece P has two
edges across the gap above R_B, not one (referee A). In "S first" the range [1.2w, S − 1.2w] comes from margin
m(N) + w ≤ 1.2w, not from reading M = 1.4w (referee A).

## 6. Reader B's check

`sh notes/proofs/check_long_arms_15_B/run.sh` ([`check.py`](check_long_arms_15_B/check.py), written from this file and
[8]; no program of the writer, referee A or an earlier reader is imported). The one borrowed part is the piece labeller
[`oracle.cpp`](check_long_arms_8_B/oracle.cpp), which only proposes; every whole tree is tested from the definition.

**Passed: exit 0.** About 40 minutes on 4 cores.

| what | size | result |
|---|---|---|
| the rows of §2.3, exact fractions; (a)-(d), depths and the root place re-checked from scratch at every breakpoint of every row, either side of it and between | at the theorem's own ratios: v/w = 8 to 10⁹, S = 6400 v to 10⁹ v, Y from 4S + 12v to 10¹² S, X − Y at both ends and inside; 300 junctions for each lower bound (S + 5v, 2S + 6v) | 96,300 of 96,300 places outside the four intervals of §2.4 built, for each |
| controls: X − Y = S/2; X − Y = 2Y; two edges exchange boundaries | | 830 places missed; 1,561 missed; 200 of 200 rejected |
| whole trees: a balanced junction over N = (S, (X, Y)) and one stretch G; each of the three rows of N, with N first and second | 6 trees of 298,792 to 301,981 nodes | all six exact α-labellings, tested from the definition |
| controls: colour counts ignored in the joining edges; one free end's place moved by one | 1 tree each | both wrong, as required |

**How far below the theorem.** The rows are checked at the theorem's sizes; the whole trees are not. The smallest tree of this theorem has
end stretches of at least 311 million nodes. The whole trees keep v ≥ 8w, the two inequalities of §1 and condition 5,
but S = 3v (condition 1 asks 6400 v or more), and parent stretches of about 30, 270 and 2,200 nodes (condition 4 asks
6,080 or more). Each finished labelling is tested, so this cannot pass a wrong one. Above N: one junction only. The top node over lopsided branches was not built. Statement D was not rerun.
