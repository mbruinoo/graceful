# Expected before running (degree-4 automaton, brief 2026-12-28_degree4_automaton.md)

1. Rows of at most 3 or 4 letters refuse many words already at 6 to 10 letters (bare runs need long rows).
2. Forward antichain on the whole table: the number of kept sets grows with each letter, by less than the number of words
   (x15 per letter) but by more than x2; refused words longer than 27 nodes appear between 8 and 18 letters.
3. Backward antichain: fewer sets than forward.
4. Guess: no certificate within 20 rounds. Likely outcome is a partial one (words over a smaller alphabet).
