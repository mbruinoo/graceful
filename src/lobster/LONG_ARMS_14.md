# The lopsided junction, written out: every root place except two short gaps

**Found.** A junction of one short stretch S and a much bigger branch B (two long stretches) can have its root
everywhere except within a few parent stretches of two places, **with no bound on how much bigger B is**. The proof of
that is short and by hand. One more junction above fills both gaps if its other branch is about as big as this one
or somewhat smaller (measured). One whole tree of this shape, which [README §43.8](../../README.md) does not cover,
was built and tested: 125,854 nodes.

**Status.** §§1-3: a written argument (by one worker; [referee A](../../tools/meet/referee/long_arms_14_A.md): stands, with one repair to §3, made here), resting on the joining rule of
[page eight](../../notes/proofs/long_arms_8_B_29dec.md) and the three-piece stretch of
[page twelve](LONG_ARMS_12.md), and on the same rough model; the step to real node counts is not written. §4:
Observation. §5: one certificate.

![which row builds which root place, and which partners leave no gap](../../figures/long_arms14.png)

The new order is drawn on [page thirteen](../../figures/long_arms13.png).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, parent stretch, rough labelling, (a)-(d), free point, root on top at z, root free | as in [page eight](../../notes/proofs/long_arms_8_B_29dec.md) §§0-2; lengths are real numbers | |
| S, B, N | S a single end stretch; B a junction over end stretches X ≥ Y; N the junction over S and B | 40, 420 + 300 |
| w | the most nodes on N's parent stretch; B's parent stretch is 4 w | |
| D | X − Y | 120 |
| m, M | 1.4 w and 5.6 w, two margins | |
| row | one of the orders in which two branches are stacked | "B first, S above" |
| σ | S + w, the room an insertion takes | |

## 0. Statement

Let S ≥ 16 w, Y ≥ 4 S + 100 w and 2 S + 24 w ≤ X − Y ≤ Y − 2 S − 24 w. Then N has a rough labelling with its root on
top at **every z from 12 w to |N| − 2 w**, except possibly in (|B| − S − 8 w, |B| − S + 4 w) and
(|B| − 12 w, |B| + 12 w). Here |B| = X + Y + 4 w and |N| = |B| + S + w.

## 1. An end stretch with room beside its cut edge

Take an end stretch s, long against σ, with its root on top at t. It is used whole, in two pieces (page eight) or in
three (page twelve, first piece of length M). Its cut edge that crosses the gap just above the root's piece has a free
end. Ask that this free end can still move by σ + 4 w inside its piece:

| shape | pieces from the bottom | works for t in | depth left after moving |
|---|---|---|---|
| two, low | t, s − t | [M, (s − σ − M)/2] | s − 2t − σ − 4w ≥ M − 4w |
| two, high | s − t, t | [(s + M)/2, s − 4w − σ − M] | s − t − σ − 4w ≥ M |
| three | t − M, M, s − t | [3M + 4w + σ, s − 2M − 4w − σ] | ≥ M |

The three-piece range covers the hole in the middle. So **every t in [M, s − M − 4w − σ]** is possible. With σ = 0 and
nothing to insert, the same three shapes give every t in [M, s − M], and t = s (whole).

## 2. B, with room σ

B is page eight's join of one stretch P (root on top at t) and the other, F, set free: F's line above P's ("above",
root of B at z = t + 4w) or below it (z = t + 4w + F). Then F's free root is at q = P + 4w − t (above) or F − t
(below). The edges crossing the gap just above B's parent stretch R_B are P's edge of §1 and, if F is above, the edge
from the junction to F's free root; both must be able to move up by σ. So t comes from §1 and, if F is above, also
q ≤ F − σ − M.

| row | P, F | z covered |
|---|---|---|
| b1 below | Y, X | [X + 4w + M, X + Y − σ − M] |
| b2 above | Y, X | [M + 4w, Y − σ − M] |
| b3 above | X, Y | [D + 8w + σ + M, X − σ − M] |
| b4 below | X, Y | [Y + 4w + M, 2Y + 4w − M] (nothing to move but P's edge) |

The four overlap: b2 meets b3 because D ≤ Y − 2S − 24w; b4 starts before b3 ends because D ≥ S + 17w, and ends after b1
begins because D ≤ Y − 2M; b1 ends at |B| − 4w − σ − M. So:

* **with room σ:** B has its root on top at every z in U = [M + 4w, |B| − S − 10.6 w];
* **with σ = 0:** at every z in U₀ = [M + 4w, |B| − 9.6 w], and at z = |B| (Y whole, X free below it at q = D).

In all of them B keeps (a)-(d) with free points at least 1.4 w inside (the depths of §1 and q ≥ M).

## 3. N, three rows

**S inside B** (new). Take B from §2 with room σ and root at z_B ∈ U. Take S in two pieces with its root on top at
t = 1.4 w or 3 w. Put into the gap just above R_B, from the bottom: S's root piece A, the junction u, N's parent
stretch R (length w), S's other piece. Join A's top to u, u to R's bottom, and u to R_B's root, now set free. Check:

* *The new edges.* A–u and u–R are pinned on a boundary. u–R_B is centred on the top of R_B: u is t above it, so the free
  end is t below it, which leaves t ≥ w above and 4w − t ≥ w below.
* *S's cut edge* crossed the gap above A; it now takes the boundary above R. Its free end moves by w, and has room
  because S ≥ 16 w.
* *B's edges that straddle the insertion.* Give P's edge the boundary at the top of the inserted block, and the edge to
  F (if F is above) keeps its own. Each free end moves within its own piece by σ, which is the room of §2. The other
  edge of a three-piece P keeps its boundary below the insertion; its free end moves by σ too, and the range of §1 for
  three pieces allows it.
* *Count.* The five boundaries (above R_B, A, u, R and S's other piece) take the five edges u–R_B, A–u, u–R, S's, P's.
  Halfway still holds, and every edge crossing a boundary above R has a free end, so (a)-(d) hold.

The root of N is at z = z_B + t + w, so this row gives **every z in [12 w, |B| − S − 7 w]**.

**B first, S above** (page eight's join). z = z_B + w with z_B ∈ U₀, S free at q = |B| + 2 w − z ∈ [1.4 w, S − 1.4 w]:
**[|B| − S + 3.4 w, |B| − 8.6 w]**.

**S first, B below** (page eight's join). S has its root on top at t ∈ [1.4 w, S − 1.4 w] (§1, σ = 0) and
z = |B| + w + t. B's root is set free at q = |B| − t inside its parent stretch, so B is taken with its root just above
q: at |B| if t ≤ 2.6 w, and at q + 1.4 w ∈ U₀ if t ≥ 11 w. This gives **[|B| + 12 w, |N| − 2 w]** (and a sliver near
|B| + 3 w). ∎

**Controls and check.** [`named.py`](longarms13/named.py) builds each place by the row named here, in exact fractions,
and re-checks halfway and (a)-(d): 16,073 of 16,073 places outside the two gaps on 300 random sizes (7 seconds).
Without the new order, or with X − Y < S/2, places are missed ([page thirteen](LONG_ARMS_13.md) §1).

**The gaps were not closed** ([`gap.py`](longarms13/gap.py), at |B|/S = 13 and 20, places just above |B| − S and one
below): the four orders, the new order at every gap of B's line with B and S either way up, X, Y or S in two or three
pieces, and either parent stretch cut in two. No labelling at any of them (about 70,000 structures each). Not tried:
two further cuts at once. The reason for the lower gap: S's free root cannot be at its very top, and S inside B ends
about σ below |B|.

## 4. The next junction (Observation)

Put T over N and a branch K of |N| + E nodes, T's parent stretch w/4. With
[page ten's exact sets](longarms10/pos.py), N given two gaps wider than proved here (half-width 32 w) and K a single
end stretch, [`next.py`](longarms13/next.py) scans E in steps of S/20 for |B|/S = 13, 20, 50, 200:

**no gap is left inside T exactly when E lies in about [−(|B| − S)/2, −2S], (−S/2, 0) or (0, S)**,

the same for both orders of N and K. So the partner should be bigger than about half of N, and shorter than N by at
least 2 S, or within S of it. Outside these ranges a few short gaps remain (e.g. E = 0: one, in the middle, which page
twelve's three pieces remove for a junction K). A partner more than S longer than N left gaps everywhere scanned (to
E = 12 S). Not proved; K a junction was not scanned.

## 5. One whole tree

T over N and K = (450, 350), with N = (S, B) = (40, (420, 300)) and root at 240, a place only the new order reaches.
Parent stretches: N's 80 nodes, B's, K's and T's 320. End stretches 3,200 to 36,000 nodes.

**Not covered by §43.8:** T's three stretches have 80, 320 and 320 nodes, and the smallest branch at T is its own parent
stretch, 320 nodes. So no stretch at T outweighs a branch in another direction by 22, and T is not an end junction.
**Not covered by §43.10:** S against B is 1 to 18, past the 2.9 that the first theorem allows, and past the second and
third. (Checked against these two sections only.)

16 blocks, **125,854 nodes, an exact α-labelling tested from the definition**
([`ex.py`](longarms13/ex.py), [`certs/whole.txt`](longarms13/certs/whole.txt),
[`realize.cpp`](longarms6/realize.cpp) with 80 nodes to the unit; about 8 minutes at most). No theorem for such trees:
that needs §4 as a proof and the step to node counts.

## Method and prior work

Kotzig 1973, Lemma 5, for stacking; placing one branch inside the other was suggested in the brief. Prior work as on
[page six](LONG_ARMS_6.md#7-prior-work); no new search.
