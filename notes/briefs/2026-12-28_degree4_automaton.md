# Brief: degree-4 lobsters as one automaton question (28 Dec 2026)

**Target.** The **Conjecture** of `src/lobster/DEG4.md` (at most 4 edges per node: an α-labelling except for the parity family and 201 trees), Option A,
the larger finding the author asked for. **State:** `src/lobster/RESETS4.md` §9 (middle closed, row 360) and §10 (endings: 4,580 bad rests grow to 32 million WORDS, a
sample of which look like table gaps, row 361). **Missing step:** the endings, and one certificate for the whole. **Model: Sonnet**, a new
session: the method is known, the table exists. Opus only if this shows a real obstacle. About 5 hours.

**The change.** Rows 342 and 361 counted words or kept exact sets, so like cases were never merged. The question is a standard one:
* Let N be the nondeterministic automaton that reads the spine word letter by letter: a state is (a row of the table being read, how far), with the join rule at the ends of
  rows (place q to place q), start = the cap (place 0), accept = an ending row finished. N accepts w exactly when the rows label w.
* Add to N a small automaton for the parity family (DEG4 §2, a regular set of words) and the finite list of exceptions, in every reading of the tree (both directions, every choice of spine).
* **The Conjecture follows if N accepts every word.** That is universality of a nondeterministic automaton. Method: **antichains** (De Wulf, Doyen, Henzinger, Raskin, CAV 2006; also Bonchi and Pous, POPL 2013;
  known to the helm by name, check the references): explore sets of states, but drop a set as soon as a SMALLER set has been explored, because whatever the smaller can finish the larger can too. It gives either a
  finite certificate or a shortest word that is not accepted. DEG4 §5's 5,000,000 states were without this rule, as far as its text says; check `grow.py` first.

**Do** (expected numbers first).
1. **Start small.** N from the rows of at most 3 or 4 letters only (nearly complete, §1), plus the rows for the parity family. Merge equal futures first: rows as a trie read backwards (share the endings), then
   merge states with the same continuation; drop a row that is a chain of shorter ones. Run forwards and backwards (backwards: from the far end, the set of places that can finish; the 32 million words should fall into few sets). Use the direction with fewer sets.
2. **Loop.** The run stops at a word w not accepted. Find why with a search: the shortest inner part and places that would let it through (a row useful to many words, not a row
   for w alone); prefer rows from the 582,649 stored ones, then search (backwards, short restarts, as `moves.cpp`). Add, resume. Log per round: sets kept, words refused, rows added.
   Bare runs: rows e^12 from p to p make loops; §9's place 5 will be needed.
3. A refused word whose rows are all proved impossible: complete search of the whole tree. If it has no α-labelling and is not on the list or in the parity family, it is
   a counterexample to the Conjecture: check with a second program, look for its family (repeat a part), and report at once.
4. **When N accepts everything:** save the certificate (the antichain: a finite list of sets, closed under every letter up to inclusion, each containing an accepting state when the word may end).
   A second, separate checker, sharing no code, reads the rows and the certificate only: each row from the definition; the closure letter by letter; acceptance. State the joins used, each with its reason (DEG4 §1; Kotzig 1973, Lemma 5).
5. Build 2,000 random and 500 periodic trees to 2,000 nodes from N, tested from the definition. Compare with the complete search to 27 nodes: exactly the same trees refused without the exception list.
6. Write `src/lobster/ALPHA4.md`: statement, half a page of proof with the certificate named, what is by hand and what by machine, Words table, one picture (script in `src/figs/`). Draft the referee A brief, do not launch.

**Ends the attempt if:** after 20 rounds the number of sets kept still grows with every round and no family explains it (say how it grows), or step 3 gives a counterexample. **Partial results count:** say
exactly what the certificate covers (for example, all words without a certain letter).
Code in `src/lobster/deg4/auto/`, C++, 4 cores, one command; rows and certificate in the scratch store under `deg4/` (tree names and counters only; never print the token). Short runs; write progress to the page every hour.
A fifth is yours. Report ONCE to the deputy (session id in the launch message), under 200 words. Copy nothing from the public degree-4 repository. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. Never write Proved.
