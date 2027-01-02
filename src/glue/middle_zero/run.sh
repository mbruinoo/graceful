#!/bin/sh
# 0 on a named node, middle case: about 5 minutes, one thread, no packages (the figure needs matplotlib)
cd "$(dirname "$0")" || exit 1
python3 starts.py            # every shape near v has a start (-v lists them)
python3 check.py 1500        # the table applied to random trees and tested from the edges
python3 routes.py            # routes B and C carried out with the new start, numbers only
