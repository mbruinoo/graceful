#!/bin/sh
# Re-check every line of the three dry-run result files with the kit's own check.
cd "$(dirname "$0")/.." && for f in dryrun/seat?.txt; do tail -n +2 "$f" | while read t name sol; do echo "$f $name $(python3 game.py check $name $sol | tail -1)"; done; done
