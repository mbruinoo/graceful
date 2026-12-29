# Checks of LONG_ARMS_7.md, one command: sh src/lobster/longarms7/run.sh   (some minutes; needs numpy, scipy, g++)
# bottom.json was written by python3 bottom.py (15 s).  build.cpp is rough.cpp's realize() with exact stretch lengths
# and one asked place; it includes ../longarms3/rough.cpp.
set -e
cd "$(dirname "$0")"
python3 check.py
g++ -O3 -std=c++17 -o build build.cpp
python3 control.py
python3 sweep.py 100 20000 1
rm -f build cert.tmp bad.tmp
