#!/bin/bash
# refeat.sh: rebuild every feature table from its rows
cd "$(dirname "$0")"; { for f in out/s_*.tsv; do echo $f ${f/s_/f_}; done; for f in out/xr_*.tsv; do echo $f ${f/xr_/x_}; done; } | xargs -P 4 -L 1 bash -c './feats < $0 > $1'
