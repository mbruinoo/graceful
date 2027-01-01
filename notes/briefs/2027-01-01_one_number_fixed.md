# Brief: one number fixed, for spiders and for merging two legs

1 Jan 2027 UTC, acting helm. Serves README §59. Model: the stronger one (same session as [closest rival](../closest_rival.md); the candidate is its own, and no route is known). One long attempt, up to three hours.

**Surviving candidate.** Path against "end leaf moved one in": for every fixed number w on the node next to the last three, the rival leads (12 to 17 nodes). Helm's scan (`src/shiftorder/merge.cpp`): take an outermost branch node, unhang one of its bare legs and hang it on the end of another. That never raises the count at 7 nodes; merges that raise it: 9 of 123 at 8 nodes, 4 of 269 at 9, 28 of 617 at 10, 19 of 1,399 at 11, 81 of 3,300 at 12. For spiders it never does, to 16 nodes (your result).

1. **Which single number?** For spiders, fix one number (on the centre, on the old end of the leg, on the first node of the moved leg, or the unused numbers' sum …) and compare "moved leg at the centre" with "moved leg at the end of another leg". Find the choice, if any, for which the spider with more legs leads for every value, all spiders, 12 to 15 nodes; then the same for a leaf anywhere on a path. Second program for what survives.
2. **Then try to prove it**, in the smallest form: induct on w, or along the rest, or from n to n+1 by deleting the arc of length n−1. Say exactly which inequality is missing.
3. *Why do merges fail where they do?* A short look: is it parity (sum of degree·number over the nodes ≡ n(n−1)/2 mod 2; the midpoint rule gives a condition mod 4 or 8)? If the failures are exactly trees that parity squeezes, say so.
4. A fifth of the time for your own lead.

**Ends the attempt:** no single number survives for spiders to 15 nodes, or it survives and no inequality simpler than the claim itself comes out. Then §59 rests, and the report says what would reopen it.

**Report** `notes/one_number_fixed.md`: result first, picture, Words table, statuses, guess against result.
