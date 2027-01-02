#!/bin/sh
# 0 on a named node, few leaves: about 3 minutes, one thread (end_to_end.py needs ortools)
cd "$(dirname "$0")" || exit 1
python3 low_start.py      # the two low parts, built and tested from the edges
python3 width.py          # the width W(t) from its definition, on trees with a named inner node
python3 end_to_end.py     # all principal nodes outside, moving inner opening, meeting: graceful trees with v on 0
