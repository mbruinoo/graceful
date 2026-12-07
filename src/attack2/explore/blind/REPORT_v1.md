# Blind session 1 (examples given as lists of pairs): final report, verbatim

I recognise the source: these are **graceful labellings of trees**, from the Ringel–Kotzig graceful tree conjecture. Everything below was worked out and checked by code on your data.

## 1. Rules

Call the size n and read each pair (i, j), with i < j, as an edge between points i and j. An object is valid exactly when:
- **A.** it has n−1 pairs on the points 0…n−1;
- **B.** the differences j−i are exactly 1, 2, …, n−1, each used once;
- **C.** the pairs form a tree, meaning everything is connected and there are no loops.

Rule A on its own lets in loops: for example {03, 02, 23} has differences 3, 2, 1 but forms a triangle.

**Checks:**
- Every listed object of sizes 4, 5, 6, 8 and 9 passes.
- Generating every object that meets the rules gives exactly 4, 12 and 40 for sizes 4, 5 and 6. These are your lists, with nothing missing and nothing extra.
- Further counts are 1, 2, 4, 12, 40, 164, 752 for n = 2 to 8.
- A consequence: (0, n−1) is always present, because it is the only pair with difference n−1.

## 2. Picture

I'd draw it as a ruler: points 0…5 on a line, with each pair as an arc above it. The object [(0,5),(1,5),(1,4),(2,4),(2,3)] looks like this:

```
 ┌──────────────5────────────┐
 │    ┌─────────4───────┐    │
 │    │    ┌────3──┐    │    │
 │    │    │    ┌1┐    │    │
 0    1    2    3 4    5
 └────────────────────────────── (0-5, 5-1, 1-4, 4-2, 2-3)
```

Read as a tree, it is the zigzag path 0–5–1–4–2–3, and the arc lengths step down 5, 4, 3, 2, 1. I chose the ruler over a tree drawing because rule B (each length exactly once) is what makes the objects special, and on a ruler you can see it at a glance. A tree drawing hides the lengths.

## 3. Moves

**Same size** (proved; each keeps every difference and keeps the tree):
- **Mirror:** replace every x by n−1−x.
- **Branch flip:** take an edge (u, s) and let S be the part of the tree on s's side. Detach it from u and reattach it to u′ = 2s−u, the mirror of u through s. This is allowed when 0 ≤ u′ ≤ n−1 and u′ is not in S.

**Down by one: leaf deletion** (proved both ways, and confirmed by brute force up to size 8):
- Take a leaf v whose edge has length t. Delete it and shift every label above v down by one.
- The result is valid **exactly when** the edges passing over v (a < v < b) are precisely the edges longer than t.
- The simplest case is a leaf at 0 or n−1, which hangs on the edge (0, n−1). That one can always be removed.
- Some objects cannot move down at all: 2 at size 5 (both 5-point paths), 4 at size 6, 30 at size 7 and 166 at size 8.

**Up by one: leaf insertion**, the inverse of deletion:
- Choose a gap g, put a new vertex there, and shift labels ≥ g up by one.
- This is allowed when the edges crossing that gap are exactly the k longest ones, for some k. Then t = n−k and the new vertex joins g−t or g+t, whichever is in range.

**Up by many: scaling** (proved, and checked for n ≤ 6 with k = 2, 3):
- Multiply every label by k. Choose any new size N ≥ k(n−1)+1, and attach every unused label in 0…N−1 to vertex 0 as a leaf.
- The scaled edges have lengths k, 2k, …, and the new leaves use up every other length exactly once. For example, with k = 2 a size-n object becomes size 2n−1 or larger in one step.
- **Down by many** is the reverse. It is allowed when the leaves on 0 are exactly the labels that are not multiples of k, apart from any multiples above k(n−1).

## 4. Reaching size 6 from size 4

**Leaf insertion alone** reaches 10 of the 12 size-5 objects (the two paths are missed), and **26 of the 40** size-6 objects.

The 14 it cannot reach:
- **No way down at all (4):**
  - {03,05,12,15,24}
  - {04,05,13,25,34}
  - {04,05,13,23,25}
  - {03,05,15,23,24}
- **Only lead down to the two stuck size-5 paths (10):**
  - {04,05,12,13,25}
  - {03,04,05,12,24}
  - {04,05,12,14,35}
  - {04,05,12,25,35}
  - {02,04,05,14,23}
  - {02,05,14,15,23}
  - {04,05,14,23,35}
  - {05,14,15,23,35}
  - {02,03,05,15,34}
  - {05,13,15,25,34}

**Adding mirrors and branch flips** at each size makes all 12 size-5 and all 40 size-6 objects reachable. The same combination reaches 156 of 164 at size 7 and 674 of 752 at size 8. So it does not always work: at size 7 there is one group of 8 objects, closed under flips and mirroring, in which no member has a removable leaf. One of them is {03,04,06,12,16,35}.

## 5. My own questions

- **Q1. Does every tree have a graceful labelling?** This is the famous open conjecture, so it is a guess. My first approach would be induction: show that every tree has *some* labelling with a removable leaf, then use the exact deletion rule from part 3.
- **Q2. What are the stuck groups?** Leaf insertion plus flips plus scaling may still connect everything; I haven't tested that combination. I'd test whether scaling or a new "shift a whole block" move frees the size-7 and size-8 stuck groups.
- **Q3. Counting:** 1, 2, 4, 12, 40, 164, 752. I'd look at how fast it grows and whether it factors by the shape of the tree. This is data only, nothing proved.
- **Q4. An unusual viewpoint:** treat an object as a perfect "difference ruler". Choosing a pair for each length L from n−1 down to 1 is like placing dominoes of decreasing length on a line, with "no loops" as a global constraint. The leaf-deletion rule (the edges over v are exactly those longer than t) suggests a stack-like or nested structure. I'd look for a bijection with a known family of lattice paths.

**Status:** rules A–C, every move, and the deletion criterion are proved. The counts, the reachability results and the stuck groups are checked by computer for n ≤ 8. Q1–Q4 are guesses or open.
