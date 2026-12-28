# Brief: degree-4 lobsters, the endings by growing suffixes (28 Dec 2026)

**Same thread** as `2026-12-28_degree4_bare.md` (target, hits, credits, rules as there; state: `src/lobster/RESETS4.md` §9, §10). **Model: Sonnet**:
a finite computation with a known plan. About 4 hours.

**The plan: look from the far end, and only at suffixes that are not full.** For a suffix z (letters up to and including the far end leaf) let
F(z) = the places p in {0, 1, 2} from which z can be finished, by one block or by a first stretch p → q and then F of what is left. Call z **full** if F(z) = {0, 1, 2}.
* If z is not full at p, take ANY listed first stretch s of z from p, p → q (§9 gives one as soon as z is long enough). Then q is not in F(z without s).
  So **every long suffix that is not full is s · y with y shorter and not full at the place where s arrives.** The candidates are therefore
  (list of first stretches) × (suffixes not full), matched on the place q. Nothing else has to be looked at.
* Each candidate is then tried with all its OTHER first stretches (any row of the table that is a prefix of it, not only the listed one), and leaves as soon as one ends in F.
  So most should die at the first or second try. Even 200,000 stretches × 5,000 suffixes is 10^9 cheap look-ups: C++, tries for the rows, a hash for the suffixes, 4 cores; share the prefixes.
* Only what survives this is searched for a new block (backwards, short restarts), and each new row goes back into the table.
* Repeat with the survivors as the new suffixes not full. **Done when no new ones appear**, or when what appears is the parity family (DEG4 §2) and suffixes of it,
  which must be recognised by the letters and the count, for all lengths at once.
The state inside a bare run (place 5 with at least 4 bare nodes ahead, §9) is a fourth place: carry it the same way, and the suffixes that are s followed by bare nodes to the end.

**In order** (expected counts written first).
1. All suffixes to 5 or 6 letters: F exactly as far as the rows go; search the gaps (989 undecided rests). How many are not full at each length?
2. The loop above. Print the number not full by length. The decisive question: does it fall to the forced kinds only?
3. The forced kinds never become full (DEG4 §6: the place is fixed mod 2 or 3). For each: which places are not in F, for all lengths, by the congruence; and that the walk from the first end leaf
   arrives on an allowed place unless the tree has the parity property. This needs a sentence of argument for each kind, not only a table. Words that begin outside a kind and end
   inside it need the walk to arrive on the right residue: that is where a second stretch into the kind must be offered (two arrivals that differ mod 2, or all residues mod 3).
   If some such word cannot, it is a candidate counterexample to the Conjecture: complete search at three sizes, and report at once.
4. If it closes: the bound N from which every tree is covered; sizes 28 to N; the induction written out in half a page; 2,000 random and 500 periodic trees to 2,000 nodes
   built from the lists, each tested from the definition; one command that checks everything from the stored rows.
5. Then draft the brief for referee A (own programs, from the text, reading the rows cold). Commit it, do not launch.

**Ends the attempt if:** the number of suffixes not full keeps growing with length outside the forced kinds (name the family), or step 3 finds a word that cannot be repaired.
Rewrite the opening of `RESETS4.md` to the result; move §1 to §8 to the end as history. Report ONCE to the deputy, under 200 words. Never write Proved.
