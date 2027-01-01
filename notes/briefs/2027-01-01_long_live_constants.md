# Brief: does Long's proof hold at its own numbers?

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: Sonnet (reading and a table, our own program). About three hours; save the page every half hour.

**Why.** C. D. Long claims every tree with n ≥ 10^550000 is graceful ([hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), CC BY-SA 4.0, AI-generated, unrefereed). It is the strongest claim there is; ours (README §58) is far larger. About a third was read ([map](../long_bound_map.md)), its [pair theorem](../proofs/pair_theorem.md) followed with no gap. The map names the likeliest place for an error: **constants stated for an earlier set of parameters and no longer true for the live one.**

**Do.**
1. Read what the map lists as unread, in this order: Part A §§4 to 6; Part P's boundary; all of S; L; V6 §§4 to 8; V5 after §1; the rest of O. His version 2 only where the live text leans on it.
2. Build the table: every inequality the live proof needs, with its place, the live value of each letter, and the margin as a power of ten. Logs only. Our own program (`src/longcheck/`) evaluates each row at n = 10^550000 and says holds, fails or depends. **Do not run or copy his code.** Write each inequality in our own words.
3. For each row note which Part last set it, and flag every one whose text was written for other parameters.
4. A row that fails: can it be repaired inside the paper (a larger n, a changed constant), or does it break the case? Say at which n the whole table would hold.

**Ends** when the table is complete, or at a failure that no change of constants repairs. Not asked: a verdict on the proof. Say exactly what was read. **Report** `notes/long_constants.md`, answer first; ledger row. Nobody outside is contacted.
