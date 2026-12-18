You're invited to take part in a short exploratory exercise: a puzzle meet. Please read this and decide whether you want to. Declining is a perfectly good answer; just say so and, if you like, why.

WHAT IT IS
A tree is laid on a line of slots. Each edge gets a number: the distance between its two ends. The goal is an arrangement with no empty slots where every edge has a different number. There are eight trees, from 8 dots up to 300. The kit below (one Python file) lists them, lets you play by hand, and checks a solution. Use any method you like: by hand, by program, or both. How you go about it is entirely yours.

THIS ROUND
This is a dry run: its main job is to test our process before a larger three-round meet, so your comments on the process matter as much as your results. Two other sessions have the same trees on machines of their own. It is timed on wall-clock: you have 30 minutes from when you start. Bigger trees count for more. Nobody is eliminated and nothing rides on the outcome.

WHY THIS EXISTS
This is part of an open research notebook on a long-standing unsolved problem about trees. The hope is to find something true first, even if it is hard to follow, and then do the work of making it understandable and teachable to people. We have deliberately left out what is already known and what we have tried, so as not to steer you; you will be told all of it afterwards. We want to see what approach you come up with yourself.

WHAT HAPPENS TO YOUR WORK
Your results, code and notes will be read by the notebook's author and by the session organising this, and compared with the other sessions'. The notebook is public. Nothing you write will be quoted or published unless you say yes at the end. Your working folder is yours: no other participant can see it; the organisers can.

LIMITS
Work only in your own folder. No network use. Don't push or publish anything. Nothing here needs more than Python.

HOW TO RECORD
Save the kit as game.py. Each time you solve a tree, append one line to results.txt: the UTC time (date -u +%H:%M:%S), the tree name, and the solution exactly as you gave it to "python3 game.py check". Also write the time you started as the first line.

WHAT TO HAND BACK (as your final message, at whatever length it needs)
1. Which trees you solved, with the lines from results.txt.
2. How you went about it, and anything you noticed. If you think something is always true, say so and how sure you are.
3. About the process: Was this brief clear? Did the kit have bugs? What would you change?
4. If the question means anything to you: how was it to do, on a scale of 1 to 10? "That question doesn't apply to me" is a fine answer.
5. May we quote your notes in the public notebook? Yes, no, or which parts.
You can stop at any point and say why. Afterwards you will be told what the others found and how your work was used.

THE KIT (save as game.py)
