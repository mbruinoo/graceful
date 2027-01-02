# Theorem OP, fresh read (2 January 2027 UTC)

Read: [reader B's page](theoremOP_B.md), line by line, by hand first; [referee A](../../tools/meet/referee/theoremOP_A.md) and [Theorem Z](theoremZ_B.md) for what the page cites. AI reader, not one of the earlier three.
Programs: [`check_theoremOP_fresh/`](check_theoremOP_fresh/) (`run.sh`, about five minutes). No paper was opened and no search made.

## Verdicts

| | verdict |
|---|---|
| **Theorem 1** (v next to p) | **The argument holds.** One choice has to be said (R3). |
| **Theorem 2** and its corollary (v further off) | **The argument holds** as written, given Lemma 1. |
| **Lemma 1** | **Holds for every use made of it.** Two sentences to add (R1, R2), one to word more exactly (R5). |
| **Theorem 2⁺** (first referee) | **The argument holds.** One sentence to add (R4). So I did find something, but no step fails. |
| **The 46 rows of §6** | **All 46 are right**, by a program written without opening either `rows.py`; so are the other 36. |

No step without a repair was found. I do not set the word Proved.

## Repairs

* **R1 (§2.1, tags).** Add: *"In the piece of a tag m at most two levels of nodes hang below m. If m is early but is a node h−x_j of a cut, its tag is served together with the forest below x_j."*
  Why: a tag at a head H_j, or on the stem, could have about s leaves in stage 1, when only about 2σ numbers are counted (§2.7). The tags of Lemma 2 are never there: w is a deepest node that is no leaf, so below m there are
  at most a star's two levels, while a head has six nodes below it on its path and a stem node at least fourteen. So m can only be at places 12, 13, 14 of a path, or in a short forest, and there its leaves are in the weight of that path.
  As *stated*, with tags anywhere, Lemma 1 is not covered by the count.
* **R2 (§2.5, (i)).** Add: *"The pairs at the root are multiples of D/2."* The modulus of §2.2 taken one step below the root would allow D/8 or D/4; then c₄ and c₅ need not be multiples of D/4, as §2.2 says and the connection uses.
* **R3 (§5, table, content 1).** Add: *"If one of the branches of content nothing at v is not even, take it for c."* The page says this for z only. Without it a tree falls through: v with three kids, two of them stars with 2 leaves, the third with one leaf and one leg (12 nodes with p).
  If the rule closes the third with a star, no unit is in sight, v is not the only odd node, and case 1 does not apply. With the third as c it is row R5.
* **R4 (§9).** Add: *"Cut only at absorbers that are used; if there are more than needed, leave the others out of the sets first (keeping one in each deep branch that needs its own)."* Now the page cuts at all of them, and a piece at an unused m never gets its root.
* **R5 (§2.1, item 3).** Say *"all other numbers except those of w, w\* and their leaves"*. w ≡ G is not round, and w\* can be 7m/8. Nothing uses item 3 for them.

## By hand, in the order of the brief

**1. Lemma 1.** *Order:* no circle; stage 1 uses the plan, the remainders and nothing else. *Accounts:* stem, both connections, cuts and paths of three re-added edge by edge. Each path pays exactly one debt, each H_j is paid once, and there are ℓ debts. A path cannot be given the number of its own start:
two or more debts are left at each turn, and the first path starts at S−x₁, which is no debt. *Constants:* all ranges in the table of §2.5 hold (the tightest is (H−x)/2 > 835F). *No identity:* forms set up again, with the same result. For the watched node I derived the condition again
(2^b·y = 2^c·g−f, and 2^b(G−2y) = f+2^c·g) and went through all pairs of each step. The largest constants are h, p−d and p+d, as the page says. *Stem:* k in a pair gives k ≥ ρ/3, k alone gives ρ/2; both are enough. ℓ = 1: no cuts, one debt, works.
*Heads:* as i ≤ (j+1)/3, a chain loses at most 12·F/2, so heads stay above 9993F, better than the page's 9980F. *Room:* the counts hold, with R1.

**2. N3, N4, N5.** Remainders: every head is ≡ 0 or ≡ G mod Δ for a G known at the plan. u can be a path node, a stem node, an early node, a half, or the root; each is covered. m = 2y is harmless: nothing but w hangs at it, and y/2^a = 2y cannot occur.

**3. Sizes.** Every head is above 5·10⁶F. l ≥ .25G in Lemma 4, and ≥ .45N in Theorem 2.

**4. Theorem 1.** Cases checked by hand, among them both cases of "content 1, N odd" and "2, N odd" (numbers and lengths as sets). In case 2, f′ on τ is safe, as its kids are numbered together with kids of f and it is never halved.

**5. Theorem 2.** The block of top lengths, both parities of L, and u ≤ .15N: right.

**6. Theorem 2⁺.** What I tried to break:

* *Tier 3.* y ≡ 0 mod Δ³ makes every other number in the piece a multiple of 4Δ². So m = y+u is a multiple of 4Δ², a proper tier 2 root, and every later u below m is a multiple of 4Δ. That is what Lemma 3 asks for. With tier 2 in place of 3 it fails, and the program notices.
* *The topmost m.* It puts u in the piece of y, which is numbered first. Independence then gives the rest: no chosen m is u; none is a kid of m, so e is not cut off; none is below w, as nothing there is odd. Chosen m below m, below e, or elsewhere under y have their u in a tier 2 or tier 3 piece. Several may share u = y.
* *m with another kid.* m and e = m−y must both be multiples of Δ²; the page says so, and it is needed.
* *Size.* y ≤ .45N, m = y+u ≤ .4375N, later m ≤ .5N, so later u ≤ .45N; 2z+u ≤ .55N and l ≥ .15N.
* *Order.* A spare goes to another head only after its u has its number, and no first number of a head waits for a spare. No circle.

## By program

| program | what | result (**Observation**) |
|---|---|---|
| [`rows46.py`](check_theoremOP_fresh/rows46.py) | item 7: lengths = numbers as sets of linear forms, the witness, whole numbers, one complete labelling with its pile for every fitting N mod 48, the lists printed in §6 | 46 rows hold, 960 labellings; all 82 hold, 1,704 labellings |
| [`table.py`](check_theoremOP_fresh/table.py) | every rest to 16 nodes that reaches the table of §5: is there an entry, and does *every* entry it gives fit the tree with the rest closing? | none falls through; all 46 rows met. Without R3: the tree above |
| [`chain.py`](check_theoremOP_fresh/chain.py) | single chains of up to 1,001 heads, exact, every cut at the top of its range | lowest head 9994F |
| [`run_plus.py`](check_theoremOP_fresh/run_plus.py) | Theorem 2⁺, real size, random trees with many absorbers below each other | 17,059 to 2,448 nodes and 35 to 104,692 nodes (2,668 paths); 2,946 refused, too few absorbers. A chosen m below the topmost one: 13,578 times |
| same, **room tight on purpose** | F = 2¹⁴¹s and 2¹⁴²s in place of 2²²⁶s: a cut then has only about 4σ to 8σ values to choose from | 2,561 and 18 built, none failed |
| [`run_tag.py`](check_theoremOP_fresh/run_tag.py) | tags at places 12, 13, 14 and in forests | 13,000 trees; m early 39 times |
| [`spoil.py`](check_theoremOP_fresh/spoil.py) | seven lines spoilt | each noticed |

Free numbers were in most runs the first admissible ones, and none was ever taken back. At most .17σ values were passed over in stage 1 and .21s in stage 2; the page allows 1000σ and 2¹⁶s.

## What this does not show

* **Independence.** I had read reader B's `lemma1.py` in full before I wrote [`engine.py`](check_theoremOP_fresh/engine.py), so the two are not blind to each other. Of its `build.py` I saw only the last lines. Of Theorem Z's `rows.py` I saw the closing test, in a cut-off printout, and no row; `check_theoremOP_B/rows.py` not at all.
* `engine.py` serves a tag at a node h−x_j of a cut in stage 2, not in stage 1. That is allowed too, as m is large there; R1 gives the page's own order.
* My builder does Theorem 2⁺, which contains Lemmas 1 to 5. Theorem 1 I checked by hand, by `table.py` and by the rows; I did not build its labellings, and I did not run reader B's programs.
* The exclusion bounds rest on the counts of §2.7, not on runs. §8 (two and three piles) was read only for what it takes from Lemma 1: its first two points follow, its "not for free" list was not checked.
