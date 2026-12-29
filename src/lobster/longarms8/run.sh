# Checks of LONG_ARMS_8.md, one command: sh src/lobster/longarms8/run.sh   (a few minutes; python3 only)
set -e
cd "$(dirname "$0")"
for H in 1 2 3; do python3 places.py $H 20 1 1; done
echo "control: pieces of one colour, out-of-range places must appear"
for H in 1 2 3; do python3 places.py $H 5 1 1e9; done
