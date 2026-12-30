# "Every sufficiently large tree is graceful": how large? (first reading, 30 Dec 2026)

**In one of the four cases the claimed proof does give a number, and it is a tower of powers of ten: already for spiders with 3 legs it has five levels, the first of them 10 to the power 2,110,930.** In the other three cases no number can be read off.
So if the claim stands, it does not leave a finite check that anyone can run; bringing the size down is a problem of its own.

Source: the Lean files of [walidelkersh/large-trees-graceful](https://github.com/walidelkersh/large-trees-graceful) (Apache 2.0; 27 and 28 Dec 2026), after A. Younso's preprint. **Read by the acting helm, nothing built or run; status of the theorem: claimed, not checked by us.**

| case | how the size enters | a number? |
|---|---|---|
| 1. at most M edges after long bare paths are shortened to one edge | `bounded_graceful M`: for every n from `nOf (M + 1) + 1` on | **yes**, computable: each scale is the power K of the last, about M + 2 scales ([`class1_size.py`](../src/largetrees/class1_size.py)) |
| 2. at least ηn leaves | a limit of leaf shares along a subsequence (`class2_holds`); trees with many parents of leaves by an ultrafilter (`parents`) | not as written. Both look like limits of a few numbers and of degree profiles, which are usually replaced by a finite list of cases; not tried |
| 3. few leaves, no huge degrees | constants chosen one after the other, mostly explicit (`class3_holds`); the start comes from a subsequence (`start_exists`) and "degrees have a uniform tail" from the class | not as written; the start is the one place seen so far |
| 4. few leaves, some huge degrees | as 3, plus the set of huge nodes | not as written |

**What joins the cases.** Case 3 and 4 begin at some M₀ and some leaf share η, not given; case 1 must then be used at M₀, and its size is a tower of height about M₀. So the first thing to improve is **case 1**, by itself: it is a statement about trees with few leaves.

**Two questions this opens for us.**

1. *Trees with at most k leaves:* is every one with at least f(k) nodes graceful, for an f that is no tower (a power of k, or C to the k)? Known: every tree with at most 4 leaves, all sizes (Huang, Kotzig, Rosa 1982, Classical). Our joining rules of README 43.8 to 43.10 place long stretches
   with explicit sizes; bare paths can also have both ends placed (literature: `LITERATURE.md`, paths with a given end). Lengths may be very different from each other: that is what the tower pays for.
2. *The subsequences in 2, 3 and 4:* which of them can be replaced by a finite list of cases?

**Words.** *Tower:* 10^(10^(10^…)). *Case 1's M:* the number of edges left when every bare path is shortened to a single edge; a spider with 3 legs has M = 3.
