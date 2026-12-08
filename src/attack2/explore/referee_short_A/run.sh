#!/bin/sh
# Re-run all three checks (about a minute in all).
python3 checkA.py 9 && python3 checkB.py 9 && python3 checkC.py 600
