# chk6.sh DIR : check7.py on every certificate in DIR not yet checked, one after another; results in DIR.chk/
d=$1; mkdir -p $d.chk; for f in $d/*.txt; do b="$d.chk/$(basename "$f")"; [ -s "$b" ] && [ "$b" -nt "$f" ] || timeout 600 python3 src/skel/check7.py "$f" -tests 100 > "$b.tmp" 2>&1; [ -s "$b.tmp" ] && mv "$b.tmp" "$b"; echo "$(basename "$f") | $(tail -1 "$b")"; done
