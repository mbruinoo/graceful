# Brief: the closest rival of the path, step by step

1 Jan 2027 UTC, acting helm. Serves README §59. Model: the stronger one (no known route; the outside-in writer's session, which found the midpoint rule). About two hours.

**Missing step.** No tree with few leaves is yet shown to have at least as many graceful labellings as the path at every size. Smallest case: the path P with its **end leaf moved one in** (legs 1, 1, rest), call it D. It is a caterpillar, so graceful; the point is the method. Then a leaf anywhere, then splitting a spider's leg (README §59), which would reach trees not known to be graceful.

**Exact form.** Take the path on n−1 nodes v₁v₂… with n−1 different numbers from 0, …, n−1, and all lengths but one, ℓ; x is the unused number. P counts the cases |v₁ − x| = ℓ, D the cases |v₂ − x| = ℓ. Claim: the second are at least as many, n ≥ 7.

**Leads**
1. *States from the outside in.* Correll's repository (README read by the helm; code not run, no proof there) states that the j longest arcs of a graceful path form at most ⌊√j⌋ paths, and that the next arc then has at most 1 + ⌊√j⌋ places. That is exact at every size, not only in the limit. What is the same law when one node has degree 3, and is there a comparison of states, arc by arc, in which D or a general three-legged tree never falls behind? Start with the table of states for n = 7 to 14, both trees; write your guess first.
2. *Many at once.* Slides (README: one arc moved, same length) lead from graceful paths to graceful three-legged trees. Count slides both ways: forward many, back at most about 12. Helm's estimate: this alone gives all three-legged trees **together** at least a constant times n times the path, about one factor n short of the average tree beating it. Check it; do two slides, or counting only labellings that have a way back, close the factor?
3. About a fifth of the time for your own lead.

**Prior work (ours):** `path_outside_in.md` with [referee A](../../tools/meet/referee/midpoint_A.md), `shift_order.md`, `longest_lengths.md`; "no local matching across a shift" is known. Limits for large n do not help here: large trees are settled (README §57, §58); what counts is an argument valid at every size. Search ten minutes: switching method for graceful labellings; Adamaszek's algorithm; transfer matrix for graceful permutations.

**Ends the attempt:** no comparison of states survives to 14 nodes and the slide count stays a factor short. Say so, with the smallest failures.

**Report** `notes/closest_rival.md`: result first, picture, Words table, statuses, guess against result.
