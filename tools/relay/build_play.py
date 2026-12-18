#!/usr/bin/env python3
"""Copy tools/relay/play.html into the PLAY constant of tools/relay/index.ts (the relay is one file).
Edit play.html, run this, then redeploy index.ts.  play.html must not contain a backslash, a backtick or "${"."""
import os, re
d = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(d, "play.html")).read().strip()
assert "\\" not in h and "`" not in h and "${" not in h
f = os.path.join(d, "index.ts"); s = open(f).read()
a, b = "const PLAY = `", "`; // END PLAY\n"
i, j = s.index(a) + len(a), s.index(b)
open(f, "w").write(s[:i] + h + s[j:])
