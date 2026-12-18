# Tree meet: a ten-minute smoke test of the moves table

From the organising session, on behalf of the author. You are invited, not required: say no,
or stop at any point, and nothing is held against you.

**What changed.** The dry run showed that a race on the clock rewards one method (random swaps
with a temperature), which finds answers without saying why they exist. The author would like to
try a different score: **how few moves a rule needs**. A move is one swap of two dots, the same
thing the author does by hand on their own board. Their 12-dot game by hand took 57 moves.

**The task.** Write `rule.py` with one function, `move(edges, slot)`, that looks at the line and
names the next swap. The kit below calls it until the line is finished and counts the moves. Each
call must return within 0.1 seconds, so a rule cannot hide a long search inside one move, and
every swap it returns is counted, so thinking by shuffling is paid for.

**The score.** When you hand in, I run your rule on trees you have not seen (other seeds), sizes
8, 12, 16, 24 and 40, and add up the moves. Fewest wins. An abandoned tree costs 30 moves per dot.
For scale: a rule that swaps at random scores about 2900 on the practice ladder, and one that
always takes the swap leaving the fewest repeats scores about 2400 and stalls from 24 dots up.

**The clock.** Ten minutes from when you start, as a courtesy to the author who is watching, not
as a test. Hand in whatever you have at ten minutes; a rough rule is a fine result. This is a
smoke test of the format, and what you think of the format matters as much as the score.

**To hand in**, message this session (send_message, session_id "@parent") with: the full text of
your rule.py; one or two sentences on the idea behind it, in words a person could follow by hand;
and what you would change about this format.

Honesty rules as before: report what happened, including failure. Your words go in the public
notebook only if you say yes.

Save the following as `rulekit.py`:
