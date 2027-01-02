# The repair of Theorem M (2 January 2027 UTC)

Brief: [close the gap in Theorem M](briefs/2027-01-02_theoremM_repair.md). The page repaired: [0 on a named node, middle case](zero_middle_case.md), changed lines marked **[R]**. The report answered: [referee A](../tools/meet/referee/theoremM_A.md). Read by nobody else, so no status word for the argument.

## Answer first

1. **The gap is closed by hand, for every m and both parities of N, with no list.** The old shift by one left a hole and had to pay for it later. The new one puts a real neighbour into the hole, so nothing has to be paid. A short count of parities shows that such a shift always exists (the free-shift lemma).
2. **The three spares are declared start sites.** Item 8 of the opening and steps 2 to 5 of the finish hold with them (below).
3. **The parity table for routes A and B now has a complete second check,** in about 2½ minutes. No shape is without a start.

No tree was found that contradicts the theorem.

## Words

| word | meaning | example |
|---|---|---|
| left i, right j, place | number i; number N−j; an edge between them has place i+j, its length is N−(i+j) | left 1 and right 1: place 2 |
| W | the nodes of even degree, when they are few | |
| Q = q₀q₁… | a path of 2ℓ nodes that begins at v = q₀ | |
| t | another neighbour of v, off Q | |
| spare | a neighbour that has no number yet | |
| free shift | a spare of q_(k−1) takes the number meant for q_k; q_k, q_(k+2), … move up by one | below |

## 1. The free shift

*The place where it is needed.* Route C, all of W on q₀, …, q_m with m < ℓ, t not in W. The rule puts Q on left 0, right 0, left 1, right 1, …: q_k gets number ⌊k/2⌋ of its end. In a graceful labelling the numbers of W add up to an even number. So an odd sum must be changed.

> **Free-shift lemma.** *If the sum over W is odd, there is k with 1 ≤ k ≤ m such that q_(k−1) has a neighbour r off Q and the number of nodes of W among q_k, q_(k+2), q_(k+4), … is odd. Give r the number meant for q_k and go on with Q by the rule. Then the sum over W is even, and no number and no place is left open.*

*Example: the referee's tree.* Q begins v, q₁, q₂, each of degree 2; q₃ and later nodes have degree 3; t is a leaf at v. W = {v, q₁, q₂}, so N is even.

| | left 0 | left 1 | right 0 | right 1 | places paid | sum over W |
|---|---|---|---|---|---|---|
| rule | v | q₂ | q₁ | q₃ | 0, 1, 2 | 0 + N + 1, odd |
| free shift, k = 1 | v | q₂ | **t** | q₁ | 0, 1, 2 | 0 + (N−1) + 1, even |

Then q₃ goes on right 2 and pays place 3, and so on.

*Proof.* Let c_k be 0 or 1, the parity of the number of nodes of W among q_k, q_(k+2), ….

*What the move does.* r is joined to q_(k−1). So it pays exactly the place that q_k would have paid. Now q_k takes the next number of the same end and pays the next place; q_(k+1) has its old number and pays the place after that; and so on. So q_k, q_(k+2), … move by one and all others stay. A move by one changes the parity of a number, on the left and on the right. r is not in W. So the sum changes by c_k.

*Which k are allowed.* k = 1 always, with r = t, since v is no leaf. And each k ≥ 2 for which q_(k−1) has degree at least 3.

*One of them has c_k = 1.* Suppose not.

* Then c₁ = 0. So W has an even number of nodes with odd index. Their numbers are N−⌊k/2⌋, so N drops out. Modulo 2 the sum is Σ⌊k/2⌋ over the q_k in W. Here q_k is counted once in each of c_k, c_(k−2), …, down to c₂ or c₃: that is ⌊k/2⌋ times. So the sum is c₂+c₃+…+c_m.
* Let k ≥ 2 and c_k = 1. Then k is not allowed, so q_(k−1) has degree 2 and lies in W. So c_(k−1) and c_(k+1) differ: exactly one of them is 1.
* So in the list c₁ = 0, c₂, …, c_m, c_(m+1) = 0 each 1 has exactly one 1 beside it. The ones come in pairs, and their number is even. But the sum is odd. Contradiction. ∎

*Both parities of N* are covered: the lemma uses only that the sum is odd, and N only through c₁.

**After the shift.** The first 2ℓ or 2ℓ+1 places are paid by edges of one connected piece that fills left 0, …, x and right 0, …, y−1. So no number lies ahead, and the first separate payment comes at 2ℓ−1 or later, as the page wants. The branch nodes of Q that pay from there are the q_i with i even, m < i < 2ℓ−1. Their left numbers are i/2 or i/2+1. So at least 0.1ℓ−2 lie at or below 0.3h, as before. The last node of Q may be a leaf; it is on the right and is not used. The node r hangs at q_(k−1) with k−1 < m, so no later payment wanted it.

If the last far path has to end one or two nodes earlier (r on the left uses one left number), nothing changes: the fillers for prepaid places already do the same.

**Test on real trees** ([`free_shift.py`](../src/glue/middle_repair/free_shift.py), from the edges). (a) All 177,146 patterns of degrees 2, 3, 4 on q₀, …, q_m with q_m in W, m ≤ 10, each on a tree whose other nodes have degree 1 or 3: every sum even, every start closed. (b) The whole opening of route C on 21 trees of about 125,000 nodes, ℓ = 5,200: among them all degree-2 patterns with m = 2, 5, 6, 9, 10, 13, 14, 17, 18, 21, 22, all nine m where the old shift failed among them, and six long ones up to m = 5,199. All places paid once, at most 18 separate payments. (**Observation.**)

## 2. The spares are start sites

| spare | where it stands | declared |
|---|---|---|
| x₁, route B: pays the slot of the first centre | left, local number below 2L | always, with the start, before the closure. Exception: if it hangs at the far centre c\*, it is a node of a ball as in the opening |
| y, case B1: neighbour of f in a slot, holds x₁ | right, number ≤ 9 | always; it is not bad by choice |
| route C: r (or t), and the neighbours off Q that pay a place below 12ℓ | right up to 12ℓ; r on either end | always; at most 48+1. They are known from Q alone, before any ordinary site has a number |

*Numbers.* At most 9 nodes besides f, then x₁ and y: below 20 in A and B. So at most 11 feeders are dropped, and 40S usable neighbours in place of 31S are enough (40−33 = 7 ≥ 3). In route C: 2ℓ+49 ≤ 5ℓ. Row 7 of §3 has to allow differences up to 13ℓ in place of 5ℓ; its constant comes after ℓ.

*Count of the closure.* y hangs at f; x₁ hangs at y or at a node of the start; the spares of route C hang at Q. So the pieces "start" and "f" stay connected, and point 2 of §1 (at most 4(r−1) ordinary sites) is the same.

*If the spare is itself an ordinary kind of trouble* (busy, above degree D\*, a cut, in W): x₁ is low, and low start sites may be anything. High ones must not be bad: y is chosen so, and in route C nothing is bad. An edge from a spare to an ordinary site is a length between two low sites (x₁; different by remainders) or a prepaid place (high spares).

*The later steps.*

| asked | holds because |
|---|---|
| item 8: a placed node that is no site is in a fed component or a ball | the spares are sites now. What is left: fed nodes and fillers, centres with their own spares (c\* and x\* among them), nodes of far paths and their spares |
| item 8: a fed component has no site; a ball has no site in it | start sites count as members of E: their components are not fed, and centres and far paths keep their distance (4 from sites that are not busy; far from touching nodes, so from busy ones) |
| item 5: a node that is no site has at most one site as neighbour | the closure begins with all start sites |
| step 2, the set D | its proof uses the line above and that placed nodes of a ball have all neighbours in the ball; both stand |
| step 3, balls | their nodes have no site and no other ball beside them, as before |
| step 4, long lengths in windows | row 6 of §3: no window has its parent at a start site, except at h |
| step 5, the rest | each node sees the one before it, at most one site, at most one node of D or a ball; in a fed component one placed spare or filler. Without the declaration x₁ or y could have been a second site, or a placed node that is neither. That was the danger, and it is gone |

Two words are also corrected: "odd" is now "of the other parity", because X may be odd in routes A and B; and the filler at m = 1 is gone with the old shift.

## 3. The parity table, checked a second time

The referee's search with parity was large because every unknown node could be of even degree. The cheaper way is the one the brief guessed, a second run over starts found without parity:

1. Ignore parity. Each shape gets one start P ([referee's enumeration](../tools/meet/referee/theoremM_check/shapes.py), which shares no code with [`starts.py`](../src/glue/middle_zero/starts.py)). W has fewer than 20 nodes here, so the small neighbours of a bad node are taken of odd degree with no neighbour in W.
2. If a node of W is outside P, its parity is free. If all of W is in P and the sum is even, done.
3. Otherwise W is a known set of nodes of P, and **every other node of the tree has odd degree**. A question about a degree now has two answers, leaf or at least 3. Search again.

| run | shapes, parity ignored | pairs (shape, W) with odd sum | shapes after more questions | without a start |
|---|---|---|---|---|
| A, B1 | 541 | 2,688 | 8,463 | 0 |
| B2 | 1,114 | 4,775 | 19,975 | 0 |
| B3 | 730 | 3,635 | 16,332 | 0 |

**Observation**, complete for these programs ([`parity_second.py`](../src/glue/middle_repair/parity_second.py)). *Control:* with at most 3 places allowed, 612 shapes of run A are left without a start, so the program can say no. W with 20 or more nodes needs the runs with parity ignored only; those the referee has completed.

It reuses the referee's search for a start, with a new test of the parity. So it is a second program next to `starts.py`, not a third independent one.

## 4. A lead, not worked out

The free-shift lemma may replace the parity half of the table in routes A and B by a written argument. Take Q from v towards f, past the last node of W, with a free shift. This fills left 0..x and right 0..y−1. Put f on left x+1, and a spare of the node on right y−2 on left x+2: it pays place x+y, and the first slot of f pays x+y+1. What has to be settled: Q too short because f is near; f next to a node on the right; bad nodes on the right; W partly off Q.

## For the next reader

Press first: the proof of the free-shift lemma (the ones come in pairs; where c₁ = 0 is used), then §2, step 5. All programs: [`run.sh`](../src/glue/middle_repair/run.sh), about three minutes.
