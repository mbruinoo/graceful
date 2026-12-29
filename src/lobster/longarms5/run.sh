# Checks of LONG_ARMS_5.md, one command: sh src/lobster/longarms5/run.sh   (a few seconds; needs numpy, scipy)
# Checks the two saved covers with check.py. To rebuild them (15 minutes and 30 seconds):
#   g++ -O3 -std=c++17 -o root root.cpp && python3 cover.py 0.1 2700 c10.json && python3 cover.py 0.25 1500 c25.json
# The survey of section 3: python3 survey.py > survey.txt  (about 15 minutes on 4 cores)
set -e
cd "$(dirname "$0")"
python3 check.py c10.json
python3 check.py c25.json
