for mk in "6 12" "5 26" "5 27" "6 26" "6 27" "6 28" "6 29" "6 30"; do echo "$mk $(python3 sat3.py $mk --time 280 --workers 8 | head -1)"; done
