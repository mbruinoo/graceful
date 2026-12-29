# sh run.sh ROWS : referee A's checks (ROWS = the unpacked rows file). About an hour, mostly ./small 22; 8 GB.
set -e
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d)
for p in rowcheck walk small whole; do g++ -O3 -march=native -std=c++17 -pthread -o "$d/$p" "$here/$p.cpp"; done
"$d/rowcheck" "$1"; "$d/walk" "$1"; NOPAR=1 "$d/walk" "$1"; "$d/small" 22; "$d/whole" "$1"
