#!/usr/bin/env python3
"""Pass live-search frames through unchanged and keep a small progress log.
usage: ... 2> >(depthlog.py LOG.csv | relay_tail.py "title")
Each frame becomes one CSV row: tree number, vertices placed now, furthest so far, positions tried, seconds."""
import sys, re
log = open(sys.argv[1], "a")
pat = re.compile(r"tree (\d+) of \d+ \(\d+ vertices\): (\d+) placed now, furthest so far (\d+); (\d+) positions tried, (\d+) s")
for line in sys.stdin:
    sys.stdout.write(line); sys.stdout.flush()
    m = pat.search(line)
    if m:
        end = re.search(r'"end":"(\w+)"', line)
        log.write(",".join(m.groups()) + "," + (end.group(1) if end else "") + "\n"); log.flush()
