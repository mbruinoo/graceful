# What a fixed number rule can put back into a graceful labelling (reader B)

A step of an induction is handed a labelling it did not choose. If it moves the old numbers by a fixed rule (old number x
becomes φ(x), whatever the labelling), then a small step is only a shift or a mirror image (Theorem B), and a shift takes
in very little: **with v left on 0, only leaves on v** (Theorem C). A large step with a fixed rule does exist: multiply
by an odd number and fill in (Theorem A).

**Reader B verdict (1 Jan 2027): no gap found in Lemma 1 or Theorems B, C, A; no computation is used by any of the four
proofs.** Two arguments here are reader B's own: the six left-over sizes of Theorem B (§2, part 2),
and part (3) of Theorem C, which no longer assumes where the new edges are. A
[fresh reader](../../tools/meet/referee/fixed_rules_fresh.md) found no gap in either. Sources:
[fresh eyes](../fresh_eyes.md), [referee A](../../tools/meet/referee/fresh_eyes_A.md). Checks:
[`check_fixed_rules_B`](../../tools/meet/referee/check_fixed_rules_B). Statuses are the helm's.

## Words

| word | plain meaning | small example |
|---|---|---|
| number rule φ | the old node numbered x gets the new number φ(x); φ depends only on m and s | "add 2 to everything" |
| shift, mirror | φ(x) = c + x; φ(x) = c − x | x + 1; 5 − x |
| m, s, N | nodes of the smaller tree T′; nodes added; N = m + s | 4, 7, 11 |
| L | m − 1, the largest number and length in T′ | m = 6: L = 5 |
| pair, class | two old numbers; the class is their distance | {2, 5}: class 3 |
| exceptional pairs | two pairs of different classes that no graceful tree holds together | {0, 1} and {1, L − 1} |
| [α-labelling](../../GLOSSARY.md#alpha-labelling) | some gap between two neighbouring numbers has every arc above it | edges 0–2, 1–2: gap between 1 and 2 |

Below, a *graceful tree on 0 … L* is a tree with node set {0, …, L} whose edge lengths |x − y| are 1, …, L.

## 1. Lemma 1: which two edges fit in one graceful tree

**Lemma 1.** Let m ≥ 3 and let P, Q be pairs from 0 … L of different lengths. Some graceful tree on 0 … L has both as
edges, except when {P, Q} is {{0, e}, {e, L}} for some e, or {{0, 1}, {1, L−1}}, or {{1, L−1}, {L−1, L}}.

A *staircase* starts with the edge {0, L}; each next shorter edge keeps the left end of the one before or moves it one
to the right. It is a graceful tree ([README §2](../../README.md#2-what-is-proved), Rosa).

*Proof.* Write P = {a, b}, b − a = p, and Q = {c, d}, d − c = q, with q < p.

1. **Q inside P** (a ≤ c and d ≤ b). A staircase can move its left end from 0 to a by length p (a ≤ L − p) and from a
   to c between lengths p and q (0 ≤ c − a ≤ p − q). It holds P and Q.
2. **Otherwise** c < a or d > b. Replacing x by L − x maps graceful trees to graceful trees and the exceptional list to
   itself, so let c < a. Since q < p, then d < b.
3. **d ≠ a.** Let M = b − c. On the numbers c … b: join c to b; for 0 < x < M join c + x to c, except that c + p and
   c + (M − p) = a are joined to b. The edge from c + x has length x, except that x = p and x = M − p swap lengths. So the
   lengths are 1 … M, once each (if p = M − p there is one such edge and nothing swaps). P is an edge. Q = {c, c + q} is
   an edge because q < p < M, q ≠ p, and q ≠ M − p (that would say d = a). Now join each of b+1, …, L to c (lengths
   M+1 … L−c) and each of 0, …, c−1 to L (lengths L−c+1 … L).
4. **d = a, c > 0.** Take the staircase for the lengths L … p+1 that ends with the edge {c−1, c+p} (possible since
   c − 1 ≥ 0 and c + p < a + p ≤ L). It uses the numbers 0 … c−1 and c+p … L. Add P: b = a + p is used, a is not
   (c < a < c + p). Add Q = {c, a}: c is new. Join c to each of c+1, …, c+p−1 other than a. These edges and Q have the
   lengths 1 … p−1. Each of these edges joined a new number to a used one, and all
   numbers are now used.
5. **d = a, c = 0, b = L.** Then {P, Q} = {{a, L}, {0, a}}, on the list.
6. **d = a, c = 0, b < L, a ≥ 2.** Join 0 to every l ∈ {1, …, L} except 1, p, b; add {1, b+1}, P, and {p, p+1}. The
   last three have lengths b, p, 1. Here q = a < p < b, so Q = {0, a} is among the edges at 0. The numbers a, b+1, p+1
   hang on 0 (p + 1 ≠ b since a ≥ 2), then b on a, 1 on b+1, p on p+1.
7. **d = a = 1, c = 0, b = p + 1 < L.** Join 0 to every l except p, p+1 (so Q = {0, 1} is in), and add P = {1, p+1}.
   Missing: the length p+1 and the number p. Let z = L − 1 − p ≥ 1.
   * z ≥ p: add {p, 2p+1}.
   * 2 ≤ z < p: replace {0, z} by {z, L} (length p+1; L hangs on 0) and add {p−z, p} (length z).
   * z = 1: then P = {1, L−1} and Q = {0, 1}, on the list.

**The exceptions are real.** {0, L} is the only pair of length L, so every graceful tree has it; with {0, e} and {e, L}
it closes a triangle. With {0, 1} and {1, L−1}, the length L − 1 must be {0, L−1}, closing a loop through 0, 1, L−1, or
{1, L}, closing one through 0, 1, L. The third case is the mirror of the second. ∎

## 2. Theorem B: small rules are shifts and mirrors

**Theorem B.** Let N = m + s and let φ send 0 … m−1 to different numbers in 0 … N−1, so that **in every graceful tree
on 0 … m−1** the new lengths |φ(x) − φ(y)| of its edges are all different. If m ≥ 3s + 3, then φ is a shift or a mirror
image.

**Scope.** It does not rule out a step that looks at the small tree or its labelling before choosing the rule, moves
different nodes by different rules (two sides: only an Observation, m ≤ 9), is only asked to work on a narrower kind of
labelling (α-labellings, ready ones), or adds more than about a third of the small tree.

*Proof.* Let A be the set of values of φ; s numbers of 0 … N−1 are missing from it. For y ∈ A let b(y) be the old number
with φ(b(y)) = y. Let R(δ) be the number of pairs of A at distance δ. There are N − δ pairs of 0 … N−1 at that distance
and each missing number spoils at most two, so

> (count) R(δ) ≥ m − s − δ.

Call distance δ **single** if all pairs of A at distance δ come from old pairs of one class D(δ). Class D has m − D pairs,
so for a single distance R(δ) ≤ m − D(δ), and with (count)

> (bound) D(δ) ≤ s + δ.

**Which distances can fail to be single.** Two old pairs of different classes with the same new distance must be
exceptional (else Lemma 1 gives a graceful tree with two equal new lengths). Draw a link between two exceptional pairs.
For m ≥ 6 the links are: one separate link {0, e} – {e, L} for each 2 ≤ e ≤ L−2 with 2e ≠ L, and one chain

> {1, L} – {0, 1} – {1, L−1} – {L−1, L} – {0, L−1}, of classes L−1, 1, L−2, 1, L−1.

So no pair has three links and there is no loop. Take the old pairs behind distance δ and suppose two classes occur.
All pairs of different classes are linked. Three classes would make a triangle; two classes of two or more a loop of
four; one pair against three others has three links. So R(δ) ≤ 3, and if R(δ) = 3, two pairs of one class are both linked
to a third: the only such case is {0, 1} and {L−1, L}, both linked to {1, L−1}. Hence **δ is single if R(δ) ≥ 4, and also if R(δ) = 3 unless the
old classes are 1, 1, L−2.**

### Part 1: m ≥ 2s + 6

By (count), every δ ≤ s+2 has R(δ) ≥ 4, so is single. Put D = D(1).

**D(j) = jD for j ≤ s+2.** True for j = 1. Suppose it holds up to j, with j ≤ s+1. The y with y, y+j, y+j+1 all in A
number at least (N − j − 1) − 3s = m − 2s − j − 1 ≥ 1. For such y, b moves by ±jD and then by ±D, so D(j+1) is (j+1)D
or (j−1)D. It is not 0, which settles j = 1. For j ≥ 2, if D(j+1) = (j−1)D = D(j−1), the pairs at distances j−1 and j+1
all lie in one class, so R(j−1) + R(j+1) ≤ m − (j−1)D ≤ m − j + 1. By (count) the sum is at least 2(m−s) − 2j. Then
m ≤ 2s + j + 1 ≤ 3s + 2, excluded.

**D = 1.** By (bound), (s+2)D ≤ 2s+2, so D = 1.

**No holes, no turns.** So two values of φ at distance δ ≤ s+2 come from old numbers at distance δ. List A as
y₁ < … < y_m. Neighbours are at most s+1 apart, so b moves by exactly the gap at each step. Also
y_{i+1} − y_{i−1} ≤ s+2, so b cannot turn at y_i: a turn would give old distance |g − g′|, not g + g′, where g, g′ are
the two gaps. So b runs one way from y₁ to y_m, over a distance y_m − y₁ ≤ m − 1. Hence A is m neighbouring numbers
and φ is a shift or a mirror image.

### Part 2: the left-over sizes, by hand

m ≥ 3s+3 with m < 2s+6 leaves six cases: s = 0 with m = 3, 4, 5; s = 1 with m = 6, 7; s = 2 with m = 9.

**s = 0, m = 3, 4, 5.** φ permutes 0 … L and the image of a graceful tree is graceful. So the image always has the edge
{0, L}, so its preimage is in every graceful tree. Only {0, L} is (a shorter length has two or more positions, and a
staircase can take any of them). So φ maps {0, L} to itself; mirroring the new numbers, φ(0) = 0 and φ(L) = L. Let
u = φ⁻¹(L−1), w = φ⁻¹(1), both strictly between 0 and L. The image has {0, L−1} or {1, L}, so **every** graceful tree
has {0, u} or {w, L}. If m = 3, u = w = 1 and φ is the identity. If L ≥ 3, take the staircase with edges {0, L},
{0, L−1} and then left end 1 for every length ≤ L−2. Apart from {0, L}, its only edge at 0 is {0, L−1} and it has none
at L; so u = L−1. Its mirror image has {1, L} as its only other edge at L and none at 0; so w = 1. Thus φ fixes
0, 1, L−1, L, and for L ≤ 4 at most one number is left over: φ is the identity.

**s = 2, m = 9** (N = 11). By (count) R(1), R(2), R(3) ≥ 4, so these are single. The induction of Part 1 for j = 1, 2
needs only m − 2s − j − 1 ≥ 1 and m > 2s + j + 1, true here; so D(2) = 2D and D(3) = 3D. By (bound) 3D ≤ 5, so D = 1.
So b moves by exactly d across any two values at distance d ≤ 3.
Neighbours in A are at most 3 apart, and b can turn at y_i only if y_{i+1} − y_{i−1} = 4, which holds both missing
numbers. If the gaps there are 2 and 2, a turn would give b(y_{i−1}) = b(y_{i+1}), impossible. So a turn needs gaps 1 and
3: the missing numbers are h, h+1 with 1 ≤ h ≤ 8. In every other case there is no turn and the end of Part 1 applies.

So let h, h+1 be missing. A is the run 0 … h−1 and the run h+2 … 10, of sizes h and 9−h. On each run b takes unit steps
one way, so the old numbers of the runs are two intervals covering 0 … 8. Replacing φ(x) by φ(8−x) if needed, the first
run has old numbers 0 … h−1 and the second h … 8. Across the gap, |b(h+2) − b(h−1)| = 3, with b(h−1) ∈ {0, h−1} and
b(h+2) ∈ {h, 8}. The four differences are 8, 9−h, h, 1. So h = 3 or h = 6, and each is the other turned round
(x → 8−x, y → 10−y). For h = 3: b(2) = 0 and b(5) = 3, so φ = (2, 1, 0, 5, 6, 7, 8, 9, 10). The old pairs {2, 3} and
{0, 5} both get new length 5. They have different lengths and no number in common, so are not exceptional: contradiction.

**s = 1, m = 6, 7** (N = m+1). One number h is missing. By (count) R(1) ≥ m−2 ≥ 4, so distance 1 is single; D = D(1).
Some y has y, y+1, y+2 ∈ A (A has m ≥ 6 numbers, so one of the runs on either side of h has three), and then b(y+2) − b(y) = ±D ± D, which
is not 0, so this pair has old class 2D. Distance 2 is single: for m = 7, R(2) ≥ 4; for m = 6, R(2) ≥ 3, and the only
other possibility, classes 1, 1, 3, contains no even class. So D(2) = 2D, and (bound) gives 2D ≤ 3, D = 1.

If h = 0 or h = m, A is an interval on which b takes unit steps and (two-steps being 2) never turns: φ is a shift or
mirror image. Otherwise there are two runs, 0 … h−1 and h+1 … m, each mapped by b one way onto an interval. As above let
the first run have old numbers 0 … h−1 and the second h … m−1. The pair (h−1, h+1) is at distance 2, with
b(h−1) ∈ {0, h−1} and b(h+1) ∈ {h, m−1}; the differences are m−1, m−h, h, 1. One equals 2 only for h = 2 or h = m−2,
and these are each other turned round (x → m−1−x, y → m−y). For h = 2: φ(0) = 1, φ(1) = 0, φ(x) = x+1 for x ≥ 2. The
old pairs {1, 2} and {0, 3} both get new length 3, have different lengths and no number in common: contradiction. ∎

**The wall.** At s = ⌊(m−1)/2⌋ ≥ 1 the conclusion fails: put x ↦ x for x < ⌊m/2⌋ and x ↦ x + s otherwise. An edge
inside one half keeps its length, at most s; an edge across gains s, so has length at least s+1. **Observation**
(program; all φ, m ≤ 15 in referee A's run, m ≤ 12 in reader B's): every s < ⌊(m−1)/2⌋ gives only shifts and mirrors.

## 3. Theorem C: what a shift takes in

Let T contain a subtree T′ with m nodes, let s < m be the number of other nodes, and N = m + s. Suppose T has a
graceful labelling in which T′ carries the numbers g + i for a graceful labelling g of T′, where 0 ≤ i ≤ s; put
j = s − i. (A mirror rule is the mirror image x → N−1−x of T with this.) The **new edges** are the s edges of T not
in T′. After subtracting i, T′ is on 0 … m−1 and the new nodes are on −i … −1 and m … m+j−1.

**Theorem C.**
1. Every node u of T′ on a new edge has g(u) ≤ s−1 or g(u) ≥ m−s.
2. If g(v) = 0 and every new edge with an end in T′ is at v, then the new edges form a tree P through v, and P has an
   α-labelling in which v is the largest number below the gap. Conversely any such P, glued at v, extends every graceful
   labelling of T′ with v on 0 in this way.
3. If g(v) = 0, then v has 0 in T exactly when i = 0, and then **all s new nodes are leaves on v**.

*Proof.* T′ uses the lengths 1 … m−1, so the new edges have the lengths m … m+s−1. Two new nodes on the same side differ
by less than s < m, so a new edge either has an end in T′ or joins a low new node to a high one.

(1) From the high node m−1+t (1 ≤ t ≤ j) to u the length m−1+t−g(u) is at least m only if g(u) ≤ t−1 ≤ s−1. From the
low node −t (1 ≤ t ≤ i) the length g(u)+t is at least m only if g(u) ≥ m−t ≥ m−s.

(2) Now every new edge joins v or new nodes, so the s new edges lie on s+1 nodes of a tree and form a tree P. An edge
from v (on 0) to a low node would be shorter than m. So every edge of P joins a number in −i … 0 to one in m … m+j−1.
Lower the high numbers by m−1 and then add i to all. P is on 0 … s, its lengths are 1 … s, each edge crosses the gap
between i and i+1, and v is on i. Read backwards, this gives the converse: it is the joining rule of Kotzig and of Koh,
Tan and Rogers (**Classical**).

(3) v is on g(v) + i = i. If i = 0 there are no low nodes, so each new edge joins one of the s high nodes to T′. Each
high node needs one of the s edges, so has exactly one, say from m−1+t to u_t. The sum of the new lengths is
Σ (m−1+t) − Σ g(u_t) over t = 1 … s, and it equals m + (m+1) + … + (m+s−1) = Σ (m−1+t). So Σ g(u_t) = 0: every u_t is
the node numbered 0, which is v. ∎

### What B and C together say

Let s ≤ (m−3)/3 and let φ be a rule as in Theorem B.

* **If φ leaves v on 0** (φ(0) = 0), then φ is the identity, and the only way to add s nodes gracefully is as s leaves
  on v, by (3).
* A step that moves v off 0 can do more: a path of 2 new nodes hung on v by one end goes back with x → x+1, by (2).
* A step that hangs something on a node u ≠ v works for a particular T′ only if every labelling of T′ it is handed has u
  within s of an end, by (1).

## 4. Theorem A: the stretch

Let k = 2h+1 and W = {−h, …, h}. Let T′ be a tree on m ≥ 2 nodes with a graceful labelling g, g(v) = 0. Let H be a tree
on h+1 nodes with a graceful labelling that has v on 0 (H and T′ share only v). For each node y ≠ v of T′, with parent x,
let π_y : W → W be such that the differences r − π_y(r), r ∈ W, are all of W; if x = v take π_y = 0. Build T: take H,
and for each y ≠ v copies (y, r), r ∈ W; join (y, r) to (x, π_y(r)), or to v if x = v.

**Theorem A.** f(y, r) = k·g(y) + r, with H keeping its numbers, is a graceful labelling of T with v on 0. T has
k(m−1) + h + 1 nodes.

*Proof.* H uses 0 … h and the copies of y use the k numbers around k·g(y): together 0 … k(m−1)+h, once each. H has the
lengths 1 … h. Let the edge yx have length D in g. Its k copies have lengths |k(g(y) − g(x)) + r − π_y(r)|. Since
kD > h ≥ |r − π_y(r)|, these are all kD + (r − π_y(r)) or all kD − (r − π_y(r)), according to which end is larger.
Either way they are kD−h … kD+h, since W = −W. Over D = 1 … m−1 these fill h+1 … k(m−1)+h once each. Each copy has one
edge towards v, so T is a tree. ∎

The recipe never needs to know which end of an edge has the larger number.

![a 4-node tree stretched by 3 into an 11-node tree, each with its linear diagram](../../figures/fresh_eyes.png)

**Free recipes it gives.**
* *Leaves (all π = 0).* Let T be a tree T′ plus leaves: 2h·c(u) on each node u ≠ v of T′ with c(u) children, and at
  least 2h·c(v) + h on v. If T′ has a graceful labelling with v on 0, so does T. (H is a star; a further leaf on the node
  numbered 0 takes the next number.)
* *Copies (all π one-to-one below the children of v).* T is H and k copies of T′ glued at v; crossing changes the
  labelling, not the tree.
* *Mixed.* Each edge of T′ may use its own π, so the k branches need not be equal, as in the picture.

**Credit.** The window argument and the leaf form are already in
[README §15](../../README.md#15-composition-fattening-and-explicit-rules-for-spider-families): Theorem 13 (fattening)
and [core fattening](../../src/attack/composition/REPORT.txt), from growth placements to a growth placement. What is
added here is only the weaker hypothesis (any graceful labelling with v on 0) and the free recipe on each edge. Blowing
numbers up into blocks is the method of Koh, Rogers and Tan and of Burzio and Ferrarese
([notes](../papers_read_5.md)); referee A notes that the case v a leaf of T′, every π one-to-one, H a star, is Classical
(Stanton and Zarnke; Koh, Rogers and Tan, Theorem 1(b)). Mavronicolas and Michael, *A substitution theorem for graceful
trees* (Discrete Math. 309, 2009), is unread.

## 5. Reader B's check

`tools/meet/referee/check_fixed_rules_B/run.sh` (Python, one process, about a minute), programs written from the
statements above:

* Lemma 1: the tree of the written proof for every pair, m ≤ 40; the exceptional list against all graceful trees,
  m ≤ 10.
* Theorem B: the link graph (m ≤ 40); the staircases, counts and witness pairs of Part 2; all rules φ, m ≤ 12.
* Theorem C: (1)–(3) on all graceful trees with N ≤ 10, (3) with nothing assumed about the new edges; the converse,
  s ≤ 6, m ≤ 7.
* Theorem A: all cases for h ≤ 2 and small m; 2,000 random cases, h ≤ 3, m ≤ 60.

These confirm; no proof above rests on them. The one machine-only statement on this page is the Observation after
Theorem B (and the two-sided Observation cited in its scope).
