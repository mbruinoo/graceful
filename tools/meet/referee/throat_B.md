# Referee throat_B: the survival rule and the throat lemma

**Result.** Both arguments hold for all sizes. A throat step never costs a peel, for single leaves, for true pairs, and for buildable rests, and here even class N is
safe (it is not for the sibling lemma). Two half-lines are missing and are written below. What does **not** hold is the short form "a universal line stays universal", and
replacing *universal* by *par-universal* does **not** cure it: a par-universal line can stop being par-universal, first at 8 dots, and at 9 dots with two spares.

| item | verdict |
|---|---|
| (1) Survival rule, [WRITEUP](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bareleaf/WRITEUP.md) §2 | **NO GAP FOUND**. One clause worth adding: a leaf that did not peel alone never starts to |
| (1′) The rule with "the rest is buildable" | **GAP REPAIRED** (not claimed there; one line) |
| (2a) Throat lemma: graceful, y peels, singles kept, new throat | **NO GAP FOUND** |
| (2b) Throat lemma: true pairs kept | **GAP REPAIRED** (step 4 uses the converse of the survival rule, which §2 does not state) |
| (2c) Buildable form | **GAP REPAIRED** (one line for the single peels); true in T, N, B and A |
| (2d) It repeats; the corollary for caterpillars, in the "relative to w" form | **NO GAP FOUND**, with the order of the inserts as a real condition |
| (2e) "nothing is lost" (finding 4) read as: universal, or par-universal, lines stay so | **FALSE**; smallest cases below. The exact par form is given |
| (2f) Count "24,902 stay universal, 1,130 lose a symmetry" | Reproduced, but only with graceful rests. By the definition of `laststep` §1 it is **24,898 and 1,134** |

I did not read any other report on these items. My code, [`throatB.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_throatB/throatB.cpp),
shares nothing with `src/bareleaf`: it lists all graceful lines bracket by bracket and decides buildability by peeling. `src/bareleaf` grows lines by moves.

## 0. Definitions, read from the code

From [`throat.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bareleaf/throat.cpp) and
[`bl.h`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bareleaf/bl.h). v is on slot 0 and is never taken out.

* **Peels alone**: L − l, closed up, is *graceful* (`cut`). **Peels last**: the rest is moreover *buildable* (found in the table `S`), alone or in a true pair. **True pair**: L − p − q graceful, neither L − p nor L − q graceful.
* **Throat**: a gap g, between slots g − 1 and g, that every bracket passes over. **Beside**: w is on slot g − 1 or g. y goes on slot g, so v stays on slot 0.
* **Universal**: every orbit of non-spare leaves under the symmetries of (T, v) has a member that peels last. **Par-universal**: every dot u ≠ v with a leaf has a leaf that does.
* `throat.cpp` takes L universal with buildable rests, but judges L⁺ by graceful rests only. That is the source of (2f).

## 1. The survival rule

**Restated.** *L is a graceful line on m ≥ 2 dots, y goes in as a leaf of w at a gap under exactly the k longest brackets, with y's bracket of length m − k, giving L⁺. Let l be a leaf of L⁺ other than y. Then L⁺ − l is graceful
iff L − l is graceful and exactly one of these holds: the gap lies strictly between l and its parent; l lies strictly between y and w.*

Silent hypotheses, all harmless: l ≠ y; l ≠ w, automatic for a leaf of L⁺ (w carries y); peels means *graceful* rest; singles only. Nothing is needed about v, spares or class.

* *Step 1.* The k brackets over the gap grow by one, to m − k + 1..m; the others keep 1..m − k − 1; y's has m − k. So order is kept. Inserting a dot does not change which side of l an old dot is on. Holds.
* *Step 2.* T1 at l in L⁺ is T1 at l in L plus one clause about y's bracket: it passes over l iff it is longer than l's. Holds.
* *Step 3.* y's bracket is longer than l's iff l's is not among the k longest, that is, iff the gap is not under l's. So the clause reads "l under y's iff the gap is not under l's": exactly one. Holds. ∎
* *The clause to add.* T1 at l in L⁺ *contains* T1 at l in L. So if l did not peel alone in L it does not in L⁺. The lemma of §3 needs this.

**Buildable rest.** *If L − l is buildable and l survives, L⁺ − l is buildable, in every class.* It is graceful, and so is L⁺ − l − y = L − l; so it is L − l plus one single insert. ∎

**Tested** on every graceful line on 3 to 13 dots, every y that peels alone, every other leaf: 43,991,312 cases, 9,928,362 with l peeling before, 0 exceptions; no leaf gained a peel; 0 buildable rests lost in 6,577,894. Both ways of failing occur (both hold: 703,658;
neither: 538,880). To 11 dots: 885,430 cases, 0 exceptions.

**Not claimed, worth a warning.** The rule says nothing about pairs: a leaf that peeled only in a pair can lose that too at a general port.
The sentence after the nested rule, "lie one inside the other", should say *leaves lie under the brackets*; the brackets themselves may cross.

## 2. The throat lemma

**Restated.** *L is a graceful line on m ≥ 2 dots with a throat, w ≠ v beside it. L⁺ = L with a leaf y of w in the throat. Then:*

1. *L⁺ is graceful, y peels alone, and the gap between w and y is a throat of L⁺.*
2. *A leaf l ≠ w of L peels alone from L⁺ iff it does from L. If w is a leaf of L (m ≥ 3), it peels alone from L.*
3. *{p, q} is a true pair of L⁺ iff it is one of L. No true pair contains w or y.*
4. *If L is buildable, so is L⁺; and every rest L − l (l ≠ w), L − p − q that is buildable gives a buildable rest of L⁺. A pair keeps its kind of move. In each of the classes T, N, B, A.*

**Step 1.** All m − 1 brackets are over the gap, so k = m − 1 and the port distance is 1. For w on g − 1 and on g alike, the old brackets still start on the left of the new gap and end on its right. Holds. (w = v would do no harm, but then every bracket starts at 0 and L is a star.)

**Step 2.** The gap is under l's bracket (it is under all), and y's bracket covers nothing. Exactly one. Holds, and the added clause of §1 gives "iff".

**Step 3.** The bracket of length 1 passes over the throat, so it joins slots g − 1 and g and ends at w. If w is a leaf this is its own bracket; every other bracket is longer and passes strictly over w. T1 holds. For m = 2 this says nothing and nothing is needed.

**Step 4, the pairs.** p, q ≠ w by step 3, and ≠ v. So L − p − q still has v and w, hence a bracket; every bracket left still passes over the gap, and w is still beside it. So y goes in by a single insert and gives L⁺ − p − q. Holds.
**The gap:** "Neither p nor q peels alone from L⁺, by the survival rule." The rule in §2 speaks only of leaves that *did* peel alone. **Repair:** the added clause of §1. Or directly: if L⁺ − p were graceful, y there still has length 1 with every other bracket over it, so by T1 L⁺ − p − y = L − p would be graceful. ∎
Backwards, y peels alone from L⁺, so it is in no true pair; and for a true pair p, q of L⁺, y peels alone from L⁺ − p − q by the same T1, which leaves L − p − q. So "iff".

**Buildable.** The write-up says it for pairs, not for singles. Written out: L⁺ is L plus a single insert; L⁺ − y = L; L⁺ − l and L⁺ − p − q are L − l and L − p − q plus a single insert each. Single inserts belong to all four classes.
*The pair stays a legal last move in each class.* In the halfway line L − p every bracket passes over the throat. Putting y in makes every length one larger and adds one bracket of length 1. So a doubled length D and a missing length M become D + 1 and M + 1, and nothing else is doubled or missing: a one-band line stays one (class B).
For a near-miss, M = D + 1 and the two new brackets D and D + 2 all go up by one, so it stays a near-miss (class N). This is better than the sibling lemma, where the extra 1 can fall between the 2 and the 0. ∎

**Picture.** The throat is a waist: everything old is stretched by one and y takes the free length 1 at the bottom.

**Tested**, every graceful line with a throat on 2 to 12 dots, buildable or not, both sides, so L⁺ to 13 dots: 60,358 steps, 289,473 single leaves, 55,172 true pairs; also every pair with graceful rest, true or not. 0 violations of 1 to 4 in any class. L and L⁺ were always buildable in the same classes.

## 3. Does it repeat? Yes, if the successor goes in last

After a step the throat has w on one side and y on the other, so *both* may carry the next leaf. But then the third dot loses its place: put another leaf on w and the first y is no longer beside the throat.
So for spine w = w₀, w₁, …: all leaves of wᵢ first, **then** wᵢ₊₁, and never back. The write-up has this order. Its sentence "the throat always lies between the last two dots of the spine" is true only just after wᵢ₊₁ goes in; in general it lies *between the current spine dot and the last dot put in*. That is what is used.

**The corollary.** *Every leaf of S that is not a spare can be moved by a symmetry of (S, v) fixing w to one that peels last; throat beside w ≠ v. Then S with a non-empty caterpillar hung on w is universal.* Check:

* A symmetry of S fixing w extends to the larger tree by fixing all new dots. So it also fixes the next spine dot, and the condition passes to every later step.
* Under these symmetries w is alone in its orbit, so it serves no other leaf; its own peel is lost but it is no longer a leaf.
* Each new leaf peels alone when it goes in, and by the lemma keeps doing so unless it becomes the spine dot.
* "Spine starting at w" matters: the new part hangs on w as *one* path with leaves. Two paths of length 2 on w are not covered. ∎

**NO GAP FOUND.** Tested end to end: from every class-A line universal relative to w on fewer than 13 dots, every order of "leaf on w" and "successor" up to 13 dots, 84,720 lines reached, all universal in class A with buildable rests.

The condition is sufficient, not necessary (223 further steps of 26,032 stay universal). For *one* step it is enough that it holds for leaves *not on w*, since y serves w. For the corollary it is not enough: if the successor goes on w at once, y is no longer a leaf and the old leaves of w need their own peel.

## 4. What is lost, and why "par-universal" does not cure it

Finding 4 says "If every bracket of a *universal* line passes over one gap … nothing is lost". No peel is lost, but the property is:

| | smallest | smallest with two spares |
|---|---|---|
| universal, then not | 7 dots, `0-6 1-6 1-5 0-3 2-4 2-3`, y between slots 2 and 3, w on 3 | 9 dots, `0-8 0-7 0-6 1-6 1-5 0-3 2-4 2-3`, same place |
| par-universal, then not | 8 dots, `0-7 0-6 1-6 3-7 2-5 3-5 4-5`, y between 4 and 5, w on 4 | 9 dots, `0-8 0-7 2-8 0-5 2-6 1-4 2-4 3-4`, y between 3 and 4, w on 3 |

* *First row.* v has two legs of length 3. The tip on slot 5 peels alone and speaks for the tip on 4, which does not peel (0–3 is longer than its bracket and stops short of it). y on 3 makes the legs different.
* *Second row, 9 dots.* The dot on 4 has two leaves, on 1 and 3. Only the one on 3 peels: 2–6 is longer than 1–4 and does not pass over 1. That leaf is w. Once it carries y, the dot on 4 has only the stuck leaf.

So par-universal fails exactly when w itself was the server of its brothers. This agrees with the write-up's "the only thing a throat step can cost is a symmetry that w had" (swapping w with a brother is one), and with its careful "relative to w" corollary, but the short form must not be used.

**Exact par form.** *L par-universal, throat beside w ≠ v. L⁺ is par-universal iff every dot u ≠ v that carries a leaf other than w has a leaf other than w that peels last. In particular always when w is not a leaf.* By 2 to 4 of the lemma the leaves other than w peel last from L⁺ iff they do from L, and w is served by y. ∎
("Iff they do from L" for the buildable sense: ⇒ needs L − l buildable when L⁺ − l is. Take the lines with a throat by size: every last move of L⁺ − l other than y is by the lemma a last move of L − l, so induction gives it.)
For the corollary the same condition, with the leaves on w included, gives par-universal lines all along the caterpillar.
Tested in each class: 24,464 steps from par-universal class-A lines, 480 lose it (100 with two or more spares), and the condition decided every one.

## 5. Numbers

| class A, steps from universal lines, L⁺ to 13 dots | steps | stay universal | lose it |
|---|---|---|---|
| write-up | 26,032 | 24,902 | 1,130 |
| mine, L⁺ judged by graceful rests | 26,032 | 24,902 | 1,130 |
| mine, L⁺ judged by buildable rests (the definition) | 26,032 | **24,898** | **1,134** |

The four extra ones include `0-11 0-10 0-9 3-11 0-7 4-10 1-6 4-8 2-5 4-6 4-5`, w on 5. I did not check the table "How much it covers", nor the counts for 14 and 15 dots.

One remark on that table: a *spare* w has a throat beside it only on a star, since its slot is its length, which must be 1, and then all brackets start at 0. "w any dot but v" therefore puts cases in the denominator that can never be reached.

## 6. Suggested edits

* §2: "It still does **iff**…; a leaf that did not peel alone never starts to." Add the line on buildable rests.
* §3 step 4: cite that clause. Add the line for single buildable rests, and that T, N and B are safe too.
* Finding 4: "no peel is lost; the line stays universal when the leaves can be served by symmetries that fix w". Not "nothing is lost".
* Corollary: "the throat lies between the current spine dot and the last dot put in".
* Counts: 24,898 and 1,134, or say that L⁺ was judged by graceful rests.

The repairs in 2b, 2c and the exact par form are mine and need a second reader.

## 7. Running it

```sh
cd tools/meet/referee/work_throatB
g++ -O2 -std=c++17 -o /tmp/throatB throatB.cpp
/tmp/throatB 11      # about 1 s
/tmp/throatB 13      # about 40 s, all numbers above
```
