# One bracket at a time: the last third is a bubble sort; the rest is still open

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`stair_A`](../../tools/meet/referee/stair_A.md), [`stair_B`](../../tools/meet/referee/stair_B.md)). README §37 says which parts are **Proved**, with the repairs, and which are not.

**What was found.**

1. **Once the brackets longer than about N/3 form a staircase, one bracket at a time finishes the job, at every size (§2).** *Argued in full; not refereed.* If the outer staircase leaves at least λ − 1 slots on one side of the inner block, every filling of the block can be brought to the next staircase step. That always holds when λ ≤ (N + 4)/3. With λ slots on one side, *all* fillings of the block are joined to one another. The reason is a picture: the inner brackets can all be pushed to the right, and then they sort like cards.
2. **The local claim of [`loopstep` §5](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/loopstep/WRITEUP.md) has no counterexample (§3).** *Observation*, bounds in §3. Kotzig's conjecture itself is **not proved**: the rounds with (N + 4)/3 < λ ≤ N − 2 are open.
3. **A sharper target for the open rounds (§4).** The number of blocks can be replaced by the slot e on which λ hangs: e can always be lowered. *Observation.* This is easier to work with: one short bracket d ending up above slot e − d is enough.
4. **A second clean reduction (§5).** Kotzig's conjecture follows if jumps can always free one of the two *extreme* outer slots. *Argued*; the claim itself is an *Observation*.
5. **Where the simple arguments stop (§6).** Moving only the brackets inside one branch **Fails** (smallest failure found: λ = 4, L = 2, R = 1). In a tight block a branch can be locked: it is a union of whole classes modulo the length of its bracket.

**What this gives and does not give.** This is about Kotzig's conjecture (any two graceful trees on the same slots are joined by moving one bracket at a time; [README §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). Even a full proof would not prove the Graceful Tree Conjecture: it would say that all graceful trees can be reached from the star, not that every tree is among them. I see no consequence for it. A by-product of §2: k free slots in a row, with the other slots already joined by the brackets longer than k and k of them to the right, can be filled in at least k! ways, one for each order of the lengths.

One web search found no statement of §2; that is not a claim of novelty, and Kotzig's 1984 paper has still not been opened here. Guesses made before each run: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/stairstep/expected.md).

---

## 1. The setting, restated

```
 slots   0 . . s-1 | s . . . . . . . t | t+1 . . N
         L slots   |  M: lam slots     |  R slots        L + R = N + 1 - lam,  L, R >= 1
```

The brackets N .. λ + 1 form a staircase on the outer slots. Glue the outer slots into one node O and number the slots of M from 0 to λ − 1. What is inside is a tree on M and O, one bracket for each length 1 .. λ. Slots −L .. −1 and λ .. λ − 1 + R are all O. Every slot of M *owns* one bracket: the one towards O. A *block* is a piece of M left when O is taken away. B is the block that hangs by λ.

**Goal.** Slot 0 or slot λ − 1 is in B. Then one jump of λ continues the staircase.

**Local claim.** From every inner tree, jumps of brackets of length at most λ reach the goal, or lower the number of blocks.

**Jump rule.** Take away the bracket g of a branch G. It may be put on any two slots of which exactly one is in G.

## 2. Room on one side: push right, then sort

**Theorem (argued, not refereed).**
(a) If R ≥ λ, any two inner trees are joined by jumps of brackets of length at most λ.
(b) If R ≥ λ − 1 and L ≥ 1, every inner tree reaches the goal.
The same holds with left and right exchanged.

**Step 1: push right.** Let G be a branch, g its bracket, u the largest slot of G. Move g to (u, u + g). The slot u + g is larger than everything in G, so it is not in G, and u + g ≤ 2λ − 1 is still on the line. So this is a legal jump. The old bracket had one foot y ≤ u in G, so its left end was at most u: a jump never moves a bracket left, and each one that is not idle moves it right. So this ends. At the end every slot v owns a bracket f(v) that runs from v to v + f(v).

Call this a **word**: write f(0) f(1) … f(λ − 1). Every order of the lengths 1 .. λ is a word, because every slot hangs on something further right, so there is no loop.

```
 word 2 4 1 3     slot   0   1   2   3 | O O O O        0-2   1-O   2-3   3-O
```

**Step 2: a trade.** Let k sit at slot v and a larger length g at slot v + k. So v hangs on v + k. Two jumps trade them:

```
 before    v --k--> v+k --g--> v+k+g
 jump 1    g moves to (v, v+g)          the branch at v+k has largest slot v+k, and v+g is beyond it
 jump 2    k moves to (v+k, v+2k)       the rest of that branch still has largest slot v+k
 after     v --g--> v+g    v+k --k--> v+2k
```

The result is again a word, with k and g exchanged. Jumps can be undone, so the trade also works backwards.

**Step 3: the sort.** *Claim for k:* any two words with the lengths above k in the same order are joined. For k = 0 there is nothing to do. For k: by the claim for k − 1, the lengths 1 .. k − 1 can be put anywhere. To let k pass the next larger length g, put exactly these k − 1 lengths between them. Then g sits k slots after k, and they trade. So k can be put anywhere among the larger lengths, then the smaller ones anywhere among those. For k = λ this says that all words are joined. This proves (a). ∎

```
 3 passes 5:    . 3 5 .  ->  . 3 1 2 5 .  ->  . 5 1 2 3 .        (1 and 2 are parked in between)
```

**(b), R = λ − 1.** Only the seat of λ from slot λ − 1 to 2λ − 1 is missing now; every other seat used above ends at 2λ − 2 or earlier. Push right as in step 1, and stop if λ − 1 is ever in B: that is the goal. As long as it is not, the largest slot of B is at most λ − 2, so λ has its seat too. The pushing ends at a word. Now sort towards the word with λ at slot 0. The only step that needs the missing seat is a backward trade that brings λ from v to v + k = λ − 1. Its first jump hangs slot λ − 1 on v, which is in B: the goal is reached right there. Otherwise the sort ends with λ at slot 0, the goal. ∎

**Consequence (argued).** Suppose the brackets longer than λ form a staircase and λ ≤ (N + 4)/3. Then jumps join the line to the star. The larger side has at least (N + 1 − λ)/2 slots, and that is at least λ − 1 after rounding up. So (b) applies, λ continues the staircase, and the next λ is smaller with more room outside. When all brackets form a staircase, right slides join it to the star ([README, Theorem 3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**).

*Checks.* `word.cpp` carries out (a) jump by jump and tests every line from the definition: 3,213 random inner trees with λ from 1 to 15, 57,030 jumps, 0 bad ones, every one sorted. The number of jumps is not small (444 for one tree with λ = 15); the point is that it always works.

## 3. The local claim: attacked, not broken

**Observation.**
* *Every inner tree* (`idx.cpp`): λ = 4 .. 7 with L from 1 to 4 and R in 1, 2, 4, and λ = 8 with margins (1,2), (2,2), (1,3), (1,7). The block count drops, or the goal is reached, in at most 4 jumps; the goal itself in at most 5. 0 failures.
* *All free sets that are intervals* (`holes.cpp`): on up to 9 slots every such set has all its fillings joined, tight margins included.

The claim does **not** extend to free slots with gaps. Smallest failure: 4 slots, free slots 0 and 3, brackets 1 and 2; the two fillings are not joined. So "any set of free slots" cannot be the induction hypothesis.

## 4. A better measure: where λ hangs

By symmetry let λ sit on e ~ e + λ with e ≥ 1. Then R ≥ e + 1.

**Claim E.** Jumps of brackets shorter than λ bring some slot below e into B. Then λ moves to that slot, and e has dropped. At e = 0 we are at the goal.

Claim E gives every remaining round, hence Kotzig's conjecture. It is a single yes-or-no question for each e, and short brackets are strong here: a length d ≤ e can always run to the right, and if slot e − d is anywhere below the bracket d, one jump to (e − d, e) wins.

**Observation.** 0 failures:

| what | bound | most jumps before λ moves |
|---|---|---|
| every inner tree, e ≤ 5, L ≤ 3, R = e + 1 or e + 2 | λ = 4 .. 8 | 5 |
| every inner tree, (L, R, e) = (1,2,1), (2,3,2), (1,6,5) | λ = 9 | 5 |
| random inner trees, any margins | λ = 6 .. 16, about 8.0 million (1 undecided) | 6 |
| hill-climbing for hard trees | λ = 14 and 20, about 2.3 million | 5 |

Larger searches also found no failure but were cut off by a size limit on some trees: 344 of 188,642 random trees with λ = 10 .. 40, and 57 of 11,361 in one hill-climb at λ = 60. Those are undecided. Climbs at λ = 40, 100 and 200 (158,971 trees) never needed more than 3 jumps. The hard trees get rarer with size.

*A short cast is not enough.* Bracket 1, the brackets on the way out of slot e − 1, and those on the way out of the owner of 1 do it for every tree with L = 1, R = 2, e = 1 and λ = 5, 7, 8. It **Fails** in general, for instance λ = 6, L = 3, R = 5, e = 4: 6 on 4~10, 5 on −2~3, 4 on 2~6, 3 on −3~0, 2 on −1~1, 1 on 5~6.

## 5. A second reduction: free an extreme slot

A **box** (λ; L, R) is the inner picture of §1 for any L, R ≥ 0 that are not both 0. The whole line on slots 0..N is the box (N; 0, 1): glue nothing, and call slot N the node O. Say a box is *joined* if any two of its trees are joined by jumps.

**Claim X.** Take a box with L + R ≥ 2, but not L = R = 1. Jumps reach a tree with no inner bracket on one extreme outer slot: −L or λ − 1 + R when both sides have slots, the one that exists when L or R is 0.

**Claim X joins every box, so it gives Kotzig's conjecture (argued).** Go by the total length, then by λ.
* *(λ; 0, 1).* λ can only be 0~λ. So slot 0 is glued to O, and what is left is the box (λ − 1; 1, 1).
* *(λ; 1, 1).* λ is −1~(λ − 1) or 0~λ. What is left is (λ − 1; 1, 2) or (λ − 1; 2, 1), each joined. The star at slot 0 has both slot 0 and slot λ − 1 in B, so one jump of λ leads from one kind to the other.
* *All other boxes.* Trees that leave the right extreme unused form the box (λ; L, R − 1); those that leave the left one unused form (λ; L − 1, R). Both are joined. If L, R ≥ 1 some tree leaves both unused. By Claim X every tree reaches one of the two kinds. ∎

By §2 the boxes with L ≥ λ or R ≥ λ are joined anyway.

*When is a bracket g on an extreme slot stuck?* Every other seat of g frees it, so g is stuck only if its branch is locked (§6), and this forces g ≥ R on the right, g ≥ L on the left. Only long brackets can be stuck.

**Observation** (`extreme.cpp`, every tree): 0 failures in the boxes with λ = 2 .. 7 and (L, R) = (0,2), (0,3), (1,2), (1,3), (2,2), (2,3), (1,5), (3,3), and λ = 8 with (0,2), (0,3), (0,5), (1,2), (1,3), (2,2). At most 8 jumps when L = 0, at most 6 when L, R ≥ 1. The number of jumps needed grows slowly with λ here, so I do not expect a proof that looks at a bounded number of jumps.

## 6. The missing case, and why it is hard

**The owner walk (argued).** Let e₁ own λ, e₂ own the length e₁, e₃ own the length e₂, and so on. Slot 0 is the only slot that is not a length, so the walk ends at 0. Let i be the first index with slot 0 below (or equal to) eᵢ. If i = 1 we are at the goal. Otherwise move the length a = eᵢ₋₁ to (0, a). If slot a is not below eᵢ this is legal, slot 0 is now below a, and i has dropped. This replaces the pigeonhole of `loopstep` §5 and says exactly what is missing: **the case where a itself is below eᵢ.**

**Peeling (argued, both margins at least λ − 1).** In that case let D be everything below eᵢ, and hang D by a on slot 0, from the left. Let t be the largest slot of D.
* If some eⱼ with j < i is on the way from t to 0 (eⱼ = a included), move a to (t, t + a). The way is turned round, and the old parent of the first such eⱼ now owns that length with slot 0 below it. So i drops.
* If not, let T be the branch at 0 that holds t. Hang T on t, to the right. If a is in T, the jump to (0, a) is now legal. If not, D has become smaller; repeat.

§2 covers this case and more; peeling needs far fewer jumps.

**Observation** (`peel.cpp`, every inner tree): moving only brackets owned inside D lowers i without exception for R = λ − 2, λ − 1 and λ in the boxes tried (λ ≤ 8), in at most 2 jumps. With less room it **Fails**: first at λ = 4, L = 2, R = 1 (2 of 82 trees); with L = 1, at λ = 6, R = 2 (2 of 2,010). A typical lock is D = {0, x, a}, with the lengths x, a − x and a on it: none of the three can leave. A bracket from outside D is then needed, and there always was one.

**What a lock looks like.** A branch G cannot be moved by its bracket g exactly when every seat of g with one foot in G is the present one. So, apart from that seat, G is a union of whole classes modulo g, cut off by the ends of the line. Room on one side means there are no such ends, which is why §2 works.

**What would finish it.** Claim X, or Claim E for (N + 4)/3 < λ ≤ N − 2. The tightest version is the second round: L = 1, R = 2, e = 1, one slot (0) to be brought below one bracket (1). I have no proof even of that for all λ.

**Whole lines.** Say slot N is not a leaf. *Observation:* jumps lower the number of brackets at N, never raising it on the way: 0 failures on every line to 10 nodes, at most 7 jumps (`endn.cpp`). By induction on size this too would give Kotzig's conjecture. Raising the number at slot 0 has not failed either, to 9 nodes, but needs up to 9 jumps (`deg0.cpp`). And "always jump left" **Fails**: at 5 nodes 0-4 1-4 0-2 2-3 has no jump to the left (`minima.cpp`).

## 7. Commands

```sh
cd src/stairstep; mkdir -p out
for p in *.cpp; do g++ -O2 -w -o out/${p%.cpp} $p; done
out/word 1 6 3000 1; out/word 7 9 200 2; out/word 10 12 10 3; out/word 13 15 3 4      # section 2
out/idx 7 2 2; out/idx 8 1 3; out/holes 7; out/holes 8 6                               # section 3
out/slide_e 8 1 2 1; out/slide_e 9 2 3 2; out/recbig 6 9 128 20 1 0; out/recbig 10 16 128 25 7 1; out/climb 20 1 2 1 45 1 30000   # section 4
out/recipe 8 1 2 1 67; out/recbig 6 9 67 12 1 0                                       # section 4, the short cast
out/peel 7 0 7; out/peel 7 1 2 6; out/endn 9; out/deg0 8; out/minima 8                 # section 6
out/extreme 7 1 2; out/extreme 8 0 2                                                  # section 5
out/canon 10 15 5000 1 0                                                              # four safe seats per bracket: not enough at lam = 10
```
